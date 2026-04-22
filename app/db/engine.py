from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncEngine, create_async_engine

from app.common import settings

engine: AsyncEngine = create_async_engine(
    "postgresql+psycopg://",
    connect_args={
        "host": settings.DB_HOST,
        "port": settings.DB_PORT,
        "dbname": settings.DB_NAME,
        "user": settings.DB_USER,
        "password": settings.DB_PASS,
        "options": f"-c search_path={settings.DB_SCHEMA}",
    },
    pool_size=settings.DB_POOL_SIZE,
    max_overflow=settings.DB_MAX_OVERFLOW,
    pool_timeout=settings.DB_POOL_TIMEOUT,
    echo=settings.DB_ECHO,
)


async def connection_dep() -> AsyncIterator[AsyncConnection]:
    async with engine.connect() as connection:
        yield connection


DBConnectionDep = Annotated[AsyncConnection, Depends(connection_dep)]
