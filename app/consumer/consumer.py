import structlog
from faststream.rabbit import RabbitMessage, RabbitRouter

from app.broker.broker import exchange, queue
from app.broker.dependencies import DBSessionDep
from app.consumer.middleware import LoggingRequestMiddleware
from app.mocks.dependencies import GatewayPaymentDep, WebHookSenderDep
from app.mocks.external_payment_gateway_mock import PaymentProcessingError
from app.mocks.webhook_sender_mock import WebHookSenderError
from app.schemas.message_schemas import ConsumerMessageBody
from app.services.payment_service import PaymentService

logger = structlog.get_logger(__name__)

router = RabbitRouter(middlewares=[LoggingRequestMiddleware])


@router.subscriber(queue=queue, exchange=exchange)
async def process_order(
    payload: ConsumerMessageBody,
    msg: RabbitMessage,
    gateway_payment_service: GatewayPaymentDep,
    webhook_sender: WebHookSenderDep,
    session: DBSessionDep,
):
    await logger.ainfo("Got message", msg=payload)
    payment_service = PaymentService(session)
    try:
        await gateway_payment_service.make_payment(
            payload.idempotency_key, payload.amount, payload.currency
        )
    except PaymentProcessingError:
        # payment processing error, put message in dead message queue
        await logger.aexception(
            "Couldnt process message, mark payment status as not successful"
        )
        await payment_service.update(payload.payment_id, {"status": "failed"})
        await payment_service.commit()
        await msg.reject(requeue=False)
        return
    await logger.ainfo(
        "Payment in external gateway processed successfuly",
        idempotency_key=payload.idempotency_key,
        payment_id=str(payload.payment_id),
    )
    try:
        await payment_service.update(payload.payment_id, {"status": "succeeded"})
        await payment_service.commit()
    except Exception:
        await logger.aexception(
            "exception occured while updating payment in db, retry until succeeded"
        )
        await msg.reject(requeue=True)
        return

    try:
        await webhook_sender.send_request(payload.webhook_url)
    except WebHookSenderError:
        logger.exception(
            "cannot send notification using webhook, skip sending",
            webhook=payload.webhook_url,
        )
        return
    await logger.ainfo(
        "request for webhook processed successfully", webhook=payload.webhook_url
    )
    try:
        await payment_service.update(
            payload.payment_id, {"noitification_success": True}
        )
        await payment_service.commit()
    except Exception:
        await logger.aexception(
            "exception occured while updating webhook in db, retry until succeeded"
        )
        await msg.reject(requeue=True)
