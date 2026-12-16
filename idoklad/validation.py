"""Validace modelů – přepis validačních atributů C# SDK (IdokladSdk.Validation).

Každý validátor je volán jako `validator(value, model, meta) -> Optional[str]`, kde
`value` je surová hodnota pole (může být NullableProperty), `model` je validovaná instance
a `meta` metadata pole. Vrací chybovou zprávu, nebo None.

Pořadí jako v ModelValidator: nejprve Required; pokud selže, ostatní validátory se přeskočí.
Vnořené modely a seznamy modelů se validují rekurzivně (názvy např. "Items[0].Name").
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import re
from decimal import Decimal, InvalidOperation
from enum import Enum
from typing import Any, Dict, List, Optional

from .models.base import (
    IdokladModel,
    ModelValidationResult,
    NullableProperty,
    PropertyValidationResult,
    unwrap,
)

INT_MAX = 2147483647


# ----------------------------------------------------------------------------- helpers
def _not_set(raw: Any, meta: Dict[str, Any]) -> bool:
    """C# NullableProperty bez hodnoty (IsSet = false) – v Pythonu None u nullable_property pole."""
    return meta.get("nullable_property", False) and raw is None


def _dep(model: IdokladModel, name: str) -> Any:
    return model.get_json(name)


def _eq(a: Any, b: Any) -> bool:
    if a is None or b is None:
        return a is None and b is None
    try:
        if isinstance(a, (int, float, Decimal)) and isinstance(b, (int, float, Decimal)) and not isinstance(a, bool):
            return Decimal(str(a)) == Decimal(str(b))
    except InvalidOperation:
        pass
    return a == b


def _to_datetime(v: Any) -> Optional[dt.datetime]:
    if v is None:
        return None
    if isinstance(v, dt.datetime):
        return v.replace(tzinfo=None) if v.tzinfo is None else v.astimezone(dt.timezone.utc).replace(tzinfo=None)
    if isinstance(v, dt.date):
        return dt.datetime(v.year, v.month, v.day)
    return _parse_date(str(v))


def _parse_date(s: str) -> dt.datetime:
    parts = [int(p) for p in s.split("-")]
    return dt.datetime(*parts)


class Validator:
    is_required = False
    error_message: Optional[str] = None

    def __init_subclass__(cls, **kwargs: Any) -> None:
        """Každý validátor přijme volitelný error_message (jako ErrorMessage atributů v C#).

        Pokud ho konstruktor podtřídy sám nezpracuje, uloží se zde a nahradí výchozí chybovou hlášku.
        """
        super().__init_subclass__(**kwargs)
        init = cls.__dict__.get("__init__")
        call = cls.__dict__.get("__call__")
        if init is not None and "error_message" not in init.__code__.co_varnames[: init.__code__.co_argcount]:
            def __init__(self, *args: Any, error_message: Optional[str] = None, __init=init, **kw: Any) -> None:
                __init(self, *args, **kw)
                if error_message is not None:
                    self.error_message = error_message
            cls.__init__ = __init__  # type: ignore[assignment]
        if call is not None:
            def __call__(self, value: Any, model: Any, meta: Dict[str, Any], __call=call) -> Optional[str]:
                result = __call(self, value, model, meta)
                if result and self.error_message:
                    return self.error_message
                return result
            cls.__call__ = __call__  # type: ignore[assignment]

    def __init__(self, error_message: Optional[str] = None) -> None:
        if error_message is not None:
            self.error_message = error_message

    def __call__(self, value: Any, model: IdokladModel, meta: Dict[str, Any]) -> Optional[str]:  # pragma: no cover
        raise NotImplementedError

    def __repr__(self) -> str:
        args = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({args})"


# ----------------------------------------------------------------------------- základní
class Required(Validator):
    is_required = True

    def __init__(self, allow_empty_strings: bool = False, error_message: Optional[str] = None) -> None:
        self.allow_empty_strings = allow_empty_strings
        self.error_message = error_message

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None or (isinstance(v, str) and not self.allow_empty_strings and not v.strip()):
            return self.error_message or f"The {meta['json']} field is required."
        return None


