"""
Contract test fixtures.

The `client` fixture performs a late import of `app.main.app`.
That module does not exist yet (Phase 3). Every test that uses `client`
will therefore ERROR with ModuleNotFoundError — the intended RED bar for TDD.
"""
import pytest
from starlette.testclient import TestClient


@pytest.fixture(scope="session")
def _app():
    """Late import so collection succeeds; fixture fails when invoked."""
    from app.main import app  # noqa: PLC0415 — intentional: app does not exist yet
    return app


@pytest.fixture
def client(_app):
    """Synchronous TestClient wrapping the ASGI app at /api/v1."""
    with TestClient(_app, raise_server_exceptions=True) as c:
        yield c


@pytest.fixture
def ctx():
    """Mutable dict for sharing state between steps within a scenario."""
    return {}
