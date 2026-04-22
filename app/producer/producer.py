import structlog
from rocketry import Rocketry

from app.broker import broker
from app.db.session import session_dep
from app.services.event_service import EventService

app = Rocketry(execution="async")
app.params(broker=broker.rabbit_broker)

publisher = broker.rabbit_broker.publisher(
    broker.queue,
    broker.exchange,
    persist=True,
    mandatory=True,
)


@app.task("every 20 second", execution="async")
async def publish():
    async for session in session_dep():
        logger = structlog.get_logger(__name__)
        event_service = EventService(session)
        events = await event_service.get_events()
        await logger.ainfo("processing events")
        for event in events:
            await publisher.publish(
                message=event.payload,
                correlation_id=event.correlation_id,
                message_id=event.id,
                headers={"idempotency_key": event.idempotency_key},
            )
            await logger.ainfo(
                "Published message",
                correlation_id=str(event.correlation_id),
                message_id=str(event.id),
                payment_id=str(event.payment_id),
            )
        cnt = await event_service.drop_events(events)
        await event_service.commit()
        await logger.ainfo("published events in queue", cnt_publushed_events=cnt)
