from decimal import Decimal
from uuid import UUID

from pydantic import Field, HttpUrl, field_serializer

from app.schemas.base import Schema


class ConsumerMessageBody(Schema):
    amount: Decimal
    currency: str = Field(max_length=255)
    webhook_url: HttpUrl | None = None
    idempotency_key: str
    payment_id: UUID

    @field_serializer("webhook_url")
    def serialize_webhook_url(self, value: HttpUrl | None):
        if value is None:
            return value
        return str(value)
