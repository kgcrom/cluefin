import { expect, test } from 'vitest';
import type { z } from 'zod';

import { candidates, type ZodLike } from '../_helpers/nhplug-response-shape';
import { handWrittenSchemaModules } from '../_helpers/schema-modules';

/**
 * KIS·키움 응답 스키마 전부가 지키는 규칙. 필드 이름과 블록 종류는 `python-parity.test.ts` 가 Python 과 대조한다.
 * passthrough 라서 "넣은 값이 그대로 나온다" 는 필드 선언이 빠져도 통과하므로 여기서 보지 않는다.
 */

type ObjectSchema = z.ZodObject<z.ZodRawShape>;

const ENVELOPES = {
  kis: { rt_cd: '0', msg_cd: '0000', msg1: 'OK' },
  kiwoom: { return_code: 0, return_msg: 'OK' },
} as const;

const cases = handWrittenSchemaModules.flatMap(([module, exports]) => {
  const envelope = module.startsWith('kis/') ? ENVELOPES.kis : ENVELOPES.kiwoom;
  if (module.startsWith('nhplug/')) return []; // 필드가 전부 nullish 라 규칙이 다르다 — tests/nhplug/schemas
  return Object.entries(exports)
    .filter(([name]) => name.endsWith('ResponseSchema'))
    .map(([name, schema]) => ({ name: `${module} ${name}`, envelope, schema: schema as ObjectSchema }));
});

test.each(cases)('$name', ({ envelope, schema }) => {
  // 데이터 없이 봉투만 와도 받고 모르는 필드를 남긴다
  expect(schema.parse({ ...envelope, unknown_field: 'x' })).toMatchObject({ ...envelope, unknown_field: 'x' });

  // 배열 항목에 필드가 빠져도 받고, 채우는 기본값은 빈 문자열이다
  for (const [key, field] of Object.entries(schema.shape)) {
    const block = candidates(field as unknown as ZodLike).find((candidate) => candidate.kind === 'array');
    if (!block?.shape) continue;
    const parsed = schema.parse({ ...envelope, ...Object.fromEntries([[key, [{ unknown_field: 'x' }]]]) });
    const [item] = new Map(Object.entries(parsed)).get(key) as Record<string, unknown>[];
    // 서버가 안 보내는 것이 확인된 필드는 optional 이라 채우지 않는다
    const { unknown_field, ...filled } = item ?? {};
    expect(unknown_field, key).toBe('x');
    expect([...new Set(Object.values(filled))], key).toEqual(Object.keys(filled).length > 0 ? [''] : []);
  }
});
