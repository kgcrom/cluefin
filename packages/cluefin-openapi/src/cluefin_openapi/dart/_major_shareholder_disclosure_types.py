import warnings

from pydantic import BaseModel, ConfigDict, Field

from cluefin_openapi.dart._model import DartHttpBody


class AssetTransferPutbackOptionItem(BaseModel):
    model_config = ConfigDict(title="자산양수도(기타), 풋백옵션 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    rp_rsn: str = Field(description="보고 사유")
    ast_inhtrf_prc: str = Field(description="자산양수ㆍ도 가액")


class AssetTransferPutbackOption(BaseModel, DartHttpBody[AssetTransferPutbackOptionItem]):
    model_config = ConfigDict(title="자산양수도(기타), 풋백옵션 응답")


class DefaultOccurrenceItem(BaseModel):
    model_config = ConfigDict(title="부도발생 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    df_cn: str = Field(description="부도내용")
    df_amt: str = Field(description="부도금액")
    df_bnk: str = Field(description="부도발생은행")
    dfd: str = Field(description="최종부도(당좌거래정지)일자")
    df_rs: str = Field(description="부도사유 및 경위")


class DefaultOccurrence(BaseModel, DartHttpBody[DefaultOccurrenceItem]):
    model_config = ConfigDict(title="부도발생 응답")


class BusinessSuspensionItem(BaseModel):
    model_config = ConfigDict(title="영업정지 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    bsnsp_rm: str = Field(description="영업정지 분야")
    bsnsp_amt: str = Field(description="영업정지 내역(영업정지금액)")
    rsl: str = Field(description="영업정지 내역(최근매출총액)")
    sl_vs: str = Field(description="영업정지 내역(매출액 대비)")
    ls_atn: str = Field(description="영업정지 내역(대규모법인여부)")
    krx_stt_atn: str = Field(description="영업정지 내역(거래소 의무공시 해당 여부)")
    bsnsp_cn: str = Field(description="영업정지 내용")
    bsnsp_rs: str = Field(description="영업정지사유")
    ft_ctp: str = Field(description="향후대책")
    bsnsp_af: str = Field(description="영업정지영향")
    bsnspd: str = Field(description="영업정지일자")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(감사위원) 참석여부")


class BusinessSuspension(BaseModel, DartHttpBody[BusinessSuspensionItem]):
    model_config = ConfigDict(title="영업정지 응답")


class CorporateRehabilitationProceedingsItem(BaseModel):
    model_config = ConfigDict(title="회생절차 개시신청 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    apcnt: str = Field(description="신청인 (회사와의 관계)")
    cpct: str = Field(description="관할법원")
    rq_rs: str = Field(description="신청사유")
    rqd: str = Field(description="신청일자")
    ft_ctp_sc: str = Field(description="향후대책 및 일정")


class CorporateRehabilitationProceedings(BaseModel, DartHttpBody[CorporateRehabilitationProceedingsItem]):
    model_config = ConfigDict(title="회생절차 개시신청 응답")


class DissolutionOccurrenceItem(BaseModel):
    model_config = ConfigDict(title="해산사유 발생 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    ds_rs: str = Field(description="해산사유")
    ds_rsd: str = Field(description="해산사유발생일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(감사위원)참석 여부")


class DissolutionOccurrence(BaseModel, DartHttpBody[DissolutionOccurrenceItem]):
    model_config = ConfigDict(title="해산사유 발생 응답")


class PaidInCapitalIncreaseDecisionItem(BaseModel):
    model_config = ConfigDict(title="유상증자 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    nstk_ostk_cnt: str = Field(description="신주의 종류와 수(보통주식 (주))")
    nstk_estk_cnt: str = Field(description="신주의 종류와 수(기타주식 (주))")
    fv_ps: str = Field(description="1주당 액면가액 (원)")
    bfic_tisstk_ostk: str = Field(description="증자전 발행주식총수 (주)(보통주식 (주))")
    bfic_tisstk_estk: str = Field(description="증자전 발행주식총수 (주)(기타주식 (주))")
    fdpp_fclt: str = Field(description="자금조달의 목적(시설자금 (원))")
    fdpp_bsninh: str | None = Field(description="자금조달의 목적(영업양수자금 (원)) ① 2019년 12월 9일부터 추가됨")
    fdpp_op: str = Field(description="자금조달의 목적(운영자금 (원))")
    fdpp_dtrp: str | None = Field(description="자금조달의 목적(채무상환자금 (원)) ① 2019년 12월 9일부터 추가됨")
    fdpp_ocsa: str = Field(description="자금조달의 목적(타법인 증권 취득자금 (원))")
    fdpp_etc: str = Field(description="자금조달의 목적(기타자금 (원))")
    ic_mthn: str = Field(description="증자방식")
    ssl_at: str = Field(description="공매도 해당여부")
    ssl_bgd: str | None = Field(description="공매도 시작일")
    ssl_edd: str | None = Field(description="공매도 종료일")


class PaidInCapitalIncreaseDecision(BaseModel, DartHttpBody[PaidInCapitalIncreaseDecisionItem]):
    model_config = ConfigDict(title="유상증자 결정 응답")


class FreeCapitalIncreaseDecisionItem(BaseModel):
    model_config = ConfigDict(title="무상증자 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    nstk_ostk_cnt: str = Field(description="신주의 종류와 수(보통주식 (주))")
    nstk_estk_cnt: str = Field(description="신주의 종류와 수(기타주식 (주))")
    fv_ps: str = Field(description="1주당 액면가액 (원)")
    bfic_tisstk_ostk: str = Field(description="증자전 발행주식총수 (주)(보통주식 (주))")
    bfic_tisstk_estk: str = Field(description="증자전 발행주식총수 (주)(기타주식 (주))")
    nstk_asstd: str = Field(description="신주배정기준일")
    nstk_ascnt_ps_ostk: str = Field(description="1주당 신주배정 주식수(보통주식 (주))")
    nstk_ascnt_ps_estk: str = Field(description="1주당 신주배정 주식수(기타주식 (주))")
    nstk_dividrk: str = Field(description="신주의 배당기산일")
    nstk_dlprd: str = Field(description="신주권교부예정일")
    nstk_lstprd: str = Field(description="신주의 상장 예정일")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(감사위원)참석 여부")


class FreeCapitalIncreaseDecision(BaseModel, DartHttpBody[FreeCapitalIncreaseDecisionItem]):
    model_config = ConfigDict(title="무상증자 결정 응답")


class PaidInAndFreeCapitalIncreaseDecisionItem(BaseModel):
    model_config = ConfigDict(title="유무상증자 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    piic_nstk_ostk_cnt: str = Field(description="유상증자(신주의 종류와 수(보통주식 (주)))")
    piic_nstk_estk_cnt: str = Field(description="유상증자(신주의 종류와 수(기타주식 (주)))")
    piic_fv_ps: str = Field(description="유상증자(1주당 액면가액 (원))")
    piic_bfic_tisstk_ostk: str = Field(description="유상증자(증자전 발행주식총수 (주)(보통주식 (주)))")
    piic_bfic_tisstk_estk: str = Field(description="유상증자(증자전 발행주식총수 (주)(기타주식 (주)))")
    piic_fdpp_fclt: str = Field(description="유상증자(자금조달의 목적(시설자금 (원)))")
    piic_fdpp_bsninh: str | None = Field(
        description="유상증자(자금조달의 목적(영업양수자금 (원))) ① 2019년 12월 9일부터 추가됨"
    )
    piic_fdpp_op: str = Field(description="유상증자(자금조달의 목적(운영자금 (원)))")
    piic_fdpp_dtrp: str | None = Field(
        description="유상증자(자금조달의 목적(채무상환자금 (원))) ① 2019년 12월 9일부터 추가됨"
    )
    piic_fdpp_ocsa: str = Field(description="유상증자(자금조달의 목적(타법인 증권 취득자금 (원)))")
    piic_fdpp_etc: str = Field(description="유상증자(자금조달의 목적(기타자금 (원)))")
    piic_ic_mthn: str = Field(description="유상증자(증자방식)")
    fric_nstk_ostk_cnt: str = Field(description="무상증자(신주의 종류와 수(보통주식 (주)))")
    fric_nstk_estk_cnt: str = Field(description="무상증자(신주의 종류와 수(기타주식 (주)))")
    fric_fv_ps: str = Field(description="무상증자(1주당 액면가액 (원))")
    fric_bfic_tisstk_ostk: str = Field(description="무상증자(증자전 발행주식총수(보통주식 (주)))")
    fric_bfic_tisstk_estk: str = Field(description="무상증자(증자전 발행주식총수(기타주식 (주)))")
    fric_nstk_asstd: str = Field(description="무상증자(신주배정기준일)")
    fric_nstk_ascnt_ps_ostk: str = Field(description="무상증자(1주당 신주배정 주식수(보통주식 (주)))")
    fric_nstk_ascnt_ps_estk: str = Field(description="무상증자(1주당 신주배정 주식수(기타주식 (주)))")
    fric_nstk_dividrk: str = Field(description="무상증자(신주의 배당기산일)")
    fric_nstk_dlprd: str = Field(description="무상증자(신주권교부예정일)")
    fric_nstk_lstprd: str = Field(description="무상증자(신주의 상장 예정일)")
    fric_bddd: str = Field(description="무상증자(이사회결의일(결정일))")
    fric_od_a_at_t: str = Field(description="무상증자(사외이사 참석여부(참석(명)))")
    fric_od_a_at_b: str = Field(description="무상증자(사외이사 참석여부(불참(명)))")
    fric_adt_a_atn: str = Field(description="무상증자(감사(감사위원)참석 여부)")
    ssl_at: str = Field(description="공매도 해당여부")
    ssl_bgd: str | None = Field(description="공매도 시작일")
    ssl_edd: str | None = Field(description="공매도 종료일")


class PaidInAndFreeCapitalIncreaseDecision(BaseModel, DartHttpBody[PaidInAndFreeCapitalIncreaseDecisionItem]):
    model_config = ConfigDict(title="유무상증자 결정 응답")


class CapitalReductionDecisionItem(BaseModel):
    model_config = ConfigDict(title="감자 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    crstk_ostk_cnt: str = Field(description="감자주식의 종류와 수(보통주식 (주))")
    crstk_estk_cnt: str = Field(description="감자주식의 종류와 수(기타주식 (주))")
    fv_ps: str = Field(description="1주당 액면가액 (원)")
    bfcr_cpt: str = Field(description="감자전후 자본금(감자전 (원))")
    atcr_cpt: str = Field(description="감자전후 자본금(감자후 (원))")
    bfcr_tisstk_ostk: str = Field(description="감자전후 발행주식수(보통주식 (주)(감자전 (원)))")
    atcr_tisstk_ostk: str = Field(description="감자전후 발행주식수(보통주식 (주)(감자후 (원)))")
    bfcr_tisstk_estk: str = Field(description="감자전후 발행주식수(기타주식 (주)(감자전 (원)))")
    atcr_tisstk_estk: str = Field(description="감자전후 발행주식수(기타주식 (주)(감자후 (원)))")
    cr_rt_ostk: str = Field(description="감자비율(보통주식 (%))")
    cr_rt_estk: str = Field(description="감자비율(기타주식 (%))")
    cr_std: str = Field(description="감자기준일")
    cr_mth: str = Field(description="감자방법")
    cr_rs: str = Field(description="감자사유")
    crsc_gmtsck_prd: str = Field(description="감자일정(주주총회 예정일)")
    crsc_trnmsppd: str = Field(description="감자일정(명의개서정지기간)")
    crsc_osprpd: str = Field(description="감자일정(구주권 제출기간) ① 2019년 12월 8일까지 사용됨")
    crsc_trspprpd: str = Field(description="감자일정(매매거래 정지예정기간) ① 2019년 12월 8일까지 사용됨")
    crsc_osprpd_bgd: str | None = Field(description="감자일정(구주권 제출기간(시작일)) ② 2019년 12월 9일부터 추가됨")
    crsc_osprpd_edd: str | None = Field(description="감자일정(구주권 제출기간(종료일)) ② 2019년 12월 9일부터 추가됨")
    crsc_trspprpd_bgd: str | None = Field(
        description="감자일정(매매거래 정지예정기간(시작일)) ② 2019년 12월 9일부터 추가됨"
    )
    crsc_trspprpd_edd: str | None = Field(
        description="감자일정(매매거래 정지예정기간(종료일)) ② 2019년 12월 9일부터 추가됨"
    )
    crsc_nstkdlprd: str = Field(description="감자일정(신주권교부예정일)")
    crsc_nstklstprd: str = Field(description="감자일정(신주상장예정일)")
    cdobprpd_bgd: str = Field(description="채권자 이의제출기간(시작일)")
    cdobprpd_edd: str = Field(description="채권자 이의제출기간(종료일)")
    ospr_nstkdl_pl: str = Field(description="구주권제출 및 신주권교부장소")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")


class CapitalReductionDecision(BaseModel, DartHttpBody[CapitalReductionDecisionItem]):
    model_config = ConfigDict(title="감자 결정 응답")


class CreditorBankManagementProcedureCommencementItem(BaseModel):
    model_config = ConfigDict(title="재권은행 등의 관리절차 개시 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    mngt_pcbg_dd: str = Field(description="관리절차개시 결정일자")
    mngt_int: str = Field(description="관리기관")
    mngt_pd: str = Field(description="관리기간")
    mngt_rs: str = Field(description="관리사유")
    cfd: str = Field(description="확인일자")


class CreditorBankManagementProcedureCommencement(
    BaseModel, DartHttpBody[CreditorBankManagementProcedureCommencementItem]
):
    model_config = ConfigDict(title="재권은행 등의 관리절차 개시 응답")


class LawsuitFilingItem(BaseModel):
    model_config = ConfigDict(title="소송 등의 제기 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    icnm: str = Field(description="사건의 명칭")
    ac_ap: str = Field(description="원고ㆍ신청인")
    rq_cn: str = Field(description="청구내용")
    cpct: str = Field(description="관할법원")
    ft_ctp: str = Field(description="향후대책")
    lgd: str = Field(description="제기일자")
    cfd: str = Field(description="확인일자")


class LawsuitFiling(BaseModel, DartHttpBody[LawsuitFilingItem]):
    model_config = ConfigDict(title="소송 등의 제기 응답")


class OverseasSecuritiesMarketListingDecisionItem(BaseModel):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    lstprstk_ostk_cnt: str = Field(description="상장예정주식 종류ㆍ수(주)(보통주식)")
    lstprstk_estk_cnt: str = Field(description="상장예정주식 종류ㆍ수(주)(기타주식)")
    tisstk_ostk: str = Field(description="발행주식 총수(주)(보통주식)")
    tisstk_estk: str = Field(description="발행주식 총수(주)(기타주식)")
    psmth_nstk_sl: str = Field(description="공모방법(신주발행 (주))")
    psmth_ostk_sl: str = Field(description="공모방법(구주매출 (주))")
    fdpp: str = Field(description="자금조달(신주발행) 목적")
    lststk_orlst: str = Field(description="상장증권(원주상장 (주))")
    lststk_drlst: str = Field(description="상장증권(DR상장 (주))")
    lstex_nt: str = Field(description="상장거래소(소재국가)")
    lstpp: str = Field(description="해외상장목적")
    lstprd: str = Field(description="상장예정일자")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(감사위원)참석여부")


class OverseasSecuritiesMarketListingDecision(BaseModel, DartHttpBody[OverseasSecuritiesMarketListingDecisionItem]):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장 결정 응답")


class OverseasSecuritiesMarketDelistingDecisionItem(BaseModel):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장폐지 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    dlststk_ostk_cnt: str = Field(description="상장폐지주식 종류ㆍ수(주)(보통주식)")
    dlststk_estk_cnt: str = Field(description="상장폐지주식 종류ㆍ수(주)(기타주식)")
    lstex_nt: str = Field(description="상장거래소(소재국가)")
    dlstrq_prd: str = Field(description="폐지신청예정일자")
    dlst_prd: str = Field(description="폐지(예정)일자")
    dlst_rs: str = Field(description="폐지사유")
    bddd: str = Field(description="이사회결의일(확인일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(감사위원)참석여부")


class OverseasSecuritiesMarketDelistingDecision(BaseModel, DartHttpBody[OverseasSecuritiesMarketDelistingDecisionItem]):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장폐지 결정 응답")


class OverseasSecuritiesMarketListingStatusItem(BaseModel):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    lststk_ostk_cnt: str = Field(description="상장주식 종류 및 수(보통주식(주))")
    lststk_estk_cnt: str = Field(description="상장주식 종류 및 수(기타주식(주))")
    lstex_nt: str = Field(description="상장거래소(소재국가)")
    stk_cd: str = Field(description="종목 명 (code)")
    lstd: str = Field(description="상장일자")
    cfd: str = Field(description="확인일자")


class OverseasSecuritiesMarketListingStatus(BaseModel, DartHttpBody[OverseasSecuritiesMarketListingStatusItem]):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장 응답")


class OverseasSecuritiesMarketDelistingStatusItem(BaseModel):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장폐지 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    lstex_nt: str = Field(description="상장거래소 및 소재국가")
    dlststk_ostk_cnt: str = Field(description="상장폐지주식의 종류(보통주식(주))")
    dlststk_estk_cnt: str = Field(description="상장폐지주식의 종류(기타주식(주))")
    tredd: str = Field(description="매매거래종료일")
    dlst_rs: str = Field(description="폐지사유")
    cfd: str = Field(description="확인일자")


class OverseasSecuritiesMarketDelistingStatus(BaseModel, DartHttpBody[OverseasSecuritiesMarketDelistingStatusItem]):
    model_config = ConfigDict(title="해외 증권시장 주권등 상장폐지 응답")


class ConvertibleBondIssuanceDecisionItem(BaseModel):
    model_config = ConfigDict(title="전환사채권 발행결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    bd_tm: str = Field(description="사채의 종류(회차)")
    bd_knd: str = Field(description="사채의 종류(종류)")
    bd_fta: str = Field(description="사채의 권면(전자등록)총액 (원)")
    atcsc_rmislmt: str = Field(description="정관상 잔여 발행한도 (원)")
    ovis_fta: str = Field(description="해외발행(권면(전자등록)총액)")
    ovis_fta_crn: str = Field(description="해외발행(권면(전자등록)총액(통화단위))")
    ovis_ster: str = Field(description="해외발행(기준환율등)")
    ovis_isar: str = Field(description="해외발행(발행지역)")
    ovis_mktnm: str = Field(description="해외발행(해외상장시 시장의 명칭)")
    fdpp_fclt: str = Field(description="자금조달의 목적(시설자금 (원))")
    fdpp_bsninh: str = Field(description="자금조달의 목적(영업양수자금 (원))")
    fdpp_op: str = Field(description="자금조달의 목적(운영자금 (원))")
    fdpp_dtrp: str = Field(description="자금조달의 목적(채무상환자금 (원))")
    fdpp_ocsa: str = Field(description="자금조달의 목적(타법인 증권 취득자금 (원))")
    fdpp_etc: str = Field(description="자금조달의 목적(기타자금 (원))")
    bd_intr_ex: str = Field(description="사채의 이율(표면이자율 (%))")
    bd_intr_sf: str = Field(description="사채의 이율(만기이자율 (%))")
    bd_mtd: str = Field(description="사채만기일")
    bdis_mthn: str = Field(description="사채발행방법")
    cv_rt: str = Field(description="전환에 관한 사항(전환비율 (%))")
    cv_prc: str = Field(description="전환에 관한 사항(전환가액 (원/주))")
    cvisstk_knd: str = Field(description="전환에 관한 사항(전환에 따라 발행할 주식(종류))")
    cvisstk_cnt: str = Field(description="전환에 관한 사항(전환에 따라 발행할 주식(주식수))")
    cvisstk_tisstk_vs: str = Field(description="전환에 관한 사항(전환에 따라 발행할 주식(주식총수 대비 비율(%)))")
    cvrqpd_bgd: str = Field(description="전환에 관한 사항(전환청구기간(시작일))")
    cvrqpd_edd: str = Field(description="전환에 관한 사항(전환청구기간(종료일))")
    act_mktprcfl_cvprc_lwtrsprc: str = Field(
        description="전환에 관한 사항(시가하락에 따른 전환가액 조정(최저 조정가액 (원)))"
    )
    act_mktprcfl_cvprc_lwtrsprc_bs: str = Field(
        description="전환에 관한 사항(시가하락에 따른 전환가액 조정(최저 조정가액 근거))"
    )
    rmislmt_lt70p: str = Field(
        description="전환에 관한 사항(시가하락에 따른 전환가액 조정(발행당시 전환가액의 70% 미만으로 조정가능한 잔여 발행한도 (원)))"
    )
    abmg: str = Field(description="합병 관련 사항")
    sbd: str = Field(description="청약일")
    pymd: str = Field(description="납입일")
    rpmcmp: str = Field(description="대표주관회사")
    grint: str = Field(description="보증기관")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석 (명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참 (명))")
    adt_a_atn: str = Field(description="감사(감사위원) 참석여부")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")
    ovis_ltdtl: str = Field(description="당해 사채의 해외발행과 연계된 대차거래 내역")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")


class ConvertibleBondIssuanceDecision(BaseModel, DartHttpBody[ConvertibleBondIssuanceDecisionItem]):
    model_config = ConfigDict(title="전환사채권 발행결정 응답")


class NewStockWarrantBondIssuanceDecisionItem(BaseModel):
    model_config = ConfigDict(title="신주인수권부사채권 발행결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    bd_tm: str = Field(description="사채의 종류(회차)")
    bd_knd: str = Field(description="사채의 종류(종류)")
    bd_fta: str = Field(description="사채의 권면(전자등록)총액 (원)")
    atcsc_rmislmt: str = Field(description="정관상 잔여 발행한도 (원)")
    ovis_fta: str = Field(description="해외발행(권면(전자등록)총액)")
    ovis_fta_crn: str = Field(description="해외발행(권면(전자등록)총액(통화단위))")
    ovis_ster: str = Field(description="해외발행(기준환율등)")
    ovis_isar: str = Field(description="해외발행(발행지역)")
    ovis_mktnm: str = Field(description="해외발행(해외상장시 시장의 명칭)")
    fdpp_fclt: str = Field(description="자금조달의 목적(시설자금 (원))")
    fdpp_bsninh: str = Field(description="자금조달의 목적(영업양수자금 (원))")
    fdpp_op: str = Field(description="자금조달의 목적(운영자금 (원))")
    fdpp_dtrp: str = Field(description="자금조달의 목적(채무상환자금 (원))")
    fdpp_ocsa: str = Field(description="자금조달의 목적(타법인 증권 취득자금 (원))")
    fdpp_etc: str = Field(description="자금조달의 목적(기타자금 (원))")
    bd_intr_ex: str = Field(description="사채의 이율(표면이자율 (%))")
    bd_intr_sf: str = Field(description="사채의 이율(만기이자율 (%))")
    bd_mtd: str = Field(description="사채만기일")
    bdis_mthn: str = Field(description="사채발행방법")
    ex_rt: str = Field(description="신주인수권에 관한 사항(행사비율 (%))")
    ex_prc: str = Field(description="신주인수권에 관한 사항(행사가액 (원/주))")
    ex_prc_dmth: str = Field(description="신주인수권에 관한 사항(행사가액 결정방법)")
    bdwt_div_atn: str = Field(description="신주인수권에 관한 사항(사채와 인수권의 분리여부)")
    nstk_pym_mth: str = Field(description="신주인수권에 관한 사항(신주대금 납입방법)")
    nstk_isstk_knd: str = Field(description="신주인수권에 관한 사항(신주인수권 행사에 따라 발행할 주식(종류))")
    nstk_isstk_cnt: str = Field(description="신주인수권에 관한 사항(신주인수권 행사에 따라 발행할 주식(주식수))")
    nstk_isstk_tisstk_vs: str = Field(
        description="신주인수권에 관한 사항(신주인수권 행사에 따라 발행할 주식(주식총수 대비 비율(%)))"
    )
    expd_bgd: str = Field(description="신주인수권에 관한 사항(권리행사기간(시작일))")
    expd_edd: str = Field(description="신주인수권에 관한 사항(권리행사기간(종료일))")
    act_mktprcfl_cvprc_lwtrsprc: str = Field(
        description="신주인수권에 관한 사항(시가하락에 따른 행사가액 조정(최저 조정가액 (원)))"
    )
    act_mktprcfl_cvprc_lwtrsprc_bs: str = Field(
        description="신주인수권에 관한 사항(시가하락에 따른 행사가액 조정(최저 조정가액 근거))"
    )
    rmislmt_lt70p: str = Field(
        description="신주인수권에 관한 사항(시가하락에 따른 행사가액 조정(발행당시 행사가액의 70% 미만으로 조정가능한 잔여 발행한도 (원)))"
    )
    abmg: str = Field(description="합병 관련 사항")
    sbd: str = Field(description="청약일")
    pymd: str = Field(description="납입일")
    rpmcmp: str = Field(description="대표주관회사")
    grint: str = Field(description="보증기관")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석 (명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참 (명))")
    adt_a_atn: str = Field(description="감사(감사위원) 참석여부")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")
    ovis_ltdtl: str = Field(description="당해 사채의 해외발행과 연계된 대차거래 내역")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")


class NewStockWarrantBondIssuanceDecision(BaseModel, DartHttpBody[NewStockWarrantBondIssuanceDecisionItem]):
    model_config = ConfigDict(title="신주인수권부사채권 발행결정 응답")


class ExchangeableBondIssuanceDecisionItem(BaseModel):
    model_config = ConfigDict(title="교환사채권 발행결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    bd_tm: str = Field(description="사채의 종류(회차)")
    bd_knd: str = Field(description="사채의 종류(종류)")
    bd_fta: str = Field(description="사채의 권면(전자등록)총액 (원)")
    ovis_fta: str = Field(description="해외발행(권면(전자등록)총액)")
    ovis_fta_crn: str = Field(description="해외발행(권면(전자등록)총액(통화단위))")
    ovis_ster: str = Field(description="해외발행(기준환율등)")
    ovis_isar: str = Field(description="해외발행(발행지역)")
    ovis_mktnm: str = Field(description="해외발행(해외상장시 시장의 명칭)")
    fdpp_fclt: str = Field(description="자금조달의 목적(시설자금 (원))")
    fdpp_bsninh: str = Field(description="자금조달의 목적(영업양수자금 (원))")
    fdpp_op: str = Field(description="자금조달의 목적(운영자금 (원))")
    fdpp_dtrp: str = Field(description="자금조달의 목적(채무상환자금 (원))")
    fdpp_ocsa: str = Field(description="자금조달의 목적(타법인 증권 취득자금 (원))")
    fdpp_etc: str = Field(description="자금조달의 목적(기타자금 (원))")
    bd_intr_sf: str = Field(description="사채의 이율(표면이자율 (%))")
    bd_intr_ex: str = Field(description="사채의 이율(만기이자율 (%))")
    bd_mtd: str = Field(description="사채만기일")
    bdis_mthn: str = Field(description="사채발행방법")
    ex_rt: str = Field(description="교환에 관한 사항(교환비율 (%))")
    ex_prc: str = Field(description="교환에 관한 사항(교환가액 (원/주))")
    ex_prc_dmth: str = Field(description="교환에 관한 사항(교환가액 결정방법)")
    extg: str = Field(description="교환에 관한 사항(교환대상(종류))")
    extg_stkcnt: str = Field(description="교환에 관한 사항(교환대상(주식수))")
    extg_tisstk_vs: str = Field(description="교환에 관한 사항(교환대상(주식총수 대비 비율(%)))")
    exrqpd_bgd: str = Field(description="교환에 관한 사항(교환청구기간(시작일))")
    exrqpd_edd: str = Field(description="교환에 관한 사항(교환청구기간(종료일))")
    sbd: str = Field(description="청약일")
    pymd: str = Field(description="납입일")
    rpmcmp: str = Field(description="대표주관회사")
    grint: str = Field(description="보증기관")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석 (명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참 (명))")
    adt_a_atn: str = Field(description="감사(감사위원) 참석여부")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")
    ovis_ltdtl: str = Field(description="당해 사채의 해외발행과 연계된 대차거래 내역")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")


class ExchangeableBondIssuanceDecision(BaseModel, DartHttpBody[ExchangeableBondIssuanceDecisionItem]):
    model_config = ConfigDict(title="교환사채권 발행결정 응답")


class CreditorBankManagementProcedureTerminationItem(BaseModel):
    model_config = ConfigDict(title="채권은행 등의 관리절차 종단 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    mngt_pcsp_dd: str = Field(description="관리절차중단 결정일자")
    mngt_int: str = Field(description="관리기관")
    sp_rs: str = Field(description="중단사유")
    ft_ctp: str = Field(description="향후대책")
    cfd: str = Field(description="확인일자")


class CreditorBankManagementProcedureTermination(
    BaseModel, DartHttpBody[CreditorBankManagementProcedureTerminationItem]
):
    model_config = ConfigDict(title="채권은행 등의 관리절차 종단 응답")


class WriteDownContingentCapitalSecuritiesIssuanceDecisionItem(BaseModel):
    model_config = ConfigDict(title="상각형 조건부자본증권 발행결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    bd_tm: str = Field(description="사채의 종류(회차)")
    bd_knd: str = Field(description="사채의 종류(종류)")
    bd_fta: str = Field(description="사채의 권면(전자등록)총액 (원)")
    ovis_fta: str = Field(description="해외발행(권면(전자등록)총액)")
    ovis_fta_crn: str = Field(description="해외발행(권면(전자등록)총액(통화단위))")
    ovis_ster: str = Field(description="해외발행(기준환율등)")
    ovis_isar: str = Field(description="해외발행(발행지역)")
    ovis_mktnm: str = Field(description="해외발행(해외상장시 시장의 명칭)")
    fdpp_fclt: str = Field(description="자금조달의 목적(시설자금 (원))")
    fdpp_bsninh: str = Field(description="자금조달의 목적(영업양수자금 (원))")
    fdpp_op: str = Field(description="자금조달의 목적(운영자금 (원))")
    fdpp_dtrp: str = Field(description="자금조달의 목적(채무상환자금 (원))")
    fdpp_ocsa: str = Field(description="자금조달의 목적(타법인 증권 취득자금 (원))")
    fdpp_etc: str = Field(description="자금조달의 목적(기타자금 (원))")
    bd_intr_sf: str = Field(description="사채의 이율(표면이자율 (%))")
    bd_intr_ex: str = Field(description="사채의 이율(만기이자율 (%))")
    bd_mtd: str = Field(description="사채만기일")
    dbtrs_sc: str = Field(description="채무재조정에 관한 사항(채무재조정의 범위)")
    sbd: str = Field(description="청약일")
    pymd: str = Field(description="납입일")
    rpmcmp: str = Field(description="대표주관회사")
    grint: str = Field(description="보증기관")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석 (명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참 (명))")
    adt_a_atn: str = Field(description="감사(감사위원) 참석여부")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")
    ovis_ltdtl: str = Field(description="당해 사채의 해외발행과 연계된 대차거래 내역")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")


class WriteDownContingentCapitalSecuritiesIssuanceDecision(
    BaseModel, DartHttpBody[WriteDownContingentCapitalSecuritiesIssuanceDecisionItem]
):
    model_config = ConfigDict(title="상각형 조건부자본증권 발행결정 응답")


class TreasuryStockAcquisitionDecisionItem(BaseModel):
    model_config = ConfigDict(title="자기주식 취득 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    aqpln_stk_ostk: str = Field(description="취득예정주식(주)(보통주식)")
    aqpln_stk_estk: str = Field(description="취득예정주식(주)(기타주식)")
    aqpln_prc_ostk: str = Field(description="취득예정금액(원)(보통주식)")
    aqpln_prc_estk: str = Field(description="취득예정금액(원)(기타주식)")
    aqexpd_bgd: str = Field(description="취득예상기간(시작일)")
    aqexpd_edd: str = Field(description="취득예상기간(종료일)")
    hdexpd_bgd: str = Field(description="보유예상기간(시작일)")
    hdexpd_edd: str = Field(description="보유예상기간(종료일)")
    aq_pp: str = Field(description="취득목적")
    aq_mth: str = Field(description="취득방법")
    cs_iv_bk: str = Field(description="위탁투자중개업자")
    aq_wtn_div_ostk: str = Field(description="취득 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(보통주식))")
    aq_wtn_div_ostk_rt: str = Field(description="취득 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(비율(%)))")
    aq_wtn_div_estk: str = Field(description="취득 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(기타주식))")
    aq_wtn_div_estk_rt: str = Field(description="취득 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(비율(%)))")
    eaq_ostk: str = Field(description="취득 전 자기주식 보유현황(기타취득(주)(보통주식))")
    eaq_ostk_rt: str = Field(description="취득 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    eaq_estk: str = Field(description="취득 전 자기주식 보유현황(기타취득(주)(기타주식))")
    eaq_estk_rt: str = Field(description="취득 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    aq_dd: str = Field(description="취득결정일")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원)참석여부")
    d1_prodlm_ostk: str = Field(description="1일 매수 주문수량 한도(보통주식)")
    d1_prodlm_estk: str = Field(description="1일 매수 주문수량 한도(기타주식)")


class TreasuryStockAcquisitionDecision(BaseModel, DartHttpBody[TreasuryStockAcquisitionDecisionItem]):
    model_config = ConfigDict(title="자기주식 취득 결정 응답")


class TreasuryStockDisposalDecisionItem(BaseModel):
    model_config = ConfigDict(title="자기주식 처분 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    dppln_stk_ostk: str = Field(description="처분예정주식(주)(보통주식)")
    dppln_stk_estk: str = Field(description="처분예정주식(주)(기타주식)")
    dpstk_prc_ostk: str = Field(description="처분 대상 주식가격(원)(보통주식)")
    dpstk_prc_estk: str = Field(description="처분 대상 주식가격(원)(기타주식)")
    dppln_prc_ostk: str = Field(description="처분예정금액(원)(보통주식)")
    dppln_prc_estk: str = Field(description="처분예정금액(원)(기타주식)")
    dpprpd_bgd: str = Field(description="처분예정기간(시작일)")
    dpprpd_edd: str = Field(description="처분예정기간(종료일)")
    dp_pp: str = Field(description="처분목적")
    dp_m_mkt: str = Field(description="처분방법(시장을 통한 매도(주))")
    dp_m_ovtm: str = Field(description="처분방법(시간외대량매매(주))")
    dp_m_otc: str = Field(description="처분방법(장외처분(주))")
    dp_m_etc: str = Field(description="처분방법(기타(주))")
    cs_iv_bk: str = Field(description="위탁투자중개업자")
    aq_wtn_div_ostk: str = Field(description="처분 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(보통주식))")
    aq_wtn_div_ostk_rt: str = Field(description="처분 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(비율(%)))")
    aq_wtn_div_estk: str = Field(description="처분 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(기타주식))")
    aq_wtn_div_estk_rt: str = Field(description="처분 전 자기주식 보유현황(배당가능이익 범위 내 취득(주)(비율(%)))")
    eaq_ostk: str = Field(description="처분 전 자기주식 보유현황(기타취득(주)(보통주식))")
    eaq_ostk_rt: str = Field(description="처분 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    eaq_estk: str = Field(description="처분 전 자기주식 보유현황(기타취득(주)(기타주식))")
    eaq_estk_rt: str = Field(description="처분 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    dp_dd: str = Field(description="처분결정일")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원)참석여부")
    d1_slodlm_ostk: str = Field(description="1일 매도 주문수량 한도(보통주식)")
    d1_slodlm_estk: str = Field(description="1일 매도 주문수량 한도(기타주식)")


class TreasuryStockDisposalDecision(BaseModel, DartHttpBody[TreasuryStockDisposalDecisionItem]):
    model_config = ConfigDict(title="자기주식 처분 결정 응답")


class TreasuryStockTrustContractDecisionItem(BaseModel):
    model_config = ConfigDict(title="자기주식취득 신탁계약 체결 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    ctr_prc: str = Field(description="계약금액(원)")
    ctr_pd_bgd: str = Field(description="계약기간(시작일)")
    ctr_pd_edd: str = Field(description="계약기간(종료일)")
    ctr_pp: str = Field(description="계약목적")
    ctr_cns_int: str = Field(description="계약체결기관")
    ctr_cns_prd: str = Field(description="계약체결 예정일자")
    aq_wtn_div_ostk: str = Field(description="계약 전 자기주식 보유현황(배당가능범위 내 취득(주)(보통주식))")
    aq_wtn_div_ostk_rt: str = Field(description="계약 전 자기주식 보유현황(배당가능범위 내 취득(주)(비율(%)))")
    aq_wtn_div_estk: str = Field(description="계약 전 자기주식 보유현황(배당가능범위 내 취득(주)(기타주식))")
    aq_wtn_div_estk_rt: str = Field(description="계약 전 자기주식 보유현황(배당가능범위 내 취득(주)(비율(%)))")
    eaq_ostk: str = Field(description="계약 전 자기주식 보유현황(기타취득(주)(보통주식))")
    eaq_ostk_rt: str = Field(description="계약 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    eaq_estk: str = Field(description="계약 전 자기주식 보유현황(기타취득(주)(기타주식))")
    eaq_estk_rt: str = Field(description="계약 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원)참석여부")
    cs_iv_bk: str = Field(description="위탁투자중개업자")


class TreasuryStockTrustContractDecision(BaseModel, DartHttpBody[TreasuryStockTrustContractDecisionItem]):
    model_config = ConfigDict(title="자기주식취득 신탁계약 체결 결정 응답")


class TreasuryStockTrustContractTerminationDecisionItem(BaseModel):
    model_config = ConfigDict(title="자기주식취득 신탁계약 해지 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    ctr_prc_bfcc: str = Field(description="계약금액(원)(해지 전)")
    ctr_prc_atcc: str = Field(description="계약금액(원)(해지 후)")
    ctr_pd_bfcc_bgd: str = Field(description="해지 전 계약기간(시작일)")
    ctr_pd_bfcc_edd: str = Field(description="해지 전 계약기간(종료일)")
    cc_pp: str = Field(description="해지목적")
    cc_int: str = Field(description="해지기관")
    cc_prd: str = Field(description="해지예정일자")
    tp_rm_atcc: str = Field(description="해지후 신탁재산의 반환방법")
    aq_wtn_div_ostk: str = Field(description="해지 전 자기주식 보유현황(배당가능범위 내 취득(주)(보통주식))")
    aq_wtn_div_ostk_rt: str = Field(description="해지 전 자기주식 보유현황(배당가능범위 내 취득(주)(비율(%)))")
    aq_wtn_div_estk: str = Field(description="해지 전 자기주식 보유현황(배당가능범위 내 취득(주)(기타주식))")
    aq_wtn_div_estk_rt: str = Field(description="해지 전 자기주식 보유현황(배당가능범위 내 취득(주)(비율(%)))")
    eaq_ostk: str = Field(description="해지 전 자기주식 보유현황(기타취득(주)(보통주식))")
    eaq_ostk_rt: str = Field(description="해지 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    eaq_estk: str = Field(description="해지 전 자기주식 보유현황(기타취득(주)(기타주식))")
    eaq_estk_rt: str = Field(description="해지 전 자기주식 보유현황(기타취득(주)(비율(%)))")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원)참석여부")


class TreasuryStockTrustContractTerminationDecision(
    BaseModel, DartHttpBody[TreasuryStockTrustContractTerminationDecisionItem]
):
    model_config = ConfigDict(title="자기주식취득 신탁계약 해지 결정 응답")


class BusinessAcquisitionDecisionItem(BaseModel):
    model_config = ConfigDict(title="영업양수 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    inh_bsn: str = Field(description="양수영업")
    inh_bsn_mc: str = Field(description="양수영업 주요내용")
    inh_prc: str = Field(description="양수가액(원)")
    absn_inh_atn: str = Field(description="영업전부의 양수 여부")
    ast_inh_bsn: str = Field(description="재무내용(원)(자산액(양수대상 영업부문(A)))")
    ast_cmp_all: str = Field(description="재무내용(원)(자산액(당사전체(B)))")
    ast_rt: str = Field(description="재무내용(원)(자산액(비중(%)(A/B)))")
    sl_inh_bsn: str = Field(description="재무내용(원)(매출액(양수대상 영업부문(A)))")
    sl_cmp_all: str = Field(description="재무내용(원)(매출액(당사전체(B)))")
    sl_rt: str = Field(description="재무내용(원)(매출액(비중(%)(A/B)))")
    dbt_inh_bsn: str = Field(description="재무내용(원)(부채액(양수대상 영업부문(A)))")
    dbt_cmp_all: str = Field(description="재무내용(원)(부채액(당사전체(B)))")
    dbt_rt: str = Field(description="재무내용(원)(부채액(비중(%)(A/B)))")
    inh_pp: str = Field(description="양수목적")
    inh_af: str = Field(description="양수영향")
    inh_prd_ctr_cnsd: str = Field(description="양수예정일자(계약체결일)")
    inh_prd_inh_std: str = Field(description="양수예정일자(양수기준일)")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    inh_pym: str = Field(description="양수대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    gmtsck_spd_atn: str = Field(description="주주총회 특별결의 여부")
    gmtsck_prd: str = Field(description="주주총회 예정일자")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_lmt: str = Field(description="주식매수청구권에 관한 사항(주식매수청구권 제한 관련 내용)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    bdlst_atn: str = Field(description="우회상장 해당 여부")
    n6m_tpai_plann: str = Field(description="향후 6월이내 제3자배정 증자 등 계획")
    otcpr_bdlst_sf_atn: str = Field(description="타법인의 우회상장 요건 충족여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class BusinessAcquisitionDecision(BaseModel, DartHttpBody[BusinessAcquisitionDecisionItem]):
    model_config = ConfigDict(title="영업양수 결정 응답")


class BusinessTransferDecisionItem(BaseModel):
    model_config = ConfigDict(title="영업양도 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    trf_bsn: str = Field(description="양도영업")
    trf_bsn_mc: str = Field(description="양도영업 주요내용")
    trf_prc: str = Field(description="양도가액(원)")
    ast_trf_bsn: str = Field(description="재무내용(원)(자산액(양도대상 영업부문(A)))")
    ast_cmp_all: str = Field(description="재무내용(원)(자산액(당사전체(B)))")
    ast_rt: str = Field(description="재무내용(원)(자산액(비중(%)(A/B)))")
    sl_trf_bsn: str = Field(description="재무내용(원)(매출액(양도대상 영업부문(A)))")
    sl_cmp_all: str = Field(description="재무내용(원)(매출액(당사전체(B)))")
    sl_rt: str = Field(description="재무내용(원)(매출액(비중(%)(A/B)))")
    trf_pp: str = Field(description="양도목적")
    trf_af: str = Field(description="양도영향")
    trf_prd_ctr_cnsd: str = Field(description="양도예정일자(계약체결일)")
    trf_prd_trf_std: str = Field(description="양도예정일자(양도기준일)")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    trf_pym: str = Field(description="양도대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    gmtsck_spd_atn: str = Field(description="주주총회 특별결의 여부")
    gmtsck_prd: str = Field(description="주주총회 예정일자")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_lmt: str = Field(description="주식매수청구권에 관한 사항(주식매수청구권 제한 관련 내용)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class BusinessTransferDecision(BaseModel, DartHttpBody[BusinessTransferDecisionItem]):
    model_config = ConfigDict(title="영업양도 결정 응답")


class TangibleAssetAcquisitionDecisionItem(BaseModel):
    model_config = ConfigDict(title="유형자산 양수 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    ast_sen: str = Field(description="자산구분")
    ast_nm: str = Field(description="자산명")
    inhdtl_inhprc: str = Field(description="양수내역(양수금액(원))")
    inhdtl_tast: str = Field(description="양수내역(자산총액(원))")
    inhdtl_tast_vs: str = Field(description="양수내역(자산총액대비(%))")
    inh_pp: str = Field(description="양수목적")
    inh_af: str = Field(description="양수영향")
    inh_prd_ctr_cnsd: str = Field(description="양수예정일자(계약체결일)")
    inh_prd_inh_std: str = Field(description="양수예정일자(양수기준일)")
    inh_prd_rgs_prd: str = Field(description="양수예정일자(등기예정일)")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    dl_pym: str = Field(description="거래대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    gmtsck_spd_atn: str = Field(description="주주총회 특별결의 여부")
    gmtsck_prd: str = Field(description="주주총회 예정일자")
    aprskh_exrq: str = Field(description="주식매수청구권에 관한 사항(행사요건)")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_ex_pc_mth_pd_pl: str = Field(description="주식매수청구권에 관한 사항(행사절차, 방법, 기간, 장소)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_lmt: str = Field(description="주식매수청구권에 관한 사항(주식매수청구권 제한 관련 내용)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class TangibleAssetAcquisitionDecision(BaseModel, DartHttpBody[TangibleAssetAcquisitionDecisionItem]):
    model_config = ConfigDict(title="유형자산 양수 결정 응답")


class TangibleAssetTransferDecisionItem(BaseModel):
    model_config = ConfigDict(title="유형자산 양도 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    ast_sen: str = Field(description="자산구분")
    ast_nm: str = Field(description="자산명")
    trfdtl_trfprc: str = Field(description="양도내역(양도금액(원))")
    trfdtl_tast: str = Field(description="양도내역(자산총액(원))")
    trfdtl_tast_vs: str = Field(description="양도내역(자산총액대비(%))")
    trf_pp: str = Field(description="양도목적")
    trf_af: str = Field(description="양도영향")
    trf_prd_ctr_cnsd: str = Field(description="양도예정일자(계약체결일)")
    trf_prd_trf_std: str = Field(description="양도예정일자(양도기준일)")
    trf_prd_rgs_prd: str = Field(description="양도예정일자(등기예정일)")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    dl_pym: str = Field(description="거래대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    gmtsck_spd_atn: str = Field(description="주주총회 특별결의 여부")
    gmtsck_prd: str = Field(description="주주총회 예정일자")
    aprskh_exrq: str = Field(description="주식매수청구권에 관한 사항(행사요건)")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_ex_pc_mth_pd_pl: str = Field(description="주식매수청구권에 관한 사항(행사절차, 방법, 기간, 장소)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_lmt: str = Field(description="주식매수청구권에 관한 사항(주식매수청구권 제한 관련 내용)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class TangibleAssetTransferDecision(BaseModel, DartHttpBody[TangibleAssetTransferDecisionItem]):
    model_config = ConfigDict(title="유형자산 양도 결정 응답")


class OtherCorporationSecuritiesAcquisitionDecisionItem(BaseModel):
    model_config = ConfigDict(title="타법인 주식 및 출자증권 양수결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    iscmp_cmpnm: str = Field(description="발행회사(회사명)")
    iscmp_nt: str = Field(description="발행회사(국적)")
    iscmp_rp: str = Field(description="발행회사(대표자)")
    iscmp_cpt: str = Field(description="발행회사(자본금(원))")
    iscmp_rl_cmpn: str = Field(description="발행회사(회사와 관계)")
    iscmp_tisstk: str = Field(description="발행회사(발행주식 총수(주))")
    iscmp_mbsn: str = Field(description="발행회사(주요사업)")
    l6m_tpa_nstkaq_atn: str = Field(description="최근 6월 이내 제3자 배정에 의한 신주취득 여부")
    inhdtl_stkcnt: str = Field(description="양수내역(양수주식수(주))")
    inhdtl_inhprc: str = Field(description="양수내역(양수금액(원)(A))")
    inhdtl_tast: str = Field(description="양수내역(총자산(원)(B))")
    inhdtl_tast_vs: str = Field(description="양수내역(총자산대비(%)(A/B))")
    inhdtl_ecpt: str = Field(description="양수내역(자기자본(원)(C))")
    inhdtl_ecpt_vs: str = Field(description="양수내역(자기자본대비(%)(A/C))")
    atinh_owstkcnt: str = Field(description="양수후 소유주식수 및 지분비율(소유주식수(주))")
    atinh_eqrt: str = Field(description="양수후 소유주식수 및 지분비율(지분비율(%))")
    inh_pp: str = Field(description="양수목적")
    inh_prd: str = Field(description="양수예정일자")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    dl_pym: str = Field(description="거래대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    bdlst_atn: str = Field(description="우회상장 해당 여부")
    n6m_tpai_plann: str = Field(description="향후 6월이내 제3자배정 증자 등 계획")
    iscmp_bdlst_sf_atn: str = Field(description="발행회사(타법인)의 우회상장 요건 충족여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class OtherCorporationSecuritiesAcquisitionDecision(
    BaseModel, DartHttpBody[OtherCorporationSecuritiesAcquisitionDecisionItem]
):
    model_config = ConfigDict(title="타법인 주식 및 출자증권 양수결정 응답")


class OtherCorporationSecuritiesTransferDecisionItem(BaseModel):
    model_config = ConfigDict(title="타법인 주식 및 출자증권 양도결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    iscmp_cmpnm: str = Field(description="발행회사(회사명)")
    iscmp_nt: str = Field(description="발행회사(국적)")
    iscmp_rp: str = Field(description="발행회사(대표자)")
    iscmp_cpt: str = Field(description="발행회사(자본금(원))")
    iscmp_rl_cmpn: str = Field(description="발행회사(회사와 관계)")
    iscmp_tisstk: str = Field(description="발행회사(발행주식 총수(주))")
    iscmp_mbsn: str = Field(description="발행회사(주요사업)")
    trfdtl_stkcnt: str = Field(description="양도내역(양도주식수(주))")
    trfdtl_trfprc: str = Field(description="양도내역(양도금액(원)(A))")
    trfdtl_tast: str = Field(description="양도내역(총자산(원)(B))")
    trfdtl_tast_vs: str = Field(description="양도내역(총자산대비(%)(A/B))")
    trfdtl_ecpt: str = Field(description="양도내역(자기자본(원)(C))")
    trfdtl_ecpt_vs: str = Field(description="양도내역(자기자본대비(%)(A/C))")
    attrf_owstkcnt: str = Field(description="양도후 소유주식수 및 지분비율(소유주식수(주))")
    attrf_eqrt: str = Field(description="양도후 소유주식수 및 지분비율(지분비율(%))")
    trf_pp: str = Field(description="양도목적")
    trf_prd: str = Field(description="양도예정일자")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    dl_pym: str = Field(description="거래대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class OtherCorporationSecuritiesTransferDecision(
    BaseModel, DartHttpBody[OtherCorporationSecuritiesTransferDecisionItem]
):
    model_config = ConfigDict(title="타법인 주식 및 출자증권 양도결정 응답")


class StockRelatedBondAcquisitionDecisionItem(BaseModel):
    model_config = ConfigDict(title="주권 관련 사채권 양수 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    stkrtbd_kndn: str = Field(description="주권 관련 사채권의 종류")
    tm: str = Field(description="주권 관련 사채권의 종류(회차)")
    knd: str = Field(description="주권 관련 사채권의 종류(종류)")
    bdiscmp_cmpnm: str = Field(description="사채권 발행회사(회사명)")
    bdiscmp_nt: str = Field(description="사채권 발행회사(국적)")
    bdiscmp_rp: str = Field(description="사채권 발행회사(대표자)")
    bdiscmp_cpt: str = Field(description="사채권 발행회사(자본금(원))")
    bdiscmp_rl_cmpn: str = Field(description="사채권 발행회사(회사와 관계)")
    bdiscmp_tisstk: str = Field(description="사채권 발행회사(발행주식 총수(주))")
    bdiscmp_mbsn: str = Field(description="사채권 발행회사(주요사업)")
    l6m_tpa_nstkaq_atn: str = Field(description="최근 6월 이내 제3자 배정에 의한 신주취득 여부")
    inhdtl_bd_fta: str = Field(description="양수내역(사채의 권면(전자등록)총액(원))")
    inhdtl_inhprc: str = Field(description="양수내역(양수금액(원)(A))")
    inhdtl_tast: str = Field(description="양수내역(총자산(원)(B))")
    inhdtl_tast_vs: str = Field(description="양수내역(총자산대비(%)(A/B))")
    inhdtl_ecpt: str = Field(description="양수내역(자기자본(원)(C))")
    inhdtl_ecpt_vs: str = Field(description="양수내역(자기자본대비(%)(A/C))")
    inh_pp: str = Field(description="양수목적")
    inh_prd: str = Field(description="양수예정일자")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    dl_pym: str = Field(description="거래대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class StockRelatedBondAcquisitionDecision(BaseModel, DartHttpBody[StockRelatedBondAcquisitionDecisionItem]):
    model_config = ConfigDict(title="주권 관련 사채권 양수 결정 응답")


class StockRelatedBondTransferDecisionItem(BaseModel):
    model_config = ConfigDict(title="주권 관련 사채권 양도 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    stkrtbd_kndn: str = Field(description="주권 관련 사채권의 종류")
    tm: str = Field(description="주권 관련 사채권의 종류(회차)")
    knd: str = Field(description="주권 관련 사채권의 종류(종류)")
    aqd: str = Field(description="취득일자")
    bdiscmp_cmpnm: str = Field(description="사채권 발행회사(회사명)")
    bdiscmp_nt: str = Field(description="사채권 발행회사(국적)")
    bdiscmp_rp: str = Field(description="사채권 발행회사(대표자)")
    bdiscmp_cpt: str = Field(description="사채권 발행회사(자본금(원))")
    bdiscmp_rl_cmpn: str = Field(description="사채권 발행회사(회사와 관계)")
    bdiscmp_tisstk: str = Field(description="사채권 발행회사(발행주식 총수(주))")
    bdiscmp_mbsn: str = Field(description="사채권 발행회사(주요사업)")
    trfdtl_bd_fta: str = Field(description="양도내역(사채의 권면(전자등록)총액(원))")
    trfdtl_trfprc: str = Field(description="양도내역(양도금액(원)(A))")
    trfdtl_tast: str = Field(description="양도내역(총자산(원)(B))")
    trfdtl_tast_vs: str = Field(description="양도내역(총자산대비(%)(A/B))")
    trfdtl_ecpt: str = Field(description="양도내역(자기자본(원)(C))")
    trfdtl_ecpt_vs: str = Field(description="양도내역(자기자본대비(%)(A/C))")
    trf_pp: str = Field(description="양도목적")
    trf_prd: str = Field(description="양도예정일자")
    dlptn_cmpnm: str = Field(description="거래상대방(회사명(성명))")
    dlptn_cpt: str = Field(description="거래상대방(자본금(원))")
    dlptn_mbsn: str = Field(description="거래상대방(주요사업)")
    dlptn_hoadd: str = Field(description="거래상대방(본점소재지(주소))")
    dlptn_rl_cmpn: str = Field(description="거래상대방(회사와의 관계)")
    dl_pym: str = Field(description="거래대금지급")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사 참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사 참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    ftc_stt_atn: str = Field(description="공정거래위원회 신고대상 여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")


class StockRelatedBondTransferDecision(BaseModel, DartHttpBody[StockRelatedBondTransferDecisionItem]):
    model_config = ConfigDict(title="주권 관련 사채권 양도 결정 응답")


class CompanyMergerDecisionItem(BaseModel):
    model_config = ConfigDict(title="회사합병 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    mg_mth: str = Field(description="합병방법")
    mg_stn: str = Field(description="합병형태")
    mg_pp: str = Field(description="합병목적")
    mg_rt: str = Field(description="합병비율")
    mg_rt_bs: str = Field(description="합병비율 산출근거")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str | None = Field(description="외부평가에 관한 사항(외부평가 의견)", default=None)
    mgnstk_ostk_cnt: str = Field(description="합병신주의 종류와 수(주)(보통주식)")
    mgnstk_cstk_cnt: str = Field(description="합병신주의 종류와 수(주)(종류주식)")
    mgptncmp_cmpnm: str = Field(description="합병상대회사(회사명)")
    mgptncmp_mbsn: str = Field(description="합병상대회사(주요사업)")
    mgptncmp_rl_cmpn: str = Field(description="합병상대회사(회사와의 관계)")
    rbsnfdtl_tast: str = Field(description="합병상대회사(최근 사업연도 재무내용(원)(자산총계))")
    rbsnfdtl_tdbt: str = Field(description="합병상대회사(최근 사업연도 재무내용(원)(부채총계))")
    rbsnfdtl_teqt: str = Field(description="합병상대회사(최근 사업연도 재무내용(원)(자본총계))")
    rbsnfdtl_cpt: str = Field(description="합병상대회사(최근 사업연도 재무내용(원)(자본금))")
    rbsnfdtl_sl: str = Field(description="합병상대회사(최근 사업연도 재무내용(원)(매출액))")
    rbsnfdtl_nic: str = Field(description="합병상대회사(최근 사업연도 재무내용(원)(당기순이익))")
    eadtat_intn: str = Field(description="합병상대회사(외부감사 여부(기관명))")
    eadtat_op: str = Field(description="합병상대회사(외부감사 여부(감사의견))")
    nmgcmp_cmpnm: str = Field(description="신설합병회사(회사명)")
    ffdtl_tast: str = Field(description="신설합병회사(설립시 재무내용(원)(자산총계))")
    ffdtl_tdbt: str = Field(description="신설합병회사(설립시 재무내용(원)(부채총계))")
    ffdtl_teqt: str = Field(description="신설합병회사(설립시 재무내용(원)(자본총계))")
    ffdtl_cpt: str = Field(description="신설합병회사(설립시 재무내용(원)(자본금))")
    ffdtl_std: str = Field(description="신설합병회사(설립시 재무내용(원)(현재기준))")
    nmgcmp_nbsn_rsl: str = Field(description="신설합병회사(신설사업부문 최근 사업연도 매출액(원))")
    nmgcmp_mbsn: str = Field(description="신설합병회사(주요사업)")
    nmgcmp_rlst_atn: str = Field(description="신설합병회사(재상장신청 여부)")
    mgsc_mgctrd: str = Field(description="합병일정(합병계약일)")
    mgsc_shddstd: str = Field(description="합병일정(주주확정기준일)")
    mgsc_shclspd_bgd: str = Field(description="합병일정(주주명부 폐쇄기간(시작일))")
    mgsc_shclspd_edd: str = Field(description="합병일정(주주명부 폐쇄기간(종료일))")
    mgsc_mgop_rcpd_bgd: str = Field(description="합병일정(합병반대의사통지 접수기간(시작일))")
    mgsc_mgop_rcpd_edd: str = Field(description="합병일정(합병반대의사통지 접수기간(종료일))")
    mgsc_gmtsck_prd: str = Field(description="합병일정(주주총회예정일자)")
    mgsc_aprskh_expd_bgd: str = Field(description="합병일정(주식매수청구권 행사기간(시작일))")
    mgsc_aprskh_expd_edd: str = Field(description="합병일정(주식매수청구권 행사기간(종료일))")
    mgsc_osprpd_bgd: str = Field(description="합병일정(구주권 제출기간(시작일))")
    mgsc_osprpd_edd: str = Field(description="합병일정(구주권 제출기간(종료일))")
    mgsc_trspprpd_bgd: str = Field(description="합병일정(매매거래 정지예정기간(시작일))")
    mgsc_trspprpd_edd: str = Field(description="합병일정(매매거래 정지예정기간(종료일))")
    mgsc_cdobprpd_bgd: str = Field(description="합병일정(채권자이의 제출기간(시작일))")
    mgsc_cdobprpd_edd: str = Field(description="합병일정(채권자이의 제출기간(종료일))")
    mgsc_mgdt: str = Field(description="합병일정(합병기일)")
    mgsc_ergmd: str = Field(description="합병일정(종료보고 총회일)")
    mgsc_mgrgsprd: str = Field(description="합병일정(합병등기예정일자)")
    mgsc_nstkdlprd: str = Field(description="합병일정(신주권교부예정일)")
    mgsc_nstklstprd: str = Field(description="합병일정(신주의 상장예정일)")
    bdlst_atn: str = Field(description="우회상장 해당 여부")
    otcpr_bdlst_sf_atn: str = Field(description="타법인의 우회상장 요건 충족여부")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")


class CompanyMergerDecision(BaseModel, DartHttpBody[CompanyMergerDecisionItem]):
    model_config = ConfigDict(title="회사합병 결정 응답")


class CorporateDivisionDecisionItem(BaseModel):
    model_config = ConfigDict(title="회사분할 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    dv_mth: str = Field(description="분할방법")
    dv_impef: str = Field(description="분할의 중요영향 및 효과")
    dv_rt: str = Field(description="분할비율")
    dv_trfbsnprt_cn: str = Field(description="분할로 이전할 사업 및 재산의 내용")
    atdv_excmp_cmpnm: str = Field(description="분할 후 존속회사(회사명)")
    atdvfdtl_tast: str = Field(description="분할 후 존속회사(분할후 재무내용(원)(자산총계))")
    atdvfdtl_tdbt: str = Field(description="분할 후 존속회사(분할후 재무내용(원)(부채총계))")
    atdvfdtl_teqt: str = Field(description="분할 후 존속회사(분할후 재무내용(원)(자본총계))")
    atdvfdtl_cpt: str = Field(description="분할 후 존속회사(분할후 재무내용(원)(자본금))")
    atdvfdtl_std: str = Field(description="분할 후 존속회사(분할후 재무내용(원)(현재기준))")
    atdv_excmp_exbsn_rsl: str = Field(description="분할 후 존속회사(존속사업부문 최근 사업연도매출액(원))")
    atdv_excmp_mbsn: str = Field(description="분할 후 존속회사(주요사업)")
    atdv_excmp_atdv_lstmn_atn: str = Field(description="분할 후 존속회사(분할 후 상장유지 여부)")
    dvfcmp_cmpnm: str = Field(description="분할설립회사(회사명)")
    ffdtl_tast: str = Field(description="분할설립회사(설립시 재무내용(원)(자산총계))")
    ffdtl_tdbt: str = Field(description="분할설립회사(설립시 재무내용(원)(부채총계))")
    ffdtl_teqt: str = Field(description="분할설립회사(설립시 재무내용(원)(자본총계))")
    ffdtl_cpt: str = Field(description="분할설립회사(설립시 재무내용(원)(자본금))")
    ffdtl_std: str = Field(description="분할설립회사(설립시 재무내용(원)(현재기준))")
    dvfcmp_nbsn_rsl: str = Field(description="분할설립회사(신설사업부문 최근 사업연도 매출액(원))")
    dvfcmp_mbsn: str = Field(description="분할설립회사(주요사업)")
    dvfcmp_rlst_atn: str = Field(description="분할설립회사(재상장신청 여부)")
    abcr_crrt: str = Field(description="감자에 관한 사항(감자비율(%))")
    abcr_osprpd_bgd: str = Field(description="감자에 관한 사항(구주권 제출기간(시작일))")
    abcr_osprpd_edd: str = Field(description="감자에 관한 사항(구주권 제출기간(종료일))")
    abcr_trspprpd_bgd: str = Field(description="감자에 관한 사항(매매거래정지 예정기간(시작일))")
    abcr_trspprpd_edd: str = Field(description="감자에 관한 사항(매매거래정지 예정기간(종료일))")
    abcr_nstkascnd: str = Field(description="감자에 관한 사항(신주배정조건)")
    abcr_shstkcnt_rt_at_rs: str = Field(description="감자에 관한 사항(주주 주식수 비례여부 및 사유)")
    abcr_nstkasstd: str = Field(description="감자에 관한 사항(신주배정기준일)")
    abcr_nstkdlprd: str = Field(description="감자에 관한 사항(신주권교부예정일)")
    abcr_nstklstprd: str = Field(description="감자에 관한 사항(신주의 상장예정일)")
    gmtsck_prd: str = Field(description="주주총회 예정일")
    cdobprpd_bgd: str = Field(description="채권자 이의제출기간(시작일)")
    cdobprpd_edd: str = Field(description="채권자 이의제출기간(종료일)")
    dvdt: str = Field(description="분할기일")
    dvrgsprd: str = Field(description="분할등기 예정일")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")


class CorporateDivisionDecision(BaseModel, DartHttpBody[CorporateDivisionDecisionItem]):
    model_config = ConfigDict(title="회사분할 결정 응답")


class CompanyDivisionMergerDecisionItem(BaseModel):
    model_config = ConfigDict(title="회사분할합병 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    dvmg_mth: str = Field(description="분할합병 방법")
    dvmg_impef: str = Field(description="분할합병의 중요영향 및 효과")
    dv_trfbsnprt_cn: str = Field(description="분할에 관한 사항(분할로 이전할 사업 및 재산의 내용)")
    atdv_excmp_cmpnm: str = Field(description="분할에 관한 사항(분할 후 존속회사(회사명))")
    atdvfdtl_tast: str = Field(description="분할에 관한 사항(분할 후 존속회사(분할후 재무내용(원)(자산총계)))")
    atdvfdtl_tdbt: str = Field(description="분할에 관한 사항(분할 후 존속회사(분할후 재무내용(원)(부채총계)))")
    atdvfdtl_teqt: str = Field(description="분할에 관한 사항(분할 후 존속회사(분할후 재무내용(원)(자본총계)))")
    atdvfdtl_cpt: str = Field(description="분할에 관한 사항(분할 후 존속회사(분할후 재무내용(원)(자본금)))")
    atdvfdtl_std: str = Field(description="분할에 관한 사항(분할 후 존속회사(분할후 재무내용(원)(현재기준)))")
    atdv_excmp_exbsn_rsl: str = Field(
        description="분할에 관한 사항(분할 후 존속회사(존속사업부문 최근 사업연도매출액(원)))"
    )
    atdv_excmp_mbsn: str = Field(description="분할에 관한 사항(분할 후 존속회사(주요사업))")
    atdv_excmp_atdv_lstmn_atn: str = Field(description="분할에 관한 사항(분할 후 존속회사(분할 후 상장유지 여부))")
    dvfcmp_cmpnm: str = Field(description="분할에 관한 사항(분할설립 회사(회사명))")
    ffdtl_tast: str = Field(description="분할에 관한 사항(분할설립 회사(설립시 재무내용(원)(자산총계)))")
    ffdtl_tdbt: str = Field(description="분할에 관한 사항(분할설립 회사(설립시 재무내용(원)(부채총계)))")
    ffdtl_teqt: str = Field(description="분할에 관한 사항(분할설립 회사(설립시 재무내용(원)(자본총계)))")
    ffdtl_cpt: str = Field(description="분할에 관한 사항(분할설립 회사(설립시 재무내용(원)(자본금)))")
    ffdtl_std: str = Field(description="분할에 관한 사항(분할설립 회사(설립시 재무내용(원)(현재기준)))")
    dvfcmp_nbsn_rsl: str = Field(description="분할에 관한 사항(분할설립 회사(신설사업부문 최근 사업연도 매출액(원)))")
    dvfcmp_mbsn: str = Field(description="분할에 관한 사항(분할설립 회사(주요사업))")
    dvfcmp_atdv_lstmn_at: str = Field(description="분할에 관한 사항(분할설립 회사(분할후 상장유지여부))")
    abcr_crrt: str = Field(description="분할에 관한 사항(감자에 관한 사항(감자비율(%)))")
    abcr_osprpd_bgd: str = Field(description="분할에 관한 사항(감자에 관한 사항(구주권 제출기간(시작일)))")
    abcr_osprpd_edd: str = Field(description="분할에 관한 사항(감자에 관한 사항(구주권 제출기간(종료일)))")
    abcr_trspprpd_bgd: str = Field(description="분할에 관한 사항(감자에 관한 사항(매매거래정지 예정기간(시작일)))")
    abcr_trspprpd_edd: str = Field(description="분할에 관한 사항(감자에 관한 사항(매매거래정지 예정기간(종료일)))")
    abcr_nstkascnd: str = Field(description="분할에 관한 사항(감자에 관한 사항(신주배정조건))")
    abcr_shstkcnt_rt_at_rs: str = Field(description="분할에 관한 사항(감자에 관한 사항(주주 주식수 비례여부 및 사유))")
    abcr_nstkasstd: str = Field(description="분할에 관한 사항(감자에 관한 사항(신주배정기준일))")
    abcr_nstkdlprd: str = Field(description="분할에 관한 사항(감자에 관한 사항(신주권교부예정일))")
    abcr_nstklstprd: str = Field(description="분할에 관한 사항(감자에 관한 사항(신주의 상장예정일))")
    mg_stn: str = Field(description="합병에 관한 사항(합병형태)")
    mgptncmp_cmpnm: str = Field(description="합병에 관한 사항(합병상대 회사(회사명))")
    mgptncmp_mbsn: str = Field(description="합병에 관한 사항(합병상대 회사(주요사업))")
    mgptncmp_rl_cmpn: str = Field(description="합병에 관한 사항(합병상대 회사(회사와의 관계))")
    rbsnfdtl_tast: str = Field(description="합병에 관한 사항(합병상대 회사(최근 사업연도 재무내용(원)(자산총계)))")
    rbsnfdtl_tdbt: str = Field(description="합병에 관한 사항(합병상대 회사(최근 사업연도 재무내용(원)(부채총계)))")
    rbsnfdtl_teqt: str = Field(description="합병에 관한 사항(합병상대 회사(최근 사업연도 재무내용(원)(자본총계)))")
    rbsnfdtl_cpt: str = Field(description="합병에 관한 사항(합병상대 회사(최근 사업연도 재무내용(원)(자본금)))")
    rbsnfdtl_sl: str = Field(description="합병에 관한 사항(합병상대 회사(최근 사업연도 재무내용(원)(매출액)))")
    rbsnfdtl_nic: str = Field(description="합병에 관한 사항(합병상대 회사(최근 사업연도 재무내용(원)(당기순이익)))")
    eadtat_intn: str = Field(description="합병에 관한 사항(합병상대 회사(외부감사 여부(기관명)))")
    eadtat_op: str = Field(description="합병에 관한 사항(합병상대 회사(외부감사 여부(감사의견)))")
    dvmgnstk_ostk_cnt: str = Field(description="합병에 관한 사항(분할합병신주의 종류와 수(주)(보통주식))")
    dvmgnstk_cstk_cnt: str = Field(description="합병에 관한 사항(분할합병신주의 종류와 수(주)(종류주식))")
    nmgcmp_cmpnm: str = Field(description="합병에 관한 사항(합병신설 회사(회사명))")
    nmgcmp_cpt: str = Field(description="합병에 관한 사항(합병신설 회사(자본금(원)))")
    nmgcmp_mbsn: str = Field(description="합병에 관한 사항(합병신설 회사(주요사업))")
    nmgcmp_rlst_atn: str = Field(description="합병에 관한 사항(합병신설 회사(재상장신청 여부))")
    dvmg_rt: str = Field(description="분할합병비율")
    dvmg_rt_bs: str = Field(description="분할합병비율 산출근거")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    dvmgsc_dvmgctrd: str = Field(description="분할합병일정(분할합병계약일)")
    dvmgsc_shddstd: str = Field(description="분할합병일정(주주확정기준일)")
    dvmgsc_shclspd_bgd: str = Field(description="분할합병일정(주주명부 폐쇄기간(시작일))")
    dvmgsc_shclspd_edd: str = Field(description="분할합병일정(주주명부 폐쇄기간(종료일))")
    dvmgsc_dvmgop_rcpd_bgd: str = Field(description="분할합병일정(분할합병반대의사통지 접수기간(시작일))")
    dvmgsc_dvmgop_rcpd_edd: str = Field(description="분할합병일정(분할합병반대의사통지 접수기간(종료일))")
    dvmgsc_gmtsck_prd: str = Field(description="분할합병일정(주주총회예정일자)")
    dvmgsc_aprskh_expd_bgd: str = Field(description="분할합병일정(주식매수청구권 행사기간(시작일))")
    dvmgsc_aprskh_expd_edd: str = Field(description="분할합병일정(주식매수청구권 행사기간(종료일))")
    dvmgsc_cdobprpd_bgd: str = Field(description="분할합병일정(채권자 이의 제출기간(시작일))")
    dvmgsc_cdobprpd_edd: str = Field(description="분할합병일정(채권자 이의 제출기간(종료일))")
    dvmgsc_dvmgdt: str = Field(description="분할합병일정(분할합병기일)")
    dvmgsc_ergmd: str = Field(description="분할합병일정(종료보고 총회일)")
    dvmgsc_dvmgrgsprd: str = Field(description="분할합병일정(분할합병등기예정일)")
    bdlst_atn: str = Field(description="우회상장 해당 여부")
    otcpr_bdlst_sf_atn: str = Field(description="타법인의 우회상장 요건 충족여부")
    aprskh_exrq: str = Field(description="주식매수청구권에 관한 사항(행사요건)")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_ex_pc_mth_pd_pl: str = Field(description="주식매수청구권에 관한 사항(행사절차, 방법, 기간, 장소)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_lmt: str = Field(description="주식매수청구권에 관한 사항(주식매수청구권 제한 관련 내용)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")


class CompanyDivisionMergerDecision(BaseModel, DartHttpBody[CompanyDivisionMergerDecisionItem]):
    model_config = ConfigDict(title="회사분할합병 결정 응답")


class StockExchangeTransferDecisionItem(BaseModel):
    model_config = ConfigDict(title="주식교환·이전 결정 항목")

    rcept_no: str = Field(description="접수번호(14자리)")
    corp_cls: str = Field(description="법인구분 : Y(유가), K(코스닥), N(코넥스), E(기타)")
    corp_code: str = Field(description="공시대상회사의 고유번호(8자리)")
    corp_name: str = Field(description="공시대상회사명")
    extr_sen: str = Field(description="구분")
    extr_stn: str = Field(description="교환ㆍ이전 형태")
    extr_tgcmp_cmpnm: str = Field(description="교환ㆍ이전 대상법인(회사명)")
    extr_tgcmp_rp: str = Field(description="교환ㆍ이전 대상법인(대표자)")
    extr_tgcmp_mbsn: str = Field(description="교환ㆍ이전 대상법인(주요사업)")
    extr_tgcmp_rl_cmpn: str = Field(description="교환ㆍ이전 대상법인(회사와의 관계)")
    extr_tgcmp_tisstk_ostk: str = Field(description="교환ㆍ이전 대상법인(발행주식총수(주)(보통주식))")
    extr_tgcmp_tisstk_cstk: str = Field(description="교환ㆍ이전 대상법인(발행주식총수(주)(종류주식))")
    rbsnfdtl_tast: str = Field(description="교환ㆍ이전 대상법인(최근 사업연도 요약재무내용(원)(자산총계))")
    rbsnfdtl_tdbt: str = Field(description="교환ㆍ이전 대상법인(최근 사업연도 요약재무내용(원)(부채총계))")
    rbsnfdtl_teqt: str = Field(description="교환ㆍ이전 대상법인(최근 사업연도 요약재무내용(원)(자본총계))")
    rbsnfdtl_cpt: str = Field(description="교환ㆍ이전 대상법인(최근 사업연도 요약재무내용(원)(자본금))")
    extr_rt: str = Field(description="교환ㆍ이전 비율")
    extr_rt_bs: str = Field(description="교환ㆍ이전 비율 산출근거")
    exevl_atn: str = Field(description="외부평가에 관한 사항(외부평가 여부)")
    exevl_bs_rs: str = Field(description="외부평가에 관한 사항(근거 및 사유)")
    exevl_intn: str = Field(description="외부평가에 관한 사항(외부평가기관의 명칭)")
    exevl_pd: str = Field(description="외부평가에 관한 사항(외부평가 기간)")
    exevl_op: str = Field(description="외부평가에 관한 사항(외부평가 의견)")
    extr_pp: str = Field(description="교환ㆍ이전 목적")
    extrsc_extrctrd: str = Field(description="교환ㆍ이전일정(교환ㆍ이전계약일)")
    extrsc_shddstd: str = Field(description="교환ㆍ이전일정(주주확정기준일)")
    extrsc_shclspd_bgd: str = Field(description="교환ㆍ이전일정(주주명부 폐쇄기간(시작일))")
    extrsc_shclspd_edd: str = Field(description="교환ㆍ이전일정(주주명부 폐쇄기간(종료일))")
    extrsc_extrop_rcpd_bgd: str = Field(description="교환ㆍ이전일정(주식교환ㆍ이전 반대의사 통지접수기간(시작일))")
    extrsc_extrop_rcpd_edd: str = Field(description="교환ㆍ이전일정(주식교환ㆍ이전 반대의사 통지접수기간(종료일))")
    extrsc_gmtsck_prd: str = Field(description="교환ㆍ이전일정(주주총회 예정일자)")
    extrsc_aprskh_expd_bgd: str = Field(description="교환ㆍ이전일정(주식매수청구권 행사기간(시작일))")
    extrsc_aprskh_expd_edd: str = Field(description="교환           ㆍ이전일정(주식매수청구권 행사기간(종료일))")
    extrsc_osprpd_bgd: str = Field(description="교환ㆍ이전일정(구주권제출기간(시작일))")
    extrsc_osprpd_edd: str = Field(description="교환ㆍ이전일정(구주권제출기간(종료일))")
    extrsc_trspprpd: str | None = Field(
        default=None, description="교환ㆍ이전일정(매매거래정지예정기간) ① 2019년 12월 8일까지 사용됨"
    )
    extrsc_trspprpd_bgd: str = Field(description="교환ㆍ이전일정(매매거래정지예정기간(시작일))")
    extrsc_trspprpd_edd: str = Field(description="교환ㆍ이전일정(매매거래정지예정기간(종료일))")
    extrsc_extrdt: str = Field(description="교환ㆍ이전일정(교환ㆍ이전일자)")
    extrsc_nstkdlprd: str = Field(description="교환ㆍ이전일정(신주권교부예정일)")
    extrsc_nstklstprd: str = Field(description="교환ㆍ이전일정(신주의 상장예정일)")
    atextr_cpcmpnm: str = Field(description="교환ㆍ이전 후 완전모회사명")
    aprskh_plnprc: str = Field(description="주식매수청구권에 관한 사항(매수예정가격)")
    aprskh_pym_plpd_mth: str = Field(description="주식매수청구권에 관한 사항(지급예정시기, 지급방법)")
    aprskh_lmt: str = Field(description="주식매수청구권에 관한 사항(주식매수청구권 제한 관련 내용)")
    aprskh_ctref: str = Field(description="주식매수청구권에 관한 사항(계약에 미치는 효력)")
    bdlst_atn: str = Field(description="우회상장 해당 여부")
    otcpr_bdlst_sf_atn: str = Field(description="타법인의 우회상장 요건 충족 여부")
    bddd: str = Field(description="이사회결의일(결정일)")
    od_a_at_t: str = Field(description="사외이사참석여부(참석(명))")
    od_a_at_b: str = Field(description="사외이사참석여부(불참(명))")
    adt_a_atn: str = Field(description="감사(사외이사가 아닌 감사위원) 참석여부")
    popt_ctr_atn: str = Field(description="풋옵션 등 계약 체결여부")
    popt_ctr_cn: str = Field(description="계약내용")
    rs_sm_atn: str = Field(description="증권신고서 제출대상 여부")
    ex_sm_r: str = Field(description="제출을 면제받은 경우 그 사유")


class StockExchangeTransferDecision(BaseModel, DartHttpBody[StockExchangeTransferDecisionItem]):
    model_config = ConfigDict(title="주식교환·이전 결정 응답")


# ---------------------------------------------------------------------------
# 2026-11-04 (B-13): 아래는 엔드포인트와 맞지 않던 옛 클래스 이름이다. 삭제하지 않고
# DeprecationWarning 별칭으로 남긴다 — 외부 사용자 호환.
# ---------------------------------------------------------------------------


class TreasuryStockAcquisitionDisposalPlanItem(AssetTransferPutbackOptionItem):
    """``AssetTransferPutbackOptionItem`` 의 옛 이름. Deprecated, use ``AssetTransferPutbackOptionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "TreasuryStockAcquisitionDisposalPlanItem is deprecated; use AssetTransferPutbackOptionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class TreasuryStockAcquisitionDisposalPlan(BaseModel, DartHttpBody[TreasuryStockAcquisitionDisposalPlanItem]):
    """``AssetTransferPutbackOption`` 의 옛 이름. Deprecated, use ``AssetTransferPutbackOption`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "TreasuryStockAcquisitionDisposalPlan is deprecated; use AssetTransferPutbackOption instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class RealEstateDevelopmentItem(DefaultOccurrenceItem):
    """``DefaultOccurrenceItem`` 의 옛 이름. Deprecated, use ``DefaultOccurrenceItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "RealEstateDevelopmentItem is deprecated; use DefaultOccurrenceItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class RealEstateDevelopment(BaseModel, DartHttpBody[RealEstateDevelopmentItem]):
    """``DefaultOccurrence`` 의 옛 이름. Deprecated, use ``DefaultOccurrence`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "RealEstateDevelopment is deprecated; use DefaultOccurrence instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class BusinessLetterItem(BusinessSuspensionItem):
    """``BusinessSuspensionItem`` 의 옛 이름. Deprecated, use ``BusinessSuspensionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "BusinessLetterItem is deprecated; use BusinessSuspensionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class BusinessLetter(BaseModel, DartHttpBody[BusinessLetterItem]):
    """``BusinessSuspension`` 의 옛 이름. Deprecated, use ``BusinessSuspension`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "BusinessLetter is deprecated; use BusinessSuspension instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class SecuritiesGrantedDecisionItem(PaidInCapitalIncreaseDecisionItem):
    """``PaidInCapitalIncreaseDecisionItem`` 의 옛 이름. Deprecated, use ``PaidInCapitalIncreaseDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "SecuritiesGrantedDecisionItem is deprecated; use PaidInCapitalIncreaseDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class SecuritiesGrantedDecision(BaseModel, DartHttpBody[SecuritiesGrantedDecisionItem]):
    """``PaidInCapitalIncreaseDecision`` 의 옛 이름. Deprecated, use ``PaidInCapitalIncreaseDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "SecuritiesGrantedDecision is deprecated; use PaidInCapitalIncreaseDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class FreeSecuritiesDecisionItem(FreeCapitalIncreaseDecisionItem):
    """``FreeCapitalIncreaseDecisionItem`` 의 옛 이름. Deprecated, use ``FreeCapitalIncreaseDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "FreeSecuritiesDecisionItem is deprecated; use FreeCapitalIncreaseDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class FreeSecuritiesDecision(BaseModel, DartHttpBody[FreeSecuritiesDecisionItem]):
    """``FreeCapitalIncreaseDecision`` 의 옛 이름. Deprecated, use ``FreeCapitalIncreaseDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "FreeSecuritiesDecision is deprecated; use FreeCapitalIncreaseDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class PaidInCapitalReductionDecisionItem(PaidInAndFreeCapitalIncreaseDecisionItem):
    """``PaidInAndFreeCapitalIncreaseDecisionItem`` 의 옛 이름. Deprecated, use ``PaidInAndFreeCapitalIncreaseDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "PaidInCapitalReductionDecisionItem is deprecated; use PaidInAndFreeCapitalIncreaseDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class PaidInCapitalReductionDecision(BaseModel, DartHttpBody[PaidInCapitalReductionDecisionItem]):
    """``PaidInAndFreeCapitalIncreaseDecision`` 의 옛 이름. Deprecated, use ``PaidInAndFreeCapitalIncreaseDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "PaidInCapitalReductionDecision is deprecated; use PaidInAndFreeCapitalIncreaseDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class GovernmentBondManagerReplacementItem(CreditorBankManagementProcedureCommencementItem):
    """``CreditorBankManagementProcedureCommencementItem`` 의 옛 이름. Deprecated, use ``CreditorBankManagementProcedureCommencementItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "GovernmentBondManagerReplacementItem is deprecated; use CreditorBankManagementProcedureCommencementItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class GovernmentBondManagerReplacement(BaseModel, DartHttpBody[GovernmentBondManagerReplacementItem]):
    """``CreditorBankManagementProcedureCommencement`` 의 옛 이름. Deprecated, use ``CreditorBankManagementProcedureCommencement`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "GovernmentBondManagerReplacement is deprecated; use CreditorBankManagementProcedureCommencement instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class ProfitRevocationItem(LawsuitFilingItem):
    """``LawsuitFilingItem`` 의 옛 이름. Deprecated, use ``LawsuitFilingItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "ProfitRevocationItem is deprecated; use LawsuitFilingItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class ProfitRevocation(BaseModel, DartHttpBody[ProfitRevocationItem]):
    """``LawsuitFiling`` 의 옛 이름. Deprecated, use ``LawsuitFiling`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "ProfitRevocation is deprecated; use LawsuitFiling instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingResolutionItem(OverseasSecuritiesMarketListingDecisionItem):
    """``OverseasSecuritiesMarketListingDecisionItem`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketListingDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingResolutionItem is deprecated; use OverseasSecuritiesMarketListingDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingResolution(BaseModel, DartHttpBody[OverseasSecuritiesTradingResolutionItem]):
    """``OverseasSecuritiesMarketListingDecision`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketListingDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingResolution is deprecated; use OverseasSecuritiesMarketListingDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingDelistingResolutionItem(OverseasSecuritiesMarketDelistingDecisionItem):
    """``OverseasSecuritiesMarketDelistingDecisionItem`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketDelistingDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingDelistingResolutionItem is deprecated; use OverseasSecuritiesMarketDelistingDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingDelistingResolution(
    BaseModel, DartHttpBody[OverseasSecuritiesTradingDelistingResolutionItem]
):
    """``OverseasSecuritiesMarketDelistingDecision`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketDelistingDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingDelistingResolution is deprecated; use OverseasSecuritiesMarketDelistingDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingStatusDelistingItem(OverseasSecuritiesMarketDelistingStatusItem):
    """``OverseasSecuritiesMarketDelistingStatusItem`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketDelistingStatusItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingStatusDelistingItem is deprecated; use OverseasSecuritiesMarketDelistingStatusItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingStatusDelisting(BaseModel, DartHttpBody[OverseasSecuritiesTradingStatusDelistingItem]):
    """``OverseasSecuritiesMarketDelistingStatus`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketDelistingStatus`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingStatusDelisting is deprecated; use OverseasSecuritiesMarketDelistingStatus instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingStatusItem(OverseasSecuritiesMarketListingStatusItem):
    """``OverseasSecuritiesMarketListingStatusItem`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketListingStatusItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingStatusItem is deprecated; use OverseasSecuritiesMarketListingStatusItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class OverseasSecuritiesTradingStatus(BaseModel, DartHttpBody[OverseasSecuritiesTradingStatusItem]):
    """``OverseasSecuritiesMarketListingStatus`` 의 옛 이름. Deprecated, use ``OverseasSecuritiesMarketListingStatus`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "OverseasSecuritiesTradingStatus is deprecated; use OverseasSecuritiesMarketListingStatus instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class CorporateBondIssuanceDecisionItem(ExchangeableBondIssuanceDecisionItem):
    """``ExchangeableBondIssuanceDecisionItem`` 의 옛 이름. Deprecated, use ``ExchangeableBondIssuanceDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "CorporateBondIssuanceDecisionItem is deprecated; use ExchangeableBondIssuanceDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class CorporateBondIssuanceDecision(BaseModel, DartHttpBody[CorporateBondIssuanceDecisionItem]):
    """``ExchangeableBondIssuanceDecision`` 의 옛 이름. Deprecated, use ``ExchangeableBondIssuanceDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "CorporateBondIssuanceDecision is deprecated; use ExchangeableBondIssuanceDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class GovernmentBondManagerTransferTerminationItem(CreditorBankManagementProcedureTerminationItem):
    """``CreditorBankManagementProcedureTerminationItem`` 의 옛 이름. Deprecated, use ``CreditorBankManagementProcedureTerminationItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "GovernmentBondManagerTransferTerminationItem is deprecated; use CreditorBankManagementProcedureTerminationItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class GovernmentBondManagerTransferTermination(BaseModel, DartHttpBody[GovernmentBondManagerTransferTerminationItem]):
    """``CreditorBankManagementProcedureTermination`` 의 옛 이름. Deprecated, use ``CreditorBankManagementProcedureTermination`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "GovernmentBondManagerTransferTermination is deprecated; use CreditorBankManagementProcedureTermination instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class ReorganizationPlanApprovedRulingItem(WriteDownContingentCapitalSecuritiesIssuanceDecisionItem):
    """``WriteDownContingentCapitalSecuritiesIssuanceDecisionItem`` 의 옛 이름. Deprecated, use ``WriteDownContingentCapitalSecuritiesIssuanceDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "ReorganizationPlanApprovedRulingItem is deprecated; use WriteDownContingentCapitalSecuritiesIssuanceDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class ReorganizationPlanApprovedRuling(BaseModel, DartHttpBody[ReorganizationPlanApprovedRulingItem]):
    """``WriteDownContingentCapitalSecuritiesIssuanceDecision`` 의 옛 이름. Deprecated, use ``WriteDownContingentCapitalSecuritiesIssuanceDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "ReorganizationPlanApprovedRuling is deprecated; use WriteDownContingentCapitalSecuritiesIssuanceDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class BusinessPlanDecisionItem(BusinessAcquisitionDecisionItem):
    """``BusinessAcquisitionDecisionItem`` 의 옛 이름. Deprecated, use ``BusinessAcquisitionDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "BusinessPlanDecisionItem is deprecated; use BusinessAcquisitionDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class BusinessPlanDecision(BaseModel, DartHttpBody[BusinessPlanDecisionItem]):
    """``BusinessAcquisitionDecision`` 의 옛 이름. Deprecated, use ``BusinessAcquisitionDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "BusinessPlanDecision is deprecated; use BusinessAcquisitionDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class TangibleAssetPlanDecisionItem(TangibleAssetAcquisitionDecisionItem):
    """``TangibleAssetAcquisitionDecisionItem`` 의 옛 이름. Deprecated, use ``TangibleAssetAcquisitionDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "TangibleAssetPlanDecisionItem is deprecated; use TangibleAssetAcquisitionDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class TangibleAssetPlanDecision(BaseModel, DartHttpBody[TangibleAssetPlanDecisionItem]):
    """``TangibleAssetAcquisitionDecision`` 의 옛 이름. Deprecated, use ``TangibleAssetAcquisitionDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "TangibleAssetPlanDecision is deprecated; use TangibleAssetAcquisitionDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class RetirementStockInvestmentPlanDecisionItem(OtherCorporationSecuritiesAcquisitionDecisionItem):
    """``OtherCorporationSecuritiesAcquisitionDecisionItem`` 의 옛 이름. Deprecated, use ``OtherCorporationSecuritiesAcquisitionDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "RetirementStockInvestmentPlanDecisionItem is deprecated; use OtherCorporationSecuritiesAcquisitionDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class RetirementStockInvestmentPlanDecision(BaseModel, DartHttpBody[RetirementStockInvestmentPlanDecisionItem]):
    """``OtherCorporationSecuritiesAcquisitionDecision`` 의 옛 이름. Deprecated, use ``OtherCorporationSecuritiesAcquisitionDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "RetirementStockInvestmentPlanDecision is deprecated; use OtherCorporationSecuritiesAcquisitionDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class RetirementStockInvestmentTransferDecisionItem(OtherCorporationSecuritiesTransferDecisionItem):
    """``OtherCorporationSecuritiesTransferDecisionItem`` 의 옛 이름. Deprecated, use ``OtherCorporationSecuritiesTransferDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "RetirementStockInvestmentTransferDecisionItem is deprecated; use OtherCorporationSecuritiesTransferDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class RetirementStockInvestmentTransferDecision(BaseModel, DartHttpBody[RetirementStockInvestmentTransferDecisionItem]):
    """``OtherCorporationSecuritiesTransferDecision`` 의 옛 이름. Deprecated, use ``OtherCorporationSecuritiesTransferDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "RetirementStockInvestmentTransferDecision is deprecated; use OtherCorporationSecuritiesTransferDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class StockRelatedBondPlanDecisionItem(StockRelatedBondAcquisitionDecisionItem):
    """``StockRelatedBondAcquisitionDecisionItem`` 의 옛 이름. Deprecated, use ``StockRelatedBondAcquisitionDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "StockRelatedBondPlanDecisionItem is deprecated; use StockRelatedBondAcquisitionDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class StockRelatedBondPlanDecision(BaseModel, DartHttpBody[StockRelatedBondPlanDecisionItem]):
    """``StockRelatedBondAcquisitionDecision`` 의 옛 이름. Deprecated, use ``StockRelatedBondAcquisitionDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "StockRelatedBondPlanDecision is deprecated; use StockRelatedBondAcquisitionDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class CorporateLawDecisionItem(CompanyMergerDecisionItem):
    """``CompanyMergerDecisionItem`` 의 옛 이름. Deprecated, use ``CompanyMergerDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "CorporateLawDecisionItem is deprecated; use CompanyMergerDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class CorporateLawDecision(BaseModel, DartHttpBody[CorporateLawDecisionItem]):
    """``CompanyMergerDecision`` 의 옛 이름. Deprecated, use ``CompanyMergerDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "CorporateLawDecision is deprecated; use CompanyMergerDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class CorporateLawMethodDecisionItem(CompanyDivisionMergerDecisionItem):
    """``CompanyDivisionMergerDecisionItem`` 의 옛 이름. Deprecated, use ``CompanyDivisionMergerDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "CorporateLawMethodDecisionItem is deprecated; use CompanyDivisionMergerDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class CorporateLawMethodDecision(BaseModel, DartHttpBody[CorporateLawMethodDecisionItem]):
    """``CompanyDivisionMergerDecision`` 의 옛 이름. Deprecated, use ``CompanyDivisionMergerDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "CorporateLawMethodDecision is deprecated; use CompanyDivisionMergerDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class StockTradingOtherDecisionItem(StockExchangeTransferDecisionItem):
    """``StockExchangeTransferDecisionItem`` 의 옛 이름. Deprecated, use ``StockExchangeTransferDecisionItem`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "StockTradingOtherDecisionItem is deprecated; use StockExchangeTransferDecisionItem instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)


class StockTradingOtherDecision(BaseModel, DartHttpBody[StockTradingOtherDecisionItem]):
    """``StockExchangeTransferDecision`` 의 옛 이름. Deprecated, use ``StockExchangeTransferDecision`` instead."""

    def __init__(self, /, **data):
        warnings.warn(
            "StockTradingOtherDecision is deprecated; use StockExchangeTransferDecision instead (2026-11-04).",
            DeprecationWarning,
            stacklevel=2,
        )
        super().__init__(**data)
