# 브로커 공식 문서 오류·누락 (실측 기준)

공식 문서와 실서버 응답이 다른 경우를 모은다. 코드는 **실측을 따르고**, 테스트의 `ignore`·주석은 이 파일을 가리킨다.
항목마다 실측일과 조건을 적는다 — 브로커가 서버를 바꾸면 다시 확인해야 하기 때문이다.

- 응답 모델에 길이 제약(`max_length`)을 넣지 않는다. 아래 "길이" 항목처럼 문서의 길이 값은 믿을 수 없다 (`AGENTS.md`).
- 문서 출처: KIS `apiportal.koreainvestment.com` 상세 명세(`api/apis/public/detail`)의 필드 표와 응답 예시(`resAuth`).
  **필드 표와 예시가 서로 다른 경우가 많다** — 아래 "표/예시" 열이 그 구분이다.

## KIS

### 응답 필드

| API (TR) | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| 업종기간별시세 `inquire-daily-indexchartprice` (FHKUP03500100) | 표: output1 에 `bstp_nmix_prdy_vrss` 없음 / 예시: 있음 | 보냄 | 2026-09-27, 0001 | 모델에 추가 |
| 시황·공시 제목 `news-title` (FHKST01011800) | 표: `iscd1~5` 만 / 예시: `iscd1~10`, `kor_isnm1~10` | 예시대로 보냄 | 2026-09-27, 전체 | 모델에 추가 |
| 주식현재가 시세 `inquire-price` (FHKST01010100) | 표: output 에 `apprch_rate`, `new_hgpr_lwpr_cls_code` | 둘 다 안 보냄 | 2026-09-27, 005930 | `apprch_rate` 는 모델에 없음. `new_hgpr_lwpr_cls_code` 는 조건부로 보고 `ignore` (평일 재확인) |
| 주식현재가 시세2 `inquire-price-2` (FHPST01010000) | 표: `new_hgpr_lwpr_cls_code`, `mxpr_llam_cls_code`, `flng_cls_name`, `revl_issu_reas_name`, `mrkt_warn_cls_name`, `fcam_mod_cls_name` | 안 보냄 — 값이 없는 조건부 필드는 키를 생략하는 것으로 보인다 | 2026-09-27, 035720 | 선택 필드로 유지, 테스트 `ignore` |
| 시간외현재가 `inquire-overtime-price` (FHPST02300000) | 표: `mang_issu_cls_name`, `mrkt_warn_cls_name`, `revl_issu_reas_name`, `flng_cls_name` | 안 보냄 (위와 같은 조건부 생략) | 2026-09-27 | 선택 필드로 유지, 테스트 `ignore` |
| 시간외호가 `inquire-overtime-asking-price` (FHPST02300400) | 표: 블록 `output1`, 증감 `ovtm_untp_askp/bidp_icdc1~10` / 예시: 블록 `output`, 증감 1~3 | 블록 `output`, 증감 **1~3 만** | 2026-09-27 | 모델은 `output`, 4~10 은 테스트 `ignore` |
| 국내주식기간별시세 `inquire-daily-itemchartprice` (FHKST03010100) | `itewhol_loan_rmnd_ratem` | 키가 **`itewhol_loan_rmnd_ratem name`** (공백 포함) | 2026-08 | 두 키 모두 수용 |
| 국내주식기간별시세 `inquire-daily-itemchartprice` (FHKST03010100), 상장폐지 종목 | output1 에 `prdy_vrss_sign`·`hts_kor_isnm`·`stck_shrn_iscd` 포함 | 폐지 종목은 output1 을 0 으로 채우고 이 세 키는 **보내지 않는다**. output2 캔들은 정상으로 온다 (rt_cd=0) | 2026-09-30, 117930(한진해운) 일봉 2016-08 (22봉) | 세 필드만 `Optional`(기본 None), 나머지는 엄격 유지. 통합테스트 `ignore` |
| 주식현재가 시세 `inquire-price` (FHKST01010100), 상장폐지 종목 | 표: 전 필드 | `rt_cd=0` 인데 `prdy_vrss_sign`·`stck_prpr` 등 8개 필드가 **빠진** 몸체가 와 모델 검증 실패(`KISValidationError`). `iscd_stat_cls_code=00`, `bstp_kor_isnm=' '`. `basic-info` 는 같은 코드에 `scts_mket_lstg_abol_dt=20170307` 을 준다 | 2026-10-18, 117930(한진해운) | 모델은 그대로. CLI `kis stock current-price` 가 검증 실패 시 `basic-info` 폐지일을 확인해 exit 4 `Delisted` 로 안내 |
| 주식현재가 회원사 `inquire-member` (FHKST01010600) | 표: output 에 `acml_vol` 없음 | 보냄 | 2026-09-27 | 모델에 있음 |
| 예상체결가 `exp-closing-price` (FHKST117300C0) | 표: 블록 `output1` / 예시: `output` | `output` | 2026-09-27 | 모델은 `output` |
| 주식현재가 시간대별체결 `inquire-time-itemconclusion` (FHPST01060000) | 표: output2 가 object, `stck_pbpr` / 예시: array | array, `stck_prpr` | 2026-09-27 | 모델은 array, `stck_prpr` |
| 업종 분봉조회 `inquire-time-indexchartprice` (FHKUP03500200) | 표: `Output1`·`Output2` (대문자) | 소문자 `output1`·`output2` | 2026-09-27 | 소문자 |
| 예탁원 유상증자일정 `ksdinfo/paidin-capin` (HHKDB669100C0) | 블록 `output` | `output1` | 2026-08-21 | `output1` |
| 배당률 상위 `ranking/dividend-rate` (HHKDB13470100) | 블록 `output1` | `output` | 2026-08-21 | `output` |
| ETF/ETN 현재가 `etfetn/inquire-price` (FHPST02400000) | 표: output 에 `nmix_ctrt` | 안 보냄 | 2026-09-27 | 모델에 없음 |
| 국내주식 종목추정실적 `estimate-perform` (HHKST668300C0) | 표: output1 필드명이 ELW 화면 것(`name1` ELW현재가, `estdate` 전일대비부호, `rcmd_name` 전일대비율, `capital` 누적거래량, `forn_item_lmtrt` 행사가). 공식 샘플 `chk_estimate_perform.py` 의 COLUMN_MAPPING 도 같다. output2·output3 행은 `DATA1~5` 로만 적혀 있어 행의 뜻이 없다 | `name1` 은 담당 애널리스트 이름(한국투자증권 리서치 — **한 증권사 추정치, 컨센서스 아님**), `estdate` 추정일 YYYYMMDD, `rcmd_name` 투자의견, `capital` 자본금(억원). output2 행 순서: 매출액·매출액증감률·영업이익·영업이익증감률·지배주주순이익·증감률. output3: EBITDA·EPS·EPS증감률·PER·EV/EBITDA·ROE·부채비율·이자보상배율. 금액은 억원, 그 밖(증감률·EPS·배수·비율)은 **×10** 으로 온다(005930 FY2023: EPS 21310 → 2,131원, 매출 증감 -143 → -14.3%, PER 368 → 36.8, ROE 41 → 4.1%). 열은 output4 `dt` 순서(실적 3개년 + E 2개년) | 2026-10-18, 005930 (행 순서는 FY2023 DART 실적과 대조; cluefin-factory 가 192820 으로도 확인) | 모델 title 을 실측대로 고침. CLI `kis stock estimated-earnings` 가 `table` 로 라벨·단위를 붙인다 |
| ETF 구성종목시세 `inquire-component-stock-price` (FHKST121600C0) | 표: `etf_cu_unit_scrt_cnt` 는 output1 에만 | output2 행에도 보냄 | 2026-09-27 | 모델에 있음 |
| 변동성완화장치(VI) 현황 `inquire-vi-status` (FHPST01390000), 국내휴장일조회 `chk-holiday` (CTCA0903R), 해외결제일자 `countries-holiday` (CTOS5011R) | 표: output 이 object | array | 2026-09-27 | array |
| 국내휴장일조회 `chk-holiday` (CTCA0903R), 당사 대주가능 종목 `lendable-by-company` (CTSC2702R) | 표: 최상위 연속조회 키 `ctx_area_*` 없음 / 예시: 있음 | 보냄 | 2026-09-27 | 모델에 있음 |
| 금리 종합 `comp-interest` (FHPST07020000) | 표: output1 에 `bond_cntg_ert`·`bond_stnd_iscd`·`date_time`·`indicator_nm`·`prdy_vrss` | 안 보냄. `FID_DIV_CLS_CODE` 도 문서에 없는 `2` 만 온전한 값을 준다 (아래 "서버 동작") | 2026-09-20·27 | 모델에 없음 |
| 프로그램매매 종합현황(일별) `comp-program-trade-daily` (FHPPG04600001) | 표: `whol_*` 순매수 계열 9개 없음 (`whol_smtn_ntby_qty` 등) / 예시: 있음 | 보냄 | 2026-09-27, K | 모델에 추가 |
| 관심종목(멀티종목) 시세조회 `intstock-multprice` (FHKST11300006) | 표: output 이 object | array | 2026-09-27 | array |
| 해외주식 현재가 10호가 `overseas-price/inquire-asking-price` (HHDFS76200100) | 표: output2 가 array | object 하나에 1~10호가 | 2026-09-27, NAS AAPL | object, 2~10호가 모델에 추가 |
| 해외주식 체결추이 `overseas-price/inquire-ccnl` (HHDFS76200300) | 표: output1 `NREC`·`ZDIV` 대문자 | 소문자 `nrec`·`zdiv` | 2026-09-27 | 소문자 |
| 해외지수·환율 기간별 시세 `overseas-price/inquire-daily-chartprice` (FHKST03030100) | 표: output1 에 `prdy_vol` | 안 보냄 | 2026-09-27 | 모델에 남기고 테스트 `ignore` |
| 해외주식 상품기본정보 `search-info` (CTPF1702R) | 표: `etp_bast_lcls_cd`·`etp_bast_mcls_cd`·`etp_bast_scls_cd`·`sgle_item_lvrg_etp_yn` / 예시: 없음 | 보냄 | 2026-09-27 | 모델에 추가 |
| 해외주식 시가총액순위 `ranking/market-cap` (HHDFS76350100) | output1 에 `curr`·`t_rate` 없음, output2 에 `*_org`(`last_org`·`diff_org`·`tomv_org`) 없음 | 보냄 | 2026-09-27 | 모델에 추가·있음 |
| 해외주식 매수체결강도상위 `ranking/volume-power` (HHDFS76280000) | output2 `knam`·`enam` | `name`·`ename` | 2026-08 | 두 이름 모두 수용 |
| 해외주식 거래회전율순위 `ranking/trade-turnover` (HHDFS76340000) | 표: output2 에 `n_tvol` | 안 보냄 | 2026-09-27 | 모델에 없음 |
| 해외주식 분봉조회 `inquire-time-itemchartprice` (HHDFS76950200) | 표: output1 array·output2 object / 예시: 반대 | 예시대로 (output1 object, output2 array) | 2026-09-27 | 예시대로 |
| 해외결제일자조회 `countries-holiday` (CTOS5011R), 기간별권리조회 `period-rights` (CTRGT011R), 담보대출가능종목 `colable-by-company` (CTLN4050R) | 표: 최상위 연속조회 키 `ctx_area_*` 없음 / 예시: 있음 | 보냄 | 2026-09-27 | 모델에 있음 |
| 담보대출가능종목 `colable-by-company` (CTLN4050R) | 표: output1 에 `mgge_evlu_objt_yn`·`erlm_hour`, output2 에 `mgge_psbl_item_num` 없음. 예시: output1 에 `stff_name`(직원명) | 앞의 셋은 보내고 `stff_name` 은 안 보냄 | 2026-12-25, 미국·홍콩·중국 | 셋은 선택 필드로 추가, `stff_name` 은 삭제 |
| 장내채권 발행정보 `issue-info` (CTPF1101R) | 표: 직원 필드 `oprt_stfno`·`oprt_stff_name`·`frst_erlm_stfno` 없음 / 예시: 있음 | 안 보냄 | 2026-12-25, KR6449111CB8 | 모델에서 삭제 |
| 채권 실시간호가 `H0BJASP0` | 5호가 잔량 필드명 `askp_rsqn52`·`bidp_rsqn53` | 위치상 `askp_rsqn5`·`bidp_rsqn5` (오타) | 2026-09-27 정적 | `askp_rsqn5`·`bidp_rsqn5` |

