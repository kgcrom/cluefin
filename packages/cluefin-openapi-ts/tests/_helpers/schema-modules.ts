import * as kisDomesticBasicQuote from '../../src/kis/schemas/domestic-basic-quote';
import * as kisDomesticIssueOther from '../../src/kis/schemas/domestic-issue-other';
import * as kisDomesticMarketAnalysis from '../../src/kis/schemas/domestic-market-analysis';
import * as kisDomesticRankingAnalysis from '../../src/kis/schemas/domestic-ranking-analysis';
import * as kisDomesticStockInfo from '../../src/kis/schemas/domestic-stock-info';
import * as kisOnmarketBondBasicQuote from '../../src/kis/schemas/onmarket-bond-basic-quote';
import * as kisOverseasAccount from '../../src/kis/schemas/overseas-account';
import * as kisOverseasBasicQuote from '../../src/kis/schemas/overseas-basic-quote';
import * as kisOverseasMarketAnalysis from '../../src/kis/schemas/overseas-market-analysis';
import * as kiwoomDomesticAccount from '../../src/kiwoom/schemas/domestic-account';
import * as kiwoomDomesticChart from '../../src/kiwoom/schemas/domestic-chart';
import * as kiwoomDomesticEtf from '../../src/kiwoom/schemas/domestic-etf';
import * as kiwoomDomesticForeign from '../../src/kiwoom/schemas/domestic-foreign';
import * as kiwoomDomesticMarketCondition from '../../src/kiwoom/schemas/domestic-market-condition';
import * as kiwoomDomesticRankInfo from '../../src/kiwoom/schemas/domestic-rank-info';
import * as kiwoomDomesticSector from '../../src/kiwoom/schemas/domestic-sector';
import * as kiwoomDomesticStockInfo from '../../src/kiwoom/schemas/domestic-stock-info';
import * as kiwoomDomesticTheme from '../../src/kiwoom/schemas/domestic-theme';
import * as nhplugCommon from '../../src/nhplug/schemas/common';
import * as nhplugKrstockInquiry from '../../src/nhplug/schemas/krstock-inquiry';
import * as nhplugKrstockOrder from '../../src/nhplug/schemas/krstock-order';
import * as nhplugKrstockQuote from '../../src/nhplug/schemas/krstock-quote';
import * as nhplugOverseasStockInquiry from '../../src/nhplug/schemas/overseas-stock-inquiry';
import * as nhplugOverseasStockOrder from '../../src/nhplug/schemas/overseas-stock-order';
import * as nhplugOverseasStockQuote from '../../src/nhplug/schemas/overseas-stock-quote';

/** 손으로 옮긴 응답 스키마 모듈 전부 — [`<브로커>/<파일>`, 모듈]. DART 스키마는 생성물이라 뺀다. */
export const handWrittenSchemaModules: ReadonlyArray<readonly [string, Record<string, unknown>]> = [
  ['kis/domestic-basic-quote', kisDomesticBasicQuote],
  ['kis/domestic-issue-other', kisDomesticIssueOther],
  ['kis/domestic-market-analysis', kisDomesticMarketAnalysis],
  ['kis/domestic-ranking-analysis', kisDomesticRankingAnalysis],
  ['kis/domestic-stock-info', kisDomesticStockInfo],
  ['kis/onmarket-bond-basic-quote', kisOnmarketBondBasicQuote],
  ['kis/overseas-account', kisOverseasAccount],
  ['kis/overseas-basic-quote', kisOverseasBasicQuote],
  ['kis/overseas-market-analysis', kisOverseasMarketAnalysis],
  ['kiwoom/domestic-account', kiwoomDomesticAccount],
  ['kiwoom/domestic-chart', kiwoomDomesticChart],
  ['kiwoom/domestic-etf', kiwoomDomesticEtf],
  ['kiwoom/domestic-foreign', kiwoomDomesticForeign],
  ['kiwoom/domestic-market-condition', kiwoomDomesticMarketCondition],
  ['kiwoom/domestic-rank-info', kiwoomDomesticRankInfo],
  ['kiwoom/domestic-sector', kiwoomDomesticSector],
  ['kiwoom/domestic-stock-info', kiwoomDomesticStockInfo],
  ['kiwoom/domestic-theme', kiwoomDomesticTheme],
  ['nhplug/common', nhplugCommon],
  ['nhplug/krstock-inquiry', nhplugKrstockInquiry],
  ['nhplug/krstock-order', nhplugKrstockOrder],
  ['nhplug/krstock-quote', nhplugKrstockQuote],
  ['nhplug/overseas-stock-inquiry', nhplugOverseasStockInquiry],
  ['nhplug/overseas-stock-order', nhplugOverseasStockOrder],
  ['nhplug/overseas-stock-quote', nhplugOverseasStockQuote],
];
