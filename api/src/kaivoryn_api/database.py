"""Database connectivity: engine, session factory, and FastAPI dependency.

This module is the single place where the application opens a connection
to Postgres. Everything else in the codebase imports from here.

Key design decisions:

- One `AsyncEngine` per process (created at import time, disposed at shutdown).
  It owns a connection pool; do NOT recreate it per request.

- One `AsyncSession` per request, provided by the `get_session` dependency.
  The session lifecycle is bound to the request: it's opened on enter,
  rolled back on exception, and closed on exit.

- A declarative `Base` class for ORM models. All models inherit from it,
  and `Base.metadata` knows about every table.
"""

from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from kaivoryn_api.config import settings


class Base(DeclarativeBase):
    """Declarative base class for ORM models.

    Every ORM model in this project inherits from `Base`. SQLAlchemy uses
    `Base.metadata` to track the full schema, which migration tools
    (Alembic, coming soon) will read to generate migration scripts.
    """


# --- Engine -----------------------------------------------------------------
# The engine is created at module import time and lives for the process
# lifetime. It owns the connection pool. Tune pool_size / max_overflow when
# the app sees real load; defaults are fine for development.

engine: AsyncEngine = create_async_engine(
    settings.database_url,
    echo=settings.debug,        # log every SQL statement when DEBUG=true
    pool_pre_ping=True,         # check connection liveness before handing out
    pool_size=5,                # connections kept idle in the pool
    max_overflow=10,            # additional connections allowed under burst
)


# --- Session factory --------------------------------------------------------
# Bound to the engine above. Calling `SessionLocal()` returns a fresh
# AsyncSession that uses a connection from the pool.

SessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,     # keep loaded attributes usable after commit
    autoflush=False,            # we control when SQL is sent to the DB
)


# --- FastAPI dependency -----------------------------------------------------
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Yield a database session scoped to a single request.

    Used as a FastAPI dependency:

        @router.get("/example")
        async def example(session: AsyncSession = Depends(get_session)):
            ...

    The session is committed on successful return, rolled back on exception,
    and always closed at the end. This makes the transaction lifecycle
    automatic from the endpoint's perspective.
    """
    async with SessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        # `async with` handles closing automatically.