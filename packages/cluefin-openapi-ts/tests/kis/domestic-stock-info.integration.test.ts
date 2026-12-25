import { describe, test } from 'vitest';
import {
  getEstimatedEarningsResponseSchema,
  getInvestmentOpinionByBrokerageResponseSchema,
  getInvestmentOpinionResponseSchema,
  getKsdCapitalReductionScheduleResponseSchema,
  getKsdDepositScheduleResponseSchema,
  getKsdDividendDecisionResponseSchema,
  getKsdForfeitedShareScheduleResponseSchema,
  getKsdIpoSubscriptionScheduleResponseSchema,
  getKsdListingInfoScheduleResponseSchema,
  getKsdMergerSplitDecisionResponseSchema,
  getKsdPaidInCapitalIncreaseScheduleResponseSchema,
  getKsdParValueChangeDecisionResponseSchema,
  getKsdShareholderMeetingScheduleResponseSchema,
  getKsdStockDividendDecisionResponseSchema,
  getKsdStockDividendScheduleResponseSchema,
  getMarginTradableStocksResponseSchema,
  getProductBasicInfoResponseSchema,
  getStockBasicInfoResponseSchema,
  getStockLoanableListResponseSchema,
} from '../../src/kis/schemas/domestic-stock-info';
import {
  assertKisResponse,
  getKisClient,
  ONE_MONTH_AGO,
  runIntegration,
  SAMSUNG,
  TODAY,
} from '../_helpers/integration-setup';
import { assertKisResponseShapeDeep } from '../_helpers/kis-response-shape';

const it = runIntegration ? test : test.skip;

describe('KIS DomesticStockInfo', () => {
  it('getProductBasicInfo', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getProductBasicInfo({
      pdno: SAMSUNG,
      prdtTypeCd: '300',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getProductBasicInfoResponseSchema);
  });

  it('getStockBasicInfo', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getStockBasicInfo({
      prdtTypeCd: '300',
      pdno: SAMSUNG,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockBasicInfoResponseSchema);
  });

  it('getMarginTradableStocks', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getMarginTradableStocks({
      fidRankSortClsCode: '0',
      fidSlctYn: 'N',
      fidInputIscd: SAMSUNG,
      fidCondScrDivCode: '20477',
      fidCondMrktDivCode: 'J',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getMarginTradableStocksResponseSchema);
  });

  it('getKsdDividendDecision', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdDividendDecision({
      cts: '',
      gb1: '0',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      shtCd: '',
      highGb: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdDividendDecisionResponseSchema);
  });

  it('getKsdStockDividendDecision', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdStockDividendDecision({
      shtCd: '',
      tDt: TODAY,
      fDt: ONE_MONTH_AGO,
      cts: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdStockDividendDecisionResponseSchema);
  });

  it('getKsdMergerSplitDecision', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdMergerSplitDecision({
      cts: '',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      shtCd: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdMergerSplitDecisionResponseSchema);
  });

  it('getKsdParValueChangeDecision', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdParValueChangeDecision({
      shtCd: '',
      cts: '',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      marketGb: '0',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdParValueChangeDecisionResponseSchema);
  });

  it('getKsdCapitalReductionSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdCapitalReductionSchedule({
      cts: '',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      shtCd: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdCapitalReductionScheduleResponseSchema);
  });

  it('getKsdListingInfoSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdListingInfoSchedule({
      shtCd: '',
      tDt: TODAY,
      fDt: ONE_MONTH_AGO,
      cts: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdListingInfoScheduleResponseSchema);
  });

  it('getKsdIpoSubscriptionSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdIpoSubscriptionSchedule({
      shtCd: '',
      cts: '',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdIpoSubscriptionScheduleResponseSchema);
  });

  it('getKsdForfeitedShareSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdForfeitedShareSchedule({
      shtCd: '',
      tDt: TODAY,
      fDt: ONE_MONTH_AGO,
      cts: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdForfeitedShareScheduleResponseSchema);
  });

  it('getKsdDepositSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdDepositSchedule({
      tDt: TODAY,
      shtCd: '',
      fDt: ONE_MONTH_AGO,
      cts: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdDepositScheduleResponseSchema);
  });

  it('getKsdPaidInCapitalIncreaseSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdPaidInCapitalIncreaseSchedule({
      cts: '',
      gb1: '0',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      shtCd: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdPaidInCapitalIncreaseScheduleResponseSchema);
  });

  it('getKsdStockDividendSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdStockDividendSchedule({
      cts: '',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      shtCd: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdStockDividendScheduleResponseSchema);
  });

  it('getKsdShareholderMeetingSchedule', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getKsdShareholderMeetingSchedule({
      cts: '',
      fDt: ONE_MONTH_AGO,
      tDt: TODAY,
      shtCd: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getKsdShareholderMeetingScheduleResponseSchema);
  });

  it('getEstimatedEarnings', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getEstimatedEarnings({
      shtCd: SAMSUNG,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getEstimatedEarningsResponseSchema);
  });

  it('getStockLoanableList', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getStockLoanableList({
      excgDvsnCd: '01',
      pdno: SAMSUNG,
      thcoStlnPsblYn: '',
      inqrDvsn1: '0',
      ctxAreaFk200: '',
      ctxAreaNk100: '',
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getStockLoanableListResponseSchema);
  });

  it('getInvestmentOpinion', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getInvestmentOpinion({
      fidCondMrktDivCode: 'J',
      fidCondScrDivCode: '16633',
      fidInputIscd: SAMSUNG,
      fidInputDate1: ONE_MONTH_AGO,
      fidInputDate2: TODAY,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getInvestmentOpinionResponseSchema);
  });

  it('getInvestmentOpinionByBrokerage', async () => {
    const client = await getKisClient();
    const res = await client.domesticStockInfo.getInvestmentOpinionByBrokerage({
      fidCondMrktDivCode: 'J',
      fidCondScrDivCode: '16634',
      fidInputIscd: SAMSUNG,
      fidDivClsCode: '0',
      fidInputDate1: ONE_MONTH_AGO,
      fidInputDate2: TODAY,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getInvestmentOpinionByBrokerageResponseSchema);
  });
});
