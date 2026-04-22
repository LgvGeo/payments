from types import TracebackType

import structlog
from faststream import BaseMiddleware
from structlog.contextvars import bind_contextvars, unbind_contextvars

logger = structlog.get_logger(__name__)


class LoggingRequestMiddleware(BaseMiddleware):
    """extract correlation id and message if from message and bind them to logger"""

    async def on_receive(self) -> None:
        if self.msg is not None:
            bind_contextvars(
                correlation_id=self.msg.correlation_id, message_id=self.msg.message_id
            )
        await logger.ainfo("consumed message")
        return await super().on_receive()

    async def after_processed(
        self,
        exc_type: type[BaseException] | None = None,
        exc_val: BaseException | None = None,
        exc_tb: TracebackType | None = None,
    ) -> bool | None:
        if exc_type:  # Catch the error if it occurred in your handler
            await logger.aexception("error occured")
        unbind_contextvars("correlation_id", "message_id")
        return await super().after_processed(exc_type, exc_val, exc_tb)