### 요청 파라미터

| API (TR) | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| 종목별일별매수매도체결량 `inquire-daily-trade-volume` (FHKST03010800) | `FID_COND_MRKT_DIV_CODE_1`·`FID_INPUT_ISCD_1` 없음 | 빠지면 `OPSQ2001`(INPUT FIELD NOT FOUND) 로 거절 | 2026-08 | 함께 보냄 |
| 금리 종합 `comp-interest` | TR `(구) FHPST07020000 (신) HHPST070200C0`, 신규 TR 은 필수 `DATA_GB` | 구 TR 로 동작 중 | 2026-09-27 문서 확인 | 구 TR 유지 — 신 TR 전환은 별도 실측 후 |

### 서버 동작 (문서에 없는 것)

- **금리 종합(`comp-interest`, FHPST07020000)은 `FID_DIV_CLS_CODE` 에 따라 배열의 의미가 바뀐다** (2026-09-20 실측).
  문서는 `1:해외금리지표` 만 적었지만 `0`/공백 → output1·output2 모두 국내 19종, `1` → output1 해외 7종 + output2 국내
  (뒤 8종만, **앞 10행은 필드가 한두 칸씩 밀리고 한글도 깨진다**), `2` → output1 에 국내 19 + 해외 7 이 온전히 온다.
  전체를 주는 것은 문서에 없는 `2` 뿐이라 CLI 기본값으로 쓴다. 배열 이름은 믿을 수 없으니 국내/해외는
  `bcdt_code` 접두어(`Y01`/`Y02`)로 가른다.
