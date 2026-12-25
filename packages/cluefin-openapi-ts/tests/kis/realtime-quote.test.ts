import { describe, expect, it, vi } from 'vitest';
import type { z } from 'zod';

import { DomesticRealtimeQuote } from '../../src/kis/domestic-realtime-quote';
import * as domestic from '../../src/kis/metadata/domestic-realtime-quote';
import * as bond from '../../src/kis/metadata/onmarket-bond-realtime-quote';
import * as overseas from '../../src/kis/metadata/overseas-realtime-quote';
import { OnmarketBondRealtimeQuote } from '../../src/kis/onmarket-bond-realtime-quote';
import { OverseasRealtimeQuote } from '../../src/kis/overseas-realtime-quote';
import type { KisSocketClient } from '../../src/kis/socket-client';

const createSocket = (env: 'prod' | 'dev') => {
  const subscribe = vi.fn().mockResolvedValue(undefined);
  const unsubscribe = vi.fn().mockResolvedValue(undefined);
  return { subscribe, unsubscribe, client: { env, subscribe, unsubscribe } as unknown as KisSocketClient };
};

interface Channel {
  name: string;
  trId: string;
  trKey: string;
  prodOnly: boolean;
  subscribe: (client: KisSocketClient) => Promise<void>;
  unsubscribe: (client: KisSocketClient) => Promise<void>;
  parse: (data: string[]) => unknown[];
  fields: readonly string[];
  schema: z.ZodObject<z.ZodRawShape>;
}

const channels: Channel[] = [
  {
    name: '국내 체결가',
    trId: 'H0UNCNT0',
    trKey: '005930',
    prodOnly: false,
    subscribe: (client) => new DomesticRealtimeQuote(client).subscribeExecution('005930'),
    unsubscribe: (client) => new DomesticRealtimeQuote(client).unsubscribeExecution('005930'),
    parse: DomesticRealtimeQuote.parseExecutionData,
    fields: domestic.EXECUTION_FIELD_NAMES,
    schema: domestic.domesticRealtimeExecutionSchema,
  },
  {
    name: '국내 호가',
    trId: 'H0STASP0',
    trKey: '005930',
    prodOnly: false,
    subscribe: (client) => new DomesticRealtimeQuote(client).subscribeOrderbook('005930'),
    unsubscribe: (client) => new DomesticRealtimeQuote(client).unsubscribeOrderbook('005930'),
    parse: DomesticRealtimeQuote.parseOrderbookData,
    fields: domestic.ORDERBOOK_FIELD_NAMES,
    schema: domestic.domesticRealtimeOrderbookSchema,
  },
  {
    name: '국내 체결통보',
    trId: 'H0STCNI0',
    trKey: 'HTSID0000001',
    prodOnly: true,
    subscribe: (client) => new DomesticRealtimeQuote(client).subscribeExecutionNotification('HTSID0000001'),
    unsubscribe: (client) => new DomesticRealtimeQuote(client).unsubscribeExecutionNotification('HTSID0000001'),
    parse: DomesticRealtimeQuote.parseExecutionNotificationData,
    fields: domestic.EXECUTION_NOTIFICATION_FIELD_NAMES,
    schema: domestic.domesticRealtimeExecutionNotificationSchema,
  },
  {
    name: '해외 호가 — 기본 서비스 구분 R',
    trId: 'HDFSASP0',
    trKey: 'RNASAAPL',
    prodOnly: true,
    subscribe: (client) => new OverseasRealtimeQuote(client).subscribeOrderbook('AAPL', 'NAS'),
    unsubscribe: (client) => new OverseasRealtimeQuote(client).unsubscribeOrderbook('AAPL', 'NAS'),
    parse: OverseasRealtimeQuote.parseOrderbookData,
    fields: overseas.OVERSEAS_ORDERBOOK_FIELD_NAMES,
    schema: overseas.overseasRealtimeOrderbookSchema,
  },
  {
    name: '해외 호가 — 서비스 구분 지정',
    trId: 'HDFSASP0',
    trKey: 'DNASAAPL',
    prodOnly: true,
    subscribe: (client) => new OverseasRealtimeQuote(client).subscribeOrderbook('AAPL', 'NAS', 'D'),
    unsubscribe: (client) => new OverseasRealtimeQuote(client).unsubscribeOrderbook('AAPL', 'NAS', 'D'),
    parse: OverseasRealtimeQuote.parseOrderbookData,
    fields: overseas.OVERSEAS_ORDERBOOK_FIELD_NAMES,
    schema: overseas.overseasRealtimeOrderbookSchema,
  },
  {
    name: '해외 체결가',
    trId: 'HDFSCNT0',
    trKey: 'DNASAAPL',
    prodOnly: true,
    subscribe: (client) => new OverseasRealtimeQuote(client).subscribeExecution('DNASAAPL'),
    unsubscribe: (client) => new OverseasRealtimeQuote(client).unsubscribeExecution('DNASAAPL'),
    parse: OverseasRealtimeQuote.parseExecutionData,
    fields: overseas.OVERSEAS_EXECUTION_FIELD_NAMES,
    schema: overseas.overseasRealtimeExecutionSchema,
  },
  {
    name: '해외 지연호가',
    trId: 'HDFSASP1',
    trKey: 'DHKS00003',
    prodOnly: true,
    subscribe: (client) => new OverseasRealtimeQuote(client).subscribeDelayedOrderbook('DHKS00003'),
    unsubscribe: (client) => new OverseasRealtimeQuote(client).unsubscribeDelayedOrderbook('DHKS00003'),
    parse: OverseasRealtimeQuote.parseDelayedOrderbookData,
    fields: overseas.OVERSEAS_DELAYED_ORDERBOOK_FIELD_NAMES,
    schema: overseas.overseasRealtimeDelayedOrderbookSchema,
  },
  {
    name: '해외 체결통보',
    trId: 'H0GSCNI0',
    trKey: 'HTSID0000001',
    prodOnly: true,
    subscribe: (client) => new OverseasRealtimeQuote(client).subscribeExecutionNotification('HTSID0000001'),
    unsubscribe: (client) => new OverseasRealtimeQuote(client).unsubscribeExecutionNotification('HTSID0000001'),
    parse: OverseasRealtimeQuote.parseExecutionNotificationData,
    fields: overseas.OVERSEAS_EXECUTION_NOTIFICATION_FIELD_NAMES,
    schema: overseas.overseasRealtimeExecutionNotificationSchema,
  },
  {
    name: '채권 체결가',
    trId: 'H0BJCNT0',
    trKey: 'KR103502GA34',
    prodOnly: true,
    subscribe: (client) => new OnmarketBondRealtimeQuote(client).subscribeBondExecution('KR103502GA34'),
    unsubscribe: (client) => new OnmarketBondRealtimeQuote(client).unsubscribeBondExecution('KR103502GA34'),
    parse: OnmarketBondRealtimeQuote.parseBondExecutionData,
    fields: bond.BOND_EXECUTION_FIELD_NAMES,
    schema: bond.bondRealtimeExecutionSchema,
  },
  {
    name: '채권 호가',
    trId: 'H0BJASP0',
    trKey: 'KR103502GA34',
    prodOnly: true,
    subscribe: (client) => new OnmarketBondRealtimeQuote(client).subscribeBondOrderbook('KR103502GA34'),
    unsubscribe: (client) => new OnmarketBondRealtimeQuote(client).unsubscribeBondOrderbook('KR103502GA34'),
    parse: OnmarketBondRealtimeQuote.parseBondOrderbookData,
    fields: bond.BOND_ORDERBOOK_FIELD_NAMES,
    schema: bond.bondRealtimeOrderbookSchema,
  },
  {
    name: '채권지수 체결가',
    trId: 'H0BICNT0',
    trKey: 'KBPR01',
    prodOnly: true,
    subscribe: (client) => new OnmarketBondRealtimeQuote(client).subscribeBondIndexExecution('KBPR01'),
    unsubscribe: (client) => new OnmarketBondRealtimeQuote(client).unsubscribeBondIndexExecution('KBPR01'),
    parse: OnmarketBondRealtimeQuote.parseBondIndexExecutionData,
    fields: bond.BOND_INDEX_EXECUTION_FIELD_NAMES,
    schema: bond.bondRealtimeIndexExecutionSchema,
  },
];

