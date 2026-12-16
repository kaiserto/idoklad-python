"""Modely skupiny received_receipt – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ReceivedReceiptPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(allow_empty_strings=False),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None, validators=(V.Required(allow_empty_strings=True), V.StringLength(20),))
    inbox_id: Optional[int] = model_field('InboxId', 'int', None)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["ReceivedReceiptItemPostModel"]] = model_field('Items', 'list:model:ReceivedReceiptItemPostModel', None, validators=(V.Required(), V.MinCollectionLength(1),))
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)


@register
@dataclass
class ReceivedReceiptDefaultGetModel(ReceivedReceiptPostModel):
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)


@register
@dataclass
class ReceivedReceiptListGetModel(IdokladModel):
    accountant_sent_status: Union[E.MailSentType, int] = model_field('AccountantSentStatus', 'enum:MailSentType', E.MailSentType.NotSent)
    attachments: Optional[List["DocumentAttachmentInfo"]] = model_field('Attachments', 'list:model:DocumentAttachmentInfo', None)
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: Optional[int] = model_field('DocumentSerialNumber', 'int', None)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None)
    id: int = model_field('Id', 'int', 0)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["ReceivedReceiptItemListGetModel"]] = model_field('Items', 'list:model:ReceivedReceiptItemListGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    status: Union[E.ReceivedReceiptDependencyStatus, int] = model_field('Status', 'enum:ReceivedReceiptDependencyStatus', E.ReceivedReceiptDependencyStatus.Unpaired)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class ReceivedReceiptGetModel(ReceivedReceiptListGetModel):
    pass


@register
@dataclass
class ReceivedReceiptItemGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ReceivedReceiptItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ReceivedReceiptItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    custom_vat: Union[Optional[Decimal], NullableProperty] = model_field('CustomVat', 'decimal', None, nullable_property=True)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    price_type: Optional[Union[E.PriceTypeWithoutOnlyBase, int]] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class ReceivedReceiptPatchModel(ValidatableModel):
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None)
    date_of_issue: Optional[Union[datetime, date]] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.NotEmptyString(),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    external_document_number: Optional[str] = model_field('ExternalDocumentNumber', 'str', None, validators=(V.StringLength(20),))
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["ReceivedReceiptItemPatchModel"]] = model_field('Items', 'list:model:ReceivedReceiptItemPatchModel', None)
    partner_id: Union[Optional[int], NullableProperty] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)


@register
@dataclass
class ReceivedReceiptItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.DecimalRange(), V.Required(),))
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class ReceivedReceiptItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Range(0.0, 1.7976931348623157e308),))
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    has_custom_vat: bool = model_field('HasCustomVat', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ReceivedReceiptItemRecountPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(),))
    custom_vat: Optional[Decimal] = model_field('CustomVat', 'decimal', None)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    price_type: Union[E.PriceTypeWithoutOnlyBase, int] = model_field('PriceType', 'enum:PriceTypeWithoutOnlyBase', E.PriceTypeWithoutOnlyBase.WithVat, validators=(V.Required(),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class ReceivedReceiptRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["ReceivedReceiptItemRecountGetModel"]] = model_field('Items', 'list:model:ReceivedReceiptItemRecountGetModel', None)
    prices: Optional["Prices"] = model_field('Prices', 'model:Prices', None)


@register
@dataclass
class ReceivedReceiptRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1", True),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["ReceivedReceiptItemRecountPostModel"]] = model_field('Items', 'list:model:ReceivedReceiptItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))


__all__ = ['ReceivedReceiptPostModel', 'ReceivedReceiptDefaultGetModel', 'ReceivedReceiptListGetModel', 'ReceivedReceiptGetModel', 'ReceivedReceiptItemGetModel', 'ReceivedReceiptItemListGetModel', 'ReceivedReceiptItemPatchModel', 'ReceivedReceiptPatchModel', 'ReceivedReceiptItemPostModel', 'ReceivedReceiptItemRecountGetModel', 'ReceivedReceiptItemRecountPostModel', 'ReceivedReceiptRecountGetModel', 'ReceivedReceiptRecountPostModel']
