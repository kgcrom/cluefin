import { expect, test } from 'vitest';

import { NhplugClient } from '../../src/nhplug/client';
import { commonEndpoints } from '../../src/nhplug/metadata/common';
import { krstockInquiryEndpoints } from '../../src/nhplug/metadata/krstock-inquiry';
import { krstockOrderEndpoints } from '../../src/nhplug/metadata/krstock-order';
import { krstockQuoteEndpoints } from '../../src/nhplug/metadata/krstock-quote';
import { overseasStockInquiryEndpoints } from '../../src/nhplug/metadata/overseas-stock-inquiry';
import { overseasStockOrderEndpoints } from '../../src/nhplug/metadata/overseas-stock-order';
import { overseasStockQuoteEndpoints } from '../../src/nhplug/metadata/overseas-stock-quote';
import { buildInput, type DomainMethods } from '../_helpers/contract';

test('NH PLUG endpoint metadata should map request path, headers, and Input_0 body', async () => {
  const requests: Array<{ url: URL; init: RequestInit }> = [];
  const fetchMock: typeof fetch = async (input, init) => {
    const url = new URL(String(input));
    requests.push({ url, init: init ?? {} });

    return new Response(JSON.stringify({ rsp_cd: '00000', rsp_msg: 'ok', Output_0: { sample_value: '1' } }), {
      status: 200,
      headers: {
        'content-type': 'application/json',
      },
    });
  };

  const client = new NhplugClient({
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
      instance: client.common as unknown as DomainMethods,
      defs: commonEndpoints,
    },
    {
      instance: client.krstockInquiry as unknown as DomainMethods,
      defs: krstockInquiryEndpoints,
    },
    {
      instance: client.krstockOrder as unknown as DomainMethods,
      defs: krstockOrderEndpoints,
    },
    {
      instance: client.krstockQuote as unknown as DomainMethods,
      defs: krstockQuoteEndpoints,
    },
    {
      instance: client.overseasStockInquiry as unknown as DomainMethods,
      defs: overseasStockInquiryEndpoints,
    },
    {
      instance: client.overseasStockOrder as unknown as DomainMethods,
      defs: overseasStockOrderEndpoints,
    },
    {
      instance: client.overseasStockQuote as unknown as DomainMethods,
      defs: overseasStockQuoteEndpoints,
    },
  ];

  for (const domain of domains) {
    for (const endpoint of domain.defs) {
      const method = domain.instance[endpoint.methodName];
      expect(typeof method).toBe('function');

      const input = buildInput(endpoint.params);
      const response = (await method?.(input)) as { body: Record<string, unknown> };
      expect(response.body.rspCd).toBe('00000');

      const latest = requests.at(-1);
      expect(latest).toBeDefined();
      if (!latest) {
        continue;
      }

      expect(latest.url.pathname).toBe(endpoint.path);
      expect(latest.init.method).toBe('POST');

      const headers = latest.init.headers as Record<string, string>;
      expect(headers.authorization).toBe('Bearer token');
      expect(headers['x-client-id']).toBe('app-key');
      expect(headers['x-client-secret']).toBe('secret-key');

      const parsedBody = JSON.parse(String(latest.init.body)) as { Input_0: Record<string, unknown> };
      for (const [apiKey, inputName] of Object.entries(endpoint.bodyMap)) {
        expect(parsedBody.Input_0[apiKey]).toBe(String(input[inputName]));
      }

      // 값도 기본값도 없는 선택 파라미터는 와이어에 나가지 않는다
      const params = new Map(endpoint.params.map((param) => [param.name, param]));
      const isSent = (name: string) => params.get(name)?.required || params.get(name)?.defaultValue !== undefined;
      await method?.(buildInput(endpoint.params.filter((param) => param.required)));
      const minimal = requests.at(-1);
      const sent = Object.keys(JSON.parse(String(minimal?.init.body)).Input_0);
      const expected = Object.entries(endpoint.bodyMap).filter(([, name]) => isSent(name));
      expect(sent.sort(), endpoint.methodName).toEqual(expected.map(([key]) => key).sort());
    }
  }
});
