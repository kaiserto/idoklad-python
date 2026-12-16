"""Autentizace – obdoba IdokladSdk.Authentication.

ClientCredentialsAuthentication:
    s application_id  -> POST {identity}/server/v2/connect/token (jako C# SDK)
    bez application_id -> POST {identity}/server/connect/token   (starší endpoint, který application_id nevyžaduje)
"""

from __future__ import annotations

import json
import threading
import time
import urllib.parse
from typing import Any, Dict, Optional

from .configuration import DokladConfiguration
from .exceptions import (
    IdokladAuthenticationException,
    IdokladAuthorizationException,
    IdokladUnavailableException,
)


class Tokenizer:
    """Access token a jeho platnost."""

    def __init__(self, access_token: str, expires_in: int, refresh_token: Optional[str] = None) -> None:
        self.access_token = access_token
        self.expires_in = int(expires_in or 0)
        self.refresh_token = refresh_token
        self.issued = time.time()

    def is_valid(self, at: Optional[float] = None) -> bool:
        return (at or time.time()) < self.issued + self.expires_in

    def __repr__(self) -> str:
        return f"Tokenizer(expires_in={self.expires_in})"


class ClientCredentialsAuthentication:
    def __init__(self, client_id: str, client_secret: str, application_id: Optional[str] = None,
                 *, scope: str = "idoklad_api") -> None:
        if not client_id or not client_id.strip():
            raise ValueError("Client ID is required.")
        if not client_secret or not client_secret.strip():
            raise ValueError("Client secret is required.")
        self.client_id = client_id
        self.client_secret = client_secret
        self.application_id = application_id or None
        self.scope = scope
        self.configuration: Optional[DokladConfiguration] = None

    def __repr__(self) -> str:  # secret nikdy nevypisovat
        return f"ClientCredentialsAuthentication(client_id={self.client_id[:8]}…, application_id={'set' if self.application_id else 'none'})"

    def token_url(self) -> str:
        cfg = self.configuration or DokladConfiguration()
        return cfg.identity_server_token_url if self.application_id else cfg.legacy_token_url

    def token_request(self) -> Dict[str, str]:
        form = {"grant_type": "client_credentials"}
        if self.application_id:
            form["application_id"] = self.application_id
        form.update(client_id=self.client_id, client_secret=self.client_secret, scope=self.scope)
        return form

    def get_token(self, transport: Any, timeout: float) -> Tokenizer:
        resp = transport.send(
            "POST", self.token_url(),
            headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "application/json"},
            body=urllib.parse.urlencode(self.token_request()).encode(),
            timeout=timeout,
        )
        return process_token_response(resp)


_AUTH_HINTS_CS = (
    ("application_id", "chybí nebo je neplatné Application ID – doplňte IDOKLAD_APPLICATION_ID z Developer portálu "
                       "(https://developer.idoklad.cz), nebo ho vynechte pro starší token endpoint"),
    ("invalid_client", "neplatné Client ID nebo Client Secret – zkontrolujte iDoklad → Nastavení → Aplikace → API"),
    ("unauthorized_client", "klient nemá povolený tento způsob přihlášení"),
    ("invalid_scope", "neplatný scope – použijte idoklad_api"),
    ("invalid_grant", "neplatné nebo prošlé přihlašovací údaje"),
)


def _auth_message(detail: str) -> str:
    low = detail.lower()
    for key, hint in _AUTH_HINTS_CS:
        if key in low:
            return f"Přihlášení selhalo: {detail} [{hint}]"
    return f"Přihlášení selhalo: {detail}"


def process_token_response(resp: Any) -> Tokenizer:
    """Obdoba HttpClientExtensions.ProcessResponseAsync."""
    try:
        payload = json.loads(resp.body or b"{}")
    except ValueError:
        payload = {}
    if 200 <= resp.status < 300:
        if not payload.get("access_token"):
            raise IdokladAuthenticationException(_auth_message(str(payload.get("error"))), payload)
        return Tokenizer(payload["access_token"], payload.get("expires_in", 3600), payload.get("refresh_token"))
    if resp.status == 503:
        raise IdokladUnavailableException(response=resp)
    if resp.status == 401:
        raise IdokladAuthorizationException(response=resp)
    if resp.status == 400:
        detail = payload.get("error_description") or payload.get("error") or resp.body.decode("utf-8", "replace")
        raise IdokladAuthenticationException(_auth_message(detail), payload or None)
    raise IdokladAuthenticationException(_auth_message(f"HTTP {resp.status}"))


class TokenCache:
    """Sdílený token pro ApiContext; obnoví se 60 s před vypršením. Bezpečné pro více vláken."""

    def __init__(self, authentication: ClientCredentialsAuthentication, refresh_margin: float = 60.0) -> None:
        self.authentication = authentication
        self.refresh_margin = refresh_margin
        self._token: Optional[Tokenizer] = None
        self._lock = threading.Lock()

    def get(self, transport: Any, timeout: float) -> Tokenizer:
        with self._lock:
            if self._token is None or not self._token.is_valid(time.time() + self.refresh_margin):
                self._token = self.authentication.get_token(transport, timeout)
            return self._token

    def invalidate(self) -> None:
        with self._lock:
            self._token = None