- **국내주식기간별시세(FHKST03010100)는 요청 구간과 무관하게 최신 100봉에서 잘린다** (2026-08-22, 1년 반 요청 → 100건).
  장기 일봉은 키움 ka10081 연속조회를 쓴다.
- 실서버는 값이 없는 조건부 필드(시장경고·관리종목·락 구분명 등)의 **키를 아예 생략한다** — 위 "응답 필드" 의
  현재가·시간외현재가 항목. 통합테스트는 이런 필드를 `ignore` 로 명시한다.
- **국내주식 종목분석 7종(대차대조표·손익계산서·재무비율·수익성·기타주요·안정성·성장성비율)은 2026-11-11 16:00 부터
  호출이 막혔다** (데이터 라이선스 사유, 신규·기존 앱 모두). 1.1.0 에서 메서드와 모델을 지웠다 — 같은 수치는 DART 에서 받는다.
- **토큰 발급 오류는 HTTP 403 본문 `error_code` 로 온다** (2026-11-03). `EGW00103`(AppKey)·`EGW00105`(AppSecret)은 키 오류,
  `EGW00133` 은 1분 1회 발급 제한이다 — 같은 403 이지만 키 문제가 아니다. 모의·실전 토큰을 섞어 쓰면 `EGW00123`
  ("기간이 만료된 token")이라 만료처럼 보인다.
- **WebSocket 은 잘못된 구독을 거절하지 않는다** (2026-10-11). 없는 종목코드와 모의가 제공하지 않는 TR(`H0UNCNT0` 등)에도
  `SUBSCRIBE SUCCESS` 를 답한다. 구독 응답은 검증 수단이 못 된다.
- **WebSocket 세션은 앱키당 하나다** (2026-10-12). 다른 세션이 열려 있으면 구독에 `OPSP8996 ALREADY IN USE appkey`,
  그 뒤 `approval_key` 를 새로 받았으면 예전 키에 `OPSP0011 invalid approval` 을 답하고 연결을 끊는다.
  키 하나를 세션을 바꿔 가며 차례로 쓰는 것은 된다.

### 길이

문서의 `propertyLength` 보다 실제 값이 길다. 요청 쪽은 문서 길이를 지키면 호출이 안 되는 경우다.

| API | 필드 | 문서 길이 | 실제 | 실측 |
|---|---|---|---|---|
| 주식현재가 체결 `inquire-ccnl` | 요청 `FID_INPUT_ISCD` | 2 | 6 (종목코드) | 2026-09-27 |
| 업종기간별시세 `inquire-daily-indexchartprice` | 요청 `FID_INPUT_ISCD` | 2 | 4 (업종코드) | 2026-09-27 |
| 주식일별분봉 `inquire-time-dailychartprice` | 요청 `FID_INPUT_DATE_1` | 2 | 8 (YYYYMMDD) | 2026-09-27 |
| 국내주식 종목추정실적 `estimate-perform` | 요청 `SHT_CD` | 2 | 6 (종목코드) | 2026-09-27 |
| 국내주식 종목추정실적 `estimate-perform` | 응답 `output1.estdate` | 1 | 8 | 2026-09-27 |
| 주식현재가 시세2 `inquire-price-2` | 응답 `output.bstp_cls_code` | 4 | 6 | 2026-09-27 |
| 주식예상체결가 추이 `exp-price-trend` | 요청 `FID_INPUT_ISCD` | 5 | 6 (종목코드) | 2026-09-27 |
| 종목별 프로그램매매추이(체결) `program-trade-by-stock` | 응답 `output.whol_ntby_tr_pbmn_icdc` | 10 | 11 | 2026-09-27 |
| HTS조회상위20종목 `hts-top-view` | 응답 `output1.mksc_shrn_iscd` | 2 | 6 | 2026-09-27 |
| 우선주 괴리율 상위 `prefer-disparate-ratio` | 응답 `output.hts_kor_isnm` / `prst_kor_isnm` / `prdy_ctrt` | 10 / 10 / 1 | 13 / 16 / 5 | 2026-09-27 |
| 해외주식 업종별시세 `industry-theme` | 요청 `ICOD` | 1 | 3 (업종코드) | 2026-09-27 |
| 장내채권 평균단가조회 `domestic-bond/avg-unit` | 응답 `output1.prdt_name` / `kis_unpr` / `avg_evlu_rf_unpr` | 1 / 8 / 3 | 13 / 14 / 4 | 2026-09-27 |
| 해외주식 순위 8종 (`industry-theme`·`market-cap`·`new-highlow`·`trade-growth`·`trade-pbmn`·`trade-turnover`·`trade-vol`·`updown-rate`) | 응답 `output2.symb` | 1 | 최대 7 (티커) | 2026-09-27 |

## Kiwoom

- 문서 출처: `openapi.kiwoom.com/guide/apiGuideContents/{jobTpCode}/{apiId}` 의 요청/응답 Body 표와 요청·응답 예시.
  Length 기준은 `tests/kiwoom/spec_lengths.json` (같은 표에서 덤프, 2026-09-27; 2026-12-19 추가 필드 반영).
- **실측 환경**: 따로 적지 않으면 `KIWOOM_ENV=dev`(모의투자, `mockapi.kiwoom.com`). 모의서버는 주말에도 시세 데이터를 준다.
- 미국주식 문서는 필드의 약 70% 가 Length 칸이 비어 있다 — 그 필드는 길이를 대조하지 못한다.
- Python 응답 모델은 문서 표와 키가 사실상 같다 (2026-09-27 정적 대조, 254 TR 중 차이 2건). 아래 차이는 모두 실서버에서 나온 것이다.

### 응답 필드

