from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import payments_endpoints
from app.api.middlewares import AuthMiddleware, RequestCorrelationMiddleware
from app.common import logging
from app.db.engine import engine

app = FastAPI()
app.add_middleware(RequestCorrelationMiddleware)
app.add_middleware(AuthMiddleware)
app.include_router(payments_endpoints.router, prefix="/api/v1")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.configure()
    yield
    await engine.dispose()
