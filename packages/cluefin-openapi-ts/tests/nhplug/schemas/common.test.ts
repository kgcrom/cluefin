import { describe, expect, it } from 'vitest';

import {
  commonInquiryPeriodPnlDetailResponseSchema,
  commonInquiryPeriodPnlResponseSchema,
  commonInquiryTradingPnlResponseSchema,
} from '../../../src/nhplug/schemas/common';

describe('NH PLUG 통합 손익(common inquiry) 응답 스키마', () => {
  it('periodPnl 은 Output_0 이 목록, Output_1 이 합계다 (기존 dailyPnl·gbstock periodPnl 과 반대)', () => {
    const parsed = commonInquiryPeriodPnlResponseSchema.parse({
      rsp_cd: '00166',
      Output_0: [{ orr_dt: '20260727', sdr_xps1: 10, rzt_pls_amt: -10 }],
      Output_1: { fc_rzt_pls_sum: -10 },
    });

    expect(parsed.Output_0?.[0]?.orr_dt).toBe('20260727');
    // 문서의 sdr_xps 는 실서버에서 sdr_xps1 로 온다 (운영 2026-12-19).
    expect(parsed.Output_0?.[0]?.sdr_xps1).toBe(10);
    expect(parsed.Output_1?.fc_rzt_pls_sum).toBe(-10);
  });

  it('tradingPnl 은 빈 Output_0 배열도 받는다', () => {
    const parsed = commonInquiryTradingPnlResponseSchema.parse({
      rsp_cd: '00166',
      Output_0: [],
      Output_1: { dcp_byn_qty: 0 },
    });

    expect(parsed.Output_0).toEqual([]);
    expect(parsed.Output_1?.dcp_byn_qty).toBe(0);
  });

  it('periodPnlDetail 은 문서에 없는 sby_dit_cd 를 선언해 둔다', () => {
    const parsed = commonInquiryPeriodPnlDetailResponseSchema.parse({
      rsp_cd: '00166',
      Output_0: [{ iem_cd: '005930', sby_dit_cd: '', sby_dit_cd_nm: '매수', fc_phs_amt: 71000 }],
    });

    expect(parsed.Output_0?.[0]?.sby_dit_cd).toBe('');
    expect(parsed.Output_0?.[0]?.fc_phs_amt).toBe(71000);
  });
});