class StringLength(Validator):
    def __init__(self, maximum_length: int, minimum_length: int = 0, error_message: Optional[str] = None) -> None:
        self.maximum_length = maximum_length
        self.error_message = error_message
        self.minimum_length = minimum_length

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None:
            return None
        n = len(str(v))
        if n > self.maximum_length or n < self.minimum_length:
            if self.minimum_length:
                return f"The field {meta['json']} must be a string with a minimum length of {self.minimum_length} and a maximum length of {self.maximum_length}."
            return f"The field {meta['json']} must be a string with a maximum length of {self.maximum_length}."
        return None


class Range(Validator):
    """RangeAttribute – None je platné. Podporuje čísla i data (Range(typeof(DateTime), ...))."""

    def __init__(self, minimum: Any, maximum: Any, type: Optional[str] = None, error_message: Optional[str] = None) -> None:
        self.error_message = error_message
        self.type = type
        self.minimum = minimum
        self.maximum = maximum

    def _conv(self, v: Any) -> Any:
        if self.type == "DateTime":
            return _to_datetime(v)
        return Decimal(str(v))

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None:
            return None
        if isinstance(v, Enum):
            v = v.value
        try:
            cv = self._conv(v)
            lo, hi = self._conv(self.minimum), self._conv(self.maximum)
        except (InvalidOperation, ValueError, TypeError):
            return f"The field {meta['json']} has invalid value {v!r}."
        if cv < lo or cv > hi:
            return f"The field {meta['json']} must be between {self.minimum} and {self.maximum}."
        return None


class NullableRange(Range):
    pass


class MinValue(Range):
    def __init__(self, minimum: Any, type: Optional[str] = None) -> None:
        super().__init__(minimum, INT_MAX if type is None else str(INT_MAX), type=type)


class DecimalRange(Range):
    def __init__(self) -> None:
        super().__init__(Decimal("-99999999999999.9999"), Decimal("99999999999999.9999"))


class DateTimeRange(Range):
    """[DateTime] atribut – rozsah 1753-01-01 až 9999-12-31."""

    def __init__(self) -> None:
        super().__init__("1753-1-1", "9999-12-31", type="DateTime")


class RequiredNonDefault(Range):
    def __init__(self) -> None:
        super().__init__(1, INT_MAX)

    def __call__(self, value, model, meta):
        return f"The {meta['json']} field is required" if super().__call__(value, model, meta) else None


class CannotEqual(Validator):
    def __init__(self, invalid_value: Any, reason: Optional[str] = None) -> None:
        self.invalid_value = invalid_value
        self.reason = reason

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is not None and _eq(v, self.invalid_value):
            return f"The {meta['json']} field value:{v} is not valid. {self.reason or ''}".strip()
        return None


class NullableForeignKey(CannotEqual):
    def __init__(self) -> None:
        super().__init__(0)


class CannotEqualIf(Validator):
    def __init__(self, invalid_value: Any, dependent_property: str, target_value: Any) -> None:
        self.invalid_value = invalid_value
        self.dependent_property = dependent_property
        self.target_value = target_value

    def __call__(self, value, model, meta):
        if _not_set(value, meta):
            return None
        dep, v = _dep(model, self.dependent_property), unwrap(value)
        if dep is not None and v is not None and _eq(dep, self.target_value) and _eq(v, self.invalid_value):
            return f"The field {meta['json']} cannot be {self.invalid_value} if {self.dependent_property} is {self.target_value}"
        return None


class NotEmptyString(Validator):
    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is not None and re.fullmatch(r"\s*", str(v)):
            return f"The field {meta['json']} cannot be empty."
        return None


class RegularExpression(Validator):
    """Jako .NET RegularExpressionAttribute: None/"" je platné, shoda musí pokrýt celý řetězec."""

    def __init__(self, pattern: str, error_message: Optional[str] = None) -> None:
        self.pattern = pattern
        self.error_message = error_message
        self._re = re.compile(pattern)

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None or v == "":
            return None
        m = self._re.search(str(v))
        if not m or m.start() != 0 or m.end() != len(str(v)):
            return self.error_message or f"The field {meta['json']} must match the regular expression '{self.pattern}'."
        return None


class BankAccountNumber(RegularExpression):
    def __init__(self) -> None:
        super().__init__(r"^(\d*|(\d+-\d+))$")


class Color(RegularExpression):
    def __init__(self) -> None:
        super().__init__(r"^#[A-Fa-f0-9]{6}$", "Color value has to be in hexadecimal format (#rrbbgg or #RRBBGG).")


