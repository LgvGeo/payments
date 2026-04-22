from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.payment_models import OutboxEvent


class EventRepository:
    """
    class for processing events on databse side
    """

    def __init__(self, session: AsyncSession):
        self._session: AsyncSession = session

    async def create(self, entity: OutboxEvent) -> OutboxEvent:
        self._session.add(entity)
        await self._session.flush()
        return entity

    async def list(self, limit: int = 100) -> Sequence[OutboxEvent]:
        stmt = select(OutboxEvent).order_by(OutboxEvent.created_at).limit(limit)
        res = (await self._session.execute(stmt)).scalars().all()
        return res

    async def delete(self, events: Sequence[OutboxEvent]) -> int:
        for event in events:
            await self._session.delete(event)
        cnt_deleted = len(self._session.deleted)
        await self._session.flush()
        return cnt_deleted
