import typing

import pytest

from cluefin_openapi.kis import _domestic_account as domestic_account_module
from cluefin_openapi.kis._domestic_account import BuyTradableOrderDivision, DomesticAccount, OrderDivision
from cluefin_openapi.kis._domestic_account_types import StockBalance, StockBalanceItem1, StockBalanceItem2

from ._case_runner import CASE_FIELDS, load_cases, run_case

DOMESTIC_ACCOUNT_CASES = load_cases("domestic_account_cases.json", relative_to=__file__)


@pytest.mark.parametrize(CASE_FIELDS, DOMESTIC_ACCOUNT_CASES)
def test_domestic_account_builds_request(
    monkeypatch,
    method_name,
    response_model_attr,
    endpoint,
    method,
    call_kwargs,
    expected_headers,
    expected_body,
    response_payload,
):
    run_case(
        module=domestic_account_module,
        wrapper_cls=DomesticAccount,
        monkeypatch=monkeypatch,
        method_name=method_name,
        response_model_attr=response_model_attr,
        endpoint=endpoint,
        method=method,
        call_kwargs=call_kwargs,
        expected_headers=expected_headers,
        expected_body=expected_body,
        response_payload=response_payload,
    )


def test_stock_balance_parses_real_response_model() -> None:
    """run_case 는 DummyResponseModel 로 검증해 실제 응답 모델은 한 번도 파싱되지 않는다.

    StockBalance 를 실제 모델로 검증해 output1/output2 파싱을 확인한다.
    """
    item1 = {field_name: "" for field_name in StockBalanceItem1.model_fields}
    item1["pdno"] = "005930"
    item1["prdt_name"] = "삼성전자"
    item1["hldg_qty"] = "10"
    item1["evlu_pfls_rt"] = "12.34"

    item2 = {field_name: "" for field_name in StockBalanceItem2.model_fields}
    item2["dnca_tot_amt"] = "1000000"
    item2["tot_evlu_amt"] = "5000000"

    payload = {
        "rt_cd": "0",
        "msg_cd": "MCA00000",
        "msg1": "정상처리 되었습니다.",
        "ctx_area_fk100": "",
        "ctx_area_nk100": "",
        "output1": [item1],
        "output2": [item2],
    }

    body = StockBalance.model_validate(payload)

    assert body.output1[0].pdno == "005930"
    assert body.output1[0].prdt_name == "삼성전자"
    assert body.output2[0].tot_evlu_amt == "5000000"


def test_order_division_covers_documented_codes() -> None:
    """포털 문서(2026-12-19)의 주문구분 코드가 타입에서 빠지지 않았는지 본다.

    27~29 는 NXT GTP, 41~47 은 KRX 애프터마켓 주문구분이다.
    """
    order_codes = set(typing.get_args(OrderDivision))
    assert {"27", "28", "29"} <= order_codes
    assert {str(code) for code in range(41, 48)} <= order_codes
    assert {"00", "01", "02", "22"} <= order_codes

    buy_tradable_codes = set(typing.get_args(BuyTradableOrderDivision))
    assert {"08", "09", "10", "51", "52", "62", "63", "67", "69", "72", "77", "79", "80"} <= buy_tradable_codes
