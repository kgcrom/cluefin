from typing import Any, Literal

from cluefin_openapi.nhplug._common_types import (
    AccountList,
    CommonInquiryPeriodPnl,
    CommonInquiryPeriodPnlDetail,
    CommonInquiryTradingPnl,
    WebsocketCloseResponse,
)
from cluefin_openapi.nhplug._exceptions import raise_for_rsp_cd
from cluefin_openapi.nhplug._http_client import HttpClient
from cluefin_openapi.nhplug._model import NHPlugHttpHeader, NHPlugHttpResponse

# 잔고유형코드 (bnc_tp_cd)
BalanceTypeCode = Literal[
    "0",  # 전체
    "1",  # 온주
    "2",  # 소수점
]

# 국내해외구분코드 (dmt_ose_dit_cd) — 종목(iem_cd)을 지정하면 1·2 중 하나여야 한다.
DomesticOverseasCode = Literal[
    "0",  # 전체
    "1",  # 국내
    "2",  # 해외
]

# 외화증권거래국가코드 (fc_sec_trd_nat_cd) — 000 은 periodPnl·tradingPnl 에선 전체(종목 지정 시 국내),
# periodPnlDetail 에선 국내.
PnlNationCode = Literal["000", "200", "070", "120", "160", "170"]

# 통화코드 (cur_cd) — periodPnl·tradingPnl 은 000(전체), periodPnlDetail 은 KRW 를 쓴다.
PnlCurrencyCode = Literal["000", "KRW", "USD", "CNY", "HKD", "JPY"]


