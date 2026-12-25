/** `^` 로 나뉜 실시간 프레임 값을 필드 이름대로 묶는다. 한 프레임에 여러 건이 이어 붙어 올 수 있다. */
export function parseRecords<T>(data: string[], fieldNames: readonly string[]): T[] {
  const fieldCount = fieldNames.length;

  if (data.length < fieldCount) {
    throw new Error(`Expected at least ${fieldCount} fields, got ${data.length}. First field: ${data[0] ?? 'empty'}`);
  }

  const numRecords = Math.floor(data.length / fieldCount);
  const results: T[] = [];

  for (let i = 0; i < numRecords; i++) {
    const startIdx = i * fieldCount;
    const entries = fieldNames.map((name, j) => [name, data[startIdx + j] ?? ''] as const);
    results.push(Object.fromEntries(entries) as T);
  }

  return results;
}
