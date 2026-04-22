from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.db import engine

Session: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=engine.engine, autoflush=False, expire_on_commit=False
)


async def session_dep() -> AsyncIterator[AsyncSession]:
    async with Session() as session:
        yield session


DBSessionDep = Annotated[AsyncSession, Depends(session_dep)]
