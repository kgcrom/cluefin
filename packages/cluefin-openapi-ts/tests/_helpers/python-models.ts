import { readFileSync } from 'node:fs';

// Python sibling 의 pydantic 응답 모델을 정규식으로 읽는다. 단위 테스트가 Python 실행 환경을 요구하지 않게 하려는 것이다.

const PYTHON_SRC = new URL('../../../cluefin-openapi/src/cluefin_openapi/', import.meta.url);

const CLASS = /^class (?<name>\w+)\((?<bases>[^)]*)\):$/gm;
// 필드는 들여쓰기 4칸의 `이름: 타입`. 여러 줄에 걸친 Field(...) 는 다음 4칸 들여쓰기 전까지를 한 덩어리로 본다.
const FIELD = /^ {4}(?<name>[a-zA-Z]\w*): (?<rest>.*(?:\n(?: {5,}.*| {4}\)|))*)/gm;
const ALIAS = /\balias="(?<alias>[^"]+)"/;
const ALIAS_CHOICES = /AliasChoices\(\s*"(?<first>[^"]+)"/;

export interface PythonModel {
  name: string;
  /** 와이어 키 → 종류(`scalar`·`object`·`array`, 둘 다 받으면 `array|object`) */
  fields: Map<string, string>;
}

/** `kis/domestic-basic-quote` → `kis/_domestic_basic_quote_types.py` */
export const readPythonTypes = (module: string): string =>
  readFileSync(new URL(`${module.replace('/', '/_').replaceAll('-', '_')}_types.py`, PYTHON_SRC), 'utf8');

const LIST = /\b(?:list|Sequence)\[[^\]]*\]/g;

const kindOf = (annotation: string, classNames: ReadonlySet<string>): string => {
  const kinds: string[] = [];
  if (annotation.search(LIST) >= 0) kinds.push('array');
  const rest = annotation.replaceAll(LIST, '');
  if (rest.split(/\W+/).some((word) => classNames.has(word))) kinds.push('object');
  return kinds.join('|') || 'scalar';
};

// 별칭이 여럿이면 첫 번째가 실서버 키다 (VENDOR_DOC_ERRATA.md)
const wireKey = (name: string, rest: string): string =>
  ALIAS_CHOICES.exec(rest)?.groups?.first || ALIAS.exec(rest)?.groups?.alias || name;

export const parsePythonModels = (source: string): PythonModel[] => {
  const headers = [...source.matchAll(CLASS)];
  const classNames = new Set(headers.map((header) => header.groups?.name || ''));
  return headers.map((header, index) => {
    const body = source.slice(header.index, headers.at(index + 1)?.index || source.length);
    const fields = new Map<string, string>();
    for (const { groups } of body.matchAll(FIELD)) {
      const rest = groups?.rest || '';
      const kind = kindOf(rest.split('=')[0] || '', classNames);
      fields.set(wireKey(groups?.name || '', rest), kind);
    }
    return { name: header.groups?.name || '', fields };
  });
};

/** `XXX_FIELD_NAMES = ["a", "b", ...]` 목록들 — 실시간 프레임의 필드 순서. */
export const parsePythonFieldNameLists = (source: string): Map<string, string[]> =>
  new Map(
    [...source.matchAll(/^(?<name>\w+_FIELD_NAMES)[^=]*= \[(?<items>[^\]]*)\]/gm)].map(({ groups }) => [
      groups?.name || '',
      [...(groups?.items || '').matchAll(/"(?<item>[^"]+)"/g)].map((match) => match.groups?.item || ''),
    ]),
  );
