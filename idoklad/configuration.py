"""DokladConfiguration – adresy API a identity serveru (obdoba IdokladSdk.DokladConfiguration)."""

from __future__ import annotations

API_VERSION = "v3"
DEFAULT_API_URL = "https://api.idoklad.cz"
DEFAULT_IDENTITY_SERVER_URL = "https://identity.idoklad.cz/"
TOKEN_ENDPOINT = "server/v2/connect/token"          # client credentials s application_id (C# SDK)
LEGACY_TOKEN_ENDPOINT = "server/connect/token"      # bez application_id (starší endpoint, stále funkční)


class DokladConfiguration:
    def __init__(self, api_url: str = DEFAULT_API_URL, identity_server_url: str = DEFAULT_IDENTITY_SERVER_URL) -> None:
        for name, url in (("api_url", api_url), ("identity_server_url", identity_server_url)):
            if not url or not url.strip():
                raise ValueError(f"URL cannot be null or empty. ({name})")
            if not url.startswith(("http://", "https://")):
                raise ValueError(f"URL is invalid and has to be absolute. ({name})")
        base = api_url.rstrip("/")
        self.api_url = base if base.endswith("/" + API_VERSION) else f"{base}/{API_VERSION}"
        identity = identity_server_url if identity_server_url.endswith("/") else identity_server_url + "/"
        self.identity_server_url = identity
        self.identity_server_token_url = identity + TOKEN_ENDPOINT
        self.legacy_token_url = identity + LEGACY_TOKEN_ENDPOINT

    def __repr__(self) -> str:
        return f"DokladConfiguration(api_url={self.api_url!r}, token_url={self.identity_server_token_url!r})"
