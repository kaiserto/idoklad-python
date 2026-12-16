"""ApiContext – sdílený stav pro všechny klienty (obdoba IdokladSdk.ApiContext).

Nese název a verzi aplikace (hlavičky X-App, X-App-Version), autentizaci, konfiguraci URL,
transport, vlastní hlavičky (např. Accept-Language přes set_language) a handlery výsledků.
"""

from __future__ import annotations

import base64
import json
import time
from typing import Any, Callable, Dict, Optional

from .authentication import ClientCredentialsAuthentication, TokenCache, Tokenizer
from .configuration import DokladConfiguration
from .response import ApiBatchResult, ApiResult
from .transport import UrllibTransport

SDK_VERSION = "0.2.0"

_LOCALES = {"Cz": "cs-CZ", "Sk": "sk-SK", "De": "de-DE"}


class ApiContext:
    refresh_token_limit = 600

    def __init__(
        self,
        app_name: str,
        app_version: str,
        authentication: ClientCredentialsAuthentication,
        configuration: Optional[DokladConfiguration] = None,
        *,
        transport: Any = None,
        timeout: float = 30.0,
        max_retries: int = 3,
        backoff: float = 1.0,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        if not app_name or not app_name.strip():
            raise ValueError("AppName has to be supplied.")
        if not app_version or not app_version.strip():
            raise ValueError("AppVersion has to be supplied.")
        if authentication is None:
            raise ValueError("Authentication cannot be null.")
        self.app_name = app_name
        self.app_version = app_version
        self.configuration = configuration or DokladConfiguration()
        self.authentication = authentication
        self.authentication.configuration = self.configuration
        self.transport = transport or UrllibTransport()
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff = backoff
        self.sleep = sleep
        self.headers: Dict[str, str] = {}
        self.api_result_handler: Optional[Callable[[ApiResult], None]] = None
        self.api_batch_result_handler: Optional[Callable[[ApiBatchResult], None]] = None
        self._tokens = TokenCache(authentication)

    def get_token(self) -> Tokenizer:
        return self._tokens.get(self.transport, self.timeout)

    def invalidate_token(self) -> None:
        self._tokens.invalidate()

    @property
    def token_claims(self) -> Dict[str, Any]:
        """Claims z JWT access tokenu (bez ověření podpisu) – např. id agendy a uživatele."""
        token = self.get_token().access_token
        try:
            payload = token.split(".")[1]
            payload += "=" * (-len(payload) % 4)
            return json.loads(base64.urlsafe_b64decode(payload))
        except (IndexError, ValueError):
            return {}

    def set_language(self, language: Any) -> None:
        """Jazyk odpovědí API (hlavička Accept-Language): Language.Cz / Sk / De, jinak en-US."""
        name = getattr(language, "name", str(language))
        self.headers["Accept-Language"] = _LOCALES.get(name, "en-US")
