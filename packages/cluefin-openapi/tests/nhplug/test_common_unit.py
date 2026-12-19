"""Unit tests for NH PLUG common APIs (account list, websocket session close, 국내·해외 통합 손익)."""

import json

import pytest
import requests
import requests_mock

from cluefin_openapi.nhplug._exceptions import (
    NHPlugAPIError,
    NHPlugAuthenticationError,
    NHPlugNetworkError,
    NHPlugRateLimitError,
    NHPlugServerError,
    NHPlugTimeoutError,
)
from cluefin_openapi.nhplug._http_client import HttpClient

from ._unit_helpers import make_client

BASE_PROD = "https://api.nhplug.com:8443"
BASE_DEV = "https://moapi.nhplug.com:8443"

ACCTINFO_BODY = {
    "rsp_cd": "00000",
    "rsp_msg": "조회가 완료되었습니다.",
    "cust_no": "100805701",
    "Output_0": [
        {"acct_no": "20101036881", "acct_type": "01"},
        {"acct_no": "50051036881", "acct_type": "03"},
    ],
}


@pytest.fixture
def client() -> HttpClient:
    return make_client("prod")


class TestHttpClient:
    def test_base_url_by_env(self, client):
        assert client.base_url == BASE_PROD
        dev = HttpClient(token="t", app_key="k", secret_key="s", env="dev")
        assert dev.base_url == BASE_DEV

    def test_post_wraps_input_envelope_and_auth_headers(self, client):
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", json=ACCTINFO_BODY)
            client.post("/n2/acctinfo", body={"foo": "bar"})

        request = m.request_history[0]
        assert json.loads(request.text) == {"Input_0": {"foo": "bar"}}
        assert request.headers["Authorization"] == "Bearer TOKEN"
        assert request.headers["x-client-id"] == "test-app-key"
        assert request.headers["x-client-secret"] == "test-secret"

    def test_post_sends_cts_headers(self, client):
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", json=ACCTINFO_BODY)
            client.post("/n2/acctinfo", cts="NEXT-KEY")

        request = m.request_history[0]
        assert request.headers["cts"] == "NEXT-KEY"
        assert request.headers["cts_flag"] == "Y"

    def test_post_maps_401_to_authentication_error(self, client):
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", status_code=401, json={})
            with pytest.raises(NHPlugAuthenticationError):
                client.post("/n2/acctinfo")

    def test_post_retries_429_then_raises(self):
        # AGENTS.md: 429 는 같은 토큰으로 재시도해야 한다 — 재발급은 보안 알림을 유발한다.
        client = HttpClient(token="t", app_key="k", secret_key="s", env="prod", max_retries=1)
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", status_code=429, json={})
            with pytest.raises(NHPlugRateLimitError):
                client.post("/n2/acctinfo")

        # initial attempt + 1 retry
        assert m.call_count == 2
        auth_headers = {request.headers["Authorization"] for request in m.request_history}
        assert auth_headers == {"Bearer t"}
        requested_paths = {request.path for request in m.request_history}
        assert "/oauth2/token" not in requested_paths

    def test_post_retries_5xx_then_succeeds(self, monkeypatch):
        # 다른 브로커 클라이언트와 같은 규칙: 5xx 는 max_retries 만큼 다시 보낸다.
        monkeypatch.setattr("cluefin_openapi._http_base.time.sleep", lambda _seconds: None)
        client = HttpClient(token="t", app_key="k", secret_key="s", env="prod", max_retries=2)
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", [{"status_code": 500, "json": {}}, {"json": ACCTINFO_BODY}])
            response = client.post("/n2/acctinfo")

        assert response.status_code == 200
        assert m.call_count == 2

    def test_post_retries_5xx_then_raises_server_error(self, monkeypatch):
        monkeypatch.setattr("cluefin_openapi._http_base.time.sleep", lambda _seconds: None)
        client = HttpClient(token="t", app_key="k", secret_key="s", env="prod", max_retries=1)
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", status_code=503, json={})
            with pytest.raises(NHPlugServerError):
                client.post("/n2/acctinfo")

        assert m.call_count == 2

    @pytest.mark.parametrize(
        ("raised", "expected"),
        [
            (requests.exceptions.Timeout, NHPlugTimeoutError),
            (requests.exceptions.ConnectionError, NHPlugNetworkError),
        ],
    )
    def test_post_retries_timeout_and_connection_error(self, monkeypatch, raised, expected):
        monkeypatch.setattr("cluefin_openapi._http_base.time.sleep", lambda _seconds: None)
        client = HttpClient(token="t", app_key="k", secret_key="s", env="prod", max_retries=1)
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", exc=raised)
            with pytest.raises(expected):
                client.post("/n2/acctinfo")

        assert m.call_count == 2
        assert {request.headers["Authorization"] for request in m.request_history} == {"Bearer t"}

    def test_post_does_not_retry_4xx(self, client):
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", status_code=400, json={})
            with pytest.raises(NHPlugAPIError):
                client.post("/n2/acctinfo")

        assert m.call_count == 1


