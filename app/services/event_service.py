from typing import Sequence
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.payment_models import OutboxEvent
from app.repositories.event_repository import EventRepository


class EventService:
    """Service for processing events for transactional outbox pattern"""

    def __init__(self, session: AsyncSession):
        self._session = session
        self._event_repository: EventRepository = EventRepository(session)

    async def get_events(self):
        return await self._event_repository.list()

    async def create_event(
        self,
        *,
        payment_id: UUID,
        idempotency_key: str,
        correlation_id: UUID | None = None,
        event_type: str,
        payload: dict,
    ) -> OutboxEvent:
        event: OutboxEvent = OutboxEvent(
            payment_id=payment_id,
            idempotency_key=idempotency_key,
            correlation_id=correlation_id,
            event_type=event_type,
            payload=payload,
        )
        return await self._event_repository.create(event)

    async def drop_events(self, events: Sequence[OutboxEvent]) -> int:
        return await self._event_repository.delete(events)

    async def commit(self):
        await self._session.commit()
