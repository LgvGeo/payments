import asyncio

from faststream import FastStream

from app.broker.broker import rabbit_broker
from app.common import logging
from app.consumer.consumer import router

app = FastStream(rabbit_broker)


async def start():
    logging.configure()

    rabbit_broker.include_router(router)
    await app.run()


if __name__ == "__main__":
    asyncio.run(start())