| TR | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| ka10044 일별기관매매종목 `daly_orgn_trde_stk[]` | 표: `prsm_avg_pric`·`cur_prc`·`avg_pric_pre`·`pre_rt` 없음 | 보냄 | 2026-08, 2026-09-27 | 모델에 추가 (TS 는 2026-08 에 이미 추가) |
| ka10099 종목정보리스트 `list[]`, ka10100 종목정보조회 | 표: `kind` 없음 | 보냄 | 2026-08, 2026-09-27 | 모델에 추가 (TS 는 이미 있음) |
| ka40004 ETF전체시세 `etfall_mrpr[]` | 표: `pipe` 없음 (2026-12 문서에 `trde_prica` 는 추가됨) | 보냄 (의미 미확인) | 2026-12-19 dev | 모델에 추가 |
| ka90009 외국인기관매매상위 `frgnr_orgn_trde_upper[]` | 표: `pipe1`·`pipe2`·`pipe3` 없음 | 보냄 (의미 미확인). 예전 기록엔 ka10131 로 적혀 있었으나 ka10131 은 문서대로 온다 | 2026-08, 2026-09-27 | 모델에 추가 (TS 는 이미 있음) |
| usa10101 미국 업종리스트 `list[]` | 표: `gubun` 없음 | 보냄 | 2026-09-27 | 모델에 추가 |
| usa10102 미국 지수리스트 `list[]` | 표: `stex_tp` 없음 | 보냄 | 2026-09-27 | 모델에 추가 |
| usa10104 미국 ETF·ETN 리스트 `list[]` | 종목코드 `code` | **`stk_cd`** 로 보냄 (`code` 는 없음) | 2026-09-27 | 두 이름 모두 수용 (`AliasChoices`), 속성명은 `code` 유지 |
| usa24140·usa24141 미국 갭상승/갭하락 | `pre_high_pric` 는 `result_list[]` 항목 | 항목엔 없고 **최상위**에 하나 | 2026-09-27 | 최상위 필드 추가, 항목 필드는 남기고 테스트 `ignore` |
| kt00015 위탁종합거래내역 `acnt_no` | 문서엔 없음 | 최상위에 보냄 | 2026-11-07 prod | Python 모델에 이미 있던 필드(문서 추가 전 선반영) — 확인됨, 변경 없음 |

### 요청 파라미터

| TR | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| ka90001 테마그룹별 | `qry_tp` 는 `0:전체검색, 2:종목검색` 만, `thema_nm` 은 "삭제 예정". 예전 문서엔 `1:테마검색` 이 있었다 | `qry_tp="1"`+`thema_nm="test"` → 빈 목록, 문서 예시값(`"0"`, `date_tp="10"`, `thema_nm=""`) → 데이터 | 2026-09-27 | Literal 은 `"1"` 을 남겨 둠 (CLI 호환), 테스트는 예시값 |
| ka90005·ka90010 프로그램매매추이 | `date` 는 "다른 날짜를 넣어도 당일치만 제공, 삭제 예정" (ka90005) | — | 2026-09-27 문서 확인 | 변경 없음 |
| ust21100 미국주식 거래내역 `strt_dt`·`end_dt`·`tp`·`krw_repl_skip_yn` | 선택(빈 값 가능) | 넷 다 비우면 순서대로 `1511:필수 입력 값에 값이 존재하지 않습니다` 로 거절 | 2026-11-07 prod | 네 파라미터를 필수(기본값 제거)로 변경 |
| ust21650 미국주식 기간별 수익률 현황 `fr_dt`·`to_dt` | 선택(빈 값 가능) | 비우면 `1511` 로 거절 | 2026-11-07 prod | 둘 다 필수로 변경 |
| ust21180 미국주식 기간별 주문내역 `stk_cd` | "미입력시 전체" | 비우면(생략해도) `1517:파라미터=stk_cd 종목코드값이 없습니다` 로 거절 | 2026-11-07 prod | 필수로 변경 |
| 연속조회 요청 헤더 (전 TR) | 일부 TR 문서가 `cond-yn`(ka90002)·`con-yn`(계좌 TR·ka10054)으로 적는다 | **`cont-yn` 만 읽는다.** ka90001 2페이지를 `cond-yn: Y` 로 요청하면 1페이지가 다시 오고, `cont-yn: Y` 는 다음 페이지를 준다 | 2026-11-08 | 전부 `cont-yn`. 오타가 다시 들어오면 단위 테스트가 실패 |
| ust21100 미국주식 거래내역 `tp` | `0,3,4,5` 만 문서에 있음 | `1,2,6,7,8,F,G,H,I,J,K,M` 도 유효한 값으로 받는다(거절 없이 "관련자료가 없습니다" 응답 — 입력값 오류 아님) | 2026-11-07 prod | Literal 유지(이미 12개 포함돼 있었음), 변경 없음 |

### 길이

요청 쪽은 **문서가 허용값으로 적은 코드가 문서 자신의 Length 보다 길다** (문서 내부 모순). 서버는 문서 허용값을 받는다.

| TR | 필드 | 문서 Length | 실제 | 실측 |
|---|---|---|---|---|
| ka10019 가격급등락 | 요청 `trde_qty_tp` | 4 | 5 (`00000` — 문서 허용값) | 2026-09-27 |
| ka10025 매물대집중 | 요청 `cycle_tp` | 2 | 3 (`100` — 문서 허용값) | 2026-09-27 |
| ka10099 종목정보리스트 | 응답 `list.state` | 20 | 21 | 2026-09-27, `mrkt_tp=0` |
| ka20007 업종주봉 | 요청 `base_dt` | 3 | 8 (Description 은 `YYYYMMDD`) | 2026-09-27 |
| ka90001 테마그룹별 | 응답 `thema_grp.thema_nm` | 20 | 27 | 2026-09-02(응답 모델 `max_length` 제거의 계기), 2026-12-25 |
| ka90009 외국인기관매매상위 | 응답 `frgnr_orgn_trde_upper.orgn_netslmt_stk_nm` (종목명 칸 4개 모두 같은 Length) | 20 | 25 | 2026-09-27 |

정적 대조로만 확인한 같은 종류의 문서 모순 (통합테스트가 짧은 허용값만 보내 서버 수용은 미확인): ka10020 `trde_qty_tp`(4, 허용값 `00100`), ka10022·23 `trde_qty_tp`(1, `1000`),
ka10023 `stk_cnd`(1, `11`~`20`), ka10030 `mang_stk_incls`·`trde_qty_tp`·`trde_prica_tp`(1), ka10033 `trde_qty_tp`(3), ka10038 `dt`(2, `119`), ka10062 `unit_tp`(1, `1000`).

### 문서 표기 함정

