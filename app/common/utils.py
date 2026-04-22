from datetime import UTC, datetime
from uuid import UUID, uuid4


def generate_uuid() -> UUID:
    return uuid4()


def utc_now():
    return datetime.now(UTC)
