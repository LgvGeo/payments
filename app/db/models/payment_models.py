from datetime import datetime
from decimal import Decimal
from uuid import UUID

from sqlalchemy import (
    JSON,
    Boolean,
    CheckConstraint,
    DateTime,
    Index,
    Numeric,
    String,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.common.utils import generate_uuid, utc_now
from app.db.base import Base


class Payment(Base):
    __tablename__ = "payment"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=generate_uuid)
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 3), nullable=False)
    currency: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(1024), nullable=True)
    meta: Mapped[dict] = mapped_column(JSON, nullable=True)
    status: Mapped[str] = mapped_column(String(255), nullable=False, default="pending")
    idempotency_key: Mapped[str] = mapped_column(String(255), nullable=False)
    webhook_url: Mapped[str] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=utc_now, nullable=False
    )
    modified_at: Mapped[datetime] = mapped_column(
        DateTime, default=utc_now, nullable=False, onupdate=utc_now
    )
    # True if webhook notification was send successfully
    noitification_success: Mapped[bool] = mapped_column(Boolean, nullable=True)

    __table_args__ = (
        CheckConstraint("amount > 0", name="ck_payment_amount_positive"),
        UniqueConstraint("idempotency_key", name="uq_payment_idempotency_key"),
    )


class OutboxEvent(Base):
    __tablename__ = "event_outbox"
    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=generate_uuid)
    payment_id: Mapped[UUID] = mapped_column(Uuid, nullable=False)
    idempotency_key: Mapped[str] = mapped_column(String(255), nullable=False)
    correlation_id: Mapped[UUID] = mapped_column(Uuid, nullable=True)
    event_type: Mapped[str] = mapped_column(String(100), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=utc_now, nullable=False
    )

    __table_args__ = (
        UniqueConstraint("idempotency_key", name="uq_outbox_event_idempotency_key"),
        UniqueConstraint("payment_id", name="uq_outbox_event_payment_id"),
        Index("ix_outbox_event_created_at", "created_at"),
    )
