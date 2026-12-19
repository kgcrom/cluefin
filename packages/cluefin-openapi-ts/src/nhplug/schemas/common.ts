import { z } from 'zod';

import type { CamelizeKeys } from '../../core/types.js';

/** 숫자 필드 — 실서버는 JSON 숫자로 보내지만 빈 문자열은 null 로 받는다. */
const num = z.union([z.number(), z.literal('').transform(() => null), z.coerce.number()]);

/** 공통 응답 봉투 (`rsp_cd`/`rsp_msg`). */
const commonEnvelope = {
  /** 응답코드 (00000: 성공) */
  rsp_cd: z.string(),
  /** 응답메시지 */
  rsp_msg: z.string(),
};

export const accountItemSchema = z
  .object({
    /** 계좌번호 (이후 API 의 입력 `act_no` 에 사용) */
    acct_no: z.string(),
    /** 계좌구분 (01: 자계좌, 02: 주문대리인계좌, 03: 모의투자계좌) */
    acct_type: z.enum(['01', '02', '03']),
  })
  .passthrough();

/** 계좌 목록 조회 (`POST /n2/acctinfo`) 응답. */
export const accountListResponseSchema = z
  .object({
    /** 응답코드 */
    rsp_cd: z.string().nullish(),
    /** 응답메시지 */
    rsp_msg: z.string().nullish(),
    /** 고객번호 */
    cust_no: z.string().nullish(),
    /** 보유 계좌 목록 */
    Output_0: z.array(accountItemSchema).nullish(),
  })
  .passthrough();

/** 실시간(Websocket) 세션해제 (`POST /websocket/close/session`) 응답. */
export const websocketCloseResponseSchema = z
  .object({
    ...commonEnvelope,
  })
  .passthrough();

/** 국내·해외주식 통합 손익 합계 (`Output_1` 객체) — periodPnl·tradingPnl 공통. */
export const commonInquiryPnlSummaryOutputSchema = z
  .object({
    /** 소수점매수수량 */
    dcp_byn_qty: num.nullish(),
    /** 외화매수금액합계 */
    fc_byn_amt_sum: num.nullish(),
    /** 소수점매도수량 */
    dcp_sll_qty: num.nullish(),
    /** 외화매도금액합계 */
    fc_sll_amt_sum: num.nullish(),
    /** 외화매매손익합계 */
    fc_sby_pls_sum: num.nullish(),
    /** 외화매매수익율 */
    fc_sby_pft_rt: num.nullish(),
    /** 외화제비용합계 */
    fc_sdr_xps_sum: num.nullish(),
    /** 외화실현손익합계 */
    fc_rzt_pls_sum: num.nullish(),
    /** 외화실현수익율 */
    fc_rzt_pft_rt: num.nullish(),
  })
  .passthrough();

/** 기간손익 주문일자별 항목. 문서의 `sdr_xps` 는 실서버에서 `sdr_xps1` 로 온다 (운영 2026-12-19). */
export const commonInquiryPeriodPnlOutputSchema = z
  .object({
    /** 주문일자 — YYYYMMDD */
    orr_dt: z.string().nullish(),
    /** 외화증권거래국가코드명 */
    fc_sec_trd_nat_cd_nm: z.string().nullish(),
    /** 통화코드 */
    cur_cd: z.string().nullish(),
    /** 매수소수점체결수량 */
    byn_dcp_cns_qty: num.nullish(),
    /** 매수단가 */
    byn_uit_pr: num.nullish(),
    /** 매수소수점체결금액 */
    byn_dcp_cns_amt: num.nullish(),
    /** 매수비용금액 */
    byn_xns_amt: num.nullish(),
    /** 매수정산금액 */
    byn_xcl_amt: num.nullish(),
    /** 매도소수점체결수량 */
    sll_dcp_cns_qty: num.nullish(),
    /** 매도단가 */
    sll_uit_pr: num.nullish(),
    /** 매도소수점체결금액 */
    sll_dcp_cns_amt: num.nullish(),
    /** 매도비용금액 */
    sll_xns_amt: num.nullish(),
    /** 매도정산금액 */
    sll_xcl_amt: num.nullish(),
    /** 매매손익금액 */
    sby_pls_amt: num.nullish(),
    /** 매매손익율 */
    sby_pls_rt: num.nullish(),
    /** 제비용1 */
    sdr_xps1: num.nullish(),
    /** 실현손익금액 */
    rzt_pls_amt: num.nullish(),
    /** 실현손익수익율 */
    rzt_pls_pft_rt: num.nullish(),
  })
  .passthrough();

/** 기간손익 (`POST /common/inquiry/v1/periodPnl`) 응답 — `Output_0` 목록, `Output_1` 합계. */
export const commonInquiryPeriodPnlResponseSchema = z
  .object({
    rsp_cd: z.string().nullish(),
    rsp_msg: z.string().nullish(),
    /** 주문일자별 손익 목록 */
    Output_0: z.array(commonInquiryPeriodPnlOutputSchema).nullish(),
    /** 손익 합계 */
    Output_1: commonInquiryPnlSummaryOutputSchema.nullish(),
  })
  .passthrough();

