"""BaseClient – HTTP vrstva pro všechny klienty (obdoba IdokladSdk.Clients.BaseClient).

Rozdíl oproti C#: metody vracejí rovnou data a při neúspěchu vyhodí výjimku
(ApiResult.check_result() se volá automaticky). Navíc: opakování při HTTP 429 (Retry-After)
a 502/503/504 u GET, obnovení tokenu při 401.
"""

from __future__ import annotations

import json
import logging
import time
import urllib.parse
import uuid
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import TYPE_CHECKING, Any, Dict, Iterable, List, Mapping, Optional, Sequence, Union

from ..context import SDK_VERSION
from ..exceptions import (
    IdokladAuthorizationException,
    IdokladSdkException,
    IdokladUnavailableException,
    IdokladValidationException,
    exception_for,
)
from ..models.base import MODELS, IdokladModel, format_datetime, from_json_value, to_json_value
from ..response import ApiBatchResult, ApiResult, Page

if TYPE_CHECKING:
    from ..context import ApiContext

log = logging.getLogger("idoklad")

_IDEMPOTENT = {"GET", "HEAD", "DELETE"}
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"  # Constants.DateFormat (yyyy-MM-dd HH:mm:ss.fff)


def query_value(value: Any) -> str:
    """Hodnota do query/URL jako v C# ToString(): enum názvem, bool True/False, datum Constants.DateFormat."""
    if isinstance(value, Enum):
        name = value.name
        return name[:-1] if name.endswith("_") else name
    if isinstance(value, bool):
        return "True" if value else "False"
    if isinstance(value, datetime):
        return value.strftime(DATE_FORMAT) + f".{value.microsecond // 1000:03d}"
    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")
    return str(value)


def _json_default(o: Any) -> Any:
    if isinstance(o, Decimal):
        return float(o)
    if isinstance(o, Enum):
        return o.value
    if isinstance(o, (date, datetime)):
        return format_datetime(o)
    raise TypeError(f"Objekt typu {type(o).__name__} nelze serializovat")


