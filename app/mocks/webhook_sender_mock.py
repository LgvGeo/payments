import asyncio
import random

from tenacity import (
    retry,
    stop_after_attempt,
    wait_random_exponential,
)


class WebHookSenderError(Exception):
    pass


class WebHookSenderMockProxyClient:
    """
    Proxy http class mock that emulates sending request to webhook
    has 90% chance to send request correctly
    """

    @retry(
        wait=wait_random_exponential(multiplier=0.5, min=0.5, max=5),
        stop=stop_after_attempt(3),
    )
    async def send_request(self, webhook):
        await asyncio.sleep(random.random() * 3)
        chance = random.randint(1, 10)
        if chance == 10:
            raise WebHookSenderError("couldnt send request using webhook url")
        return True
