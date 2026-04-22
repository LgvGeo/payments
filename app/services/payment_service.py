from typing import Annotated, Any
from uuid import UUID

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.payment_models import Payment
from app.db.session import DBSessionDep
from app.repositories.payment_repository import PaymentsRepository
from app.schemas.payment_schemas import PaymentCreateRequest
from app.services.event_service import EventService


class PaymentService:
    """Service for processing payments"""

    def __init__(self, session: AsyncSession):
        self._session = session
        self._payments_repository: PaymentsRepository = PaymentsRepository(session)
        self._event_service: EventService = EventService(session)

    async def get(self, id_: UUID) -> Payment | None:
        return await self._payments_repository.get(id_)

    async def update(self, id_: UUID, values: dict):
        await self._payments_repository.update(id_, values)

    async def create(
        self,
        idempotency_key: str,
        payment_create: PaymentCreateRequest,
        correlation_id: UUID | None = None,
    ) -> Payment:
        payment: Payment = Payment(
            idempotency_key=idempotency_key, **payment_create.model_dump()
        )
        payment = await self._payments_repository.add(payment)
        payload: dict[str, Any] = {}
        payload["webhook_url"] = payment.webhook_url
        payload["amount"] = str(payment.amount)
        payload["currency"] = payment.currency
        payload["idempotency_key"] = payment.idempotency_key
        payload["payment_id"] = str(payment.id)
        await self._event_service.create_event(
            payment_id=payment.id,
            idempotency_key=payment.idempotency_key,
            correlation_id=correlation_id,
            payload=payload,
            event_type="payment created",
        )
        return payment

    async def commit(self):
        await self._session.commit()


async def payment_service_dep(session: DBSessionDep) -> PaymentService:
    return PaymentService(session)


PaymentServiceDep = Annotated[PaymentService, Depends(payment_service_dep)]
