import { afterEach, beforeEach, vi } from 'vitest';

/** 재시도 백오프·rate limit 대기를 실제로 기다리지 않게, 걸린 타이머를 곧바로 다음으로 넘긴다. */
export const useInstantTimers = (): void => {
  beforeEach(() => {
    vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout', 'Date', 'performance'] });
    vi.setTimerTickMode('nextTimerAsync');
  });
  afterEach(() => {
    vi.useRealTimers();
  });
};