EMAIL_REGEX = (
    r"^((([a-zA-Z]|\d|[!#\$%&'\*\+\-\/=\?\^_`{\|}~]|[ -퟿豈-﷏ﷰ-￯])+(\.([a-zA-Z]|\d|[!#\$%&'\*\+\-\/=\?\^_`{\|}~]|"
    r"[ -퟿豈-﷏ﷰ-￯])+)*)|((\x22)((((\x20|\x09)*(\x0d\x0a))?(\x20|\x09)+)?(([\x01-\x08\x0b\x0c\x0e-\x1f\x7f]|\x21|"
    r"[\x23-\x5b]|[\x5d-\x7e]|[ -퟿豈-﷏ﷰ-￯])|(\\([\x01-\x09\x0b\x0c\x0d-\x7f]|[ -퟿豈-﷏ﷰ-￯]))))*"
    r"(((\x20|\x09)*(\x0d\x0a))?(\x20|\x09)+)?(\x22)))@((([a-zA-Z]|\d|[ -퟿豈-﷏ﷰ-￯])|(([a-zA-Z]|\d|"
    r"[ -퟿豈-﷏ﷰ-￯])([a-zA-Z]|\d|-|\.|_|~|[ -퟿豈-﷏ﷰ-￯])*([a-zA-Z]|\d|"
    r"[ -퟿豈-﷏ﷰ-￯])))\.)+(([a-zA-Z]|[ -퟿豈-﷏ﷰ-￯])|(([a-zA-Z]|"
    r"[ -퟿豈-﷏ﷰ-￯])([a-zA-Z]|\d|-|\.|_|~|[ -퟿豈-﷏ﷰ-￯])*([a-zA-Z]|"
    r"[ -퟿豈-﷏ﷰ-￯])))\.?$"
)


class Email(RegularExpression):
    def __init__(self) -> None:
        super().__init__(EMAIL_REGEX, None)


class EmailCollection(Validator):
    _re = re.compile(EMAIL_REGEX)

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None:
            return None
        if all(x is not None and self._re.search(x) for x in v):
            return None
        return f"The field {meta['json']} contains invalid e-mail address."


class VatIdentificationNumber(RegularExpression):
    def __init__(self) -> None:
        super().__init__(r"^((CZ){1}[0-9]{8,10}|(SK){1}[0-9]{10})$", "The VAT ID is not in the right format.")


def is_vat_identification_number_sk_valid(value: Optional[str]) -> bool:
    if not value:
        return True
    return len(value) == 10 and bool(re.fullmatch(r"\d{10}", value)) and int(value) % 11 == 0


class VatIdentificationNumberSk(Validator):
    def __call__(self, value, model, meta):
        return None if is_vat_identification_number_sk_valid(unwrap(value)) else "The VAT ID is not in the right format."


def is_iban_valid(iban: str) -> bool:
    s = re.sub(r"\s+", "", iban).upper()
    if not re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]{10,30}", s):
        return False
    rearranged = s[4:] + s[:4]
    digits = "".join(str(int(ch, 36)) for ch in rearranged)
    return int(digits) % 97 == 1


class Iban(Validator):
    def __call__(self, value, model, meta):
        v = unwrap(value)
        if not v or is_iban_valid(v):
            return None
        return f"The field {meta['json']} is not a valid IBAN."


# ----------------------------------------------------------------------------- data
class DateGreaterOrEqualThan(Validator):
    def __init__(self, date_time: str, allow_null: bool = False) -> None:
        self.date_time = date_time
        self.allow_null = allow_null
        self._min = _parse_date(date_time)

    def __call__(self, value, model, meta):
        if _not_set(value, meta):
            return None
        v = _to_datetime(unwrap(value))
        if v is None and self.allow_null:
            return None
        if v is not None and v >= self._min:
            return None
        return f"The field {meta['json']} is invalid. Must be greater or equal {self._min:%Y-%m-%d}"


class DateGreaterOrEqualThanToday(Validator):
    def __call__(self, value, model, meta):
        if _not_set(value, meta):
            return None
        v = _to_datetime(unwrap(value))
        if v is None or v.date() < dt.datetime.utcnow().date():
            return f"The field {meta['json']} is invalid. Must be greater or equal than today"
        return None


