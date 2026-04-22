import asyncio
import random
from decimal import Decimal

from tenacity import (
    retry,
    stop_after_attempt,
    wait_random_exponential,
)


class PaymentProcessingError(Exception):
    pass


class ExternalGatewayPaymentServiceMock:
    """
    Simulation of sending request to external gateway service.
    Keeps local cache in memory of successfully processed
    requests whith given idempotency keys.
    Sleeps 2-5 secs to simulate latency,
    chance to correctly process payment is 90%, otherwise raises error
    """

    cache = set()

    @retry(
        wait=wait_random_exponential(multiplier=0.5, min=0.5, max=5),
        stop=stop_after_attempt(3),
        reraise=True,
    )
    async def make_payment(
        self, idempotency_key: str, amount: Decimal, currency: str
    ) -> bool:
        if idempotency_key in self.cache:
            return True
        if len(self.cache) > 1000000:
            self.cache.pop()
        await asyncio.sleep(random.randint(2, 5))
        chance = random.randint(1, 10)
        if chance == 10:
            raise PaymentProcessingError(
                "Error while processing payment in external gateway"
            )
        return True
