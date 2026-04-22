from uuid import UUID

from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models.payment_models import Payment


class PaymentsRepository:
    """
    Class for processing payments on database side
    """

    def __init__(self, session: AsyncSession):
        self._session: AsyncSession = session

    async def get(self, id_: UUID) -> Payment | None:
        return await self._session.get(Payment, id_)

    async def add(self, entity: Payment) -> Payment:
        self._session.add(entity)
        await self._session.flush()
        return entity

    async def update(self, id_: UUID, values: dict):
        stmt = (
            update(Payment)
            .where(Payment.id == id_)
            .values(values)
            .returning(Payment.id)
        )
        result = await self._session.execute(stmt)
        return result.scalar_one()
