"""DART 통합 테스트가 같이 쓰는 클라이언트."""

import os
from pathlib import Path

import dotenv
import pytest

from cluefin_openapi.dart._client import Client


@pytest.fixture(scope="session")
def client() -> Client:
    """세션 하나에 클라이언트 하나 — 호출 간격은 클라이언트 rate limiter 가 전체 테스트에 걸쳐 지킨다."""
    dotenv.load_dotenv(dotenv_path=Path(__file__).resolve().parents[4] / ".env.test")
    return Client(auth_key=os.getenv("DART_AUTH_KEY", ""))