- 종목코드 Description 의 `거래소별 종목코드 (KRX:039490,NXT:039490_NX,SOR:039490_AL)` 는 거래소별 **형식 예시**다.
  `KRX:` 는 접두어가 아니다 — `KRX:069500` 을 보내면 에러 없이 빈 결과가 온다 (2026-09-27 ETF 8 TR, TS 테스트가 그렇게 통과하고 있었다).
- 기간 필드(`dt`: `5:5일, 10:10일…`)에 날짜를 넣으면 에러 없이 빈 결과가 오거나 요청 Length 를 넘는다.
- 계좌 TR 의 `dmst_stex_tp` 는 문서 허용값(`KRX`·`NXT`·`%` 등, TR 마다 다름)이 아니면 `501307:거래소구분을 확인해주십시오`
  로 거절된다. kt00004·kt00018 TS 테스트는 `'0'` 을 보내 이 에러를 받고 "모의 미지원" 으로 오해해 skip 돼 있었다 —
  문서 값이면 모의에서도 동작한다 (2026-09-27).
- usa06011 미국 분봉의 `strt_dt` 는 이름과 달리 **그 날짜부터 과거로** 준다. 보관 기간이 지난 날짜에는 에러 없이 빈 목록이
  온다 — 2026-12-25 dev 에서 `20260305` 는 0행, `20260901` 이후는 100행.
- ka10088 미체결분할주문상세는 없는 주문번호에 에러 없이 빈 목록을 준다 (2026-09-27 dev).

### 서버 동작 (문서에 없는 것)

- ka10009 는 문서 목록에서 빠졌지만 API 는 동작한다. ka10087·ka10098 은 2026-09-23 문서·서버 모두에서 제거됐다
  (`1504:해당 URI에서는 지원하는 API ID가 아닙니다`). 코드를 의심하기 전에 문서의 TR 목록부터 본다.
- **WebSocket REG 는 없는 종목(`999999`)에도 `return_code: 0` 을 답한다** (2026-10-12). 등록 응답으로는 검증할 수 없다.
- **REAL 프레임 하나에 여러 type 이 섞여 온다** — `0B`·`0D` 를 함께 등록하면 `data` 가 `0B/0D/0D/0B` 처럼 온다 (2026-10-12).
  첫 항목의 type 으로 모델을 고르면 다른 type 의 값이 오류 없이 빈 문자열이 된다.
- 음수를 부호 겹침(`--123`)으로 내려준다 — `float()` 전에 정규화해야 한다.
- ka10051 업종별투자자순매수는 `cur_prc`·`pred_pre`·`flu_rt` 를 소수점 없는 100배 정수로 준다 (`-210` = -2.10%).
  같은 업종 TR 인 ka20001·ka20002 는 소수 문자열이라 TR 마다 다르다. ka10051·ka20002 의 `mrkt_tp` 는 한 자리
  (`"0"` 코스피 / `"1"` 코스닥)만 맞고, `"0001"` 을 주면 에러 없이 **코스닥** 데이터가 온다 (2026-09-02 prod).
- ka10061 종목별투자자기관별합계 `amt_qty_tp="1"`(금액)의 단위는 백만원이다.
- **kt00010 주문인출가능금액은 장이 열려 있어야 응답한다.** 주말·휴장일엔 입력값과 무관하게
  `[2000](571489:장이 열리지 않는 날입니다.)` 로 거절된다 (2026-11-07 토요일 prod 실측). `ENV_BLOCKED_CODES`
  에 추가해 평일 재실행 시 자동으로 검증되게 해 뒀다 — 모양은 아직 평일 실측 전.
- **kt00012 신용융자가능수량은 신용계좌에서만 응답한다.** 일반 위탁 계좌는 입력값과 무관하게
  `[2000](503721:신용계좌만 조회가능합니다.)` 로 거절된다 (2026-11-07 prod 실측, TS 는 이미 같은 이유로
  무조건 skip 돼 있었다). 신용계좌가 없으면 이 TR 의 응답 모양은 영구히 이 계정으로 검증할 수 없다.
- **해외 계좌 이력 TR 은 "내역 없음" 을 TR 마다 다른 방식으로 알린다.** usa21670·680·690·730·731·732 는
  성공 응답에 빈 `result_list` 를 준다. 반면 ust21100(거래내역)·ust21131(특정일평가금액)·ust21180(기간별주문내역)·
  ust21661(월별실현손익) 은 내역이 없으면 **에러 코드**(`501724:관련자료가 없습니다`·`571758:조회내역이 없습니다`·
  `506372:선택자료가 존재하지 않습니다`)로 거절해 모델 검증 자체가 안 일어난다 (2026-11-07 prod 실측, 해외 거래
  이력이 없는 계좌). `ENV_BLOCKED_CODES` 에 세 코드를 추가해 skip 되게 해 뒀다 — 해외 주식을 실제로 거래한
  계좌가 있어야 모양을 확인할 수 있다.

### 모의투자(dev) 서버

문서는 모의투자 도메인만 적고 무엇이 안 되는지는 적지 않는다. 아래 코드는 코드 결함이 아니라 모의 환경의 상태다.

| 응답 | 뜻 | 실측 |
|---|---|---|
| 토큰 발급이 HTTP 200 + `return_code: 3`, `인증에 실패했습니다[8005:Token이 유효하지 않습니다]` | **모의 키가 만료됐다.** 본문에 토큰이 없어 `TokenResponse` 검증 오류로 드러난다. 모의투자를 다시 신청해 키를 재발급한다 | 2026-08-31, 2026-09-23 |
| `RC4091:모의투자 종료된 계좌입니다` (주문) | 모의 계좌 만료. **국내·미국 모의투자는 따로 신청**하므로 한쪽만 만료될 수 있다. 이때 미국 계좌 조회는 HTTP 200 에 금액이 전부 0 이다 (`get_deposit_detail()` 의 `won_entr`, `usd_exch_rate`) | 2026-07-26 |
| `RC9000:모의투자에서는 해당업무가 제공되지 않습니다`, `8104:모의투자에서 지원하지 않는 API`, `RC7006:모의투자 조회실패`(kt00010) | 모의가 제공하지 않는 TR — 계좌 만료와 무관하고 풀리지 않는다 | 2026-08-11 |
| `RC4041` (정정 주문) | 원주문과 **같은 가격**으로 정정하면 거부된다 | 2026-10-12 |
| `800033:모의투자 매도가능수량이 부족합니다` | 모의 계좌에 그 종목 보유가 없다 | 2026-10-12 |
| `RC4010`·`RC4058` | 모의투자 영업일 아님 · 장 종료 | 2026-08-11 |