/** 종목별실현손익 항목. `sdr_xps1` 은 periodPnl 과 같은 이유다. */
export const commonInquiryTradingPnlOutputSchema = z
  .object({
    /** 외화증권거래국가코드명 */
    fc_sec_trd_nat_cd_nm: z.string().nullish(),
    /** 통화코드 */
    cur_cd: z.string().nullish(),
    /** 티커종목코드 — 해외 */
    iem_cd: z.string().nullish(),
    /** 종목명 */
    iem_nm: z.string().nullish(),
    /** 매수소수점체결수량 */
    byn_dcp_cns_qty: num.nullish(),
    /** 매수단가 */
    byn_uit_pr: num.nullish(),
    /** 매수소수점체결금액 */
    byn_dcp_cns_amt: num.nullish(),
    /** 매수비용금액 */
    byn_xns_amt: num.nullish(),
    /** 매수정산금액 */
    byn_xcl_amt: num.nullish(),
    /** 매도소수점체결수량 */
    sll_dcp_cns_qty: num.nullish(),
    /** 매도단가 */
    sll_uit_pr: num.nullish(),
    /** 매도소수점체결금액 */
    sll_dcp_cns_amt: num.nullish(),
    /** 매도비용금액 */
    sll_xns_amt: num.nullish(),
    /** 매도정산금액 */
    sll_xcl_amt: num.nullish(),
    /** 매매손익금액 */
    sby_pls_amt: num.nullish(),
    /** 매매손익율 */
    sby_pls_rt: num.nullish(),
    /** 제비용 */
    sdr_xps1: num.nullish(),
    /** 실현손익금액 */
    rzt_pls_amt: num.nullish(),
    /** 실현손익수익율 */
    rzt_pls_pft_rt: num.nullish(),
  })
  .passthrough();

/** 종목별실현손익현황조회 (`POST /common/inquiry/v1/tradingPnl`) 응답 — `Output_0` 목록, `Output_1` 합계. */
export const commonInquiryTradingPnlResponseSchema = z
  .object({
    rsp_cd: z.string().nullish(),
    rsp_msg: z.string().nullish(),
    /** 종목별 손익 목록 */
    Output_0: z.array(commonInquiryTradingPnlOutputSchema).nullish(),
    /** 손익 합계 */
    Output_1: commonInquiryPnlSummaryOutputSchema.nullish(),
  })
  .passthrough();

/** 기간손익 상세 항목. 실서버는 문서에 없는 `sby_dit_cd` 를 더 보내고 `sdr_xps` 대신 `sdr_xps1` 을 보낸다 (운영 2026-12-19). */
export const commonInquiryPeriodPnlDetailOutputSchema = z
  .object({
    /** 티커종목코드 — 해외 */
    iem_cd: z.string().nullish(),
    /** 종목명 */
    iem_nm: z.string().nullish(),
    /** 매매구분코드 (문서에 없음) */
    sby_dit_cd: z.string().nullish(),
    /** 매매구분코드명 */
    sby_dit_cd_nm: z.string().nullish(),
    /** 소수점체결수량 */
    dcp_cns_qty: num.nullish(),
    /** 매매단가 */
    sby_uit_pr: num.nullish(),
    /** 외화매매체결금액 */
    fc_sby_cns_amt: num.nullish(),
    /** 외화매매수수료 */
    fc_sby_fee: num.nullish(),
    /** 외화매매거래세 */
    fc_sby_trd_tax: num.nullish(),
    /** 대출이자외화환산금액 */
    lon_int_fc_tsl_amt: num.nullish(),
    /** 제비용1 */
    sdr_xps1: num.nullish(),
    /** 매매손익금액 */
    sby_pls_amt: num.nullish(),
    /** 매매손익율 */
    sby_pls_rt: num.nullish(),
    /** 실현손익금액 */
    rzt_pls_amt: num.nullish(),
    /** 실현손익수익율 */
    rzt_pls_pft_rt: num.nullish(),
    /** 외화매입금액 */
    fc_phs_amt: num.nullish(),
    /** 외화매입수수료 */
    fc_phs_fee: num.nullish(),
  })
  .passthrough();

/** 기간손익 상세 (`POST /common/inquiry/v1/periodPnlDetail`) 응답. */
export const commonInquiryPeriodPnlDetailResponseSchema = z
  .object({
    rsp_cd: z.string().nullish(),
    rsp_msg: z.string().nullish(),
    /** 종목별 손익 상세 목록 */
    Output_0: z.array(commonInquiryPeriodPnlDetailOutputSchema).nullish(),
  })
  .passthrough();

// ── Response Types ──

export type AccountListResponse = CamelizeKeys<z.infer<typeof accountListResponseSchema>>;
export type WebsocketCloseResponse = CamelizeKeys<z.infer<typeof websocketCloseResponseSchema>>;
export type CommonInquiryPeriodPnlResponse = CamelizeKeys<z.infer<typeof commonInquiryPeriodPnlResponseSchema>>;
export type CommonInquiryTradingPnlResponse = CamelizeKeys<z.infer<typeof commonInquiryTradingPnlResponseSchema>>;
export type CommonInquiryPeriodPnlDetailResponse = CamelizeKeys<
  z.infer<typeof commonInquiryPeriodPnlDetailResponseSchema>
>;

// ── Response Map ──

export interface CommonResponseMap {
  getAccountList: AccountListResponse;
  closeWebsocketSession: WebsocketCloseResponse;
  periodPnl: CommonInquiryPeriodPnlResponse;
  tradingPnl: CommonInquiryTradingPnlResponse;
  periodPnlDetail: CommonInquiryPeriodPnlDetailResponse;
}
