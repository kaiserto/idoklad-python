"""Modely skupiny sales_order – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class SalesOrderCopyGetModel(IdokladModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_expiration: Union[datetime, date] = model_field('DateOfExpiration', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    items: Optional[List["SalesOrderItemCopyModel"]] = model_field('Items', 'list:model:SalesOrderItemCopyModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.RequiredNonDefault(),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    state: Union[E.SalesOrderState, int] = model_field('State', 'enum:SalesOrderState', E.SalesOrderState.Created)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class SalesOrderItemCopyModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class SalesOrderPostModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_expiration: Union[datetime, date] = model_field('DateOfExpiration', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    items: Optional[List["SalesOrderItemPostModel"]] = model_field('Items', 'list:model:SalesOrderItemPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.RequiredNonDefault(),))
    purchaser_sent_status: Union[E.MailSentType, int] = model_field('PurchaserSentStatus', 'enum:MailSentType', E.MailSentType.NotSent)
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    state: Union[E.SalesOrderState, int] = model_field('State', 'enum:SalesOrderState', E.SalesOrderState.Created)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)


@register
@dataclass
class SalesOrderDefaultGetModel(SalesOrderPostModel):
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class SalesOrderListGetModel(IdokladModel):
    attachments: Optional[List["DocumentAttachmentInfo"]] = model_field('Attachments', 'list:model:DocumentAttachmentInfo', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_expiration: Union[datetime, date] = model_field('DateOfExpiration', 'datetime', None)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    delivery_address: Optional["DeliveryDocumentAddressGetModel"] = model_field('DeliveryAddress', 'model:DeliveryDocumentAddressGetModel', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    items: Optional[List["SalesOrderItemListGetModel"]] = model_field('Items', 'list:model:SalesOrderItemListGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None)
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: int = model_field('PartnerId', 'int', 0)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)
    purchaser_sent_status: Union[E.MailSentType, int] = model_field('PurchaserSentStatus', 'enum:MailSentType', E.MailSentType.NotSent)
    state: Union[E.SalesOrderState, int] = model_field('State', 'enum:SalesOrderState', E.SalesOrderState.Created)
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class SalesOrderGetModel(SalesOrderListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)
    items: Optional[List["SalesOrderItemGetModel"]] = model_field('Items', 'list:model:SalesOrderItemGetModel', None)


@register
@dataclass
class SalesOrderItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.SalesOrderItemType, int] = model_field('ItemType', 'enum:SalesOrderItemType', E.SalesOrderItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class SalesOrderItemGetModel(SalesOrderItemListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class SalesOrderItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    price_list_item_id: Union[Optional[int], NullableProperty] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class SalesOrderPatchModel(ValidatableModel):
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_issue: Optional[Union[datetime, date]] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    date_of_expiration: Optional[Union[datetime, date]] = model_field('DateOfExpiration', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),))
    delivery_address_id: Union[Optional[int], NullableProperty] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.NotEmptyString(),))
    document_serial_number: Optional[int] = model_field('DocumentSerialNumber', 'int', None)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    items: Optional[List["SalesOrderItemPatchModel"]] = model_field('Items', 'list:model:SalesOrderItemPatchModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    my_address: Optional["MyDocumentAddressPatchModel"] = model_field('MyAddress', 'model:MyDocumentAddressPatchModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_address: Optional["DocumentAddressPatchModel"] = model_field('PartnerAddress', 'model:DocumentAddressPatchModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None, validators=(V.NullableForeignKey(),))
    state: Optional[Union[E.SalesOrderState, int]] = model_field('State', 'enum:SalesOrderState', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)


@register
@dataclass
class SalesOrderItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class SalesOrderItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.SalesOrderItemType, int] = model_field('ItemType', 'enum:SalesOrderItemType', E.SalesOrderItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class SalesOrderItemRecountPostModel(ItemRecountPostModel):
    item_type: Union[E.SalesOrderItemType, int] = model_field('ItemType', 'enum:SalesOrderItemType', E.SalesOrderItemType.ItemTypeNormal)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))


@register
@dataclass
class SalesOrderRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["SalesOrderItemRecountGetModel"]] = model_field('Items', 'list:model:SalesOrderItemRecountGetModel', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)


@register
@dataclass
class SalesOrderRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["SalesOrderItemRecountPostModel"]] = model_field('Items', 'list:model:SalesOrderItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"), V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))


__all__ = ['SalesOrderCopyGetModel', 'SalesOrderItemCopyModel', 'SalesOrderPostModel', 'SalesOrderDefaultGetModel', 'SalesOrderListGetModel', 'SalesOrderGetModel', 'SalesOrderItemListGetModel', 'SalesOrderItemGetModel', 'SalesOrderItemPatchModel', 'SalesOrderPatchModel', 'SalesOrderItemPostModel', 'SalesOrderItemRecountGetModel', 'SalesOrderItemRecountPostModel', 'SalesOrderRecountGetModel', 'SalesOrderRecountPostModel']
