"""Modely skupiny cash_register – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class CashRegisterListGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_initial_state: Optional[Union[datetime, date]] = model_field('DateInitialState', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    initial_state: Optional[Decimal] = model_field('InitialState', 'decimal', None)
    is_default: bool = model_field('IsDefault', 'bool', False)
    is_eet: bool = model_field('IsEet', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)


@register
@dataclass
class CashRegisterGetModel(CashRegisterListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)


@register
@dataclass
class CashRegisterPatchModel(ValidatableModel):
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_initial_state: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateInitialState', 'datetime', None, validators=(V.RequiredIfHasValue('InitialState'), V.DateTimeRange(),), nullable_property=True)
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    initial_state: Union[Optional[Decimal], NullableProperty] = model_field('InitialState', 'decimal', None, validators=(V.NullableRange(0.0, 1.7976931348623157e308), V.RequiredIfHasValue('DateInitialState'),), nullable_property=True)
    is_default: Optional[bool] = model_field('IsDefault', 'bool', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(100), V.NotEmptyString(),))


@register
@dataclass
class CashRegisterPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_initial_state: Optional[Union[datetime, date]] = model_field('DateInitialState', 'datetime', None, validators=(V.RequiredIfHasValue('InitialState'), V.DateTimeRange(),))
    initial_state: Optional[Decimal] = model_field('InitialState', 'decimal', None, validators=(V.RequiredIfHasValue('DateInitialState'), V.Range(0.0, 1.7976931348623157e308),))
    is_default: Optional[bool] = model_field('IsDefault', 'bool', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(), V.StringLength(100),))


__all__ = ['CashRegisterListGetModel', 'CashRegisterGetModel', 'CashRegisterPatchModel', 'CashRegisterPostModel']
