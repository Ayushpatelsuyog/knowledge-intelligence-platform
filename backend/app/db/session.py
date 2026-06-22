"""
FILE: backend/app/db/session.py
PURPOSE: Async SQLAlchemy engine and session factory for AKIP backend.
PRD SECTION: Section 6.1 (Project Structure), Section 7.1 (ORM Base & Mixins)

WHAT TO BUILD:
- `engine`: async engine from `create_async_engine(settings.DATABASE_URL, ...)`.
  - `echo=settings.DEBUG`
  - `future=True`
  - `pool_pre_ping=True` (verify connections before use)
- `AsyncSessionLocal`: sessionmaker bound to engine with `class_=AsyncSession`, `expire_on_commit=False`, `autoflush=False`, `autocommit=False`.
- `get_db() -> AsyncSession`: async generator for dependency injection that yields a session and closes it in a `finally` block.

KEY REQUIREMENTS:
- DATABASE_URL must be async-compatible (e.g., `mysql+aiomysql://...`).
- `expire_on_commit=False` is required for async patterns to avoid detached instance errors.
- Sessions must be explicitly closed to prevent connection leaks.

DATA MODELS / SCHEMAS: None directly.

DEPENDENCIES:
- sqlalchemy.ext.asyncio (AsyncSession, create_async_engine)
- sqlalchemy.orm (sessionmaker)
- app.config.settings

ACCEPTANCE CRITERIA:
- [ ] `engine` created with `pool_pre_ping=True` and `echo=settings.DEBUG`.
- [ ] `AsyncSessionLocal` configured with `expire_on_commit=False`.
- [ ] `get_db` yields an AsyncSession.
- [ ] `get_db` closes the session in `finally` regardless of exceptions.
- [ ] Module can be imported without errors (no DB connection attempted on import).

TODO: Replace all stub code below with full working implementation.
"""

"""Database engine and session management."""

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

# Create async engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True,
    pool_pre_ping=True,
)

# Async session factory
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)


async def get_db() -> AsyncSession:
    """Yield an async database session for dependency injection.

    Yields:
        AsyncSession: SQLAlchemy async session.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
