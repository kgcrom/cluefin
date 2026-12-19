from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from cluefin_openapi.nhplug._model import NHPlugAssetHttpBody, NHPlugHttpBody


class AccountItem(BaseModel):
    acct_no: str = Field(description="계좌번호 (이후 API 의 입력 `act_no` 에 사용)")
    acct_type: Literal["01", "02", "03"] = Field(
        description="계좌구분 (01: 자계좌, 02: 주문대리인계좌, 03: 모의투자계좌)"
    )


class AccountList(BaseModel):
    """계좌 목록 조회 (`POST /n2/acctinfo`) 응답."""

    model_config = ConfigDict(extra="allow")

    rsp_cd: str | None = Field(default=None, description="응답코드")
    rsp_msg: str | None = Field(default=None, description="응답메시지")
    cust_no: str | None = Field(default=None, description="고객번호")
    output_0: list[AccountItem] | None = Field(default=None, alias="Output_0", description="보유 계좌 목록")


class WebsocketCloseResponse(NHPlugHttpBody):
    """실시간(Websocket) 세션해제 (`POST /websocket/close/session`) 응답."""

    pass


class CommonInquiryPnlSummaryOutput(BaseModel):
    """국내·해외주식 통합 손익 합계 (`Output_1` 객체) — periodPnl·tradingPnl 공통."""

    model_config = ConfigDict(extra="allow")

    dcp_byn_qty: float | None = Field(default=None, description="소수점매수수량 / 길이 21.6")
    fc_byn_amt_sum: float | None = Field(default=None, description="외화매수금액합계 / 길이 18.3")
    dcp_sll_qty: float | None = Field(default=None, description="소수점매도수량 / 길이 21.6")
    fc_sll_amt_sum: float | None = Field(default=None, description="외화매도금액합계 / 길이 18.3")
    fc_sby_pls_sum: float | None = Field(default=None, description="외화매매손익합계 / 길이 15.3")
    fc_sby_pft_rt: float | None = Field(default=None, description="외화매매수익율 / 길이 15.9")
    fc_sdr_xps_sum: float | None = Field(default=None, description="외화제비용합계 / 길이 15.3")
    fc_rzt_pls_sum: float | None = Field(default=None, description="외화실현손익합계 / 길이 15.3")
    fc_rzt_pft_rt: float | None = Field(default=None, description="외화실현수익율 / 길이 15.9")


class CommonInquiryPeriodPnlOutput(BaseModel):
    """기간손익 주문일자별 항목 (`Output_0` 배열 원소).

    문서(API명세서 261015)의 `sdr_xps`(제비용1)는 실서버에서 `sdr_xps1` 로 온다 (운영 2026-12-19).
    """

    model_config = ConfigDict(extra="allow")

    orr_dt: str | None = Field(default=None, description="주문일자 / 길이 8 / YYYYMMDD")
    fc_sec_trd_nat_cd_nm: str | None = Field(default=None, description="외화증권거래국가코드명 / 길이 50")
    cur_cd: str | None = Field(default=None, description="통화코드 / 길이 3")
    byn_dcp_cns_qty: float | None = Field(default=None, description="매수소수점체결수량 / 길이 21.6")
    byn_uit_pr: float | None = Field(default=None, description="매수단가 / 길이 15.3")
    byn_dcp_cns_amt: float | None = Field(default=None, description="매수소수점체결금액 / 길이 15.3")
    byn_xns_amt: float | None = Field(default=None, description="매수비용금액 / 길이 15.3")
    byn_xcl_amt: float | None = Field(default=None, description="매수정산금액 / 길이 15.3")
    sll_dcp_cns_qty: float | None = Field(default=None, description="매도소수점체결수량 / 길이 21.6")
    sll_uit_pr: float | None = Field(default=None, description="매도단가 / 길이 15.3")
    sll_dcp_cns_amt: float | None = Field(default=None, description="매도소수점체결금액 / 길이 15.3")
    sll_xns_amt: float | None = Field(default=None, description="매도비용금액 / 길이 15.3")
    sll_xcl_amt: float | None = Field(default=None, description="매도정산금액 / 길이 15.3")
    sby_pls_amt: float | None = Field(default=None, description="매매손익금액 / 길이 15.3")
    sby_pls_rt: float | None = Field(default=None, description="매매손익율 / 길이 10.3")
    sdr_xps1: float | None = Field(default=None, description="제비용1 / 길이 15.3")
    rzt_pls_amt: float | None = Field(default=None, description="실현손익금액 / 길이 15.3")
    rzt_pls_pft_rt: float | None = Field(default=None, description="실현손익수익율 / 길이 15.9")


class CommonInquiryPeriodPnl(NHPlugAssetHttpBody):
    """기간손익 (`POST /common/inquiry/v1/periodPnl`) 응답.

    기존 `/krstock/inquiry/v1/dailyPnl`·`/gbstock/inquiry/v1/periodPnl` 과 달리
    `Output_0` 이 목록, `Output_1` 이 합계다. 응답 블록은 데이터가 있을 때만 내려온다.
    """

    output_0: list[CommonInquiryPeriodPnlOutput] | None = Field(
        default=None, alias="Output_0", description="주문일자별 손익 목록"
    )
    output_1: CommonInquiryPnlSummaryOutput | None = Field(default=None, alias="Output_1", description="손익 합계")


