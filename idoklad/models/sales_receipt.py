"""Modely skupiny sales_receipt – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register
from .base_models import ValidatableModel
from .common import ItemRecountPostModel


@register
@dataclass
class SalesReceiptCopyGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    e_kasa: Optional["EKasaApiModel"] = model_field('EKasa', 'model:EKasaApiModel', None)
    electronic_records_of_sales: Optional["ElectronicRecordsOfSalesPostModel"] = model_field('ElectronicRecordsOfSales', 'model:ElectronicRecordsOfSalesPostModel', None)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None)
    is_cumulative: bool = model_field('IsCumulative', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["SalesReceiptItemCopyGetModel"]] = model_field('Items', 'list:model:SalesReceiptItemCopyGetModel', None)
    name: Optional[str] = model_field('Name', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    payments: Optional[List["SalesReceiptPaymentPostModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentPostModel', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class SalesReceiptItemCopyGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    item_type: Union[E.SalesReceiptItemType, int] = model_field('ItemType', 'enum:SalesReceiptItemType', E.SalesReceiptItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class SalesReceiptPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    e_kasa: Optional["EKasaApiModel"] = model_field('EKasa', 'model:EKasaApiModel', None)
    electronic_records_of_sales: Optional["ElectronicRecordsOfSalesPostModel"] = model_field('ElectronicRecordsOfSales', 'model:ElectronicRecordsOfSalesPostModel', None)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None, validators=(V.Required(allow_empty_strings=True), V.StringLength(20),))
    is_cumulative: bool = model_field('IsCumulative', 'bool', False, validators=(V.Required(),))
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.Required(),))
    items: Optional[List["SalesReceiptItemPostModel"]] = model_field('Items', 'list:model:SalesReceiptItemPostModel', None, validators=(V.MinCollectionLength(1),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.Required(allow_empty_strings=False),))
    note: Optional[str] = model_field('Note', 'str', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    payments: Optional[List["SalesReceiptPaymentPostModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentPostModel', None, validators=(V.CollectionRange(1, 2),))
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None, validators=(V.NullableForeignKey(),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)


@register
@dataclass
class SalesReceiptDefaultGetModel(SalesReceiptPostModel):
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class SalesReceiptListGetModel(IdokladModel):
    accountant_sent_status: Union[E.MailSentType, int] = model_field('AccountantSentStatus', 'enum:MailSentType', E.MailSentType.NotSent)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    eet_status: Union[E.EetStatus, int] = model_field('EetStatus', 'enum:EetStatus', E.EetStatus.None_)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None)
    id: int = model_field('Id', 'int', 0)
    imported: Union[E.ImportedState, int] = model_field('Imported', 'enum:ImportedState', E.ImportedState.NotImported)
    is_accounted: bool = model_field('IsAccounted', 'bool', False)
    is_cumulative: bool = model_field('IsCumulative', 'bool', False)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["SalesReceiptItemListGetModel"]] = model_field('Items', 'list:model:SalesReceiptItemListGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    name: Optional[str] = model_field('Name', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    payments: Optional[List["SalesReceiptPaymentListGetModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentListGetModel', None)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)
    purchaser_sent_status: Union[E.MailSentType, int] = model_field('PurchaserSentStatus', 'enum:MailSentType', E.MailSentType.NotSent)
    registered_sale: Optional["RegisteredSaleGetModel"] = model_field('RegisteredSale', 'model:RegisteredSaleGetModel', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class SalesReceiptGetModel(SalesReceiptListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    items: Optional[List["SalesReceiptItemGetModel"]] = model_field('Items', 'list:model:SalesReceiptItemGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    payments: Optional[List["SalesReceiptPaymentGetModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentGetModel', None)
    sales_pos_equipment: Optional["SalesPosEquipmentGetModel"] = model_field('SalesPosEquipment', 'model:SalesPosEquipmentGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)


@register
@dataclass
class SalesReceiptItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    cash_voucher_item_id: Optional[int] = model_field('CashVoucherItemId', 'int', None)
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.SalesReceiptItemType, int] = model_field('ItemType', 'enum:SalesReceiptItemType', E.SalesReceiptItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class SalesReceiptItemGetModel(SalesReceiptItemListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class SalesReceiptPaymentListGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)
    transaction_code: Optional[str] = model_field('TransactionCode', 'str', None)


@register
@dataclass
class SalesReceiptPaymentGetModel(SalesReceiptPaymentListGetModel):
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)


@register
@dataclass
class SalesReceiptItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=True), V.StringLength(200),))
    price_type: Optional[Union[E.PriceTypeWithoutOnlyBase, int]] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class SalesReceiptPatchModel(ValidatableModel):
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_issue: Optional[Union[datetime, date]] = model_field('DateOfIssue', 'datetime', None)
    electronic_records_of_sales: Optional["ElectronicRecordsOfSalesPostModel"] = model_field('ElectronicRecordsOfSales', 'model:ElectronicRecordsOfSalesPostModel', None)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None, validators=(V.StringLength(20),))
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["SalesReceiptItemPatchModel"]] = model_field('Items', 'list:model:SalesReceiptItemPatchModel', None, validators=(V.MinCollectionLength(1, True),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    note: Optional[str] = model_field('Note', 'str', None)
    partner_address: Optional["DocumentAddressPatchModel"] = model_field('PartnerAddress', 'model:DocumentAddressPatchModel', None)
    partner_id: Union[Optional[int], NullableProperty] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    payments: Optional[List["SalesReceiptPaymentPatchModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentPatchModel', None, validators=(V.CollectionRange(1, 2, True),))
    sales_pos_equipment_id: Union[Optional[int], NullableProperty] = model_field('SalesPosEquipmentId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)


@register
@dataclass
class SalesReceiptPaymentPatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0)
    payment_amount: Optional[Decimal] = model_field('PaymentAmount', 'decimal', None)
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None, validators=(V.NullableForeignKey(),))
    payment_transaction_code: Optional[str] = model_field('PaymentTransactionCode', 'str', None, validators=(V.Required(allow_empty_strings=True), V.StringLength(50),))


@register
@dataclass
class SalesReceiptItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class SalesReceiptPaymentPostModel(ValidatableModel):
    payment_amount: Decimal = model_field('PaymentAmount', 'decimal', Decimal(0))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    payment_transaction_code: Optional[str] = model_field('PaymentTransactionCode', 'str', None, validators=(V.Required(allow_empty_strings=True), V.StringLength(50),))


@register
@dataclass
class SalesReceiptItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)
    item_type: Union[E.SalesReceiptItemType, int] = model_field('ItemType', 'enum:SalesReceiptItemType', E.SalesReceiptItemType.ItemTypeNormal)


@register
@dataclass
class SalesReceiptItemRecountPostModel(ItemRecountPostModel):
    item_type: Union[E.SalesReceiptItemType, int] = model_field('ItemType', 'enum:SalesReceiptItemType', E.SalesReceiptItemType.ItemTypeNormal)
    price_type: Optional[Union[E.PriceTypeWithoutOnlyBase, int]] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', None, validators=(V.Required(),))


@register
@dataclass
class SalesReceiptPaymentRecountGetModel(IdokladModel):
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)


@register
@dataclass
class SalesReceiptPaymentRecountPostModel(ValidatableModel):
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))


@register
@dataclass
class SalesReceiptRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["SalesReceiptItemRecountGetModel"]] = model_field('Items', 'list:model:SalesReceiptItemRecountGetModel', None)
    payments: Optional[List["SalesReceiptPaymentRecountGetModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentRecountGetModel', None)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)


@register
@dataclass
class SalesReceiptRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["SalesReceiptItemRecountPostModel"]] = model_field('Items', 'list:model:SalesReceiptItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"), V.Required(),))
    payments: Optional[List["SalesReceiptPaymentRecountPostModel"]] = model_field('Payments', 'list:model:SalesReceiptPaymentRecountPostModel', None, validators=(V.CollectionRange(1, 2), V.Required(),))


__all__ = ['SalesReceiptCopyGetModel', 'SalesReceiptItemCopyGetModel', 'SalesReceiptPostModel', 'SalesReceiptDefaultGetModel', 'SalesReceiptListGetModel', 'SalesReceiptGetModel', 'SalesReceiptItemListGetModel', 'SalesReceiptItemGetModel', 'SalesReceiptPaymentListGetModel', 'SalesReceiptPaymentGetModel', 'SalesReceiptItemPatchModel', 'SalesReceiptPatchModel', 'SalesReceiptPaymentPatchModel', 'SalesReceiptItemPostModel', 'SalesReceiptPaymentPostModel', 'SalesReceiptItemRecountGetModel', 'SalesReceiptItemRecountPostModel', 'SalesReceiptPaymentRecountGetModel', 'SalesReceiptPaymentRecountPostModel', 'SalesReceiptRecountGetModel', 'SalesReceiptRecountPostModel']
