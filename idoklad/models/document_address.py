"""Modely skupiny document_address – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class DocumentAddressModel(IdokladModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None)
    bank_code: Optional[str] = model_field('BankCode', 'str', None)
    bank_name: Optional[str] = model_field('BankName', 'str', None)
    city: Optional[str] = model_field('City', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    country_name: Optional[str] = model_field('CountryName', 'str', None)
    email: Optional[str] = model_field('Email', 'str', None)
    fax: Optional[str] = model_field('Fax', 'str', None)
    firstname: Optional[str] = model_field('Firstname', 'str', None)
    iban: Optional[str] = model_field('Iban', 'str', None)
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None)
    mobile: Optional[str] = model_field('Mobile', 'str', None)
    nick_name: Optional[str] = model_field('NickName', 'str', None)
    phone: Optional[str] = model_field('Phone', 'str', None)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None)
    street: Optional[str] = model_field('Street', 'str', None)
    surname: Optional[str] = model_field('Surname', 'str', None)
    swift: Optional[str] = model_field('Swift', 'str', None)
    title: Optional[str] = model_field('Title', 'str', None)
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None)
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None)
    www: Optional[str] = model_field('Www', 'str', None)


@register
@dataclass
class DocumentAddressPatchModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Union[Optional[int], NullableProperty] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    city: Optional[str] = model_field('City', 'str', None, validators=(V.StringLength(50),))
    company_name: Optional[str] = model_field('CompanyName', 'str', None, validators=(V.StringLength(200),))
    country_id: Optional[int] = model_field('CountryId', 'int', None, validators=(V.NullableForeignKey(),))
    fax: Optional[str] = model_field('Fax', 'str', None, validators=(V.StringLength(20),))
    firstname: Optional[str] = model_field('Firstname', 'str', None, validators=(V.StringLength(50),))
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None, validators=(V.StringLength(20),))
    mobile: Optional[str] = model_field('Mobile', 'str', None, validators=(V.StringLength(20),))
    phone: Optional[str] = model_field('Phone', 'str', None, validators=(V.StringLength(20),))
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.StringLength(11),))
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.StringLength(100),))
    surname: Optional[str] = model_field('Surname', 'str', None, validators=(V.StringLength(50),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    title: Optional[str] = model_field('Title', 'str', None, validators=(V.StringLength(50),))
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None, validators=(V.StringLength(20),))
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None, validators=(V.StringLength(20),))
    www: Optional[str] = model_field('Www', 'str', None, validators=(V.StringLength(50),))


@register
@dataclass
class MyDocumentAddressPatchModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Union[Optional[int], NullableProperty] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))


__all__ = ['DocumentAddressModel', 'DocumentAddressPatchModel', 'MyDocumentAddressPatchModel']
