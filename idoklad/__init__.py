"""Python knihovna pro iDoklad API v3 – port oficiálního C# SDK (https://github.com/Solitea/IdokladSdk).

    from idoklad import DokladApi
    from idoklad.enums import ReceivedDocumentType

    api = DokladApi.from_env()                    # čte .env
    page = (api.received_invoice_client.list()
            .filter(lambda f: f.date_of_issue.is_greater_than(datetime(2026, 1, 1)))
            .sort(lambda s: s.date_of_issue.desc())
            .page_size(50)
            .get())
    invoice = api.received_invoice_client.detail(page.items[0].id).include("Partner").get()
"""

from . import enums, models
from .api import DokladApi, DokladApiBuilder
from .authentication import ClientCredentialsAuthentication
from .config import find_dotenv, load_dotenv
from .configuration import DokladConfiguration
from .context import SDK_VERSION, ApiContext
from .exceptions import (
    IdokladAuthenticationException,
    IdokladAuthorizationException,
    IdokladBadRequestException,
    IdokladBaseException,
    IdokladForbiddenException,
    IdokladNotFoundException,
    IdokladPaymentRequiredException,
    IdokladSdkException,
    IdokladServerException,
    IdokladTooManyRequestsException,
    IdokladTransportException,
    IdokladUnavailableException,
    IdokladValidationException,
)
from .response import ApiBatchResult, ApiResult, Page

__version__ = SDK_VERSION

__all__ = [
    "ApiBatchResult", "ApiContext", "ApiResult", "ClientCredentialsAuthentication", "DokladApi", "DokladApiBuilder",
    "DokladConfiguration", "IdokladAuthenticationException", "IdokladAuthorizationException",
    "IdokladBadRequestException", "IdokladBaseException", "IdokladForbiddenException", "IdokladNotFoundException",
    "IdokladPaymentRequiredException", "IdokladSdkException", "IdokladServerException",
    "IdokladTooManyRequestsException", "IdokladTransportException", "IdokladUnavailableException",
    "IdokladValidationException", "Page", "enums", "find_dotenv", "load_dotenv", "models",
]
