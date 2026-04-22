from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import Field, HttpUrl, JsonValue, field_serializer, field_validator

from app.schemas.base import Schema


class PaymentCreateRequest(Schema):
    amount: Decimal
    currency: str = Field(max_length=255)
    description: str | None = Field(max_length=1024, default=None)
    meta: JsonValue | None = None
    webhook_url: HttpUrl | None = None

    @field_serializer("webhook_url")
    def serialize_webhook_url(self, value: HttpUrl | None):
        if value is None:
            return value
        return str(value)


class PaymentCreateResponse(Schema):
    id: UUID
    status: str
    created_at: datetime


class PaymentReadResponse(Schema):
    id: UUID
    amount: str
    currency: str
    description: str | None
    meta: str | None
    idempotency_key: str
    webhook_url: str | None
    created_at: datetime
    modified_at: datetime

    @field_validator("amount", mode="before")
    @classmethod
    def convert_decimal_to_str(cls, value):
        if isinstance(value, Decimal):
            return str(value)
        return value
