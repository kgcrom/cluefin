import { describe, expect, it } from 'vitest';

import { silentLogger } from '../../src/core/logger';
import { DartClient } from '../../src/dart/client';
import { executiveMajorShareholderOwnershipReportItemSchema } from '../../src/dart/schemas/share-disclosure-comprehensive';

describe('shareDisclosureComprehensive', () => {
  type Service = DartClient['shareDisclosureComprehensive'];
  const input = { corpCode: '00126380' };

  it.each([
    ['largeHoldingReport', '/api/majorstock.json', (s: Service) => s.largeHoldingReport(input)],
    [
      'executiveMajorShareholderOwnershipReport',
      '/api/elestock.json',
      (s: Service) => s.executiveMajorShareholderOwnershipReport(input),
    ],
  ] as const)('%s 는 %s 를 corp_code 로 호출한다', async (_method, path, call) => {
    const urls: URL[] = [];
    const fetchMock: typeof fetch = async (input) => {
      urls.push(new URL(String(input)));
      return new Response(
        JSON.stringify({ status: '000', message: '정상', list: [{ rcept_no: '1', isu_main_shrholdr: null }] }),
      );
    };
    const client = new DartClient({ authKey: 'key', fetchImpl: fetchMock, logger: silentLogger, maxRetries: 0 });

    const response = await call(client.shareDisclosureComprehensive);

    expect(urls[0]?.pathname).toBe(path);
    expect(Object.fromEntries(urls[0]?.searchParams ?? [])).toEqual({ corp_code: '00126380', crtfc_key: 'key' });
    expect(response.body.list?.[0]).toMatchObject({ rceptNo: '1' });
  });

  it('elestock 의 주요 주주 키는 문서·실서버대로 isu_main_shrholdr 다 (2026-12-19 실측)', () => {
    const item = executiveMajorShareholderOwnershipReportItemSchema.parse({
      rcept_no: '1',
      rcept_dt: '2024-03-15',
      corp_code: '00126380',
      corp_name: '회사',
      repror: '보고자',
      isu_exctv_rgist_at: '비등기임원',
      isu_exctv_ofcps: '-',
      isu_main_shrholdr: '10%이상주주',
      sp_stock_lmp_cnt: '1',
      sp_stock_lmp_irds_cnt: '0',
      sp_stock_lmp_rate: '0.00',
      sp_stock_lmp_irds_rate: '0.00',
    });

    expect(item.isu_main_shrholdr).toBe('10%이상주주');
  });
});
