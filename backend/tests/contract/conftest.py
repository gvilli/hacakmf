"""
Contract test fixtures.
"""
import asyncio

import pytest
from sqlalchemy import text
from starlette.testclient import TestClient


@pytest.fixture(scope="session")
def _app():
    from app.main import app  # noqa: PLC0415
    return app


@pytest.fixture(autouse=True)
def clean_db():
    """Truncate all tables before each test to ensure a clean state."""
    async def _truncate() -> None:
        from app.database import engine
        async with engine.begin() as conn:
            await conn.execute(text(
                "TRUNCATE orders, line_items, offers, dependency_rules, modules, product_families "
                "RESTART IDENTITY CASCADE"
            ))

    asyncio.run(_truncate())


@pytest.fixture
def client(_app):
    """Synchronous TestClient wrapping the ASGI app at /api/v1."""
    with TestClient(_app, raise_server_exceptions=True) as c:
        yield c


@pytest.fixture
def ctx():
    """Mutable dict for sharing state between steps within a scenario."""
    return {}
