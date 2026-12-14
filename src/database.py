from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.config import settings

engine_admin = create_async_engine(settings.db_admin.db_url)
engine_competition = create_async_engine(settings.db_competition.db_url)

session_admin_factory = async_sessionmaker(
    engine_admin, class_=AsyncSession, expire_on_commit=False
)
session_competition_factory = async_sessionmaker(
    engine_competition, class_=AsyncSession, expire_on_commit=False
)
