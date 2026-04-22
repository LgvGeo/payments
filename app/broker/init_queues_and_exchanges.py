from faststream.rabbit import RabbitBroker

from app.broker import broker


async def init_queues_and_exchanges(rabbit_broker: RabbitBroker):
    """Create exhanges and queues for payments and dead letters"""

    dlx_exchange = await rabbit_broker.declare_exchange(broker.dlx_exchange)
    dlx_queue = await rabbit_broker.declare_queue(broker.dlx_queue)

    await dlx_queue.bind(exchange=dlx_exchange, routing_key=dlx_queue.name)

    exchange = await rabbit_broker.declare_exchange(broker.exchange)
    queue = await rabbit_broker.declare_queue(broker.queue)

    await queue.bind(exchange=exchange, routing_key=queue.name)