class Common:
    """공통 (계좌·실시간 세션·국내/해외 통합 손익) — 자산군과 무관한 플랫폼 공통 API.

    명세 정본: https://www.nhplug.com/openapi-docs/common/llms-full.txt
    (2026-12 개정으로 자산군 openapi.json 은 없어졌다)
    """

    def __init__(self, client: HttpClient):
        self.client = client

    def get_account_list(self, cts: str | None = None) -> NHPlugHttpResponse[AccountList]:
        """계좌 목록 조회 (`POST /n2/acctinfo`).

        모든 자산군 조회·주문 API 는 계좌번호(`act_no`)를 입력으로 요구하므로
        토큰 발급 후 가장 먼저 호출한다. `acct_type` 이 호출 환경과 일치하는
        계좌를 선택할 것 (01·02: 운영 전용, 03: 모의투자 전용).

        Args:
            cts: 연속거래키. 이전 응답 헤더 `cts_flag` 가 "Y" 면 그 `cts` 값을 전달.
        """
        response = self.client.post("/n2/acctinfo", cts=cts)
        data = response.json()
        raise_for_rsp_cd(data)
        header = NHPlugHttpHeader.model_validate(dict(response.headers))
        body = AccountList.model_validate(data)
        return NHPlugHttpResponse(header=header, body=body)

    def close_websocket_session(self) -> NHPlugHttpResponse[WebsocketCloseResponse]:
        """실시간(Websocket) 세션해제 (`POST /websocket/close/session`).

        현재 토큰으로 열려 있는 실시간 WebSocket 세션을 서버측에서 정리한다.
        """
        response = self.client.post("/websocket/close/session")
        data = response.json()
        raise_for_rsp_cd(data)
        header = NHPlugHttpHeader.model_validate(dict(response.headers))
        body = WebsocketCloseResponse.model_validate(data)
        return NHPlugHttpResponse(header=header, body=body)

    @staticmethod
    def _drop_none(body: dict[str, Any]) -> dict[str, Any]:
        """선택 파라미터는 값이 있을 때만 전송한다."""
        return {k: v for k, v in body.items() if v is not None}

    def period_pnl(
        self,
        act_no: str,
        iqr_sta_dt: str,
        iqr_end_dt: str,
        bnc_tp_cd: BalanceTypeCode,
        dmt_ose_dit_cd: DomesticOverseasCode,
        iqr_dit: Literal["1", "2"],
        fc_sec_trd_nat_cd: PnlNationCode,
        iem_cd: str | None = None,
        cur_cd: PnlCurrencyCode | None = None,
        cts: str | None = None,
    ) -> NHPlugHttpResponse[CommonInquiryPeriodPnl]:
        """기간손익 (`POST /common/inquiry/v1/periodPnl`) — 국내·해외주식 통합.

        `/krstock/inquiry/v1/dailyPnl`·`/gbstock/inquiry/v1/periodPnl` 을 대신한다(두 API 는
        2026-12-20 삭제). 응답은 `Output_0`=주문일자별 목록, `Output_1`=합계로 기존 API 와
        블록 순서가 반대다. 국내만: `dmt_ose_dit_cd="1"`·`fc_sec_trd_nat_cd="000"`,
        해외만: `dmt_ose_dit_cd="2"`.

        Args:
            act_no: 계좌번호 (`/n2/acctinfo` 의 acct_no — 운영은 acct_type 01·02, 모의투자는 03)
            iqr_sta_dt: 조회시작일자 (YYYYMMDD)
            iqr_end_dt: 조회종료일자 (YYYYMMDD)
            bnc_tp_cd: 잔고유형코드 (0.전체 1.온주 2.소수점)
            dmt_ose_dit_cd: 국내해외구분코드 (0.전체 1.국내 2.해외)
            iqr_dit: 조회구분 (1.거래통화기준 2.원화기준)
            fc_sec_trd_nat_cd: 외화증권거래국가코드 (000.전체(종목조회 시 국내) 200.미국 070.일본
                120.홍콩 160.상해 170.심천)
            iem_cd: 티커종목코드. 지정하면 `dmt_ose_dit_cd` 를 1(국내) 또는 2(해외)로 준다.
            cur_cd: 통화코드 (000.전체 USD CNY HKD JPY)
            cts: 연속거래키. 이전 응답 헤더 `cts_flag` 가 "Y" 면 그 `cts` 값을 전달.
        """
        body = self._drop_none(
            {
                "act_no": act_no,
                "iem_cd": iem_cd,
                "iqr_sta_dt": iqr_sta_dt,
                "iqr_end_dt": iqr_end_dt,
                "bnc_tp_cd": bnc_tp_cd,
                "dmt_ose_dit_cd": dmt_ose_dit_cd,
                "iqr_dit": iqr_dit,
                "fc_sec_trd_nat_cd": fc_sec_trd_nat_cd,
                "cur_cd": cur_cd,
            }
        )
        response = self.client.post("/common/inquiry/v1/periodPnl", body=body, cts=cts)
        data = response.json()
        raise_for_rsp_cd(data)
        header = NHPlugHttpHeader.model_validate(dict(response.headers))
        return NHPlugHttpResponse(header=header, body=CommonInquiryPeriodPnl.model_validate(data))

    def trading_pnl(
        self,
        act_no: str,
        iqr_sta_dt: str,
        iqr_end_dt: str,
        bnc_tp_cd: BalanceTypeCode,
        dmt_ose_dit_cd: DomesticOverseasCode,
        iqr_dit: Literal["1", "2"],
        fc_sec_trd_nat_cd: PnlNationCode,
        iem_cd: str | None = None,
        cur_cd: PnlCurrencyCode | None = None,
        cts: str | None = None,
    ) -> NHPlugHttpResponse[CommonInquiryTradingPnl]:
        """종목별실현손익현황조회 (`POST /common/inquiry/v1/tradingPnl`) — 국내·해외주식 통합.

        `/krstock/inquiry/v1/tradingPnl` 을 대신한다(2026-12-20 삭제). 응답은 `Output_0`=종목별
        목록, `Output_1`=합계로 기존 API 와 블록 순서가 반대다. 인자는 `period_pnl` 과 같다.

        Args:
            act_no: 계좌번호 (`/n2/acctinfo` 의 acct_no — 운영은 acct_type 01·02, 모의투자는 03)
            iqr_sta_dt: 조회시작일자 (YYYYMMDD)
            iqr_end_dt: 조회종료일자 (YYYYMMDD)
            bnc_tp_cd: 잔고유형코드 (0.전체 1.온주 2.소수점)
            dmt_ose_dit_cd: 국내해외구분코드 (0.전체 1.국내 2.해외)
            iqr_dit: 조회구분 (1.거래통화기준 2.원화기준)
            fc_sec_trd_nat_cd: 외화증권거래국가코드 (000.전체(종목조회 시 국내) 200.미국 070.일본
                120.홍콩 160.상해 170.심천)
            iem_cd: 티커종목코드. 지정하면 `dmt_ose_dit_cd` 를 1(국내) 또는 2(해외)로 준다.
            cur_cd: 통화코드 (000.전체 USD CNY HKD JPY)
            cts: 연속거래키. 이전 응답 헤더 `cts_flag` 가 "Y" 면 그 `cts` 값을 전달.
        """
        body = self._drop_none(
            {
                "act_no": act_no,
                "iem_cd": iem_cd,
                "iqr_sta_dt": iqr_sta_dt,
                "iqr_end_dt": iqr_end_dt,
                "bnc_tp_cd": bnc_tp_cd,
                "dmt_ose_dit_cd": dmt_ose_dit_cd,
                "iqr_dit": iqr_dit,
                "fc_sec_trd_nat_cd": fc_sec_trd_nat_cd,
                "cur_cd": cur_cd,
            }
        )
        response = self.client.post("/common/inquiry/v1/tradingPnl", body=body, cts=cts)
        data = response.json()
        raise_for_rsp_cd(data)
        header = NHPlugHttpHeader.model_validate(dict(response.headers))
        return NHPlugHttpResponse(header=header, body=CommonInquiryTradingPnl.model_validate(data))

    def period_pnl_detail(
        self,
        act_no: str,
        bnc_tp_cd: BalanceTypeCode,
        iqr_dit: Literal["1", "2"],
        orr_dt: str,
        fc_sec_trd_nat_cd: PnlNationCode,
        cur_cd: PnlCurrencyCode,
        cts: str | None = None,
    ) -> NHPlugHttpResponse[CommonInquiryPeriodPnlDetail]:
        """기간손익 상세 (`POST /common/inquiry/v1/periodPnlDetail`) — 국내·해외주식 통합.

        `/gbstock/inquiry/v1/periodPnlDetail` 을 대신한다(2026-12-20 삭제). 주문일자 하루의
        종목별 손익 상세가 `Output_0` 배열로 온다.

        Args:
            act_no: 계좌번호 (`/n2/acctinfo` 의 acct_no — 운영은 acct_type 01·02, 모의투자는 03)
            bnc_tp_cd: 잔고유형코드 (0.전체 1.온주 2.소수점)
            iqr_dit: 조회구분 (1.거래통화기준 2.원화기준)
            orr_dt: 주문일자 (YYYYMMDD)
            fc_sec_trd_nat_cd: 외화증권거래국가코드 (000.국내 200.미국 070.일본 120.홍콩 160.상해 170.심천)
            cur_cd: 통화코드 (KRW USD CNY HKD JPY)
            cts: 연속거래키. 이전 응답 헤더 `cts_flag` 가 "Y" 면 그 `cts` 값을 전달.
        """
        body = {
            "act_no": act_no,
            "bnc_tp_cd": bnc_tp_cd,
            "iqr_dit": iqr_dit,
            "orr_dt": orr_dt,
            "fc_sec_trd_nat_cd": fc_sec_trd_nat_cd,
            "cur_cd": cur_cd,
        }
        response = self.client.post("/common/inquiry/v1/periodPnlDetail", body=body, cts=cts)
        data = response.json()
        raise_for_rsp_cd(data)
        header = NHPlugHttpHeader.model_validate(dict(response.headers))
        return NHPlugHttpResponse(header=header, body=CommonInquiryPeriodPnlDetail.model_validate(data))