describe.each(channels)('$name', ({ trId, trKey, prodOnly, subscribe, unsubscribe, parse, fields, schema }) => {
  it('TR ID 와 키로 구독·해제한다', async () => {
    const socket = createSocket('prod');
    await subscribe(socket.client);
    await unsubscribe(socket.client);
    expect(socket.subscribe.mock.calls).toEqual([[trId, trKey]]);
    expect(socket.unsubscribe.mock.calls).toEqual([[trId, trKey]]);
  });

  it(prodOnly ? '모의투자에서는 거부한다' : '모의투자에서도 된다', async () => {
    const socket = createSocket('dev');
    if (prodOnly) {
      await expect(subscribe(socket.client)).rejects.toThrow('운영 서버(prod)에서만 사용 가능');
      await expect(unsubscribe(socket.client)).rejects.toThrow('운영 서버(prod)에서만 사용 가능');
      expect(socket.subscribe).not.toHaveBeenCalled();
      expect(socket.unsubscribe).not.toHaveBeenCalled();
    } else {
      await subscribe(socket.client);
      expect(socket.subscribe).toHaveBeenCalledOnce();
    }
  });

  it('이어 붙은 여러 건을 필드 순서대로 나누고 남는 값은 버린다', () => {
    const record = (n: number) => fields.map((field) => `${n}-${field}`);
    const parsed = parse([...record(1), ...record(2), 'extra']);
    expect(parsed).toEqual([1, 2].map((n) => Object.fromEntries(fields.map((field) => [field, `${n}-${field}`]))));
  });

  it('필드가 모자라면 실패한다', () => {
    expect(() => parse(['a', 'b'])).toThrow(`Expected at least ${fields.length} fields, got 2`);
    expect(() => parse([])).toThrow(`Expected at least ${fields.length} fields, got 0`);
  });

  it('공개 스키마의 필드가 필드 목록과 같다', () => {
    expect(Object.keys(schema.shape).sort()).toEqual([...fields].sort());
  });
});
