from http import HTTPStatus
from uuid import UUID

import structlog
from fastapi import APIRouter, Header, HTTPException, Response

from app.api.middlewares import CorrelationIdDep
from app.schemas.payment_schemas import (
    PaymentCreateRequest,
    PaymentCreateResponse,
    PaymentReadResponse,
)
from app.services.payment_service import PaymentServiceDep

router = APIRouter(
    prefix="/payments",
)

logger = structlog.get_logger(__name__)


@router.get(
    "/ping",
    response_class=Response,
)
async def ping():
    return Response("pong")


@router.post(
    "/",
    response_model=PaymentCreateResponse,
    summary="create payment",
    description="create payment",
    status_code=HTTPStatus.ACCEPTED,
)
async def create(
    *,
    idempotency_key: str = Header(alias="Idempotency-Key"),
    correlation_id: CorrelationIdDep,
    payment: PaymentCreateRequest,
    payment_service: PaymentServiceDep,
):
    res = await payment_service.create(idempotency_key, payment, correlation_id)
    await payment_service.commit()
    return PaymentCreateResponse.from_db(res)


@router.get(
    "/{payment_id}",
    response_model=PaymentReadResponse,
    summary="get payment info",
    description="get payment info with details",
)
async def get_payment(
    *,
    payment_id: UUID,
    payment_service: PaymentServiceDep,
):
    logger.info("user created", user_id=123)
    res = await payment_service.get(payment_id)
    await payment_service.commit()
    if res is None:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail="payment not found"
        )
    return PaymentReadResponse.from_db(res)
