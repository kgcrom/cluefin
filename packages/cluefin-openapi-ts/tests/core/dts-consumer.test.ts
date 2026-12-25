import { execFile } from 'node:child_process';
import fs from 'node:fs';
import { promisify } from 'node:util';
import { beforeAll, expect, test } from 'vitest';

/**
 * 배포되는 선언(`dist/types`)이 **소비자 쪽에서 실제로 해석·컴파일되는가**를 본다.
 *
 * - `package.json` 의 `exports["."].types` 로 import 하는 픽스처가 `tsc` 를 통과해야 한다.
 *   **moduleResolution 두 가지 모두**로 본다. Bundler 만 보면 확장자 없는 상대 지정자가 통과해
 *   node16/nodenext 소비자에서만 터지는 회귀(TS2834 → 전 export TS2305)를 놓친다. 실제로 한 번 놓쳤다.
 * - 브로커 배럴의 export 가 선언에 전부 있어야 한다(엔트리 배럴 누락 방지, `barrels.ts`).
 */

// vitest 는 패키지 루트를 cwd 로 실행한다. 경로를 조립하지 않고 리터럴로 둔다.
const DECLARATION_ENTRY = 'dist/types/index.d.ts';
// npx 는 매번 0.5초쯤 더 든다
const TSC = 'node_modules/typescript/bin/tsc';
const projects = [
  { name: 'Bundler 소비자', project: 'tests/fixtures/dts-consumer/tsconfig.json' },
  { name: 'NodeNext 소비자', project: 'tests/fixtures/dts-consumer/tsconfig.nodenext.json' },
  { name: '배럴 export 누락', project: 'tests/fixtures/dts-consumer/tsconfig.barrels.json' },
] as const;

/** 컴파일 오류 출력. 통과하면 빈 문자열. */
const compile = async (project: string): Promise<string> => {
  try {
    await promisify(execFile)(process.execPath, [TSC, '-p', project]);
    return '';
  } catch (error) {
    const { stdout, stderr } = error as { stdout?: string; stderr?: string };
    return `${stdout || ''}${stderr || ''}` || String(error);
  }
};

beforeAll(async () => {
  // 빌드 산출물이 없으면 검사할 대상이 없다 — 스킵하지 말고 직접 뽑는다.
  if (!fs.existsSync(DECLARATION_ENTRY)) {
    expect(await compile('tsconfig.build.json')).toBe('');
  }
}, 120_000);

test('package.json 의 types 엔트리가 실제로 존재한다', () => {
  const pkg = JSON.parse(fs.readFileSync('package.json', 'utf8'));
  expect(pkg.types).toBe(`./${DECLARATION_ENTRY}`);
  expect(pkg.exports['.'].types).toBe(`./${DECLARATION_ENTRY}`);
  expect(fs.existsSync(DECLARATION_ENTRY)).toBe(true);
});

test.concurrent.each(projects)('배포될 선언이 컴파일된다 — $name', async ({ project }) => {
  expect(await compile(project)).toBe('');
}, 120_000);

test('두 소비자 프로젝트가 서로 다른 moduleResolution 을 쓴다', () => {
  // 한쪽이 조용히 다른 쪽 설정을 베끼면 두 모드 검사가 무의미해진다.
  expect(fs.readFileSync('tests/fixtures/dts-consumer/tsconfig.json', 'utf8')).toContain(
    '"moduleResolution": "Bundler"',
  );
  expect(fs.readFileSync('tests/fixtures/dts-consumer/tsconfig.nodenext.json', 'utf8')).toContain(
    '"moduleResolution": "NodeNext"',
  );
});
