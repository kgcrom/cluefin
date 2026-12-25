/**
 * 브로커 배럴의 런타임 export 가 배포 선언에 전부 있는지 타입으로 확인한다.
 * 빠진 이름이 있으면 그 이름이 `never` 에 대입할 수 없다는 컴파일 오류로 나온다.
 */
import type * as Published from 'cluefin-openapi';
import type * as Kis from '../../../src/kis/index.js';
import type * as Kiwoom from '../../../src/kiwoom/index.js';
import type * as Nhplug from '../../../src/nhplug/index.js';

type Missing<Barrel> = Exclude<keyof Barrel, keyof typeof Published>;

declare const missing: Missing<typeof Kis> | Missing<typeof Kiwoom> | Missing<typeof Nhplug>;
export const nothingMissing: never = missing;
