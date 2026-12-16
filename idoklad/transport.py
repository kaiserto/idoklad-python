"""Nízkoúrovňové HTTP – oddělené, aby šlo v testech nahradit falešným transportem."""

from __future__ import annotations

import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Dict, Optional

from .exceptions import IdokladTransportException as TransportError


@dataclass
class HttpResponse:
    status: int
    body: bytes
    headers: Dict[str, str] = field(default_factory=dict)

    def header(self, name: str) -> Optional[str]:
        lname = name.lower()
        for k, v in self.headers.items():
            if k.lower() == lname:
                return v
        return None


class UrllibTransport:
    """Transport nad standardním urllib (žádné závislosti)."""

    def send(
        self,
        method: str,
        url: str,
        *,
        headers: Dict[str, str],
        body: Optional[bytes] = None,
        timeout: float = 30.0,
    ) -> HttpResponse:
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return HttpResponse(resp.status, resp.read(), dict(resp.headers.items()))
        except urllib.error.HTTPError as e:
            # HTTP chyba je pro nás normální odpověď – vyhodnotí ji klient.
            return HttpResponse(e.code, e.read() or b"", dict(e.headers.items()) if e.headers else {})
        except urllib.error.URLError as e:
            raise TransportError(f"{method} {url}: síťová chyba – {e.reason}") from None
        except TimeoutError:
            raise TransportError(f"{method} {url}: vypršel časový limit {timeout} s") from None
