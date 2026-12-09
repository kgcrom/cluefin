from typing import Any

from textual.widgets import Static


class MarketOverviewBar(Static):
    """장세(KOSPI200 60일선 대비) 한 줄 바. 화면의 워커가 `update_regime` 으로 채운다."""

    DEFAULT_CSS = """
    MarketOverviewBar {
        height: 1;
        background: $surface;
        color: $text;
        padding: 0 1;
    }
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._regime_text: str = ""

    def update_regime(self, text: str) -> None:
        """장세 칸을 갱신한다."""
        self._regime_text = text
        self._refresh_text()

    def _refresh_text(self) -> None:
        self.update(self._regime_text or "Market data loading...")

    @staticmethod
    def format_regime_cell(closes: list[float], window: int = 60, label: str = "KOSPI200") -> str:
        """마지막 종가와 최근 `window` 영업일 종가 평균의 괴리(%)·위/아래.

        정보 표시용이다(장세 필터는 3그룹 성과를 개선하지 못했다 — 메모리). `closes` 는 날짜
        오름차순이어야 한다. `window` 개 미만이거나 평균이 0이면 계산할 수 없으므로 "—" 를 보인다 —
        KIS 호출이 실패했을 때도 호출부가 같은 값을 넘긴다.
        """
        if len(closes) < window:
            return f"{label} —"
        last = closes[-1]
        moving_average = sum(closes[-window:]) / window
        if moving_average == 0:
            return f"{label} —"
        pct = (last - moving_average) / moving_average * 100
        sign = "+" if pct >= 0 else ""
        direction = "위" if pct >= 0 else "아래"
        return f"{label} {last:,.0f} · {window}일선 {sign}{pct:.1f}% {direction}"