- 모의투자 재신청은 REST API 포털이 아니라 키움증권 홈페이지·영웅문S# 의 모의투자 메뉴에서 한다.
- 모의 국내 WebSocket 은 KRX 만 된다. 조건검색 목록(CNSRLST)은 저장된 조건식이 없으면 `return_code: 0` 에 빈 목록이다 (2026-10-12).

## NH PLUG

문서 출처: `https://www.nhplug.com/openapi-docs/<slug>/llms-full.txt` (2026-12-19 기준 "API명세서 261015", 12-03 개정).
예전 정본 `openapi.json` 은 2026-12 개정으로 404 이고, 포털 JSON API(`/api/apis/public/api-list/…`)도 익명 접근이 403 이다 (2026-12-19).
길이 기준은 그 스냅샷 `tests/nhplug/spec_lengths.json` — 확인된 초과는 그 파일의 `known_exceed` 와 아래 "길이" 에 함께 적는다.
모의(moapi)만 확인한 항목은 "모의" 로 표시한다. 테스트는 모의에서만 `mock_omits`/`nhplugMockOmits` 로 건너뛰고
운영(`NHPLUG_ENV=prod`)에서는 그대로 검사한다 — 운영에서 확인되면 이 표를 고친다.

### 요청 파라미터

| API | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| 주식잔고조회 `balance`·잔고조회_실현손익 `realizedPnl`·투자계좌자산현황 `assetStatus` | `aly_qut_cd`(적용시세코드) **필수** (260911 추가) | 생략해도 `00000`, 1·2 와 같은 형태 (보유 0 계좌라 값 차이는 미확인) | 2026-09-27 모의 | 선택 인자, 값이 있을 때만 전송 |
| 주식현재가 체결 `currentExecution`·일자별 `currentDaily`·기간별 `period` | `view_main_yn`(정규장시세보기여부) **필수** (260911 추가) | 생략 = `N`(전체장)과 같은 값. `Y` 는 정규장 값만 (005930 일자별 종가·거래량이 달라짐) | 2026-09-27 운영 | 선택 인자, 값이 있을 때만 전송 |
| 시세 전 API (`/krstock/quote/*`, `/gbstock/quote/*`) | 문서 머리말은 "모의투자·운영 모두 제공" | 모의는 `IGW40023`·`IGW40019` 로 거부. API 별 `x-available-env` 는 `live` 로 맞게 적혀 있다 | 2026-08-22·09-23 | 운영 전용 테스트 |
| 국내 주문 호가유형 `nmn_pr_tp_cd` | 현금매수만 `81.시간외단일가` 가 목록에 없다 (현금매도·신용매수·신용매도·매수가능수량에는 있음) | 미확인 (주문 실호출 금지) | 2026-09-27 정적 | 문서끼리 불일치라 81 유지 |
| 매수가능수량 `buyableQuantity` `cfd_lon_cd` | `01~04` 만 (신용매수·예약주문에는 `10.매입자금대출` 도 있음) | 미확인 | 2026-09-27 정적 | 문서끼리 불일치라 10 유지 |
| 국내주문체결 `dailyOrderExecution` `orr_mkt_cd`·`ost_cns_dit` | 261015 에서 `orr_mkt_cd` **필수**, `ost_cns_dit` 선택(미입력=전체, 1.체결 2.미체결) | `orr_mkt_cd` 를 빼면 주문이 있는 날도 `11512`(데이터 없음). `ost_cns_dit` 생략·`0` 은 같은 결과, `1` 이 체결분 | 2026-12-19 운영 | `orr_mkt_cd` 필수 인자, `ost_cns_dit` 선택 |

### 응답 필드

| API | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| 주식현재가 시간외일자별주가 `currentAfterHoursDaily` | 필드 **이름이 설명과 어긋남** — Output_0 `qry_date`(일자)·`qry_time`(시가)·`shrn_iscd`(고가)·`hts_kor_isnm`(저가)·`stck_prpr`(락구분)·`prdy_vrss_sign`(Filler), Output_1 `prdy_ctrt`(현재가)·`prdy_vol`(Filler) | 설명에 맞는 이름: Output_0 `bsop_date`(YYMMDD)·`stck_oprc`·`stck_hgpr`·`stck_lwpr`·`nh_rights`, Output_1 `stck_prpr`·`acml_vol`·`acml_tr_pbmn`. 스펙 이름은 한 번도 안 옴 | 2026-09-27 운영 | 실서버 이름으로 교체 |
| 주식현재가 체결 `currentExecution` | Output_0 `uncrate` | `unc_rate` | 2026-09-27 운영 | `unc_rate` |
| 주식현재가 시세 `currentPrice` | `main_cls_*`·`market_status` 는 "KRX PRE/AFTER", `nxt_vi_antc_*` 는 "UNT 조회 시" | 조건과 무관하게 KRX·UNT 모두 키를 보냄. `nxt_vi_*` 는 KRX 에서 0 | 2026-09-27 운영 (휴장일) | 모델에 추가 |
| 국내주문체결 `dailyOrderExecution` | 261015 에서 블록 구조가 바뀜: 주문·체결 목록이 `Output_0` 배열 (예전 `Output_0.cus_fnm` + `Output_1` 목록), 신용대출코드 `cfd_lon_cd` | 문서 구조대로 `Output_0` 배열. 다만 `cfd_lon_cd` 대신 코드명 `cfd_lon_cd_nm` 이 온다 | 2026-12-19 운영 | 모델을 `Output_0` 목록으로 교체, `cfd_lon_cd_nm` |
| 통합 손익 `/common/inquiry/v1/periodPnl`·`tradingPnl`·`periodPnlDetail` | 제비용 `sdr_xps` | `sdr_xps1` 로 온다. `periodPnlDetail` 은 문서에 없는 `sby_dit_cd`(빈 문자열)도 보낸다 | 2026-12-19 운영 | 실서버 이름으로 모델 작성 |
| 해외주식 기간별시세 `gbstock period` | Output_1 `close_prc`·`movolume`·`movalue` 는 string | JSON **숫자**로 온다 | 2026-08-22 운영 | `float`·`int`·`float` |
| 해외 기간별시세(지수·환율) `symbolIndexFxPeriod` | Output_0·Output_1 숫자 필드 | 값이 없으면 **빈 문자열 `""`** 로 온다 | 2026-08-22 운영 | 모델이 `""` 를 `None` 으로 바꾼다. 새 시세 API 도 같은 표기를 의심한다 |

실서버가 보내지 않는 스펙 필드 (운영). 채움·연속조회용으로 보이는 이름이 대부분이다. 모델에 두고 테스트 `ignore`:

