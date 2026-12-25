import { expect, test } from 'vitest';

import { KisHttpClient } from '../../src/kis/http-client';
import { domesticAccountEndpoints } from '../../src/kis/metadata/domestic-account';
import { domesticBasicQuoteEndpoints } from '../../src/kis/metadata/domestic-basic-quote';
import { domesticIssueOtherEndpoints } from '../../src/kis/metadata/domestic-issue-other';
import { domesticMarketAnalysisEndpoints } from '../../src/kis/metadata/domestic-market-analysis';
import { domesticRankingAnalysisEndpoints } from '../../src/kis/metadata/domestic-ranking-analysis';
import { domesticStockInfoEndpoints } from '../../src/kis/metadata/domestic-stock-info';
import { onmarketBondBasicQuoteEndpoints } from '../../src/kis/metadata/onmarket-bond-basic-quote';
import { overseasAccountEndpoints } from '../../src/kis/metadata/overseas-account';
import { overseasBasicQuoteEndpoints } from '../../src/kis/metadata/overseas-basic-quote';
import { overseasMarketAnalysisEndpoints } from '../../src/kis/metadata/overseas-market-analysis';
import { buildInput, type DomainMethods } from '../_helpers/contract';

test('KIS metadata should expose expected endpoint count', () => {
  expect(domesticBasicQuoteEndpoints.length).toBe(21);
  expect(domesticStockInfoEndpoints.length).toBe(19);
  expect(overseasAccountEndpoints.length).toBe(18);
  expect(overseasBasicQuoteEndpoints.length).toBe(13);
  expect(overseasMarketAnalysisEndpoints.length).toBe(15);
  expect(onmarketBondBasicQuoteEndpoints.length).toBe(8);
  expect(domesticIssueOtherEndpoints.length).toBe(14);
  expect(domesticMarketAnalysisEndpoints.length).toBe(29);
  expect(domesticRankingAnalysisEndpoints.length).toBe(22);
  expect(domesticAccountEndpoints.length).toBe(23);
});

// 헤더로 나가는 per-call 파라미터 — requestMap(쿼리/바디)에 없어도 된다
const HEADER_PARAMS = new Set(['trId', 'trCont', 'custtype']);

test('KIS endpoint params should all reach the request (requestMap or header)', () => {
  // 선언만 되고 requestMap 에 없는 파라미터는 조용히 버려진다 (생성기가 못 읽는 파이썬 패턴에서 생김)
  const unmapped = [
    domesticAccountEndpoints,
    domesticBasicQuoteEndpoints,
    domesticIssueOtherEndpoints,
    domesticMarketAnalysisEndpoints,
    domesticRankingAnalysisEndpoints,
    domesticStockInfoEndpoints,
    onmarketBondBasicQuoteEndpoints,
    overseasAccountEndpoints,
    overseasBasicQuoteEndpoints,
    overseasMarketAnalysisEndpoints,
  ].flatMap((defs) =>
    defs.flatMap((endpoint) => {
      const mapped = new Set(Object.values(endpoint.requestMap));
      return endpoint.params
        .filter((param) => !HEADER_PARAMS.has(param.name) && !mapped.has(param.name))
        .map((param) => `${endpoint.methodName}.${param.name}`);
    }),
  );
  expect(unmapped).toEqual([]);
});

test('KIS endpoint metadata should map request path, headers, and query/body', async () => {
  const requests: Array<{ url: URL; init: RequestInit }> = [];
  const fetchMock: typeof fetch = async (input, init) => {
    const url = new URL(String(input));
    requests.push({ url, init: init ?? {} });

    return new Response(
      JSON.stringify({
        rt_cd: '0',
        msg_cd: '0',
        msg1: 'ok',
        output_item: { sample_value: '1' },
      }),
      {
        status: 200,
        headers: {
          'content-type': 'application/json',
          'tr-id': 'mock',
        },
      },
    );
  };

  const client = new KisHttpClient({
    token: 'token',
    appKey: 'app-key',
    secretKey: 'secret-key',
    env: 'dev',
    rateLimitRequestsPerSecond: 1_000,
    rateLimitBurst: 1_000,
    fetchImpl: fetchMock,
  });

  const domains = [
    {
      instance: client.domesticBasicQuote as unknown as DomainMethods,
      defs: domesticBasicQuoteEndpoints,
    },
    {
      instance: client.domesticStockInfo as unknown as DomainMethods,
      defs: domesticStockInfoEndpoints,
    },
    {
      instance: client.overseasAccount as unknown as DomainMethods,
      defs: overseasAccountEndpoints,
    },
    {
      instance: client.overseasBasicQuote as unknown as DomainMethods,
      defs: overseasBasicQuoteEndpoints,
    },
    {
      instance: client.overseasMarketAnalysis as unknown as DomainMethods,
      defs: overseasMarketAnalysisEndpoints,
    },
    {
      instance: client.onmarketBondBasicQuote as unknown as DomainMethods,
      defs: onmarketBondBasicQuoteEndpoints,
    },
    {
      instance: client.domesticIssueOther as unknown as DomainMethods,
      defs: domesticIssueOtherEndpoints,
    },
    {
      instance: client.domesticMarketAnalysis as unknown as DomainMethods,
      defs: domesticMarketAnalysisEndpoints,
    },
    {
      instance: client.domesticRankingAnalysis as unknown as DomainMethods,
      defs: domesticRankingAnalysisEndpoints,
    },
    {
      instance: client.domesticAccount as unknown as DomainMethods,
      defs: domesticAccountEndpoints,
    },
  ];

  for (const domain of domains) {
    for (const endpoint of domain.defs) {
      const method = domain.instance[endpoint.methodName];
      expect(typeof method).toBe('function');

      const input = buildInput(endpoint.params);
      const response = (await method?.(input)) as { body: Record<string, unknown> };
      expect(response.body.rtCd).toBe('0');

      const latest = requests.at(-1);
      expect(latest).toBeDefined();
      if (!latest) {
        continue;
      }

      expect(latest.url.pathname).toBe(endpoint.path);
      // 정적 trId가 없는 엔드포인트는 입력의 trId가 헤더로 나가야 한다
      const expectedTrId = endpoint.trId ?? (input.trId as string | undefined);
      expect((latest.init.headers as Record<string, string>).tr_id).toBe(expectedTrId);
      if (input.trCont !== undefined) {
        expect((latest.init.headers as Record<string, string>).tr_cont).toBe(input.trCont);
      }

      for (const [apiKey, inputName] of Object.entries(endpoint.requestMap)) {
        const expected = String(input[inputName]);
        if (endpoint.method === 'GET') {
          expect(latest.url.searchParams.get(apiKey)).toBe(expected);
        } else {
          const body = JSON.parse(String(latest.init.body));
          expect(body[apiKey]).toBe(expected);
        }
      }

      // 값도 기본값도 없는 선택 파라미터는 와이어에 나가지 않는다
      const params = new Map(endpoint.params.map((param) => [param.name, param]));
      const isSent = (name: string) => params.get(name)?.required || params.get(name)?.defaultValue !== undefined;
      await method?.(buildInput(endpoint.params.filter((param) => param.required)));
      const minimal = requests.at(-1);
      const sent =
        endpoint.method === 'GET'
          ? [...(minimal?.url.searchParams.keys() ?? [])]
          : Object.keys(JSON.parse(String(minimal?.init.body)));
      const expected = Object.entries(endpoint.requestMap).filter(([, name]) => isSent(name));
      expect(sent.sort(), endpoint.methodName).toEqual(expected.map(([key]) => key).sort());
    }
  }
});
