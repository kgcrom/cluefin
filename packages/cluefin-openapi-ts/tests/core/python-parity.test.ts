import { readdirSync } from 'node:fs';
import { expect, test } from 'vitest';

import { toCamelCase } from '../../src/core/case-convert';
import * as domesticRealtime from '../../src/kis/metadata/domestic-realtime-quote';
import * as onmarketBondRealtime from '../../src/kis/metadata/onmarket-bond-realtime-quote';
import * as overseasRealtime from '../../src/kis/metadata/overseas-realtime-quote';
import { candidates, type ZodLike } from '../_helpers/nhplug-response-shape';
import {
  type PythonModel,
  parsePythonFieldNameLists,
  parsePythonModels,
  readPythonTypes,
} from '../_helpers/python-models';
import { handWrittenSchemaModules } from '../_helpers/schema-modules';

/**
 * 메타데이터와 DART 스키마는 `npm run generate:metadata` 가 만들지만, KIS·키움·NH PLUG 응답 스키마와 KIS 실시간
 * 필드 순서는 Python 을 보고 손으로 옮긴다. Python 만 고치고 TS 를 빠뜨리면 여기서 실패한다.
 */

// 공통 봉투는 두 언어가 다른 방식으로 선언한다 (Python 은 상속, TS 는 전개)
const ENVELOPE = new Set(['rt_cd', 'msg_cd', 'msg1', 'return_code', 'return_msg', 'rsp_cd', 'rsp_msg', 'message']);
// Python 은 별칭으로만 받는 문서 키를 TS 는 필드로 함께 선언한다
const TS_ALIASES = new Set(['itewhol_loan_rmnd_ratem']);

const signature = (fields: Iterable<readonly [string, string]>): string =>
  [...fields]
    .filter(([key]) => !ENVELOPE.has(key) && !TS_ALIASES.has(key))
    .map(([key, kind]) => (kind === 'scalar' ? key : `${key}:${kind}`))
    .sort()
    .join(' ');

const kindOf = (field: ZodLike): string => {
  const kinds = new Set(candidates(field).map((candidate) => candidate.kind));
  return [...kinds].sort().join('|');
};

// 같은 항목 스키마를 TS 는 하나로 공유하고 Python 은 모델마다 따로 두는 곳이 있어 중복을 지우고 비교한다.
const unique = (signatures: string[]): string[] => [...new Set(signatures.filter(Boolean))].sort();

const pythonSignatures = (models: PythonModel[]): string[] => unique(models.map((model) => signature(model.fields)));

const schemaSignatures = (module: Record<string, unknown>): string[] =>
  unique(
    Object.entries(module)
      .filter(([name]) => name.endsWith('Schema'))
      .map(([, schema]) => {
        const shape = candidates(schema as ZodLike)[0]?.shape || {};
        return signature(Object.entries(shape).map(([key, field]) => [key, kindOf(field)] as const));
      }),
  );

test.each(handWrittenSchemaModules)('%s 응답 스키마의 필드가 Python 모델과 같다', (name, module) => {
  const expected = pythonSignatures(parsePythonModels(readPythonTypes(name)));
  expect(expected.length).toBeGreaterThan(0);
  expect(schemaSignatures(module)).toEqual(expected);
});

test('손으로 옮긴 스키마 파일이 모두 대조 대상에 들어 있다', () => {
  const files = [
    ...readdirSync('src/kis/schemas').map((file) => `kis/${file}`),
    ...readdirSync('src/kiwoom/schemas').map((file) => `kiwoom/${file}`),
    ...readdirSync('src/nhplug/schemas').map((file) => `nhplug/${file}`),
  ];
  expect(handWrittenSchemaModules.map(([name]) => `${name}.ts`).sort()).toEqual(files.sort());
});

test.each([
  ['kis/domestic-realtime-quote', domesticRealtime],
  ['kis/onmarket-bond-realtime-quote', onmarketBondRealtime],
  ['kis/overseas-realtime-quote', overseasRealtime],
] as const)('%s 필드 순서가 Python 과 같다', (name, module) => {
  const expected = Object.fromEntries(
    [...parsePythonFieldNameLists(readPythonTypes(name))].map(([key, fields]) => [key, fields.map(toCamelCase)]),
  );
  const actual = Object.fromEntries(Object.entries(module).filter(([key]) => key.endsWith('_FIELD_NAMES')));
  expect(Object.keys(expected).length).toBeGreaterThan(0);
  expect(actual).toEqual(expected);
});
