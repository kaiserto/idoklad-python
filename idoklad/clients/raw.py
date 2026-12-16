"""RawClient – obecné volání libovolného endpointu (rozšíření oproti C# SDK).

Hodí se pro endpointy, které knihovna (zatím) nemá, nebo pro rychlé pokusy:

    api.raw.get("ReceivedInvoices", {"pageSize": 5})                 # -> dict (Data z ApiResult)
    api.raw.get("Contacts/123", model=M.ContactGetModel)              # -> ContactGetModel
    api.raw.get("Contacts", {"filter": "(Id~eq~1)"}, model=M.ContactListGetModel)   # -> Page[ContactListGetModel]
    api.raw.post("Tags", {"Name": "agent", "ColorHex": "#ff0000"})
    api.raw.patch("Contacts", {"Id": 123, "Note": "x"})
    api.raw.delete("Tags/5")

Chování je stejné jako u ostatních klientů: token, hlavičky, opakování při 429/503, výjimka při neúspěchu.
Vrací se obsah `Data` z odpovědi API (dict/list/bool/…); čísla s desetinnou čárkou jako Decimal.
"""

from __future__ import annotations

from typing import Any, Mapping, Optional, Type

from ..models.base import IdokladModel
from ..response import Page
from .base import BaseClient


class RawClient(BaseClient):
    resource_url = ""

    # ------------------------------------------------------------------ pomocné
    def _path(self, path: str) -> str:
        """Přijme 'Contacts', '/Contacts', '/v3/Contacts' i celou URL API."""
        api_url = self.api_context.configuration.api_url
        if path.startswith(api_url):
            path = path[len(api_url):]
        path = "/" + path.lstrip("/")
        if path.startswith("/v3/"):
            path = path[3:]
        return path

    @staticmethod
    def _parse(data: Any, model: Optional[Type[IdokladModel]]) -> Any:
        if model is None or data is None:
            return data
        if isinstance(data, dict) and "Items" in data and "TotalItems" in data:
            return Page([model.from_dict(i) for i in data.get("Items") or []],
                        data.get("TotalItems") or 0, data.get("TotalPages") or 0)
        if isinstance(data, list):
            return [model.from_dict(i) if isinstance(i, dict) else i for i in data]
        if isinstance(data, dict):
            return model.from_dict(data)
        return data

    def _body(self, body: Any, patch: bool, validate: bool) -> Optional[bytes]:
        if body is None:
            return None
        return self._model_body(body, None, patch=patch, validate=validate)

    def request(self, method: str, path: str, query: Optional[Mapping[str, Any]] = None, body: Any = None, *,
                model: Optional[Type[IdokladModel]] = None, validate: bool = True) -> Any:
        """Obecný požadavek. body: dict, list nebo model (model se před odesláním validuje, PATCH posílá jen vyplněné)."""
        method = method.upper()
        data = self._body(body, method == "PATCH", validate)
        result = self.execute(method, self._path(path), "any", query=query, body=data,
                              content_type="application/json" if data is not None else None)
        return self._parse(result, model)

    # ------------------------------------------------------------------ zkratky
    def get(self, path: str, query: Optional[Mapping[str, Any]] = None, *,
            model: Optional[Type[IdokladModel]] = None) -> Any:
        return self.request("GET", path, query, model=model)

    def post(self, path: str, body: Any = None, query: Optional[Mapping[str, Any]] = None, *,
             model: Optional[Type[IdokladModel]] = None, validate: bool = True) -> Any:
        return self.request("POST", path, query, body, model=model, validate=validate)

    def patch(self, path: str, body: Any, query: Optional[Mapping[str, Any]] = None, *,
              model: Optional[Type[IdokladModel]] = None, validate: bool = True) -> Any:
        return self.request("PATCH", path, query, body, model=model, validate=validate)

    def put(self, path: str, body: Any = None, query: Optional[Mapping[str, Any]] = None, *,
            model: Optional[Type[IdokladModel]] = None, validate: bool = True) -> Any:
        return self.request("PUT", path, query, body, model=model, validate=validate)

    def delete(self, path: str, query: Optional[Mapping[str, Any]] = None) -> Any:
        return self.request("DELETE", path, query)

    def put_file(self, path: str, file_name: str, file_bytes: bytes,
                 query: Optional[Mapping[str, Any]] = None) -> Any:
        """multipart/form-data (pole "file") – jako nahrávání příloh."""
        return self._put_file(self._path(path), file_name, file_bytes, "any", query)
