import type { EndpointParamDefinition } from '../../src/core/types';

/** 메타데이터로 만든 도메인 메서드를 이름으로 부르기 위한 표면. */
export type DomainMethods = Record<string, (input: Record<string, unknown>) => Promise<unknown>>;

/** 파라미터마다 기본값, 없으면 `v_<이름>` 을 넣은 입력. */
export const buildInput = (params: readonly EndpointParamDefinition[]): Record<string, unknown> =>
  Object.fromEntries(params.map((param) => [param.name, String(param.defaultValue ?? `v_${param.name}`)]));
