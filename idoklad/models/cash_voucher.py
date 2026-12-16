"""Modely skupiny cash_voucher – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class CashVoucherPostModel(ValidatableModel):
    cash_register_id: int = model_field('CashRegisterId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_transaction: Union[datetime, date] = model_field('DateOfTransaction', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    electronic_records_of_sales: Optional["ElectronicRecordsOfSalesPostModel"] = model_field('ElectronicRecordsOfSales', 'model:ElectronicRecordsOfSalesPostModel', None)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.Required(),))
    items: Optional[List["CashVoucherItemPostModel"]] = model_field('Items', 'list:model:CashVoucherItemPostModel', None, validators=(V.Required(),))
    movement_type: Union[E.MovementType, int] = model_field('MovementType', 'enum:MovementType', 0, validators=(V.Required(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.Required(allow_empty_strings=False),))
    paired_document: Optional["PairedDocumentPostModel"] = model_field('PairedDocument', 'model:PairedDocumentPostModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    person: Optional[str] = model_field('Person', 'str', None, validators=(V.StringLength(100),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))


@register
@dataclass
class CashVoucherDefaultGetModel(CashVoucherPostModel):
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class CashVoucherListGetModel(IdokladModel):
    cash_register_id: int = model_field('CashRegisterId', 'int', 0)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_transaction: Union[datetime, date] = model_field('DateOfTransaction', 'datetime', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    eet_status: Union[E.EetStatus, int] = model_field('EetStatus', 'enum:EetStatus', E.EetStatus.None_)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    invoice_id: Optional[int] = model_field('InvoiceId', 'int', None)
    invoice_type: Optional[Union[E.InvoiceType, int]] = model_field('InvoiceType', 'enum:InvoiceType', None)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    issued_tax_document_id: Optional[int] = model_field('IssuedTaxDocumentId', 'int', None)
    is_summary_sales_receipt: bool = model_field('IsSummarySalesReceipt', 'bool', False)
    items: Optional[List["CashVoucherItemListGetModel"]] = model_field('Items', 'list:model:CashVoucherItemListGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    movement_type: Union[E.MovementType, int] = model_field('MovementType', 'enum:MovementType', 0)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    paired_document: Optional["PairedDocumentGetModel"] = model_field('PairedDocument', 'model:PairedDocumentGetModel', None)
    name: Optional[str] = model_field('Name', 'str', None)
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    person: Optional[str] = model_field('Person', 'str', None)
    prices: Optional["CashVoucherPrices"] = model_field('Prices', 'model:CashVoucherPrices', None)
    registered_sale: Optional["RegisteredSaleListGetModel"] = model_field('RegisteredSale', 'model:RegisteredSaleListGetModel', None)
    status: Union[E.CashVoucherDependencyStatus, int] = model_field('Status', 'enum:CashVoucherDependencyStatus', E.CashVoucherDependencyStatus.Unpaired)
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class CashVoucherGetModel(CashVoucherListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    cash_register: Optional["CashRegisterGetModel"] = model_field('CashRegister', 'model:CashRegisterGetModel', None)
    registered_sale: Optional["RegisteredSaleGetModel"] = model_field('RegisteredSale', 'model:RegisteredSaleGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)


@register
@dataclass
class CashVoucherItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    issued_tax_document_id: Optional[int] = model_field('IssuedTaxDocumentId', 'int', None)
    name: Optional[str] = model_field('Name', 'str', None)
    price: Decimal = model_field('Price', 'decimal', Decimal(0))
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    status: Union[E.CashVoucherDependencyStatus, int] = model_field('Status', 'enum:CashVoucherDependencyStatus', E.CashVoucherDependencyStatus.Unpaired)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class CashVoucherPairPostModel(ValidatableModel):
    cash_voucher_id: int = model_field('CashVoucherId', 'int', 0, validators=(V.RequiredNonDefault(),))
    document_type: Union[E.PairedDocumentType, int] = model_field('DocumentType', 'enum:PairedDocumentType', E.PairedDocumentType.IssuedInvoice, validators=(V.Required(),))
    document_id: int = model_field('DocumentId', 'int', 0, validators=(V.RequiredNonDefault(),))


@register
@dataclass
class CashVoucherItemPatchModel(ValidatableModel):
    custom_vat: Union[Optional[Decimal], NullableProperty] = model_field('CustomVat', 'decimal', None, nullable_property=True)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    price: Optional[Decimal] = model_field('Price', 'decimal', None)
    price_type: Optional[Union[E.PriceTypeWithoutOnlyBase, int]] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', None)
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class CashVoucherPatchModel(ValidatableModel):
    cash_register_id: Optional[int] = model_field('CashRegisterId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_transaction: Optional[Union[datetime, date]] = model_field('DateOfTransaction', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    electronic_records_of_sales: Optional["ElectronicRecordsOfSalesPostModel"] = model_field('ElectronicRecordsOfSales', 'model:ElectronicRecordsOfSalesPostModel', None)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["CashVoucherItemPatchModel"]] = model_field('Items', 'list:model:CashVoucherItemPatchModel', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    paired_document: Optional["PairedDocumentPatchModel"] = model_field('PairedDocument', 'model:PairedDocumentPatchModel', None)
    partner_id: Union[Optional[int], NullableProperty] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    person: Optional[str] = model_field('Person', 'str', None, validators=(V.StringLength(100),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))


@register
@dataclass
class CashVoucherItemPostModel(ValidatableModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price: Decimal = model_field('Price', 'decimal', Decimal(0), validators=(V.Required(),))
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat, validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class CashVoucherItemRecountGetModel(IdokladModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class CashVoucherItemRecountPostModel(ValidatableModel):
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None, validators=(V.Required(),))
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None, validators=(V.Required(),))


@register
@dataclass
class CashVoucherRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["CashVoucherItemRecountGetModel"]] = model_field('Items', 'list:model:CashVoucherItemRecountGetModel', None)
    prices: Optional["CashVoucherPrices"] = model_field('Prices', 'model:CashVoucherPrices', None)


@register
@dataclass
class CashVoucherRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_transaction: Union[datetime, date] = model_field('DateOfTransaction', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.Required(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["CashVoucherItemRecountPostModel"]] = model_field('Items', 'list:model:CashVoucherItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))


__all__ = ['CashVoucherPostModel', 'CashVoucherDefaultGetModel', 'CashVoucherListGetModel', 'CashVoucherGetModel', 'CashVoucherItemListGetModel', 'CashVoucherPairPostModel', 'CashVoucherItemPatchModel', 'CashVoucherPatchModel', 'CashVoucherItemPostModel', 'CashVoucherItemRecountGetModel', 'CashVoucherItemRecountPostModel', 'CashVoucherRecountGetModel', 'CashVoucherRecountPostModel']
