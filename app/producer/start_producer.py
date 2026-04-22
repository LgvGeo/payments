import asyncio

from app.broker import broker
from app.broker.init_queues_and_exchanges import init_queues_and_exchanges
from app.common import logging
from app.producer.producer import app


async def start_app():
    async with broker.rabbit_broker:
        await init_queues_and_exchanges(broker.rabbit_broker)
        await app.serve()


if __name__ == "__main__":
    logging.configure()
    asyncio.run(start_app())
