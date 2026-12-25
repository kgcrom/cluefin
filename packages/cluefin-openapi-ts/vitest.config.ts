import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'node',
    // 기본값은 코어 수만큼 띄워 다른 작업의 CPU·메모리를 뺏는다. 3개면 1초 안팎 느려지는 대신 메모리가 크게 준다
    maxWorkers: 3,
    include: ['tests/**/*.test.ts'],
    exclude: ['tests/**/*.integration.test.ts'],
    coverage: {
      provider: 'v8',
      include: ['src/**/*.ts'],
      all: true,
      reporter: ['text'],
    },
  },
});
