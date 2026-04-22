from typing import Annotated

from faststream import Depends

from app.mocks.external_payment_gateway_mock import ExternalGatewayPaymentServiceMock
from app.mocks.webhook_sender_mock import WebHookSenderMockProxyClient


def gateway_dep() -> ExternalGatewayPaymentServiceMock:
    return ExternalGatewayPaymentServiceMock()


def webhook_sender_dep() -> WebHookSenderMockProxyClient:
    return WebHookSenderMockProxyClient()


GatewayPaymentDep = Annotated[ExternalGatewayPaymentServiceMock, Depends(gateway_dep)]
WebHookSenderDep = Annotated[WebHookSenderMockProxyClient, Depends(webhook_sender_dep)]
