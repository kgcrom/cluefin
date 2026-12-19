"""Integration tests for NH PLUG 국내·해외주식 통합 손익 API (`/common/inquiry/v1/*`).

조회 전용이다. 계좌번호는 `/n2/acctinfo` 에서 호출 환경에 맞는 것을 고른다(conftest).
"""

from datetime import date, timedelta

import pytest

from cluefin_openapi.nhplug._exceptions import NHPlugAPIError
from cluefin_openapi.nhplug._http_client import HttpClient
from cluefin_openapi.nhplug._model import SUCCESS_RSP_CODES

from ._integration_helpers import skip_if_env_blocked
from ._response_shape import assert_matches_spec

# 문서의 제비용 `sdr_xps` 는 실서버에서 `sdr_xps1` 로 온다 — 모델은 실서버 이름만 둔다 (VENDOR_DOC_ERRATA.md).
_PERIOD = {
    "iqr_sta_dt": (date.today() - timedelta(days=365)).strftime("%Y%m%d"),
    "iqr_end_dt": date.today().strftime("%Y%m%d"),
    "bnc_tp_cd": "0",
    "dmt_ose_dit_cd": "0",
    "iqr_dit": "1",
    "fc_sec_trd_nat_cd": "000",
}


@pytest.mark.integration
def test_period_pnl(client: HttpClient, krstock_account: str):
    """기간손익 (국내·해외 전체, 최근 1년)."""
    try:
        response = client.common.period_pnl(act_no=krstock_account, **_PERIOD)
    except NHPlugAPIError as e:
        skip_if_env_blocked(e)

    assert response.body.rsp_cd in SUCCESS_RSP_CODES
    assert_matches_spec(client, response)


@pytest.mark.integration
def test_trading_pnl(client: HttpClient, krstock_account: str):
    """종목별실현손익현황 (국내·해외 전체, 최근 1년)."""
    try:
        response = client.common.trading_pnl(act_no=krstock_account, **_PERIOD)
    except NHPlugAPIError as e:
        skip_if_env_blocked(e)

    assert response.body.rsp_cd in SUCCESS_RSP_CODES
    assert_matches_spec(client, response)


@pytest.mark.integration
def test_period_pnl_detail(client: HttpClient, krstock_account: str):
    """기간손익 상세 — 기간손익 목록의 첫 주문일자로 조회한다. 거래가 없으면 skip."""
    try:
        period = client.common.period_pnl(act_no=krstock_account, **_PERIOD)
    except NHPlugAPIError as e:
        skip_if_env_blocked(e)
    rows = period.body.output_0 or []
    if not rows or not rows[0].orr_dt:
        pytest.skip("최근 1년 거래가 없어 상세를 조회할 주문일자가 없다")

    try:
        response = client.common.period_pnl_detail(
            act_no=krstock_account,
            bnc_tp_cd="0",
            iqr_dit="1",
            orr_dt=rows[0].orr_dt,
            fc_sec_trd_nat_cd="000",
            cur_cd="KRW",
        )
    except NHPlugAPIError as e:
        skip_if_env_blocked(e)

    assert response.body.rsp_cd in SUCCESS_RSP_CODES
    assert_matches_spec(client, response)