class TestGetAccountList:
    def test_parses_accounts(self, client):
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", json=ACCTINFO_BODY, headers={"cts_flag": "N"})
            response = client.common.get_account_list()

        assert response.body.cust_no == "100805701"
        assert len(response.body.output_0) == 2
        assert response.body.output_0[0].acct_no == "20101036881"
        assert response.body.output_0[1].acct_type == "03"
        assert response.header.cts_flag == "N"

    def test_parses_body_without_envelope_fields(self, client):
        # 응답 예시에는 rsp_cd 없이 Output_0 만 오는 경우가 있다.
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", json={"Output_0": [{"acct_no": "1", "acct_type": "01"}]})
            response = client.common.get_account_list()

        assert response.body.rsp_cd is None
        assert response.body.output_0[0].acct_no == "1"

    def test_raises_on_failing_rsp_cd(self, client):
        with requests_mock.Mocker() as m:
            m.post(f"{BASE_PROD}/n2/acctinfo", json={"rsp_cd": "40310", "rsp_msg": "권한이 없습니다."})
            with pytest.raises(NHPlugAPIError, match="40310"):
                client.common.get_account_list()


class TestCloseWebsocketSession:
    def test_parses_response(self, client):
        with requests_mock.Mocker() as m:
            m.post(
                f"{BASE_PROD}/websocket/close/session",
                json={"rsp_cd": "00000", "rsp_msg": "정상처리 되었습니다."},
            )
            response = client.common.close_websocket_session()

        assert response.body.rsp_cd == "00000"
        assert json.loads(m.request_history[0].text) == {"Input_0": {}}


PERIOD_PNL_URL = f"{BASE_PROD}/common/inquiry/v1/periodPnl"
TRADING_PNL_URL = f"{BASE_PROD}/common/inquiry/v1/tradingPnl"
PERIOD_PNL_DETAIL_URL = f"{BASE_PROD}/common/inquiry/v1/periodPnlDetail"

# 통합 손익 API 는 Output_0=목록, Output_1=합계 (기존 dailyPnl·periodPnl 과 반대). 제비용은 sdr_xps1 로 온다
# (운영 2026-12-19).
PERIOD_PNL_BODY = {
    "rsp_cd": "00166",
    "rsp_msg": "조회가 완료되었습니다.",
    "Output_0": [
        {
            "orr_dt": "20260727",
            "fc_sec_trd_nat_cd_nm": "국내",
            "cur_cd": "KRW",
            "byn_dcp_cns_qty": 1.0,
            "byn_uit_pr": 71000.0,
            "byn_dcp_cns_amt": 71000.0,
            "byn_xns_amt": 10.0,
            "byn_xcl_amt": 71010.0,
            "sll_dcp_cns_qty": 0.0,
            "sll_uit_pr": 0.0,
            "sll_dcp_cns_amt": 0.0,
            "sll_xns_amt": 0.0,
            "sll_xcl_amt": 0.0,
            "sby_pls_amt": 0.0,
            "sby_pls_rt": 0.0,
            "sdr_xps1": 10.0,
            "rzt_pls_amt": -10.0,
            "rzt_pls_pft_rt": -0.01,
        }
    ],
    "Output_1": {
        "dcp_byn_qty": 1.0,
        "fc_byn_amt_sum": 71000.0,
        "dcp_sll_qty": 0.0,
        "fc_sll_amt_sum": 0.0,
        "fc_sby_pls_sum": 0.0,
        "fc_sby_pft_rt": 0.0,
        "fc_sdr_xps_sum": 10.0,
        "fc_rzt_pls_sum": -10.0,
        "fc_rzt_pft_rt": -0.01,
    },
}