class DateGreaterThanOrEqualThanAnotherDate(Validator):
    def __init__(self, other_property_name: str, allow_default_date: bool = False) -> None:
        self.other_property_name = other_property_name
        self.allow_default_date = allow_default_date

    def __call__(self, value, model, meta):
        v = _to_datetime(unwrap(value))
        if v is None:
            return None
        if self.allow_default_date and v == dt.datetime(1753, 1, 1):
            return None
        other = _to_datetime(_dep(model, self.other_property_name))
        if other is not None and v < other:
            return f"The {meta['json']} cannot be earlier than the {self.other_property_name}"
        return None


# ----------------------------------------------------------------------------- závislé
class RequiredIf(Validator):
    def __init__(self, dependent_property: str, target_value: Any, error_message: Optional[str] = None) -> None:
        self.dependent_property = dependent_property
        self.target_value = target_value
        self.error_message = error_message

    def __call__(self, value, model, meta):
        if _not_set(value, meta):
            return None
        dep = _dep(model, self.dependent_property)
        if (dep is None and self.target_value is None) or (dep is not None and _eq(dep, self.target_value)):
            if Required()(value, model, meta):
                return self.error_message or f"The {meta['json']} field is required if {self.dependent_property} is {self.target_value}."
        return None


class RequiredIfHasValue(Validator):
    def __init__(self, dependent_property: str, error_message: Optional[str] = None) -> None:
        self.dependent_property = dependent_property
        self.error_message = error_message

    def __call__(self, value, model, meta):
        if _dep(model, self.dependent_property) is not None and unwrap(value) is None:
            return self.error_message or f"The {meta['json']} field is required if {self.dependent_property} has value."
        return None


class NullIf(Validator):
    def __init__(self, dependent_property: str, target_value: Any) -> None:
        self.dependent_property = dependent_property
        self.target_value = target_value

    def __call__(self, value, model, meta):
        if _not_set(value, meta):
            return None
        dep = _dep(model, self.dependent_property)
        if dep is not None and _eq(dep, self.target_value) and unwrap(value) is not None:
            return f"The field {meta['json']} cannot be set if {self.dependent_property} is {self.target_value}"
        return None


class NullOrEmptyStringIf(Validator):
    def __init__(self, dependent_property: str, target_value: Any) -> None:
        self.dependent_property = dependent_property
        self.target_value = target_value

    def __call__(self, value, model, meta):
        dep = _dep(model, self.dependent_property)
        if dep is not None and _eq(dep, self.target_value) and unwrap(value):
            return f"The field {meta['json']} must be null or empty if {self.dependent_property} is {self.target_value}"
        return None


class DecimalZeroOrDefaultIf(Validator):
    def __init__(self, dependent_property: str, target_value: Any) -> None:
        self.dependent_property = dependent_property
        self.target_value = target_value

    def __call__(self, value, model, meta):
        if _not_set(value, meta):
            return None
        v, dep = unwrap(value), _dep(model, self.dependent_property)
        if v is not None and Decimal(str(v)) != 0 and dep is not None and _eq(dep, self.target_value):
            return f"The field {meta['json']} must be zero or null if {self.dependent_property} is {self.target_value}"
        return None


class DecimalGreaterThanZero(Validator):
    """V C# SDK je kontrola prázdná (vždy úspěch) – zachováno kvůli shodě."""

    def __call__(self, value, model, meta):
        return None


# ----------------------------------------------------------------------------- kolekce
class CollectionRange(Validator):
    def __init__(self, min_length: int = 0, max_length: int = INT_MAX, allow_null: bool = False) -> None:
        self.min_length = min_length
        self.max_length = max_length
        self.allow_null = allow_null

    def _ok(self, n: int) -> bool:
        return self.min_length <= n <= self.max_length

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None:
            return None if self.allow_null else f"{meta['json']} must be a collection with length within required range <{self.min_length}, {self.max_length}>."
        if not self._ok(len(v)):
            return f"{meta['json']} count is not within required range <{self.min_length}, {self.max_length}>. Actual length is {len(v)}"
        return None