class BaseClient:
    resource_url: str = ""

    def __init__(self, api_context: "ApiContext") -> None:
        if api_context is None:
            raise ValueError("API context cannot be null.")
        self.api_context = api_context

    @property
    def batch_url(self) -> str:
        return f"{self.resource_url}/Batch"

    # ------------------------------------------------------------------ HTTP
    def _url(self, resource: str, query: Optional[Mapping[str, Any]] = None) -> str:
        url = self.api_context.configuration.api_url + resource
        clean = {k: query_value(v) for k, v in (query or {}).items() if v is not None}
        if clean:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(clean)
        return url

    def _headers(self, content_type: Optional[str]) -> Dict[str, str]:
        ctx = self.api_context
        headers = {
            "Authorization": f"Bearer {ctx.get_token().access_token}",
            "Accept": "application/json",
            "X-App": ctx.app_name,
            "X-App-Version": ctx.app_version,
            "X-Sdk-Version": f"python-{SDK_VERSION}",
        }
        if content_type:
            headers["Content-Type"] = content_type
        headers.update(ctx.headers)
        return headers

    def _send(self, method: str, resource: str, query: Optional[Mapping[str, Any]] = None,
              body: Optional[bytes] = None, content_type: Optional[str] = None) -> Any:
        ctx = self.api_context
        url = self._url(resource, query)
        attempt, reauth = 0, False
        while True:
            started = time.monotonic()
            resp = ctx.transport.send(method, url, headers=self._headers(content_type), body=body, timeout=ctx.timeout)
            log.debug("%s %s -> %s (%.0f ms)", method, url, resp.status, (time.monotonic() - started) * 1000)
            if resp.status == 401 and not reauth:
                ctx.invalidate_token()
                reauth = True
                continue
            retry = resp.status == 429 or (resp.status in (502, 503, 504) and method in _IDEMPOTENT)
            if retry and attempt < ctx.max_retries:
                delay = ctx.backoff * (2 ** attempt)
                ra = resp.header("Retry-After")
                if ra:
                    try:
                        delay = max(0.0, float(ra))
                    except ValueError:
                        pass
                log.warning("%s %s -> HTTP %s, opakuji za %.1f s", method, resource, resp.status, delay)
                ctx.sleep(delay)
                attempt += 1
                continue
            return resp

    @staticmethod
    def _parse_body(resp: Any) -> Any:
        if not resp.body:
            return None
        try:
            return json.loads(resp.body, parse_float=Decimal)
        except ValueError:
            return None

    def _api_result(self, resp: Any, spec: str) -> ApiResult:
        if resp.status == 503:
            raise IdokladUnavailableException(response=resp)
        payload = self._parse_body(resp)
        if not isinstance(payload, dict) or "IsSuccess" not in payload:
            text = resp.body[:500].decode("utf-8", "replace") if resp.body else ""
            if resp.status == 401:
                raise IdokladAuthorizationException(response=resp)
            if 200 <= resp.status < 300:
                raise IdokladValidationException(f"Response is not valid: {text}")
            raise exception_for(ApiResult(None, False, text or f"HTTP {resp.status}", resp.status, 0))
        return self._to_api_result(payload, spec, resp.status)

    @staticmethod
    def _to_api_result(payload: Dict[str, Any], spec: str, http_status: int) -> ApiResult:
        from ..enums import DokladErrorCode

        code = payload.get("ErrorCode") or 0
        try:
            code = DokladErrorCode(code)
        except ValueError:
            pass
        return ApiResult(
            data=parse_data(spec, payload.get("Data")) if payload.get("IsSuccess") else payload.get("Data"),
            is_success=bool(payload.get("IsSuccess")),
            message=payload.get("Message"),
            status_code=int(payload.get("StatusCode") or http_status),
            error_code=code,
        )

    def execute(self, method: str, resource: str, spec: str, *, query: Optional[Mapping[str, Any]] = None,
                body: Optional[bytes] = None, content_type: Optional[str] = None) -> Any:
        resp = self._send(method, resource, query, body, content_type)
        result = self._api_result(resp, spec)
        if self.api_context.api_result_handler:
            self.api_context.api_result_handler(result)
        return result.check_result()

    def execute_batch(self, method: str, resource: str, spec: str, *, body: Optional[bytes] = None,
                      accept_partial_success: bool = False) -> List[Any]:
        resp = self._send(method, resource, None, body, "application/json" if body is not None else None)
        if resp.status == 503:
            raise IdokladUnavailableException(response=resp)
        payload = self._parse_body(resp)
        if not isinstance(payload, dict) or "Results" not in payload:
            if isinstance(payload, dict) and payload.get("IsSuccess") is False:
                raise exception_for(self._to_api_result(payload, spec, resp.status))
            raise IdokladValidationException(f"Response is not valid: {resp.body[:500]!r}")
        batch = ApiBatchResult([self._to_api_result(r, spec, resp.status) for r in payload.get("Results") or []])
        if self.api_context.api_batch_result_handler:
            self.api_context.api_batch_result_handler(batch)
        return batch.check_result(accept_partial_success)

    # ------------------------------------------------------- serializace modelů
    @staticmethod
    def _model_body(model: Any, model_cls: Optional[type], *, patch: bool = False, validate: bool = True) -> bytes:
        if isinstance(model, IdokladModel):
            if model_cls is not None and not isinstance(model, model_cls):
                model = model.convert(model_cls)  # např. DefaultGetModel -> PostModel
            if validate:
                result = model.validate()
                if not result.is_valid:
                    raise IdokladValidationException(result.invalid_properties)
            data = model.to_dict(patch=patch)
        else:
            data = to_json_value(model, patch=patch)  # dict / primitiva – posílá se, jak je
        return json.dumps(data, default=_json_default, ensure_ascii=False).encode("utf-8")

    @classmethod
    def _batch_body(cls, models: Sequence[Any], model_cls: Optional[type], *, patch: bool = False) -> bytes:
        if not 1 <= len(models) <= 50:
            raise IdokladValidationException("Items count is not within required range <1, 50>.")
        items = [json.loads(cls._model_body(m, model_cls, patch=patch)) for m in models]
        return json.dumps({"Items": items}, ensure_ascii=False).encode("utf-8")

    # ---------------------------------------------------- obdoba metod BaseClient
    def _get(self, resource: str, spec: str, query: Optional[Mapping[str, Any]] = None) -> Any:
        return self.execute("GET", resource, spec, query=query)

    def _post(self, resource: str, model: Any, spec: str, model_cls: Optional[type] = None, *,
              query: Optional[Mapping[str, Any]] = None) -> Any:
        body = None if model is None else self._model_body(model, model_cls)
        return self.execute("POST", resource, spec, query=query, body=body,
                            content_type="application/json" if body is not None else None)

    def _patch(self, resource: str, model: Any, spec: str, model_cls: Optional[type] = None) -> Any:
        return self.execute("PATCH", resource, spec, body=self._model_body(model, model_cls, patch=True),
                            content_type="application/json")

    def _put(self, resource: str, model: Any, spec: str, model_cls: Optional[type] = None, *,
             query: Optional[Mapping[str, Any]] = None) -> Any:
        body = None if model is None else self._model_body(model, model_cls)
        return self.execute("PUT", resource, spec, query=query, body=body,
                            content_type="application/json" if body is not None else None)

    def _delete(self, resource: str, spec: str = "bool", query: Optional[Mapping[str, Any]] = None) -> Any:
        return self.execute("DELETE", resource, spec, query=query)

    def _put_file(self, resource: str, file_name: str, file_bytes: bytes, spec: str,
                  query: Optional[Mapping[str, Any]] = None) -> Any:
        body, ctype = encode_multipart([(file_name, file_bytes)])
        return self.execute("PUT", resource, spec, query=query, body=body, content_type=ctype)

    def _post_files(self, resource: str, model: Any, files: Iterable[Any], spec: str,
                    query: Optional[Mapping[str, Any]] = None) -> Any:
        model_json = self._model_body(model, None).decode("utf-8")
        body, ctype = encode_multipart([(f.file_name, f.file_bytes) for f in files], model_json=model_json)
        return self.execute("POST", resource, spec, query=query, body=body, content_type=ctype)

    def _default(self, spec: str, query: Optional[Mapping[str, Any]] = None, id: Optional[int] = None) -> Any:
        resource = f"{self.resource_url}/Default" + (f"/{id}" if id is not None else "")
        return self._get(resource, spec, query)

    def _post_batch(self, resource: str, models: Sequence[Any], spec: str, model_cls: Optional[type] = None) -> List[Any]:
        return self.execute_batch("POST", resource, spec, body=self._batch_body(models, model_cls))

    def _patch_batch(self, resource: str, models: Sequence[Any], spec: str, model_cls: Optional[type] = None) -> List[Any]:
        return self.execute_batch("PATCH", resource, spec, body=self._batch_body(models, model_cls, patch=True))

    def _put_batch(self, resource: str, models: Sequence[Any], spec: str, model_cls: Optional[type] = None) -> List[Any]:
        return self.execute_batch("PUT", resource, spec, body=self._batch_body(models, model_cls))

    def _delete_batch(self, resource: str, ids: Sequence[int]) -> List[Any]:
        if not 1 <= len(ids) <= 50:
            raise IdokladValidationException("Items count is not within required range <1, 50>.")
        body = json.dumps({"Items": list(ids)}).encode("utf-8")
        return self.execute_batch("DELETE", resource, "model:DeleteResultModel", body=body)


