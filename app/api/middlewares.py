import uuid
from http import HTTPStatus
from typing import Annotated

import structlog
from fastapi import Depends, Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from structlog.contextvars import bind_contextvars, unbind_contextvars

logger = structlog.get_logger(__name__)


class RequestCorrelationMiddleware(BaseHTTPMiddleware):
    """Middleware extracts X-Request-ID and X-Correlation-ID from headers
    if they present, otherwise create them,
    adds these params to response headers and binds them to logger,
    logs start and and of request
    """

    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
        correlation_id = request.headers.get("X-Correlation-ID", str(uuid.uuid4()))
        request.state.request_id = request_id
        request.state.correlation_id = correlation_id
        bind_contextvars(correlation_id=correlation_id, request_id=request_id)

        try:
            await logger.ainfo("Started processing request", endpoint=request.url)
            response = await call_next(request)
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Correlation-ID"] = correlation_id

            return response

        finally:
            await logger.ainfo("Finished processing request", endpoint=request.url)
            unbind_contextvars(request_id, correlation_id)


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware checks X-API-Key header and if param not in header discards request"""

    async def dispatch(self, request: Request, call_next):
        auth_header = request.headers.get("X-API-Key", None)
        if auth_header is None:
            return JSONResponse(
                status_code=HTTPStatus.UNAUTHORIZED, content={"detail": "Unauthorized"}
            )
        return await call_next(request)


async def get_correlation_id(request: Request):
    return request.state.correlation_id


async def get_request_id(request: Request):
    return request.state.request_id


CorrelationIdDep = Annotated[uuid.UUID, Depends(get_correlation_id)]
RequestIdDep = Annotated[uuid.UUID, Depends(get_request_id)]