class MinCollectionLength(CollectionRange):
    def __init__(self, min_length: int, allow_null: bool = False) -> None:
        super().__init__(min_length, INT_MAX, allow_null)

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v is None:
            return None if self.allow_null else f"{meta['json']} can not be null. Must have at least {self.min_length} elements."
        if len(v) < self.min_length:
            return f"{meta['json']} must have at least {self.min_length} elements. Actual number of elements is {len(v)}"
        return None


# ----------------------------------------------------------------------------- IČO, číselné řady, soubory
def identification_number_validation(value: Optional[str]) -> str:
    """Kontrola IČO (mod 11). Vrací 'NoValue', 'BadFormat', 'CheckFailed' nebo 'Ok'."""
    if not value:
        return "NoValue"
    if not re.fullmatch(r"[0-9]{8}", value):
        return "BadFormat"
    weights = [2, 3, 4, 5, 6, 7, 8]
    digits = list(reversed(value[:7]))
    total = sum(int(d) * w for d, w in zip(digits, weights))
    result = (11 - total % 11) % 10
    return "Ok" if str(result) == value[7] else "CheckFailed"


class IdentificationNumberPost(Validator):
    def __init__(self, has_no_identification_number: str) -> None:
        self.has_no_identification_number = has_no_identification_number

    def __call__(self, value, model, meta):
        ico = unwrap(value)
        has_no = bool(_dep(model, self.has_no_identification_number) or False)
        if ico != "" and has_no:
            return "Cannot update IdentificationNumber if HasNoIdentificationNumber field is set to true"
        if not has_no:
            if ico == "":
                return "IdentificationNumber is required if HasNoIdentificationNumber field is set to false"
            if identification_number_validation(ico) != "Ok":
                return "IdentificationNumber is not valid"
        return None


class IdentificationNumberPatch(Validator):
    def __init__(self, has_no_identification_number: str) -> None:
        self.has_no_identification_number = has_no_identification_number

    def __call__(self, value, model, meta):
        ico = unwrap(value)
        has_no = _dep(model, self.has_no_identification_number)
        if (ico is not None and has_no is None) or (ico is None and has_no is not None):
            return "Both or neither fields HasNoIdentificationNumber and IdentificationNumber must be filled"
        if ico is not None:
            if ico != "" and has_no:
                return "Cannot update IdentificationNumber if HasNoIdentificationNumber field is set to true"
            if not has_no:
                if ico == "":
                    return "IdentificationNumber is required if HasNoIdentificationNumber field is set to false"
                if identification_number_validation(ico) != "Ok":
                    return "IdentificationNumber is not valid"
        return None


MAX_DOCUMENT_NUMBER_LENGTH = 10


def replace_date_values(number_format: str, date: dt.datetime) -> str:
    r = number_format
    r = r.replace("{RR}", date.strftime("%y")).replace("{RRRR}", str(date.year))
    r = r.replace("{M}", str(date.month)).replace("{MM}", f"{date.month:02d}")
    r = r.replace("{D}", str(date.day)).replace("{DD}", f"{date.day:02d}")
    return r


def number_generator(number_format: str, date: dt.datetime, number: int) -> str:
    r = replace_date_values(number_format, date).replace("{N}", str(number))
    for width in range(2, 11):
        r = r.replace("{" + "N" * width + "}", str(number).zfill(width))
    return r


class NumericSequenceNumberFormat(Validator):
    def __init__(self, document_number_property: str) -> None:
        self.document_number_property = document_number_property

    def __call__(self, value, model, meta):
        fmt = unwrap(value)
        if fmt is None:
            return None
        doc_no = int(_dep(model, self.document_number_property) or 0)
        ok = bool(re.search(r"\{N+?\}", fmt)) and len(number_generator(fmt, dt.datetime.utcnow(), doc_no + 1)) <= MAX_DOCUMENT_NUMBER_LENGTH
        if not ok:
            return ("Invalid number format. The field must contain the {N} variable meant for increasing the serial "
                    "number and can have a maximum of 10 characters.")
        return None


class LogoAndSignatureExtension(Validator):
    ALLOWED = (".png", ".jpeg", ".jpg", ".gif")

    def __call__(self, value, model, meta):
        name = unwrap(value) or ""
        ext = "." + name.split(".")[-1].lower()
        if ext not in self.ALLOWED:
            return f"The extension {ext} is not allowed. Allowed extensions: {', '.join(self.ALLOWED)}"
        return None


