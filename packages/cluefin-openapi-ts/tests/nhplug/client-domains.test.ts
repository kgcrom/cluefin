import { describe, expect, test } from 'vitest';

import { NhplugClient } from '../../src/nhplug/client';
import type { OverseasStockQuoteCurrentPriceResponse } from '../../src/nhplug/schemas/overseas-stock-quote';

const createClient = (body: unknown): NhplugClient =>
  new NhplugClient({
    token: 'test-token',
    appKey: 'test-app-key',
    secretKey: 'test-secret-key',
    fetchImpl: async () => new Response(JSON.stringify(body), { headers: { 'content-type': 'application/json' } }),
  });

const domains = [
  'common',
  'krstockOrder',
  'krstockInquiry',
  'krstockQuote',
  'overseasStockOrder',
  'overseasStockInquiry',
  'overseasStockQuote',
] as const;

describe('NhplugClient 도메인 getter', () => {
  test.each(domains)('%s 는 같은 인스턴스를 재사용한다', (prop) => {
    const client = createClient({});
    expect(client[prop]).toBe(client[prop]);
  });

  test('응답 타입의 키가 실제 camelCase 변환 결과와 같다', async () => {
    const client = createClient({ rsp_cd: '00000', Output_0: { iem_cd: 'AAPL' } });
    const result = await client.overseasStockQuote.current({ iemCd: 'AAPL' });
    const body: OverseasStockQuoteCurrentPriceResponse = result.body;

    // `Output_0` 은 런타임 camelize 후 `output0` 이 된다 — 타입과 런타임이 같은 키를 가리켜야 한다.
    expect(body.output0?.iemCd).toBe('AAPL');
    expect(body.rspCd).toBe('00000');
  });
});
