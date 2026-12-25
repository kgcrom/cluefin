import { expect, test } from 'vitest';

import type { ApiResponse } from '../../src/core/types';
import { KisDomainBase } from '../../src/kis/domain-base';
import type { KisHttpClient } from '../../src/kis/http-client';
import { domesticAccountEndpoints as kisEndpoints } from '../../src/kis/metadata/domestic-account';
import type { KiwoomClient } from '../../src/kiwoom/client';
import { KiwoomDomainBase } from '../../src/kiwoom/domain-base';
import { domesticAccountEndpoints as kiwoomEndpoints } from '../../src/kiwoom/metadata/domestic-account';
import type { NhplugClient } from '../../src/nhplug/client';
import { NhplugDomainBase } from '../../src/nhplug/domain-base';
import { commonEndpoints as nhplugEndpoints } from '../../src/nhplug/metadata/common';

// 메타데이터 메서드가 클라이언트까지 이어지는지는 브로커별 contract.test.ts 가 전 엔드포인트로 본다.
// 여기는 하위 클래스가 이름으로 부르는 `invoke` 만 본다.

const response: ApiResponse = { headers: {}, body: { ok: true } };
const client = { invokeEndpoint: async () => response };

class KisDomain extends KisDomainBase {
  public call = async (name: string): Promise<ApiResponse> => this.invoke(name, {});
}
class KiwoomDomain extends KiwoomDomainBase {
  public call = async (name: string): Promise<ApiResponse> => this.invoke(name, {});
}
class NhplugDomain extends NhplugDomainBase {
  public call = async (name: string): Promise<ApiResponse> => this.invoke(name, {});
}

test.each([
  {
    broker: 'KIS',
    domain: new KisDomain(client as unknown as KisHttpClient, kisEndpoints),
    known: 'requestStockQuoteCurrent',
  },
  {
    broker: 'Kiwoom',
    domain: new KiwoomDomain(client as unknown as KiwoomClient, kiwoomEndpoints),
    known: 'getExecuted',
  },
  {
    broker: 'NH PLUG',
    domain: new NhplugDomain(client as unknown as NhplugClient, nhplugEndpoints),
    known: 'getAccountList',
  },
])('$broker invoke 는 아는 메서드만 부른다', async ({ broker, domain, known }) => {
  await expect(domain.call(known)).resolves.toBe(response);
  await expect(domain.call('missingMethod')).rejects.toThrow(`Unknown ${broker} endpoint`);
});
