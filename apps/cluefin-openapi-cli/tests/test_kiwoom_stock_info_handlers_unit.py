from __future__ import annotations

import pytest

from cluefin_openapi_cli.handlers.kiwoom import domestic_stock_info as handlers

from ._handler_fakes import assert_all_handlers_broker, assert_calls_client_once


@pytest.mark.parametrize("handler", handlers._ALL_HANDLERS, ids=lambda h: h._rpc_schema.name)
def test_handler_calls_underlying_client(handler) -> None:
    assert_calls_client_once(handler)


def test_kiwoom_stock_info_handlers_broker() -> None:
    assert_all_handlers_broker(handlers._ALL_HANDLERS, "kiwoom")
