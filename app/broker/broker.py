from faststream.rabbit import (
    Channel,
    ExchangeType,
    RabbitBroker,
    RabbitExchange,
    RabbitQueue,
)

from app.common import settings

rabbit_broker = RabbitBroker(
    f"amqp://{settings.RABBITMQ_USER}:{settings.RABBITMQ_PASSWORD}"
    f"@{settings.RABBITMQ_HOST}:{settings.RABBITMQ_PORT}"
    f"/{settings.RABBITMQ_VHOST}",
    default_channel=Channel(publisher_confirms=True, on_return_raises=True),
)

dlx_exchange = RabbitExchange(
    name=settings.RABBIT_DEAD_LETTER_EXCHANGE, type=ExchangeType.DIRECT, durable=True
)


dlx_queue = RabbitQueue(name=settings.RABBIT_DEAD_LETTER_QUEUE, durable=True)


exchange = RabbitExchange(
    name=settings.RABBIT_NEW_PAYMENTS_EXCHANGE, type=ExchangeType.DIRECT, durable=True
)
queue = RabbitQueue(
    name=settings.RABBIT_NEW_PAYMENTS_QUEUE,
    durable=True,
    arguments={
        "x-dead-letter-exchange": dlx_exchange.name,
        "x-dead-letter-routing-key": dlx_queue.name,
    },
)
