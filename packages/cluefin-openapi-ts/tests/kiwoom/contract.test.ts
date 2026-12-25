import { expect, test } from 'vitest';

import { KiwoomClient } from '../../src/kiwoom/client';
import { domesticAccountEndpoints } from '../../src/kiwoom/metadata/domestic-account';
import { domesticChartEndpoints } from '../../src/kiwoom/metadata/domestic-chart';
import { domesticEtfEndpoints } from '../../src/kiwoom/metadata/domestic-etf';
import { domesticForeignEndpoints } from '../../src/kiwoom/metadata/domestic-foreign';
import { domesticMarketConditionEndpoints } from '../../src/kiwoom/metadata/domestic-market-condition';
import { domesticOrderEndpoints } from '../../src/kiwoom/metadata/domestic-order';
import { domesticRankInfoEndpoints } from '../../src/kiwoom/metadata/domestic-rank-info';
import { domesticSectorEndpoints } from '../../src/kiwoom/metadata/domestic-sector';
import { domesticStockInfoEndpoints } from '../../src/kiwoom/metadata/domestic-stock-info';
import { domesticThemeEndpoints } from '../../src/kiwoom/metadata/domestic-theme';
import { buildInput, type DomainMethods } from '../_helpers/contract';

test('Kiwoom metadata should expose expected endpoint count', () => {
  expect(domesticChartEndpoints.length).toBe(14);
  expect(domesticStockInfoEndpoints.length).toBe(28);
  expect(domesticRankInfoEndpoints.length).toBe(22);
  expect(domesticAccountEndpoints.length).toBe(25);
  expect(domesticEtfEndpoints.length).toBe(9);
  expect(domesticForeignEndpoints.length).toBe(3);
  expect(domesticMarketConditionEndpoints.length).toBe(19);
  expect(domesticOrderEndpoints.length).toBe(4);
  expect(domesticSectorEndpoints.length).toBe(6);
  expect(domesticThemeEndpoints.length).toBe(2);
});

test('Kiwoom endpoint metadata should map request path, headers, and body', async () => {
  const requests: Array<{ url: URL; init: RequestInit }> = [];
  const fetchMock: typeof fetch = async (input, init) => {
    const url = new URL(String(input));
    requests.push({ url, init: init ?? {} });

    return new Response(
      JSON.stringify({
        return_code: 0,
        return_msg: 'ok',
        sample_value: '1',
      }),
      {
        status: 200,
        headers: {
          'content-type': 'application/json',
          'api-id': 'mock',
        },
      },
    );
  };

  const client = new KiwoomClient({
    token: 'token',
    env: 'dev',
    rateLimitRequestsPerSecond: 1_000,
    rateLimitBurst: 1_000,
    fetchImpl: fetchMock,
  });

  const domains = [
    {
      instance: client.domesticChart as unknown as DomainMethods,
      defs: domesticChartEndpoints,
    },
    {
      instance: client.domesticStockInfo as unknown as DomainMethods,
      defs: domesticStockInfoEndpoints,
    },
    {
      instance: client.domesticRankInfo as unknown as DomainMethods,
      defs: domesticRankInfoEndpoints,
    },
    {
      instance: client.domesticAccount as unknown as DomainMethods,
      defs: domesticAccountEndpoints,
    },
    {
      instance: client.domesticEtf as unknown as DomainMethods,
      defs: domesticEtfEndpoints,
    },
    {
      instance: client.domesticForeign as unknown as DomainMethods,
      defs: domesticForeignEndpoints,
    },
    {
      instance: client.domesticMarketCondition as unknown as DomainMethods,
      defs: domesticMarketConditionEndpoints,
    },
    {
      instance: client.domesticOrder as unknown as DomainMethods,
      defs: domesticOrderEndpoints,
    },
    {
      instance: client.domesticSector as unknown as DomainMethods,
      defs: domesticSectorEndpoints,
    },
    {
      instance: client.domesticTheme as unknown as DomainMethods,
      defs: domesticThemeEndpoints,
    },
  ];

  for (const domain of domains) {
    for (const endpoint of domain.defs) {
      const method = domain.instance[endpoint.methodName];
      expect(typeof method).toBe('function');

      const input = buildInput(endpoint.params);
      const response = (await method?.(input)) as { body: Record<string, unknown> };
      expect(response.body.returnCode).toBe(0);

      const latest = requests.at(-1);
      expect(latest).toBeDefined();
      if (!latest) {
        continue;
      }

      expect(latest.url.pathname).toBe(endpoint.path);

      const headers = latest.init.headers as Record<string, string>;
      expect(headers['api-id']).toBe(endpoint.apiId);
      const body = JSON.parse(String(latest.init.body));

      for (const [apiKey, inputName] of Object.entries(endpoint.bodyMap)) {
        expect(body[apiKey]).toBe(String(input[inputName]));
      }
      for (const [headerName, inputName] of Object.entries(endpoint.headerParamMap)) {
        expect(headers[headerName]).toBe(String(input[inputName]));
      }

      // 값도 기본값도 없는 선택 파라미터는 와이어에 나가지 않는다
      const params = new Map(endpoint.params.map((param) => [param.name, param]));
      const isSent = (name: string) => params.get(name)?.required || params.get(name)?.defaultValue !== undefined;
      await method?.(buildInput(endpoint.params.filter((param) => param.required)));
      const minimal = requests.at(-1);
      const sent = Object.keys(JSON.parse(String(minimal?.init.body)));
      const expected = Object.entries(endpoint.bodyMap).filter(([, name]) => isSent(name));
      expect(sent.sort(), endpoint.methodName).toEqual(expected.map(([key]) => key).sort());
    }
  }
});