TRADING_PNL_BODY = {
    "rsp_cd": "00166",
    "rsp_msg": "조회가 완료되었습니다.",
    "Output_0": [
        {
            "iem_cd": "005930",
            "iem_nm": "삼성전자",
            "fc_sec_trd_nat_cd_nm": "국내",
            "cur_cd": "KRW",
            "byn_dcp_cns_qty": 1.0,
            "byn_uit_pr": 71000.0,
            "byn_dcp_cns_amt": 71000.0,
            "byn_xns_amt": 10.0,
            "byn_xcl_amt": 71010.0,
            "sll_dcp_cns_qty": 0.0,
            "sll_uit_pr": 0.0,
            "sll_dcp_cns_amt": 0.0,
            "sll_xns_amt": 0.0,
            "sll_xcl_amt": 0.0,
            "sby_pls_amt": 0.0,
            "sby_pls_rt": 0.0,
            "sdr_xps1": 10.0,
            "rzt_pls_amt": -10.0,
            "rzt_pls_pft_rt": -0.01,
        }
    ],
    "Output_1": {
        "dcp_byn_qty": 1.0,
        "fc_byn_amt_sum": 71000.0,
        "dcp_sll_qty": 0.0,
        "fc_sll_amt_sum": 0.0,
        "fc_sby_pls_sum": 0.0,
        "fc_sby_pft_rt": 0.0,
        "fc_sdr_xps_sum": 10.0,
        "fc_rzt_pls_sum": -10.0,
        "fc_rzt_pft_rt": -0.01,
    },
}

PERIOD_PNL_DETAIL_BODY = {
    "rsp_cd": "00166",
    "rsp_msg": "조회가 완료되었습니다.",
    "Output_0": [
        {
            "iem_cd": "005930",
            "iem_nm": "삼성전자",
            "sby_dit_cd": "",
            "sby_dit_cd_nm": "매수",
            "dcp_cns_qty": 1.0,
            "sby_uit_pr": 71000.0,
            "fc_sby_cns_amt": 71000.0,
            "fc_sby_fee": 10.0,
            "fc_sby_trd_tax": 0.0,
            "lon_int_fc_tsl_amt": 0.0,
            "sdr_xps1": 10.0,
            "sby_pls_amt": 0.0,
            "sby_pls_rt": 0.0,
            "rzt_pls_amt": -10.0,
            "rzt_pls_pft_rt": -0.01,
            "fc_phs_amt": 71000.0,
            "fc_phs_fee": 10.0,
        }
    ],
}


class TestPeriodPnl:
    def test_sends_input_envelope_and_parses_output(self, client):
        with requests_mock.Mocker() as m:
            m.post(PERIOD_PNL_URL, json=PERIOD_PNL_BODY, headers={"cts_flag": "N"})
            response = client.common.period_pnl(
                act_no="20101036881",
                iqr_sta_dt="20260701",
                iqr_end_dt="20260731",
                bnc_tp_cd="0",
                dmt_ose_dit_cd="1",
                iqr_dit="1",
                fc_sec_trd_nat_cd="000",
            )

        # 선택 인자(iem_cd·cur_cd)는 값이 없으면 보내지 않는다.
        assert json.loads(m.request_history[0].text) == {
            "Input_0": {
                "act_no": "20101036881",
                "iqr_sta_dt": "20260701",
                "iqr_end_dt": "20260731",
                "bnc_tp_cd": "0",
                "dmt_ose_dit_cd": "1",
                "iqr_dit": "1",
                "fc_sec_trd_nat_cd": "000",
            }
        }
        row = response.body.output_0[0]
        assert row.orr_dt == "20260727"
        assert row.sdr_xps1 == 10.0
        assert response.body.output_1.fc_rzt_pls_sum == -10.0
        assert response.header.cts_flag == "N"

    def test_sends_optional_params_and_cts(self, client):
        with requests_mock.Mocker() as m:
            m.post(PERIOD_PNL_URL, json=PERIOD_PNL_BODY)
            client.common.period_pnl(
                act_no="20101036881",
                iqr_sta_dt="20260701",
                iqr_end_dt="20260731",
                bnc_tp_cd="0",
                dmt_ose_dit_cd="2",
                iqr_dit="2",
                fc_sec_trd_nat_cd="200",
                iem_cd="AAPL",
                cur_cd="USD",
                cts="NEXT-KEY",
            )

        request = m.request_history[0]
        body = json.loads(request.text)["Input_0"]
        assert (body["iem_cd"], body["cur_cd"]) == ("AAPL", "USD")
        assert request.headers["cts"] == "NEXT-KEY"


