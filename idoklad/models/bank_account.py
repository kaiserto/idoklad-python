"""Modely skupiny bank_account – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class BankAccountListGetModel(IdokladModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50),))
    bank_id: Optional[int] = model_field('BankId', 'int', None)
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None)
    date_initial_state: Optional[Union[datetime, date]] = model_field('DateInitialState', 'datetime', None)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    initial_state: Optional[Decimal] = model_field('InitialState', 'decimal', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(100),))
    is_default: bool = model_field('IsDefault', 'bool', False)
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    id: int = model_field('Id', 'int', 0)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)


@register
@dataclass
class BankAccountGetModel(BankAccountListGetModel):
    bank: Optional["BankGetModel"] = model_field('Bank', 'model:BankGetModel', None)


@register
@dataclass
class BankAccountPatchModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Union[Optional[int], NullableProperty] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_initial_state: Optional[Union[datetime, date]] = model_field('DateInitialState', 'datetime', None, validators=(V.RequiredIfHasValue('InitialState'), V.DateTimeRange(),))
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50), V.Iban(),))
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    initial_state: Optional[Decimal] = model_field('InitialState', 'decimal', None, validators=(V.RequiredIfHasValue('DateInitialState'),))
    is_default: Optional[bool] = model_field('IsDefault', 'bool', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(100), V.NotEmptyString(),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))


@register
@dataclass
class BankAccountPostModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_initial_state: Optional[Union[datetime, date]] = model_field('DateInitialState', 'datetime', None, validators=(V.RequiredIfHasValue('InitialState'), V.DateTimeRange(),))
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50), V.Iban(),))
    initial_state: Optional[Decimal] = model_field('InitialState', 'decimal', None, validators=(V.RequiredIfHasValue('DateInitialState'),))
    is_default: bool = model_field('IsDefault', 'bool', False)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(100), V.Required(),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))


__all__ = ['BankAccountListGetModel', 'BankAccountGetModel', 'BankAccountPatchModel', 'BankAccountPostModel']
