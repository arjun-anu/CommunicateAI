from collections.abc import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import get_settings
from app.db.base import Base

settings = get_settings()

engine = create_async_engine(settings.database_url, echo=(settings.app_env == "development"))

async_session_factory = async_sessionmaker(engine, expire_on_commit=False)


async def get_db() -> AsyncIterator[AsyncSession]:
    """FastAPI dependency: yields a session, closes it when the request ends."""
    async with async_session_factory() as session:
        yield session


async def init_models() -> None:
    """Dev-only bootstrap: creates tables from ORM metadata.

    This is a stand-in until Step 13, where we replace it with real
    Alembic migrations for anything beyond local development.
    """
    import app.models  # noqa: F401  (registers all models on Base.metadata)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
