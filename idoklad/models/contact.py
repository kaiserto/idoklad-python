"""Modely skupiny contact – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ContactListGetModel(IdokladModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None)
    bank_id: Optional[int] = model_field('BankId', 'int', None)
    city: Optional[str] = model_field('City', 'str', None)
    company_name: Optional[str] = model_field('CompanyName', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    email: Optional[str] = model_field('Email', 'str', None)
    fax: Optional[str] = model_field('Fax', 'str', None)
    firstname: Optional[str] = model_field('Firstname', 'str', None)
    iban: Optional[str] = model_field('Iban', 'str', None)
    id: int = model_field('Id', 'int', 0)
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None)
    is_registered_for_vat_on_pay: bool = model_field('IsRegisteredForVatOnPay', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    mobile: Optional[str] = model_field('Mobile', 'str', None)
    phone: Optional[str] = model_field('Phone', 'str', None)
    postal_code: Optional[str] = model_field('PostalCode', 'str', None)
    send_reminders: bool = model_field('SendReminders', 'bool', False)
    street: Optional[str] = model_field('Street', 'str', None)
    surname: Optional[str] = model_field('Surname', 'str', None)
    swift: Optional[str] = model_field('Swift', 'str', None)
    title: Optional[str] = model_field('Title', 'str', None)
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None)
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None)
    www: Optional[str] = model_field('Www', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    default_invoice_maturity: Optional[int] = model_field('DefaultInvoiceMaturity', 'int', None)
    delivery_addresses: Optional[List["DeliveryAddressGetModel"]] = model_field('DeliveryAddresses', 'list:model:DeliveryAddressGetModel', None)


@register
@dataclass
class ContactGetModel(ContactListGetModel):
    country: Optional["CountryGetModel"] = model_field('Country', 'model:CountryGetModel', None)
    bank: Optional["BankGetModel"] = model_field('Bank', 'model:BankGetModel', None)


@register
@dataclass
class ContactPatchModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Union[Optional[int], NullableProperty] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    city: Optional[str] = model_field('City', 'str', None, validators=(V.StringLength(50),))
    company_name: Optional[str] = model_field('CompanyName', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    country_id: Union[Optional[int], NullableProperty] = model_field('CountryId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    default_invoice_maturity: Union[Optional[int], NullableProperty] = model_field('DefaultInvoiceMaturity', 'int', None, nullable_property=True)
    delivery_addresses: Optional[List["DeliveryAddressPatchModel"]] = model_field('DeliveryAddresses', 'list:model:DeliveryAddressPatchModel', None)
    discount_percentage: Optional[Decimal] = model_field('DiscountPercentage', 'decimal', None)
    email: Optional[str] = model_field('Email', 'str', None, validators=(V.StringLength(254), V.Email(),))
    fax: Optional[str] = model_field('Fax', 'str', None, validators=(V.StringLength(20),))
    firstname: Optional[str] = model_field('Firstname', 'str', None, validators=(V.StringLength(50),))
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None, validators=(V.StringLength(20),))
    is_registered_for_vat_on_pay: Optional[bool] = model_field('IsRegisteredForVatOnPay', 'bool', None)
    mobile: Optional[str] = model_field('Mobile', 'str', None, validators=(V.StringLength(20),))
    note: Optional[str] = model_field('Note', 'str', None)
    phone: Optional[str] = model_field('Phone', 'str', None, validators=(V.StringLength(20),))
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.StringLength(11),))
    send_reminders: Optional[bool] = model_field('SendReminders', 'bool', None)
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.StringLength(100),))
    surname: Optional[str] = model_field('Surname', 'str', None, validators=(V.StringLength(50),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    title: Optional[str] = model_field('Title', 'str', None, validators=(V.StringLength(50),))
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None, validators=(V.StringLength(20),))
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None, validators=(V.StringLength(20),))
    www: Optional[str] = model_field('Www', 'str', None, validators=(V.StringLength(50),))


@register
@dataclass
class ContactPostModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),))
    city: Optional[str] = model_field('City', 'str', None, validators=(V.StringLength(50),))
    company_name: Optional[str] = model_field('CompanyName', 'str', None, validators=(V.StringLength(200), V.Required(),))
    country_id: int = model_field('CountryId', 'int', 0, validators=(V.RequiredNonDefault(),))
    default_invoice_maturity: Optional[int] = model_field('DefaultInvoiceMaturity', 'int', None)
    delivery_addresses: Optional[List["DeliveryAddressPostModel"]] = model_field('DeliveryAddresses', 'list:model:DeliveryAddressPostModel', None)
    discount_percentage: Optional[Decimal] = model_field('DiscountPercentage', 'decimal', None)
    email: Optional[str] = model_field('Email', 'str', None, validators=(V.StringLength(254), V.Email(),))
    fax: Optional[str] = model_field('Fax', 'str', None, validators=(V.StringLength(20),))
    firstname: Optional[str] = model_field('Firstname', 'str', None, validators=(V.StringLength(50),))
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None, validators=(V.StringLength(20),))
    is_registered_for_vat_on_pay: Optional[bool] = model_field('IsRegisteredForVatOnPay', 'bool', None)
    mobile: Optional[str] = model_field('Mobile', 'str', None, validators=(V.StringLength(20),))
    note: Optional[str] = model_field('Note', 'str', None)
    phone: Optional[str] = model_field('Phone', 'str', None, validators=(V.StringLength(20),))
    postal_code: Optional[str] = model_field('PostalCode', 'str', None, validators=(V.StringLength(11),))
    send_reminders: Optional[bool] = model_field('SendReminders', 'bool', None)
    street: Optional[str] = model_field('Street', 'str', None, validators=(V.StringLength(100),))
    surname: Optional[str] = model_field('Surname', 'str', None, validators=(V.StringLength(50),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    title: Optional[str] = model_field('Title', 'str', None, validators=(V.StringLength(50),))
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None, validators=(V.StringLength(20),))
    vat_identification_number_sk: Optional[str] = model_field('VatIdentificationNumberSk', 'str', None, validators=(V.StringLength(20),))
    www: Optional[str] = model_field('Www', 'str', None, validators=(V.StringLength(50),))


__all__ = ['ContactListGetModel', 'ContactGetModel', 'ContactPatchModel', 'ContactPostModel']
