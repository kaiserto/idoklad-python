"""Výjimky – názvy a hierarchie jako v IdokladSdk.Exceptions.

    IdokladBaseException
    ├── IdokladSdkException            – API vrátilo neúspěch (IsSuccess = false); nese api_result
    │   ├── IdokladBadRequestException       400   (rozšíření oproti C#: podtřídy podle HTTP kódu)
    │   ├── IdokladPaymentRequiredException  402
    │   ├── IdokladForbiddenException        403
    │   ├── IdokladNotFoundException         404
    │   ├── IdokladTooManyRequestsException  429
    │   └── IdokladServerException           5xx
    ├── IdokladUnavailableException    – 503, iDoklad je nedostupný (odstávka)
    ├── IdokladAuthorizationException  – 401 při získání tokenu
    └── IdokladTransportException      – síťová chyba (rozšíření)
    IdokladAuthenticationException     – chyba přihlášení (neplatné údaje, chybí application_id …)
    IdokladValidationException         – model neprošel validací před odesláním
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Dict, Optional

if TYPE_CHECKING:
    from .models.base import PropertyValidationResult
    from .response import ApiBatchResult, ApiResult


# Vysvětlení HTTP kódů česky (podle dokumentace iDoklad API v3) – připojuje se ke zprávě výjimky.
STATUS_HINTS_CS: Dict[int, str] = {
    400: "špatný formát požadavku nebo validační chyba (podrobnosti jsou ve zprávě API)",
    401: "nepřihlášený uživatel – neplatný nebo prošlý token, zkontrolujte Client ID / Client Secret",
    402: "operace vyžaduje vyšší předplatné iDokladu",
    403: "přístup odepřen – přihlaste se do webového iDokladu a vyřešte přechod na nižší předplatné",
    404: "záznam nebyl nalezen – špatné Id nebo neexistující endpoint",
    429: "překročen limit volání API (200 požadavků/min nebo měsíční kvóta podle tarifu)",
    500: "interní chyba serveru iDokladu – pokud přetrvává, kontaktujte podporu iDokladu s celým požadavkem",
    502: "chyba brány iDokladu – zkuste to později",
    503: "iDoklad je dočasně nedostupný (odstávka) – zkuste to později",
    504: "iDoklad neodpověděl včas – zkuste to později",
}


def status_hint(status: Optional[int]) -> Optional[str]:
    """Český popis HTTP kódu, nebo None."""
    if status is None:
        return None
    if status in STATUS_HINTS_CS:
        return STATUS_HINTS_CS[status]
    if status >= 500:
        return STATUS_HINTS_CS[500]
    return None


class IdokladBaseException(Exception):
    pass


class IdokladSdkException(IdokladBaseException):
    def __init__(self, api_result: "Optional[ApiResult]" = None, *, api_batch_result: "Optional[ApiBatchResult]" = None,
                 message: Optional[str] = None) -> None:
        self.api_result = api_result
        self.api_batch_result = api_batch_result
        if message is None:
            if api_batch_result is not None:
                message = "\r\n".join(r.message or "" for r in api_batch_result.results if not r.is_success)
            elif api_result is not None:
                message = api_result.message
        super().__init__(message or "Neúspěšná odpověď iDoklad API.")

    @property
    def status_code(self) -> Optional[int]:
        return self.api_result.status_code if self.api_result else None

    @property
    def error_code(self) -> Optional[int]:
        return self.api_result.error_code if self.api_result else None

    @property
    def hint(self) -> Optional[str]:
        """Český popis HTTP kódu (např. 402 → vyžaduje vyšší předplatné)."""
        return status_hint(self.status_code)

    def __str__(self) -> str:
        base = super().__str__()
        if self.api_result is not None:
            code = self.api_result.error_code
            code_name = getattr(code, "name", code)
            hint = self.hint
            return (f"HTTP {self.api_result.status_code}" + (f" ({code_name})" if code else "") + f": {base}"
                    + (f" [{hint}]" if hint else ""))
        return base


class IdokladBadRequestException(IdokladSdkException):
    pass


class IdokladPaymentRequiredException(IdokladSdkException):
    pass


class IdokladForbiddenException(IdokladSdkException):
    pass


class IdokladNotFoundException(IdokladSdkException):
    pass


class IdokladTooManyRequestsException(IdokladSdkException):
    pass


class IdokladServerException(IdokladSdkException):
    pass


_BY_STATUS = {400: IdokladBadRequestException, 402: IdokladPaymentRequiredException, 403: IdokladForbiddenException,
              404: IdokladNotFoundException, 429: IdokladTooManyRequestsException}


def exception_for(api_result: "ApiResult") -> IdokladSdkException:
    status = api_result.status_code or 0
    cls = IdokladServerException if status >= 500 else _BY_STATUS.get(status, IdokladSdkException)
    return cls(api_result)


class IdokladUnavailableException(IdokladBaseException):
    def __init__(self, message: str = "iDoklad je dočasně nedostupný (HTTP 503, odstávka) – zkuste to později.",
                 response: Any = None) -> None:
        super().__init__(message)
        self.response = response


class IdokladAuthorizationException(IdokladBaseException):
    def __init__(self, message: str = "HTTP 401: " + STATUS_HINTS_CS[401], response: Any = None) -> None:
        super().__init__(message)
        self.response = response


class IdokladTransportException(IdokladBaseException):
    pass


class IdokladAuthenticationException(IdokladBaseException):
    def __init__(self, message: str = "Authentication failed", authentication_error: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message)
        self.authentication_error = authentication_error


class IdokladValidationException(IdokladBaseException, ValueError):
    def __init__(self, message_or_properties: Any = "Model is not valid.") -> None:
        if isinstance(message_or_properties, dict):
            self.invalid_properties: "Dict[str, PropertyValidationResult]" = message_or_properties
            lines = ["Model is not valid."]
            for prop in message_or_properties.values():
                lines.extend(f"  {prop.name}: {e}" for e in prop.errors)
            message = "\n".join(lines)
        else:
            self.invalid_properties = {}
            message = str(message_or_properties)
        super().__init__(message)