# ----------------------------------------------------------------------------- specifické
class ReceivedInvoiceRequiredId(RequiredNonDefault):
    def __init__(self, allow_zero_for_tax_document: bool = False) -> None:
        super().__init__()
        self.allow_zero_for_tax_document = allow_zero_for_tax_document

    def __call__(self, value, model, meta):
        v = unwrap(value)
        if v == 0:
            from .enums import ReceivedDocumentType

            doc_type = model.get_json("DocumentType")
            if model.get_json("InboxId") is not None or (
                self.allow_zero_for_tax_document and _eq(doc_type, ReceivedDocumentType.ReceivedTaxDocument)
            ):
                return None
        return super().__call__(value, model, meta)


class ReceivedInvoiceMaturityDate(DateGreaterThanOrEqualThanAnotherDate):
    def __init__(self) -> None:
        super().__init__("DateOfIssue")

    def __call__(self, value, model, meta):
        from .enums import ReceivedDocumentType

        if model.get_json("InboxId") is not None or _eq(model.get_json("DocumentType"), ReceivedDocumentType.ReceivedTaxDocument):
            return None
        return super().__call__(value, model, meta)


class CopyCountEndOnRecurringInvoice(Validator):
    def __init__(self, type_of_end: str) -> None:
        self.type_of_end = type_of_end

    def __call__(self, value, model, meta):
        from .enums import RecurrenceTypeOfEnd

        if _not_set(value, meta):
            return None
        if _eq(_dep(model, self.type_of_end), RecurrenceTypeOfEnd.AfterNumberCreated) and unwrap(value) is None:
            return f"The field {meta['json']} is required for RecurrenceTypeOfEnd.AfterNumberCreated"
        return None


class DateOfEndOnRecurringInvoice(Validator):
    def __init__(self, type_of_end: str) -> None:
        self.type_of_end = type_of_end

    def __call__(self, value, model, meta):
        from .enums import RecurrenceTypeOfEnd

        if _not_set(value, meta):
            return None
        if _eq(_dep(model, self.type_of_end), RecurrenceTypeOfEnd.OnSpecificDate) and unwrap(value) is None:
            return f"The field {meta['json']} is required for RecurrenceTypeOfEnd.OnSpecificDate"
        return None


class IssueLastDayOfMonthOnRecurringInvoice(Validator):
    def __init__(self, type_of_end: str, recurrence_count: str) -> None:
        self.type_of_end = type_of_end
        self.recurrence_count = recurrence_count

    def __call__(self, value, model, meta):
        from .enums import RecurrenceType

        if unwrap(value):
            if not _eq(_dep(model, self.type_of_end), RecurrenceType.Months):
                return f"For the field {meta['json']} is valid only RecurrenceType.Months"
            if _dep(model, self.recurrence_count) != 1:
                return f"For the field {meta['json']} is valid only RecurrenceCount equals 1"
        return None


# ----------------------------------------------------------------------------- běh validace
def validate_model(model: IdokladModel) -> ModelValidationResult:
    invalid: Dict[str, PropertyValidationResult] = {}
    _validate(model, "", invalid)
    return ModelValidationResult(invalid)


def _validate(model: IdokladModel, prefix: str, invalid: Dict[str, PropertyValidationResult]) -> None:
    for f in dataclasses.fields(model):
        meta = f.metadata
        if "json" not in meta:
            continue
        raw = getattr(model, f.name)
        name = f"{prefix}.{meta['json']}" if prefix else meta["json"]
        errors = _validate_property(raw, model, meta)
        if errors:
            invalid[name] = PropertyValidationResult(name, errors)
        value = unwrap(raw)
        if isinstance(value, IdokladModel):
            _validate(value, name, invalid)
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, IdokladModel):
                    _validate(item, f"{name}[{i}]", invalid)


def _validate_property(raw: Any, model: IdokladModel, meta: Dict[str, Any]) -> List[str]:
    validators = meta.get("validators") or ()
    required = next((v for v in validators if v.is_required), None)
    if required is not None:
        err = required(raw, model, meta)
        if err:
            return [err]
    errors = []
    for v in validators:
        if v is required:
            continue
        err = v(raw, model, meta)
        if err:
            errors.append(err)
    return errors


__all__ = [name for name in dir() if not name.startswith("_")]
