"""The local DuckDB file behind `cache *`: where it lives, its schema, and how it is opened.

DuckDB allows one writing process per file, and while it writes no other process can open
the file at all — not even read-only. `cache load` is the only writer; every other command
opens with ``read_only=True`` and turns the lock error into a message instead of a trace.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import duckdb

from cluefin_openapi_cli.errors import EXIT_UNEXPECTED, EXIT_USAGE, CliError

__all__ = ["CACHE_DIR_ENV", "SCHEMA", "cache_path", "open_store", "status"]

CACHE_DIR_ENV = "CLUEFIN_CACHE_DIR"
_FILE_NAME = "market.duckdb"

SCHEMA = (
    # 기업정보: one row per stock, delisted ones kept (survivorship).
    """
    CREATE TABLE IF NOT EXISTS company (
      code TEXT PRIMARY KEY,
      name TEXT,
      market TEXT,
      kind TEXT,
      sector TEXT,
      industry TEXT,
      corp_code TEXT,
      settle_month SMALLINT,
      listed_on DATE,
      delisted_on DATE,
      list_count BIGINT,
      is_admin BOOLEAN,
      is_halted BOOLEAN,
      seen_on DATE,
      updated_at TIMESTAMP
    )
    """,
    # 차트: stock and index daily bars; unadjusted prices, adjusted = close * adj_factor.
    """
    CREATE TABLE IF NOT EXISTS ohlcv (
      code TEXT,
      date DATE,
      open DOUBLE,
      high DOUBLE,
      low DOUBLE,
      close DOUBLE,
      volume DOUBLE,
      value DOUBLE,
      adj_factor DOUBLE DEFAULT 1.0,
      lock_code TEXT,
      prtt_rate DOUBLE,
      reval_code TEXT,
      loaded_at TIMESTAMP,
      PRIMARY KEY (code, date)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS load_log (
      run_at TIMESTAMP,
      kind TEXT,
      codes INTEGER,
      rows INTEGER,
      replaced INTEGER,
      errors INTEGER,
      seconds DOUBLE
    )
    """,
    # 시장금리·환율: ECOS daily series by `rates.RATE_SERIES` slug. Rate slugs are annual percent as
    # published (3.5 = 3.5%); `usdkrw` is a level (원/달러 매매기준율), not a percent.
    """
    CREATE TABLE IF NOT EXISTS rates (
      series TEXT,
      date DATE,
      value DOUBLE,
      loaded_at TIMESTAMP,
      PRIMARY KEY (series, date)
    )
    """,
    # 키움 테마 스냅샷: Kiwoom answers with today's values only, so each day is kept under its own as_of.
    """
    CREATE TABLE IF NOT EXISTS theme (
      as_of DATE,
      theme_code TEXT,
      name TEXT,
      stock_count INTEGER,
      change_pct DOUBLE,
      period_return_pct DOUBLE,
      period_days INTEGER,
      rising INTEGER,
      falling INTEGER,
      main_stocks TEXT,
      loaded_at TIMESTAMP,
      PRIMARY KEY (as_of, theme_code)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS theme_member (
      as_of DATE,
      theme_code TEXT,
      code TEXT,
      name TEXT,
      change_pct DOUBLE,
      period_return_pct DOUBLE,
      PRIMARY KEY (as_of, theme_code, code)
    )
    """,
    # The earliest day each code's bars were fetched from, so a start moved earlier is backfilled.
    """
    CREATE TABLE IF NOT EXISTS bar_log (
      code TEXT PRIMARY KEY,
      fetched_from DATE
    )
    """,
    # How far each stock's adj_factor is known to be current (cache/adjust.py).
    """
    CREATE TABLE IF NOT EXISTS adj_log (
      code TEXT PRIMARY KEY,
      checked_through DATE,
      computed_at TIMESTAMP
    )
    """,
    # Codes already checked as delisting candidates, so basic-info is not asked twice.
    """
    CREATE TABLE IF NOT EXISTS probe_log (
      code TEXT PRIMARY KEY,
      mket_id_cd TEXT,
      scty_grp_id_cd TEXT,
      delisted_on DATE,
      checked_at TIMESTAMP
    )
    """,
    # 기저율(cache base-rate) 표본: sampled trading days' trend-setup state × market-cap tercile,
    # built by `cache base-rate build` (cache/baserate.py). `state` is one of g1/g2/g3/none —
    # illiquid stocks are dropped (same as the backtest universe, `trend_setup`'s "거래대금" gate).
    """
    CREATE TABLE IF NOT EXISTS setup_state (
      sample_date DATE,
      code TEXT,
      market TEXT,
      state TEXT,
      mcap_bucket SMALLINT,
      mcap DOUBLE,
      adj_close DOUBLE,
      index_code TEXT,
      index_close DOUBLE,
      PRIMARY KEY (sample_date, code)
    )
    """,
    # What built `setup_state`: the judging code's fingerprint and the stride (cache/baserate.py). A build
    # whose fingerprint differs empties `setup_state` and samples again from scratch.
    """
    CREATE TABLE IF NOT EXISTS setup_state_meta (
      key TEXT PRIMARY KEY,
      value TEXT
    )
    """,
    # DART fnlttMultiAcnt(다중회사 주요계정) 연간(reprt_code 11011) 주요계정: one row per
    # (code, year, account_nm). `basis` is CFS (연결) when the company files one, else OFS
    # (별도) — there is no 지배/비지배 split and no cash-flow line (cache/financials.py).
    """
    CREATE TABLE IF NOT EXISTS financials (
      code TEXT,
      year TEXT,
      reprt_code TEXT,
      basis TEXT,
      account_nm TEXT,
      amount DOUBLE,
      currency TEXT,
      loaded_at TIMESTAMP,
      PRIMARY KEY (code, year, account_nm)
    )
    """,
    # DART fnlttMultiAcnt 분기·반기 보고서(1Q 11013, 반기 11012, 3Q 11014) 주요계정, one row per
    # (code, year, quarter, account_nm). For income-statement lines `amount` is that quarter's three
    # months, `cum_amount` the year-to-date total and `prior_cum_amount` the same filing's prior-year
    # year-to-date comparative; balance-sheet lines have only `amount` (the quarter-end balance)
    # (cache/financials_quarterly.py).
    """
    CREATE TABLE IF NOT EXISTS financials_quarterly (
      code TEXT,
      year TEXT,
      quarter SMALLINT,
      reprt_code TEXT,
      basis TEXT,
      account_nm TEXT,
      amount DOUBLE,
      cum_amount DOUBLE,
      prior_cum_amount DOUBLE,
      currency TEXT,
      loaded_at TIMESTAMP,
      PRIMARY KEY (code, year, quarter, account_nm)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS financials_quarterly_fetch_log (
      code TEXT,
      year TEXT,
      quarter SMALLINT,
      status TEXT,
      fetched_at TIMESTAMP,
      PRIMARY KEY (code, year, quarter)
    )
    """,
    # Quarter (3-month) and trailing-twelve-month figures derived from `financials_quarterly` +
    # `financials` — rebuilt whole after every quarterly load, never written by hand. Account names
    # are folded (`financials.ACCOUNT_ALIASES`); quarter 4 comes from the annual report.
    """
    CREATE TABLE IF NOT EXISTS financials_ttm (
      code TEXT,
      year TEXT,
      quarter SMALLINT,
      account_nm TEXT,
      quarter_amount DOUBLE,
      ttm_amount DOUBLE,
      basis TEXT,
      PRIMARY KEY (code, year, quarter, account_nm)
    )
    """,
    # (code, year) pairs already asked of DART, success or not — so a company with no filing
    # for a year (013) is not re-queried on every `cache load` (cache/financials.py).
    """
    CREATE TABLE IF NOT EXISTS financials_fetch_log (
      code TEXT,
      year TEXT,
      status TEXT,
      fetched_at TIMESTAMP,
      PRIMARY KEY (code, year)
    )
    """,
)


def cache_path() -> Path:
    """`$CLUEFIN_CACHE_DIR/market.duckdb`, defaulting to `~/.cache/cluefin/`."""

    base = os.environ.get(CACHE_DIR_ENV, "").strip()
    directory = Path(base).expanduser() if base else Path.home() / ".cache" / "cluefin"
    return directory / _FILE_NAME


def open_store(path: Path | str | None = None, *, read_only: bool = False) -> duckdb.DuckDBPyConnection:
    """Open the cache. Writers create the file and schema; readers need an existing file.

    ``path=":memory:"`` gives an empty in-memory store with the schema (tests).
    """

    if path == ":memory:":
        conn = duckdb.connect(":memory:")
        _apply_schema(conn)
        return conn

    target = Path(path) if path is not None else cache_path()
    if read_only and not target.exists():
        raise CliError(
            f"No cache at {target}.",
            exit_code=EXIT_USAGE,
            error_type="CacheMissing",
            hint="Run `cache load` first (it needs broker credentials and takes a while).",
            data={"path": str(target)},
        )
    if not read_only:
        target.parent.mkdir(parents=True, exist_ok=True)
    try:
        conn = duckdb.connect(str(target), read_only=read_only)
    except duckdb.IOException as exc:
        if "lock" not in str(exc).lower():
            raise
        raise CliError(
            f"The cache at {target} is locked by another process.",
            exit_code=EXIT_UNEXPECTED,
            error_type="CacheLocked",
            retryable=True,
            hint="A `cache load` is probably running; DuckDB allows no readers while it writes. Retry after it ends.",
            data={"path": str(target)},
        ) from exc
    if not read_only:
        _apply_schema(conn)
    return conn


# Columns added after a table first shipped; CREATE TABLE IF NOT EXISTS leaves old files without them.
_ADDED_COLUMNS = (
    "ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS lock_code TEXT",
    "ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS prtt_rate DOUBLE",
    "ALTER TABLE ohlcv ADD COLUMN IF NOT EXISTS reval_code TEXT",
    "ALTER TABLE probe_log ADD COLUMN IF NOT EXISTS scty_grp_id_cd TEXT",
)


def _apply_schema(conn: duckdb.DuckDBPyConnection) -> None:
    for statement in (*SCHEMA, *_ADDED_COLUMNS):
        conn.execute(statement)


def _scalar_row(conn: duckdb.DuckDBPyConnection, sql: str) -> tuple[Any, ...]:
    row = conn.execute(sql).fetchone()
    return tuple(row) if row else ()


def _iso(value: Any) -> str | None:
    return value.isoformat() if value is not None else None


def status(conn: duckdb.DuckDBPyConnection) -> dict[str, Any]:
    """Row counts, date span and the last load per kind."""

    listed, delisted = _scalar_row(
        conn,
        "SELECT count(*) FILTER (WHERE delisted_on IS NULL), count(*) FILTER (WHERE delisted_on IS NOT NULL) "
        "FROM company",
    )
    rows, codes, first, last = _scalar_row(
        conn, "SELECT count(*), count(DISTINCT code), min(date), max(date) FROM ohlcv"
    )
    rates = conn.execute(
        "SELECT series, count(*), min(date), max(date) FROM rates GROUP BY series ORDER BY series"
    ).fetchall()
    snapshots, theme_first, theme_last = _scalar_row(
        conn, "SELECT count(DISTINCT as_of), min(as_of), max(as_of) FROM theme"
    )
    fin_codes, fin_years_first, fin_years_last = _scalar_row(
        conn, "SELECT count(DISTINCT code), min(year), max(year) FROM financials"
    )
    q_codes, q_first, q_last = _scalar_row(
        conn,
        "SELECT count(DISTINCT code), min(year || 'Q' || quarter), max(year || 'Q' || quarter) FROM financials_quarterly",
    )
    q_log = dict(conn.execute("SELECT status, count(*) FROM financials_quarterly_fetch_log GROUP BY status").fetchall())
    loads = conn.execute(
        "SELECT kind, max(run_at) FROM load_log GROUP BY kind ORDER BY kind",
    ).fetchall()
    return {
        "company": {"listed": listed, "delisted": delisted},
        "ohlcv": {"rows": rows, "codes": codes, "first_date": _iso(first), "last_date": _iso(last)},
        "rates": {
            series: {"rows": rows, "first_date": _iso(first), "last_date": _iso(last)}
            for series, rows, first, last in rates
        },
        "theme": {"snapshots": snapshots, "first_date": _iso(theme_first), "last_date": _iso(theme_last)},
        "financials": {"codes": fin_codes, "first_year": fin_years_first, "last_year": fin_years_last},
        "financials_quarterly": {"codes": q_codes, "first_period": q_first, "last_period": q_last, "fetch_log": q_log},
        "last_load": {kind: _iso(run_at) for kind, run_at in loads},
    }
