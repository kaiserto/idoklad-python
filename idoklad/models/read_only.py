"""Modely skupiny read_only – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class BankListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    is_out_of_date: bool = model_field('IsOutOfDate', 'bool', False)
    name: Optional[str] = model_field('Name', 'str', None)
    number_code: Optional[str] = model_field('NumberCode', 'str', None)
    swift: Optional[str] = model_field('Swift', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class BankGetModel(BankListGetModel):
    country: Optional["CountryGetModel"] = model_field('Country', 'model:CountryGetModel', None)


@register
@dataclass
class CodeBooksChangesGetModel(IdokladModel):
    bank: bool = model_field('Bank', 'bool', False)
    constant_symbols: bool = model_field('ConstantSymbols', 'bool', False)
    country: bool = model_field('Country', 'bool', False)
    currencies: bool = model_field('Currencies', 'bool', False)
    exchange_rates: bool = model_field('ExchangeRates', 'bool', False)
    measure_codes: bool = model_field('MeasureCodes', 'bool', False)
    payment_options: bool = model_field('PaymentOptions', 'bool', False)
    vat_codes: bool = model_field('VatCodes', 'bool', False)
    vat_rates: bool = model_field('VatRates', 'bool', False)
    vat_reverse_charge_codes: bool = model_field('VatReverseChargeCodes', 'bool', False)


@register
@dataclass
class CodeBooksGetModel(IdokladModel):
    measure_codes: Optional[List["MeasureCodeListGetModel"]] = model_field('MeasureCodes', 'list:model:MeasureCodeListGetModel', None)
    banks: Optional[List["BankListGetModel"]] = model_field('Banks', 'list:model:BankListGetModel', None)
    constant_symbols: Optional[List["ConstantSymbolListGetModel"]] = model_field('ConstantSymbols', 'list:model:ConstantSymbolListGetModel', None)
    countries: Optional[List["CountryListGetModel"]] = model_field('Countries', 'list:model:CountryListGetModel', None)
    currencies: Optional[List["CurrencyListGetModel"]] = model_field('Currencies', 'list:model:CurrencyListGetModel', None)
    payment_options: Optional[List["PaymentOptionListGetModel"]] = model_field('PaymentOptions', 'list:model:PaymentOptionListGetModel', None)
    vat_codes: Optional[List["VatCodeListGetModel"]] = model_field('VatCodes', 'list:model:VatCodeListGetModel', None)
    vat_rates: Optional[List["VatRateListGetModel"]] = model_field('VatRates', 'list:model:VatRateListGetModel', None)
    vat_reverse_charge_codes: Optional[List["VatReverseChargeCodeListGetModel"]] = model_field('VatReverseChargeCodes', 'list:model:VatReverseChargeCodeListGetModel', None)


@register
@dataclass
class ConstantSymbolListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    is_default: bool = model_field('IsDefault', 'bool', False)
    name: Optional[str] = model_field('Name', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class ConstantSymbolGetModel(ConstantSymbolListGetModel):
    country: Optional["CountryGetModel"] = model_field('Country', 'model:CountryGetModel', None)


@register
@dataclass
class CountryListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    is_eu_member: bool = model_field('IsEuMember', 'bool', False)
    name: Optional[str] = model_field('Name', 'str', None)
    name_english: Optional[str] = model_field('NameEnglish', 'str', None)
    name_german: Optional[str] = model_field('NameGerman', 'str', None)
    name_slovak: Optional[str] = model_field('NameSlovak', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class CountryGetModel(CountryListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)


@register
@dataclass
class CurrencyListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    country_name: Optional[str] = model_field('CountryName', 'str', None)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    priority: int = model_field('Priority', 'int', 0)
    symbol: Optional[str] = model_field('Symbol', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class CurrencyGetModel(CurrencyListGetModel):
    pass


@register
@dataclass
class ExchangeRateListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date: Union[datetime, date] = model_field('Date', 'datetime', None)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    exchange_list_id: int = model_field('ExchangeListId', 'int', 0)
    exchange_rate_value: Decimal = model_field('ExchangeRateValue', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)


@register
@dataclass
class ExchangeRateGetModel(ExchangeRateListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)


@register
@dataclass
class MeasureCodeListGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    code: Optional[str] = model_field('Code', 'str', None)
    name: Optional[str] = model_field('Name', 'str', None)
    rank: int = model_field('Rank', 'int', 0)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)


@register
@dataclass
class MeasureCodeGetModel(MeasureCodeListGetModel):
    pass


@register
@dataclass
class PaymentOptionListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    eet_mode: Union[E.EetMode, int] = model_field('EetMode', 'enum:EetMode', E.EetMode.Never)
    id: int = model_field('Id', 'int', 0)
    is_auto_payment: bool = model_field('IsAutoPayment', 'bool', False)
    is_default: bool = model_field('IsDefault', 'bool', False)
    is_rounded: bool = model_field('IsRounded', 'bool', False)
    name: Optional[str] = model_field('Name', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class PaymentOptionGetModel(PaymentOptionListGetModel):
    pass


@register
@dataclass
class VatCodeListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    country_id: int = model_field('CountryId', 'int', 0)
    country_type: Union[E.VatCodeFilterPartner, int] = model_field('CountryType', 'enum:VatCodeFilterPartner', E.VatCodeFilterPartner.WithoutRestriction)
    date_validity_from: Union[datetime, date] = model_field('DateValidityFrom', 'datetime', None)
    date_validity_to: Union[datetime, date] = model_field('DateValidityTo', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    money_s3_code: Optional[str] = model_field('MoneyS3Code', 'str', None)
    money_s5_code: Optional[str] = model_field('MoneyS5Code', 'str', None)
    moss: bool = model_field('Moss', 'bool', False)
    name: Optional[str] = model_field('Name', 'str', None)
    reverse_charge_type: Union[E.ReverseChargeType, int] = model_field('ReverseChargeType', 'enum:ReverseChargeType', E.ReverseChargeType.NoReverseCharge)
    vat_movement_type: Union[E.VatMovementType, int] = model_field('VatMovementType', 'enum:VatMovementType', E.VatMovementType.None_)
    vat_return_row: Optional[str] = model_field('VatReturnRow', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class VatCodeGetModel(VatCodeListGetModel):
    country: Optional["CountryGetModel"] = model_field('Country', 'model:CountryGetModel', None)


@register
@dataclass
class VatRateListGetModel(IdokladModel):
    country_id: int = model_field('CountryId', 'int', 0)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    date_validity_from: Union[datetime, date] = model_field('DateValidityFrom', 'datetime', None)
    date_validity_to: Union[datetime, date] = model_field('DateValidityTo', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    rate: Decimal = model_field('Rate', 'decimal', Decimal(0))
    rate_type: Union[E.VatRateType, int] = model_field('RateType', 'enum:VatRateType', E.VatRateType.Reduced1)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class VatRateGetModel(VatRateListGetModel):
    country: Optional["CountryGetModel"] = model_field('Country', 'model:CountryGetModel', None)


@register
@dataclass
class VatReverseChargeCodeListGetModel(IdokladModel):
    code: Optional[str] = model_field('Code', 'str', None)
    date_created: Union[datetime, date] = model_field('DateCreated', 'datetime', None)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    date_validity_from: Union[datetime, date] = model_field('DateValidityFrom', 'datetime', None)
    date_validity_to: Union[datetime, date] = model_field('DateValidityTo', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    vector: Optional[List[float]] = model_field('Vector', 'list:float', None)


@register
@dataclass
class VatReverseChargeCodeGetModel(VatReverseChargeCodeListGetModel):
    pass


__all__ = ['BankListGetModel', 'BankGetModel', 'CodeBooksChangesGetModel', 'CodeBooksGetModel', 'ConstantSymbolListGetModel', 'ConstantSymbolGetModel', 'CountryListGetModel', 'CountryGetModel', 'CurrencyListGetModel', 'CurrencyGetModel', 'ExchangeRateListGetModel', 'ExchangeRateGetModel', 'MeasureCodeListGetModel', 'MeasureCodeGetModel', 'PaymentOptionListGetModel', 'PaymentOptionGetModel', 'VatCodeListGetModel', 'VatCodeGetModel', 'VatRateListGetModel', 'VatRateGetModel', 'VatReverseChargeCodeListGetModel', 'VatReverseChargeCodeGetModel']