| API | 생략 필드 | 실측 |
|---|---|---|
| `currentPrice` | Output_0 `filler` | 2026-09-27 운영 |
| `currentExecution` | Output_0 `filler`, Output_1 `filler`·`ctsz20`·`nextbutton` | 2026-09-27 운영 |
| `currentDaily` | Output_0 `high_date`·`low_date`·`filler`·`next_key`·`nextbutton` | 2026-09-27 운영 |
| 주식현재가 투자자 `currentInvestor` | Output_0 `jasaz10`·`filler` | 2026-09-27 운영 |
| `period` | Output_0 `ctsz30`, Output_1 `vol_prtt_rate` | 2026-09-27 운영 |
| ETF 구성종목 `etfComponents` | Output_0 `filler` | 2026-09-27 운영 |
| 해외주식 현재가상세 `gbstock current` | Output_0 `kor_name` — 대신 `iem_nm` 을 보낸다 (2026-08-22 부터, 두 필드 모두 모델에 있음) | 2026-09-27 운영 |
| 해외주식 체결추이 `executionTrend` | Output_0 `nextbutton`·`ctsz18` | 2026-09-27 운영 |
| 해외주식 기간별시세 `gbstock period` | Output_0 `kor_name`(→ `iem_nm`)·`ctsz16` | 2026-09-27 운영 |
| 해외 기간별시세(지수·환율) `symbolIndexFxPeriod` | Output_0 `hts_kor_isnm`(→ `iem_nm`)·`localtime`·`bsop_date`·`base_ptr`·`ctsz30`·`lasttickcount` | 2026-09-27 운영, SPX |
| 계좌 목록 `/n2/acctinfo` | `cust_no` | 2026-09-27 운영·모의 |
| `assetStatus` | Output_0 `cus_fnm`·`rnm_cfm_no`·`ctc_tp_cd_nm`·`act_amn_tab_cd`·`act_pdt_llf_cd`·`amn_emp_fnm` | 2026-09-27 운영·모의 |
| `balance` | Output_0 `fc_dca`·`fc_mgg_amt`·`fc_orr_pbl_amt`·`fnn_amt`·`rit_eal_amt`·`orr_pbl_amt`·`act_no` | 2026-09-27 운영·모의 |
| 매수가능수량 `buyableQuantity` | Output_0 `sll_ctc_amt(1)`·`byn_ctc_amt1`·`sdr_xps(1)`·`ost_byn_ctc_amt`·`byn_ny_cns_orr_amt`·`int_rt`·`orr_pr`·`rp_eal_amt`·`ny_stl_qty` | 2026-09-27 운영·모의 |
| `realizedPnl` | Output_0 `cus_fnm`·`rnm_cfm_no`·`act_atv_tp_dtl_cd`·`act_amn_tab_cd`·`act_pdt_llf_cd` | 2026-09-27 운영·모의 |
| 주식예약주문조회 `reservedInquiry` | Output_0 `tab_nm` | 2026-09-27 운영 (모의 미제공) |

모의 서버만 보내지 않는 스펙 필드:

모의 서버는 아래 필드를 키째 생략한다. 모델에서 지우지 않고, 테스트는 `mock_omits` 로 운영에서만 검사한다.
운영에서 확인하면 위 표로 옮긴다 — 계좌 조회 대부분은 2026-09-27 운영 실측으로 옮겼다.

| API | 생략 필드 | 실측 |
|---|---|---|
| `assetStatus` | Output_0 `ima_wtm` — 운영은 보낸다 | 2026-09-27 모의·운영 |
| 매도가능수량 `sellableQuantity` | Output_0 `cus_fnm`·`ost_dit_cd`·`cfd_lon_cd(_nm)`·`ttn_tp_cd(_nm)`·`sll_ny_stl_qty`·`byn_ny_stl_qty`·`phs_uit_pr` | 2026-09-27 모의 (운영은 잔고 없음 `16935` 이라 미확인) |
| 해외주식 일별거래내역 `dailyTransaction` | Output_1 `cus_fnm`·`rnm_cfm_no` | 2026-09-27 모의 (운영은 빈 결과 `13578` 이라 미확인) |

### 서버 동작 (문서에 없는 것)

- 국내 `dailyPnl`·`tradingPnl`·`dailyTradingPnl`, 해외 `periodPnl`·`periodPnlDetail` 은 2026-12-20 삭제 예정이다 —
  `/common/inquiry/v1/` 통합 손익 API 로 대체 (도메인 문서 "대신 사용을 권장" + NH 공식 SDK 저장소 안내, 2026-12-19 확인).
  클라이언트는 기존 4종을 지우고 `Common.period_pnl`·`trading_pnl`·`period_pnl_detail` 을 쓴다. 2026-12-19 에는 기존 API 도 아직 응답했다.
- 응답 최상위에 스펙의 `message` 블록이 **키째 없다** (null 도 아님). 결과는 `rsp_cd`/`rsp_msg` 로 온다 (2026-09-27 모의).
- 모의 조회 성공 코드에 `XA102`("모의투자 조회가 완료되었습니다")가 섞인다 (2026-08-22). 문서의 성공은 `00000` 뿐.
- 운영 계좌 조회는 성공에 `00166`("조회가 완료되었습니다")을 준다 — 국내 `assetStatus`·`balance`·`realizedPnl`·
  `dailyPnl`·`tradingPnl`·`integratedMargin`·`rightsHeld`·`reservedInquiry`, 해외 `balance`·`buyableAmount`·`margin`.
  국내 `buyableQuantity` 는 `00221`("계좌/종목별 주문가능수량/금액 조회가 완료되었습니다") (2026-09-27 운영).
- **빈 결과는 성공 코드가 아니라 실패 코드로 온다** (HTTP 200, 2026-09-27 운영 — 잔고·거래내역이 없는 계좌).
  `13578`("조회할 내역이 없습니다") — 국내 `rightsScheduled`, 해외 `unexecuted`·`reservedInquiry`·`dailyTransaction`·
  `periodPnl`·`periodPnlDetail`. `11512`("데이터가 존재하지 않습니다") — 국내 `dailyOrderExecution`.
  `16935`("해당 잔고가 없습니다") — 국내 `sellableQuantity`. 클라이언트는 `NHPlugNoDataError` 로 구분해 올린다.
