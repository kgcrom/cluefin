import pytest

from cluefin_openapi.dart._client import Client
from cluefin_openapi.dart._model import DartStatusCode
from cluefin_openapi.dart._share_disclosure_comprehensive import ShareDisclosureComprehensive
from cluefin_openapi.dart._share_disclosure_comprehensive_types import (
    ExecutiveMajorShareholderOwnershipReport,
    ExecutiveMajorShareholderOwnershipReportItem,
    LargeHoldingReport,
    LargeHoldingReportItem,
)


@pytest.fixture(scope="module")
def service(client: Client) -> ShareDisclosureComprehensive:
    return ShareDisclosureComprehensive(client)


@pytest.mark.integration
def test_large_holding_report_with_different_corp_codes(service: ShareDisclosureComprehensive) -> None:
    corp_codes = ["00126380", "00164779"]

    for corp_code in corp_codes:
        response = service.large_holding_report(corp_code=corp_code)

        assert isinstance(response, LargeHoldingReport)
        assert response.result.status == DartStatusCode.SUCCESS

        assert response.result.list
        for item in response.result.list:
            assert isinstance(item, LargeHoldingReportItem)
            assert item.corp_code == corp_code
            assert item.rcept_no
            assert item.rcept_dt


@pytest.mark.integration
def test_executive_major_shareholder_ownership_report_with_different_corp_codes(
    service: ShareDisclosureComprehensive,
) -> None:
    corp_codes = ["00126380", "00164779"]

    for corp_code in corp_codes:
        response = service.executive_major_shareholder_ownership_report(corp_code=corp_code)

        assert isinstance(response, ExecutiveMajorShareholderOwnershipReport)
        assert response.result.status == DartStatusCode.SUCCESS

        assert response.result.list
        for item in response.result.list:
            assert isinstance(item, ExecutiveMajorShareholderOwnershipReportItem)
            assert item.corp_code == corp_code
            assert item.rcept_no
            assert item.rcept_dt