class TestTradingPnl:
    def test_sends_input_envelope_and_parses_output(self, client):
        with requests_mock.Mocker() as m:
            m.post(TRADING_PNL_URL, json=TRADING_PNL_BODY)
            response = client.common.trading_pnl(
                act_no="20101036881",
                iqr_sta_dt="20260701",
                iqr_end_dt="20260731",
                bnc_tp_cd="0",
                dmt_ose_dit_cd="0",
                iqr_dit="1",
                fc_sec_trd_nat_cd="000",
            )

        assert json.loads(m.request_history[0].text)["Input_0"]["dmt_ose_dit_cd"] == "0"
        row = response.body.output_0[0]
        assert (row.iem_cd, row.sdr_xps1) == ("005930", 10.0)
        assert response.body.output_1.dcp_byn_qty == 1.0


class TestPeriodPnlDetail:
    def test_sends_input_envelope_and_parses_output(self, client):
        with requests_mock.Mocker() as m:
            m.post(PERIOD_PNL_DETAIL_URL, json=PERIOD_PNL_DETAIL_BODY)
            response = client.common.period_pnl_detail(
                act_no="20101036881",
                bnc_tp_cd="0",
                iqr_dit="1",
                orr_dt="20260727",
                fc_sec_trd_nat_cd="000",
                cur_cd="KRW",
            )

        assert json.loads(m.request_history[0].text) == {
            "Input_0": {
                "act_no": "20101036881",
                "bnc_tp_cd": "0",
                "iqr_dit": "1",
                "orr_dt": "20260727",
                "fc_sec_trd_nat_cd": "000",
                "cur_cd": "KRW",
            }
        }
        row = response.body.output_0[0]
        assert (row.sby_dit_cd_nm, row.sdr_xps1, row.fc_phs_amt) == ("매수", 10.0, 71000.0)


@pytest.mark.parametrize(
    ("endpoint", "call"),
    [
        pytest.param(
            PERIOD_PNL_URL,
            lambda client: client.common.period_pnl(
                act_no="00000000000",
                iqr_sta_dt="20260701",
                iqr_end_dt="20260731",
                bnc_tp_cd="0",
                dmt_ose_dit_cd="0",
                iqr_dit="1",
                fc_sec_trd_nat_cd="000",
            ),
            id="period_pnl",
        ),
        pytest.param(
            TRADING_PNL_URL,
            lambda client: client.common.trading_pnl(
                act_no="00000000000",
                iqr_sta_dt="20260701",
                iqr_end_dt="20260731",
                bnc_tp_cd="0",
                dmt_ose_dit_cd="0",
                iqr_dit="1",
                fc_sec_trd_nat_cd="000",
            ),
            id="trading_pnl",
        ),
        pytest.param(
            PERIOD_PNL_DETAIL_URL,
            lambda client: client.common.period_pnl_detail(
                act_no="00000000000",
                bnc_tp_cd="0",
                iqr_dit="1",
                orr_dt="20260727",
                fc_sec_trd_nat_cd="000",
                cur_cd="KRW",
            ),
            id="period_pnl_detail",
        ),
    ],
)
def test_pnl_raises_on_failing_rsp_cd(client, endpoint, call):
    with requests_mock.Mocker() as m:
        m.post(endpoint, json={"rsp_cd": "IGW40018", "rsp_msg": "계좌정보가 존재하지 않습니다."})
        with pytest.raises(NHPlugAPIError, match="IGW40018"):
            call(client)
