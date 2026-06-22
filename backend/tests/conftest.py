"""
FILE: backend/tests/conftest.py
PURPOSE: Shared pytest fixtures for the entire test suite. Provides test database, HTTP client, and auth fixtures.
PRD SECTION: Section 6.1 (Project Structure - tests/conftest.py), Section 16 (Acceptance Criteria)

WHAT TO BUILD:
- event_loop fixture: Scoped session event loop for async tests.
- db_engine fixture: Create an in-memory SQLite+aiosqlite engine, run migrations, tear down after session.
- db_session fixture: Fresh async session per test with automatic rollback.
- client fixture: httpx AsyncClient wired to the FastAPI app with get_db dependency overridden to db_session.
- auth_headers fixture: Generate valid JWT Bearer headers for authenticated test requests.
- tenant_context fixture: Create a test tenant and inject tenant_id into requests.

KEY REQUIREMENTS:
- Use pytest-asyncio for async fixtures.
- Database must be fully isolated per test (rollback or recreate).
- Override app.dependencies.get_db so API routes use the test session.
- JWT tokens for auth fixture must use the test SECRET_KEY.

DEPENDENCIES:
- pytest, pytest-asyncio, httpx.AsyncClient
- sqlalchemy.ext.asyncio.create_async_engine, AsyncSession
- app.db.base.Base, app.main.create_app, app.config.Settings

ACCEPTANCE CRITERIA:
- [ ] All fixtures are importable and work with async test functions.
- [ ] db_session rolls back after each test (no data leakage).
- [ ] client fixture can make requests to any API v1 endpoint.
- [ ] auth_headers produces tokens accepted by require_auth dependency.
- [ ] No real external services are contacted during tests.

TODO: Complete get_db override in client fixture. Generate real JWTs in auth_headers fixture.
"""

import asyncio
from typing import AsyncGenerator, Generator

import pytest
import pytest_asyncio
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.main import create_app

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def event_loop() -> Generator[asyncio.AbstractEventLoop, None, None]:
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest_asyncio.fixture(scope="session")
async def db_engine() -> AsyncGenerator:
    """Create a test database engine."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False, future=True)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest_asyncio.fixture
async def db_session(db_engine) -> AsyncGenerator[AsyncSession, None]:
    """Create a fresh database session for each test."""
    async_session = sessionmaker(db_engine, class_=AsyncSession, expire_on_commit=False)
    async with async_session() as session:
        yield session
        await session.rollback()


@pytest_asyncio.fixture
async def client(db_session: AsyncSession) -> AsyncGenerator[AsyncClient, None]:
    """Create an HTTP test client with overridden dependencies.

    TODO: Override get_db dependency to use db_session.
    """
    app = create_app()
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def auth_headers() -> dict:
    """Return example authorization headers for authenticated requests.

    TODO: Generate valid JWT for test user.
    """
    return {"Authorization": "Bearer test-token"}
