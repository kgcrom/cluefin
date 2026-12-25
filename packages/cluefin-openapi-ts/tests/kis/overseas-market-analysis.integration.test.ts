import { describe, test } from 'vitest';
import {
  getBreakingNewsTitleResponseSchema,
  getNewsAggregateTitleResponseSchema,
  getStockBuyExecutionStrengthTopResponseSchema,
  getStockCollateralLoanEligibleResponseSchema,
  getStockMarketCapRankResponseSchema,
  getStockNewHighLowPriceResponseSchema,
  getStockPeriodRightsInquiryResponseSchema,
  getStockPriceFluctuationResponseSchema,
  getStockRightsAggregateResponseSchema,
  getStockRiseDeclineRateResponseSchema,
  getStockTradingAmountRankResponseSchema,
  getStockTradingIncreaseRateRankResponseSchema,
  getStockTradingTurnoverRateRankResponseSchema,
  getStockTradingVolumeRankResponseSchema,
  getStockVolumeSurgeResponseSchema,
} from '../../src/kis/schemas/overseas-market-analysis';
import { assertKisResponse, getKisClient, ONE_MONTH_AGO, runIntegration, TODAY } from '../_helpers/integration-setup';
import { assertKisResponseShapeDeep } from '../_helpers/kis-response-shape';

const it = runIntegration ? test : test.skip;

describe('KIS OverseasMarketAnalysis', () => {
  it('getStockPriceFluctuation', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockPriceFluctuation({
      excd: 'NAS',
      gubn: '1',
      minx: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockPriceFluctuationResponseSchema);
  });

  it('getStockMarketCapRank', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockMarketCapRank({
      keyb: '',
      auth: '',
      excd: 'NAS',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockMarketCapRankResponseSchema);
  });

  it('getStockTradingVolumeRank', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockTradingVolumeRank({
      keyb: '',
      auth: '',
      excd: 'NAS',
      nday: '0',
      prc1: '0',
      prc2: '9999999',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockTradingVolumeRankResponseSchema);
  });

  it('getStockVolumeSurge', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockVolumeSurge({
      excd: 'NAS',
      keyb: '',
      auth: '',
      minx: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockVolumeSurgeResponseSchema);
  });

  it('getStockBuyExecutionStrengthTop', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockBuyExecutionStrengthTop({
      keyb: '',
      auth: '',
      excd: 'NAS',
      nday: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockBuyExecutionStrengthTopResponseSchema);
  });

  it('getStockRiseDeclineRate', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockRiseDeclineRate({
      keyb: '',
      auth: '',
      excd: 'NAS',
      gubn: '0',
      nday: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockRiseDeclineRateResponseSchema);
  });

  it('getStockNewHighLowPrice', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockNewHighLowPrice({
      keyb: '',
      auth: '',
      excd: 'NAS',
      gubn: '0',
      gubn2: '0',
      nday: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockNewHighLowPriceResponseSchema);
  });

  it('getStockTradingAmountRank', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockTradingAmountRank({
      keyb: '',
      auth: '',
      excd: 'NAS',
      nday: '0',
      volRang: '0',
      prc1: '0',
      prc2: '9999999',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockTradingAmountRankResponseSchema);
  });

  it('getStockTradingIncreaseRateRank', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockTradingIncreaseRateRank({
      keyb: '',
      auth: '',
      excd: 'NAS',
      nday: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockTradingIncreaseRateRankResponseSchema);
  });

  it('getStockTradingTurnoverRateRank', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockTradingTurnoverRateRank({
      keyb: '',
      auth: '',
      excd: 'NAS',
      nday: '0',
      volRang: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockTradingTurnoverRateRankResponseSchema);
  });

  it('getStockPeriodRightsInquiry', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockPeriodRightsInquiry({
      rghtTypeCd: '00',
      inqrDvsnCd: '0',
      inqrStrtDt: ONE_MONTH_AGO,
      inqrEndDt: TODAY,
      pdno: 'AAPL',
      prdtTypeCd: '512',
      ctxAreaNk50: '',
      ctxAreaFk50: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockPeriodRightsInquiryResponseSchema);
  });

  it('getNewsAggregateTitle', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getNewsAggregateTitle({
      infoGb: '0',
      classCd: '',
      nationCd: '',
      exchangeCd: 'NAS',
      symb: 'AAPL',
      dataDt: '',
      dataTm: '',
      cts: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getNewsAggregateTitleResponseSchema);
  });

  it('getStockRightsAggregate', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockRightsAggregate({
      ncod: 'US',
      symb: 'AAPL',
      stYmd: ONE_MONTH_AGO,
      edYmd: TODAY,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockRightsAggregateResponseSchema);
  });

  it('getStockCollateralLoanEligible', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getStockCollateralLoanEligible({
      pdno: 'AAPL',
      prdtTypeCd: '512',
      inqrStrtDt: ONE_MONTH_AGO,
      inqrEndDt: TODAY,
      inqrDvsn: '0',
      natnCd: '840',
      inqrSqnDvsn: '0',
      rtDvsnCd: '0',
      rt: '0',
      loanPsblYn: '',
      ctxAreaFk100: '',
      ctxAreaNk100: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockCollateralLoanEligibleResponseSchema);
  });

  it('getBreakingNewsTitle', async () => {
    const client = await getKisClient();
    const res = await client.overseasMarketAnalysis.getBreakingNewsTitle({
      fidNewsOferEntpCode: '',
      fidCondMrktClsCode: '',
      fidInputIscd: 'AAPL',
      fidTitlCntt: '',
      fidInputDate1: ONE_MONTH_AGO,
      fidInputHour1: '',
      fidRankSortClsCode: '0',
      fidInputSrno: '',
      fidCondScrDivCode: 'N',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBreakingNewsTitleResponseSchema);
  });
});