class CommonInquiryTradingPnlOutput(BaseModel):
    """종목별실현손익 항목 (`Output_0` 배열 원소). `sdr_xps1` 은 periodPnl 과 같은 이유다."""

    model_config = ConfigDict(extra="allow")

    fc_sec_trd_nat_cd_nm: str | None = Field(default=None, description="외화증권거래국가코드명 / 길이 50")
    cur_cd: str | None = Field(default=None, description="통화코드 / 길이 3")
    iem_cd: str | None = Field(default=None, description="티커종목코드 / 길이 12 / 해외")
    iem_nm: str | None = Field(default=None, description="종목명 / 길이 60")
    byn_dcp_cns_qty: float | None = Field(default=None, description="매수소수점체결수량 / 길이 21.6")
    byn_uit_pr: float | None = Field(default=None, description="매수단가 / 길이 15.3")
    byn_dcp_cns_amt: float | None = Field(default=None, description="매수소수점체결금액 / 길이 15.3")
    byn_xns_amt: float | None = Field(default=None, description="매수비용금액 / 길이 15.3")
    byn_xcl_amt: float | None = Field(default=None, description="매수정산금액 / 길이 15.3")
    sll_dcp_cns_qty: float | None = Field(default=None, description="매도소수점체결수량 / 길이 21.6")
    sll_uit_pr: float | None = Field(default=None, description="매도단가 / 길이 15.3")
    sll_dcp_cns_amt: float | None = Field(default=None, description="매도소수점체결금액 / 길이 15.3")
    sll_xns_amt: float | None = Field(default=None, description="매도비용금액 / 길이 15.3")
    sll_xcl_amt: float | None = Field(default=None, description="매도정산금액 / 길이 15.3")
    sby_pls_amt: float | None = Field(default=None, description="매매손익금액 / 길이 15.3")
    sby_pls_rt: float | None = Field(default=None, description="매매손익율 / 길이 10.3")
    sdr_xps1: float | None = Field(default=None, description="제비용 / 길이 15.3")
    rzt_pls_amt: float | None = Field(default=None, description="실현손익금액 / 길이 15.3")
    rzt_pls_pft_rt: float | None = Field(default=None, description="실현손익수익율 / 길이 15.9")


class CommonInquiryTradingPnl(NHPlugAssetHttpBody):
    """종목별실현손익현황조회 (`POST /common/inquiry/v1/tradingPnl`) 응답.

    기존 `/krstock/inquiry/v1/tradingPnl` 과 달리 `Output_0` 이 목록, `Output_1` 이 합계다.
    """

    output_0: list[CommonInquiryTradingPnlOutput] | None = Field(
        default=None, alias="Output_0", description="종목별 손익 목록"
    )
    output_1: CommonInquiryPnlSummaryOutput | None = Field(default=None, alias="Output_1", description="손익 합계")


class CommonInquiryPeriodPnlDetailOutput(BaseModel):
    """기간손익 상세 항목 (`Output_0` 배열 원소).

    실서버는 문서에 없는 `sby_dit_cd`(매매구분코드)를 더 보내고, `sdr_xps` 대신 `sdr_xps1` 을
    보낸다 (운영 2026-12-19).
    """

    model_config = ConfigDict(extra="allow")

    iem_cd: str | None = Field(default=None, description="티커종목코드 / 길이 12 / 해외")
    iem_nm: str | None = Field(default=None, description="종목명 / 길이 60")
    sby_dit_cd: str | None = Field(default=None, description="매매구분코드 (문서에 없음)")
    sby_dit_cd_nm: str | None = Field(default=None, description="매매구분코드명 / 길이 50")
    dcp_cns_qty: float | None = Field(default=None, description="소수점체결수량 / 길이 21.6")
    sby_uit_pr: float | None = Field(default=None, description="매매단가 / 길이 18.3")
    fc_sby_cns_amt: float | None = Field(default=None, description="외화매매체결금액 / 길이 18.3")
    fc_sby_fee: float | None = Field(default=None, description="외화매매수수료 / 길이 18.3")
    fc_sby_trd_tax: float | None = Field(default=None, description="외화매매거래세 / 길이 18.3")
    lon_int_fc_tsl_amt: float | None = Field(default=None, description="대출이자외화환산금액 / 길이 18.3")
    sdr_xps1: float | None = Field(default=None, description="제비용1 / 길이 15.3")
    sby_pls_amt: float | None = Field(default=None, description="매매손익금액 / 길이 15.3")
    sby_pls_rt: float | None = Field(default=None, description="매매손익율 / 길이 10.3")
    rzt_pls_amt: float | None = Field(default=None, description="실현손익금액 / 길이 15.3")
    rzt_pls_pft_rt: float | None = Field(default=None, description="실현손익수익율 / 길이 15.9")
    fc_phs_amt: float | None = Field(default=None, description="외화매입금액 / 길이 18.3")
    fc_phs_fee: float | None = Field(default=None, description="외화매입수수료 / 길이 18.3")


class CommonInquiryPeriodPnlDetail(NHPlugAssetHttpBody):
    """기간손익 상세 (`POST /common/inquiry/v1/periodPnlDetail`) 응답."""

    output_0: list[CommonInquiryPeriodPnlDetailOutput] | None = Field(
        default=None, alias="Output_0", description="종목별 손익 상세 목록"
    )
