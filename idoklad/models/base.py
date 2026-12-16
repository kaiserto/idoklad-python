"""Základ datových modelů – obdoba ValidatableModel / Newtonsoft serializace v C# SDK.

Každý model je dataclass, jehož pole nesou v `metadata`:
    json         – název vlastnosti v API (PascalCase, jako v C# SDK)
    type         – typová specifikace: int, decimal, float, str, bool, datetime, bytes, any,
                   enum:<Name>, model:<Name>, list:<spec>
    validators   – n-tice validátorů (idoklad.validation)
    nullable_property – vlastnost je v C# NullableProperty<T> (PATCH může poslat explicitní null)

Serializace:
    POST/PUT  – posílá všechna pole (None jako null), jako CommonJsonSerializerSettings
    PATCH     – posílá jen pole, která nejsou None; NullableProperty(None) pošle explicitní null
"""

from __future__ import annotations

import base64
import dataclasses
import datetime as dt
from decimal import Decimal
from enum import Enum
from typing import Any, Dict, Generic, List, Optional, Type, TypeVar

T = TypeVar("T")

# Registry: název třídy -> Python třída (plní generované moduly přes @register).
MODELS: Dict[str, Type["IdokladModel"]] = {}

DEFAULT_DATE = "1753-01-01"  # iDoklad používá jako „žádné datum“


class NullableProperty(Generic[T]):
    """Obdoba C# NullableProperty<T>: odliší „nenastaveno“ od „nastavit na null“ v PATCH.

        patch.date_of_maturity = NullableProperty(None)   # pošle "DateOfMaturity": null
        patch.date_of_maturity = date(2026, 12, 31)        # pošle hodnotu
        patch.date_of_maturity = None                      # nepošle nic
    """

    __slots__ = ("value",)

    def __init__(self, value: Optional[T] = None) -> None:
        self.value = value

    @property
    def is_set(self) -> bool:
        return True

    def __eq__(self, other: object) -> bool:
        if isinstance(other, NullableProperty):
            return self.value == other.value
        return self.value == other

    def __hash__(self) -> int:
        return hash(self.value)

    def __repr__(self) -> str:
        return f"NullableProperty({self.value!r})"


def unwrap(value: Any) -> Any:
    return value.value if isinstance(value, NullableProperty) else value


def model_field(json: str, type: str, default: Any = None, *, validators: tuple = (),
                nullable_property: bool = False, default_factory: Any = None) -> Any:
    meta = {"json": json, "type": type, "validators": validators, "nullable_property": nullable_property}
    if default_factory is not None:
        return dataclasses.field(default_factory=default_factory, metadata=meta)
    return dataclasses.field(default=default, metadata=meta)


def register(cls: Type["IdokladModel"]) -> Type["IdokladModel"]:
    MODELS[cls.__name__] = cls
    return cls


# --------------------------------------------------------------------------- serializace
def format_datetime(value: Any) -> str:
    """Formát CommonJsonSerializerSettings: yyyy-MM-ddTHH:mm:ss.fff (UTC)."""
    if isinstance(value, dt.datetime):
        if value.tzinfo is not None:
            value = value.astimezone(dt.timezone.utc).replace(tzinfo=None)
        return value.strftime("%Y-%m-%dT%H:%M:%S.") + f"{value.microsecond // 1000:03d}"
    if isinstance(value, dt.date):
        return value.strftime("%Y-%m-%dT00:00:00.000")
    return str(value)


def to_json_value(value: Any, *, patch: bool = False) -> Any:
    value = unwrap(value)
    if value is None:
        return None
    if isinstance(value, IdokladModel):
        return value.to_dict(patch=patch)
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, (bool, Decimal, int, float, str)):
        return value
    if isinstance(value, (dt.date, dt.datetime)):
        return format_datetime(value)
    if isinstance(value, (bytes, bytearray)):
        return base64.b64encode(bytes(value)).decode("ascii")
    if isinstance(value, (list, tuple, set)):
        return [to_json_value(v, patch=patch) for v in value]
    if isinstance(value, dict):
        return {k: to_json_value(v, patch=patch) for k, v in value.items()}
    return value


def parse_datetime(value: Any) -> Any:
    """ISO datum z API -> datetime; '1753-01-01' (výchozí datum iDokladu) -> None."""
    if value is None or isinstance(value, (dt.datetime, dt.date)):
        return value
    s = str(value)
    if s.startswith(DEFAULT_DATE) or s.startswith("0001-01-01"):
        return None
    tz = None
    if s.endswith("Z"):
        s, tz = s[:-1], dt.timezone.utc
    elif len(s) > 19 and s[-6] in "+-" and s[-3] == ":":
        s, offset = s[:-6], s[-6:]
        sign = 1 if offset[0] == "+" else -1
        tz = dt.timezone(sign * dt.timedelta(hours=int(offset[1:3]), minutes=int(offset[4:6])))
    if "." in s:
        head, frac = s.split(".", 1)
        s = f"{head}.{frac[:6]}"
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            parsed = dt.datetime.strptime(s, fmt)
        except ValueError:
            continue
        if tz is not None:
            parsed = parsed.replace(tzinfo=tz).astimezone(dt.timezone.utc).replace(tzinfo=None)
        return parsed
    return value


