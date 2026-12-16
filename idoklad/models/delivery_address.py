"""Modely skupiny delivery_address – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register
from .base_models import ValidatableModel


@register
@dataclass
class DeliveryAddressGetModel(IdokladModel):
    city: Optional[str] = model_field('City', 'str', None)
    name: Optional[str] = model_field('Name', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    id: int = model_field('Id', 'int', 0)
    is_default: bool = model_field('IsDefault', 'bool', False)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None)
    street: Optional[str] = model_field('Street', 'str', None)


@register
@dataclass
class DeliveryAddressPatchModel(ValidatableModel):
    city: Optional[str] = model_field('City', 'str', None, validators=(V.StringLength(50),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    id: int = model_field('Id', 'int', 0)
    is_default: Optional[bool] = model_field('IsDefault', 'bool', None)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.StringLength(11),))
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.StringLength(100),))


@register
@dataclass
class DeliveryAddressPostModel(ValidatableModel):
    city: Optional[str] = model_field('City', 'str', None, validators=(V.StringLength(50),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(), V.StringLength(200),))
    is_default: bool = model_field('IsDefault', 'bool', False)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.StringLength(11),))
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.StringLength(100),))


@register
@dataclass
class DeliveryDocumentAddressGetModel(IdokladModel):
    contact_delivery_address_id: Optional[int] = model_field('ContactDeliveryAddressId', 'int', None)
    city: Optional[str] = model_field('City', 'str', None)
    name: Optional[str] = model_field('Name', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None)
    street: Optional[str] = model_field('Street', 'str', None)


__all__ = ['DeliveryAddressGetModel', 'DeliveryAddressPatchModel', 'DeliveryAddressPostModel', 'DeliveryDocumentAddressGetModel']
