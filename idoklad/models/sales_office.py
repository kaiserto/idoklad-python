"""Modely skupiny sales_office – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register


@register
@dataclass
class SalesOfficeListGetModel(IdokladModel):
    city: Optional[str] = model_field('City', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    designation: int = model_field('Designation', 'int', 0)
    id: int = model_field('Id', 'int', 0)
    is_registered_eet: bool = model_field('IsRegisteredEet', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None)
    street: Optional[str] = model_field('Street', 'str', None)


@register
@dataclass
class SalesOfficeGetModel(SalesOfficeListGetModel):
    country: Optional["CountryGetModel"] = model_field('Country', 'model:CountryGetModel', None)


__all__ = ['SalesOfficeListGetModel', 'SalesOfficeGetModel']