def from_json_value(spec: str, value: Any) -> Any:
    if value is None:
        return None
    if spec.startswith("list:"):
        inner = spec[5:]
        return [from_json_value(inner, v) for v in value] if isinstance(value, list) else value
    if spec.startswith("model:"):
        cls = MODELS.get(spec[6:])
        return cls.from_dict(value) if cls is not None and isinstance(value, dict) else value
    if spec.startswith("enum:"):
        from .. import enums

        enum_cls = getattr(enums, spec[5:], None)
        if enum_cls is None:
            return value
        try:
            return enum_cls[value] if isinstance(value, str) else enum_cls(value)
        except (ValueError, KeyError):
            return value  # hodnota, kterou SDK ještě nezná – nevyhazovat
    if spec == "datetime":
        return parse_datetime(value)
    if spec == "decimal":
        return value if isinstance(value, Decimal) else Decimal(str(value))
    if spec == "int":
        return int(value) if isinstance(value, (int, float, Decimal)) and not isinstance(value, bool) else value
    if spec == "float":
        return float(value)
    if spec == "bytes":
        return base64.b64decode(value) if isinstance(value, str) else value
    return value


# --------------------------------------------------------------------------- model
M = TypeVar("M", bound="IdokladModel")


@dataclasses.dataclass
class IdokladModel:
    """Základ všech modelů. Neznámé vlastnosti z odpovědi API se uchovají v atributu `extra`."""

    @classmethod
    def json_fields(cls) -> Dict[str, dataclasses.Field]:
        """{JsonName: Field} – cache na třídě."""
        cache = cls.__dict__.get("_json_fields_cache")
        if cache is None:
            cache = {f.metadata["json"]: f for f in dataclasses.fields(cls) if "json" in f.metadata}
            setattr(cls, "_json_fields_cache", cache)
        return cache

    @classmethod
    def attr_for(cls, json_name: str) -> Optional[str]:
        f = cls.json_fields().get(json_name)
        return f.name if f else None

    def get_json(self, json_name: str) -> Any:
        """Hodnota podle C# názvu vlastnosti (pro validátory s nameof(...))."""
        attr = self.attr_for(json_name)
        return unwrap(getattr(self, attr)) if attr else None

    # --- deserializace
    @classmethod
    def from_dict(cls: Type[M], data: Dict[str, Any]) -> M:
        fields = cls.json_fields()
        kwargs, extra = {}, {}
        for key, value in (data or {}).items():
            f = fields.get(key)
            if f is None:
                extra[key] = value
            else:
                kwargs[f.name] = from_json_value(f.metadata["type"], value)
        obj = cls(**kwargs)
        if extra:
            object.__setattr__(obj, "extra", extra)
        return obj

    # --- serializace
    def to_dict(self, *, patch: bool = False) -> Dict[str, Any]:
        out: Dict[str, Any] = {}
        for json_name, f in self.json_fields().items():
            value = getattr(self, f.name)
            if patch and value is None:
                continue
            out[json_name] = to_json_value(value, patch=patch)
        return out

    def convert(self, target: Type[M]) -> M:
        """Převede model na jiný typ podle shodných vlastností (např. DefaultGetModel -> PostModel).

        Obdoba DefaultModelPostContractResolver v C# SDK – pole, která cílový model nemá, se zahodí.
        """
        tf = target.json_fields()
        kwargs = {}
        for json_name, f in self.json_fields().items():
            if json_name in tf:
                kwargs[tf[json_name].name] = _convert_value(getattr(self, f.name), tf[json_name].metadata["type"])
        return target(**kwargs)

    # --- validace
    def validate(self) -> "ModelValidationResult":
        from ..validation import validate_model

        return validate_model(self)


def _convert_value(value: Any, spec: str) -> Any:
    if isinstance(value, IdokladModel) and spec.startswith("model:"):
        cls = MODELS.get(spec[6:])
        return value.convert(cls) if cls and not isinstance(value, cls) else value
    if isinstance(value, list) and spec.startswith("list:model:"):
        cls = MODELS.get(spec[11:])
        if cls:
            return [v.convert(cls) if isinstance(v, IdokladModel) and not isinstance(v, cls) else v for v in value]
    return value


@dataclasses.dataclass
class PropertyValidationResult:
    name: str
    errors: List[str]


@dataclasses.dataclass
class ModelValidationResult:
    invalid_properties: Dict[str, PropertyValidationResult]

    @property
    def is_valid(self) -> bool:
        return not self.invalid_properties