def parse_data(spec: str, data: Any) -> Any:
    """Data z ApiResult podle specifikace: model:X, list:..., page:model:X, bool, str, int, any…"""
    if data is None:
        return None
    if spec.startswith("page:"):
        inner = spec[5:]
        if not isinstance(data, dict):
            return data
        return Page([from_json_value(inner, i) for i in data.get("Items") or []],
                    int(data.get("TotalItems") or 0), int(data.get("TotalPages") or 0))
    if spec == "bool":
        return bool(data)
    if spec in ("str", "any"):
        return data
    return from_json_value(spec, data)


def encode_multipart(files: List[Any], *, model_json: Optional[str] = None) -> Any:
    """multipart/form-data jako PutFileAsync/PostFilesAsync v C# (pole souboru "file", modelu "model")."""
    boundary = "--" + uuid.uuid4().hex
    parts = []
    if model_json is not None:
        parts.append(
            f"--{boundary}\r\nContent-Type: text/plain; charset=utf-8\r\n"
            f'Content-Disposition: form-data; name=model\r\n\r\n'.encode("utf-8") + model_json.encode("utf-8") + b"\r\n"
        )
    for name, content in files:
        safe = str(name).replace('"', "_")
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{safe}"\r\n'
            f"Content-Type: application/octet-stream\r\n\r\n".encode("utf-8") + content + b"\r\n"
        )
    body = b"".join(parts) + f"--{boundary}--\r\n".encode("ascii")
    return body, f"multipart/form-data; boundary={boundary}"


def model_cls(name: str) -> type:
    return MODELS[name]
