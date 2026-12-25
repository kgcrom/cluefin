import { describe, test } from 'vitest';
import {
  getBondAskingPriceResponseSchema,
  getBondAvgUnitPriceResponseSchema,
  getBondDailyChartPriceResponseSchema,
  getBondDailyPriceResponseSchema,
  getBondExecutionResponseSchema,
  getBondInfoResponseSchema,
  getBondIssueInfoResponseSchema,
  getBondPriceResponseSchema,
} from '../../src/kis/schemas/onmarket-bond-basic-quote';
import { assertKisResponse, getKisClient, runIntegration, TODAY } from '../_helpers/integration-setup';
import { assertKisResponseShapeDeep } from '../_helpers/kis-response-shape';

const it = runIntegration ? test : test.skip;

const BOND_CODE = 'KR2033022D33';

describe('KIS OnmarketBondBasicQuote', () => {
  it('getBondPrice', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondPrice({
      fidInputIscd: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondPriceResponseSchema);
  });

  it('getBondInfo', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondInfo({
      pdno: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondInfoResponseSchema);
  });

  it('getBondAskingPrice', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondAskingPrice({
      fidInputIscd: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondAskingPriceResponseSchema);
  });

  it('getBondExecution', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondExecution({
      fidInputIscd: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondExecutionResponseSchema);
  });

  it('getBondDailyPrice', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondDailyPrice({
      fidInputIscd: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondDailyPriceResponseSchema);
  });

  it('getBondDailyChartPrice', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondDailyChartPrice({
      fidInputIscd: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondDailyChartPriceResponseSchema);
  });

  it('getBondAvgUnitPrice', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondAvgUnitPrice({
      inqrStrtDt: TODAY,
      inqrEndDt: TODAY,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondAvgUnitPriceResponseSchema);
  });

  it('getBondIssueInfo', async () => {
    const client = await getKisClient();
    const res = await client.onmarketBondBasicQuote.getBondIssueInfo({
      pdno: BOND_CODE,
    });
    assertKisResponse(res);
    assertKisResponseShapeDeep(res.body, getBondIssueInfoResponseSchema);
  });
});