- 모의 미제공 업무의 `19999` 도 HTTP 200 본문으로 온다 (`integratedMargin`·`rightsHeld`, 2026-09-27 모의).
- 모의 서버는 연속 호출에 `IGW42903`(HTTP 429, "API 호출 거래건수를 초과")을 준다. 1.5초 간격이면 통과 (2026-09-27).
- **WebSocket 은 경로 `/websocket` 이 있어야 업그레이드된다** (지금 정본 `llms.txt` "환경" 절에도 적혀 있음).
  `wss://host:port/` 로는 응답이 없고 `/websocket` 만 `101` — 운영 7070·7080, 모의 17070 모두 (2026-09-27).
  Python·TS 소켓 클라이언트가 경로 없이 붙고 있어 **연결 자체가 안 됐다** — 문서 오류가 아니라 코드 버그, 수정.
  문서의 "Python OpenSSL 기본 검증이 중간 CA 누락으로 실패" 는 macOS·Python 3.10 에서 재현되지 않았다.
- **운영 7080 은 해외 시세만 받는다.** 해외 체결·주문 통보(`d0`·`d1` 등)는 해외도 7070 이고, 7080 에 구독하면
  `WSS10006` 이다 (2026-09-27).
- **모의 소켓(17070)은 시세 채널을 거부한다** — `oc` 구독에 `rsp_cd=WSS10006`("허용되지 않는 tr_cd 입니다.") (2026-10-12).
  반대로 운영 소켓은 없는 종목(`999999`) 구독에도 `rsp_cd=00000` 을 답한다 (2026-10-12) — 구독 응답은 검증 수단이 못 된다.
- 접근토큰폐기 `/oauth2/revoke` 응답: 필드 표는 `error_code`·`error_description`, 예시는 `code`·`message`.
  성공은 예시 쪽으로 온다 — 모델은 네 필드를 모두 선택으로 둔다.
- 웹소켓 세션해제 `/websocket/close/session`: 표는 `rsp_msg` 길이 2 — 실제 메시지는 한글 문장("연결된 세션이 존재하지 않습니다").
  열린 세션이 없으면 실패로 온다 (운영·모의 동일): 2026-08-22 는 HTTP 500 + `IGW50025`("일시적인 오류"), 2026-09-23 은
  HTTP 200 + `rsp_cd="10000"`. 500 으로 오면 다른 5xx 처럼 `max_retries` 만큼 다시 보낸 뒤 `NHPlugServerError` 다.
- **요청 필드 타입을 엄격히 검사한다.** 스펙이 integer/number 인 필드를 JSON 문자열로 보내면 `IGW40011`
  ("req_cnt 길이나 data type을 확인하세요", HTTP 400)로 거부한다 (해외 체결추이 `req_cnt`, 운영 2026-09-27).
  TS 클라이언트가 모든 값을 문자열로 바꿔 보내고 있었다 — 값을 받은 그대로 보내도록 수정.

### 길이

2026-09-27 모의 조회(국내 12·해외 8)·계좌 목록과 운영 해외 시세 4종에서는 스펙 길이를 넘는 값이 없었다.

| API | 필드 | 문서 길이 | 실제 | 실측 |
|---|---|---|---|---|
| 국내 시세 전 API (`/krstock/quote/*`) | 등락부호 `*_sign` (예: `prdy_vrss_sign`·`pre_prdy_sign`) | 1 (코드 1~9) | `"1E"` 처럼 2자리, 또는 빈 문자열 | 2026-09-27 운영 (휴장일) |
| 국내주식 시간외현재가 `afterHoursCurrent` | Output_0 `mkop_cls_code` | 1 | 휴장일에 호출마다 다른 쓰레기 바이트 (`Z`·`-`·`t`·`\`·U+FFFD) | 2026-09-27 운영 |

부호 필드는 길이 1 인 `*sign*` 전부를 `known_exceed` 에 올렸다 — 지금 빈 값인 필드도 같은 표기로 올 수 있어서다.
`"1E"` 의 의미는 문서에 없다 (평일 장중 재확인 필요).

## DART

문서 출처: `opendart.fss.or.kr` 개발가이드의 응답 결과 표. 표에는 타입 열이 없고 설명에 "(원)", "(주)" 같은 단위만 있다.

### 응답 필드

| API | 문서 | 실서버 | 실측 | 코드 |
|---|---|---|---|---|
| 주요사항보고서 8종 — 유상증자 `piicDecsn`·무상증자 `fricDecsn`·유무상증자 `pifricDecsn`·감자 `crDecsn`·부도발생 `dfOcr`·영업정지 `bsnSp`·해산사유 `dsRsOcr`·자산양수도(기타)/풋백옵션 `astInhtrfEtcPtbkOpt` | 금액·주식수·참석 인원 (단위만 표기) | **콤마 문자열**(`"12,345,678,900"`), 값이 없으면 `"-"`, 비율은 `"0.5"` | 2026-10-17, 종류당 최근 공시 2~6건 | 59개 필드를 `int`/`float` → `str` (다른 28종처럼 패스스루). 예전엔 실데이터마다 `int_parsing` 으로 응답 전체가 거부됐다 |
| 회계감사인 명칭·감사의견 `accnutAdtorNmNdAdtOpinion` | `adt_opinion`·`emphs_matter`·`core_adt_matter` 항상 있음 | 값이 없는 행은 키를 뺀다. 항상 온 것은 `adt_reprt_spcmnt_matter` 뿐 | 2026-10-17, 9개사 54행 (2025 사업보고서) | 세 필드 선택(`None`) |
| 이사·감사 전체 보수 `hmvAuditAllSttus`·유형별 `drctrAdtAllMendngSttusMendngPymntamtTyCl` | `fscl_year`(당기·전기·전전기) 항상 있음 | 1·3분기보고서 행은 `fscl_year` 키를 뺀다 (사업·반기보고서는 보냄) | 2026-12-19, 1개사 FY2025 사업 + FY2026 1분기·반기·3분기 | `fscl_year` 선택(`None`) |

### 서버 동작 (문서에 없는 것)

- **키 오류는 HTTP 200 본문 `status` 010·011·012·901 로 온다** (2026-11-02). ZIP 을 주는 엔드포인트(`corpCode.xml`·
  `document.xml`·`fnlttXbrl.xml`)는 ZIP 자리에 오류 XML 을 준다 — 그대로 풀면 "ZIP 손상"으로 보인다.
  클라이언트는 둘 다 `DartAuthenticationError` 로 올린다.
- **`fnlttXbrl.xml` ZIP 은 FY2022 이전 분이 linkbase 여섯 개의 이름에 Windows `\` 구분자를 쓴다**
  (`ifrs_for_…\dimensions_…\pre_….xml`). FY2023 부터는 평평하다 (2026-10-11, 3개사 FY2011–2024). macOS·Linux 의 `extractall` 은
  `\` 를 파일 이름에 그대로 두고, Arelle 은 오류 없이 그 회사의 label·presentation 을 버린다 — 항목마다 경로를 고쳐 푼다.
