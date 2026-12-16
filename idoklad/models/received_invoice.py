"""Modely skupiny received_invoice – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ReceivedInvoicePostModel(ValidatableModel):
    document_type: Optional[Union[E.ReceivedDocumentType, int]] = model_field('DocumentType', 'enum:ReceivedDocumentType', None)
    corrected_document_number: Optional[str] = model_field('CorrectedDocumentNumber', 'str', None, validators=(V.StringLength(20),))
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Optional[Union[datetime, date]] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"), V.ReceivedInvoiceMaturityDate(),))
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_receiving: Union[datetime, date] = model_field('DateOfReceiving', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"), V.Required(),))
    date_of_taxing: Optional[Union[datetime, date]] = model_field('DateOfTaxing', 'datetime', None)
    date_of_vat_application: Optional[Union[datetime, date]] = model_field('DateOfVatApplication', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50), V.Iban(),))
    inbox_id: Optional[int] = model_field('InboxId', 'int', None)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.Required(),))
    items: Optional[List["ReceivedInvoiceItemPostModel"]] = model_field('Items', 'list:model:ReceivedInvoiceItemPostModel', None, validators=(V.Required(), V.MinCollectionLength(1),))
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.ReceivedInvoiceRequiredId(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.ReceivedInvoiceRequiredId(allow_zero_for_tax_document=True),))
    received_document_number: Optional[str] = model_field('ReceivedDocumentNumber', 'str', None, validators=(V.StringLength(30),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class ReceivedInvoiceDefaultGetModel(ReceivedInvoicePostModel):
    is_document_type_locked: Optional[bool] = model_field('IsDocumentTypeLocked', 'bool', None)
    embedded_attachments: Optional[List["EmbeddedAttachmentModel"]] = model_field('EmbeddedAttachments', 'list:model:EmbeddedAttachmentModel', None)
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    e_invoice_channel: Union[E.EInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:EInvoiceChannel', E.EInvoiceChannel.None_)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)


@register
@dataclass
class ReceivedInvoiceListGetModel(IdokladModel):
    document_type: Union[E.ReceivedDocumentType, int] = model_field('DocumentType', 'enum:ReceivedDocumentType', 0)
    corrected_document_number: Optional[str] = model_field('CorrectedDocumentNumber', 'str', None)
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    e_invoice_channel: Union[E.EInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:EInvoiceChannel', E.EInvoiceChannel.None_)
    attachments: Optional[List["DocumentAttachmentInfo"]] = model_field('Attachments', 'list:model:DocumentAttachmentInfo', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_accounting_event: Union[datetime, date] = model_field('DateOfAccountingEvent', 'datetime', None)
    date_of_issue: Optional[Union[datetime, date]] = model_field('DateOfIssue', 'datetime', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_receiving: Union[datetime, date] = model_field('DateOfReceiving', 'datetime', None)
    date_of_taxing: Optional[Union[datetime, date]] = model_field('DateOfTaxing', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None, validators=(V.StringLength(10),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    is_sent_to_accountant: bool = model_field('IsSentToAccountant', 'bool', False)
    items: Optional[List["ReceivedInvoiceItemListGetModel"]] = model_field('Items', 'list:model:ReceivedInvoiceItemListGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(20),))
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: int = model_field('PartnerId', 'int', 0)
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None)
    payment_status: Union[E.PaymentStatus, int] = model_field('PaymentStatus', 'enum:PaymentStatus', E.PaymentStatus.Unpaid)
    prices: Optional["InvoicePrices"] = model_field('Prices', 'model:InvoicePrices', None)
    received_document_number: Optional[str] = model_field('ReceivedDocumentNumber', 'str', None, validators=(V.StringLength(20),))
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class ReceivedInvoiceGetModel(ReceivedInvoiceListGetModel):
    items: Optional[List["ReceivedInvoiceItemGetModel"]] = model_field('Items', 'list:model:ReceivedInvoiceItemGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)
    vat_reverse_charge_code: Optional["VatReverseChargeCodeGetModel"] = model_field('VatReverseChargeCode', 'model:VatReverseChargeCodeGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)


@register
@dataclass
class ReceivedInvoiceItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Range(0.0, 1.7976931348623157e308),))
    custom_vat_rate: Optional[Decimal] = model_field('CustomVatRate', 'decimal', None)
    has_custom_vat_rate: bool = model_field('HasCustomVatRate', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ReceivedInvoiceItemGetModel(ReceivedInvoiceItemListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class ReceivedInvoiceItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Range(0.0, 1.7976931348623157e308),))
    custom_vat_rate: Optional[Decimal] = model_field('CustomVatRate', 'decimal', None)
    has_custom_vat_rate: bool = model_field('HasCustomVatRate', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ReceivedInvoiceRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["ReceivedInvoiceItemRecountGetModel"]] = model_field('Items', 'list:model:ReceivedInvoiceItemRecountGetModel', None)
    prices: Optional["InvoicePrices"] = model_field('Prices', 'model:InvoicePrices', None)


@register
@dataclass
class ReceivedInvoiceItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    custom_vat_rate: Union[Optional[Decimal], NullableProperty] = model_field('CustomVatRate', 'decimal', None, nullable_property=True)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class ReceivedInvoicePatchModel(ValidatableModel):
    corrected_document_number: Optional[str] = model_field('CorrectedDocumentNumber', 'str', None, validators=(V.StringLength(20),))
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_issue: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),), nullable_property=True)
    date_of_maturity: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfMaturity', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),), nullable_property=True)
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_receiving: Optional[Union[datetime, date]] = model_field('DateOfReceiving', 'datetime', None)
    date_of_taxing: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfTaxing', 'datetime', None, nullable_property=True)
    date_of_vat_application: Optional[Union[datetime, date]] = model_field('DateOfVatApplication', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.NotEmptyString(),))
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["ReceivedInvoiceItemPatchModel"]] = model_field('Items', 'list:model:ReceivedInvoiceItemPatchModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_address: Optional["DocumentAddressPatchModel"] = model_field('PartnerAddress', 'model:DocumentAddressPatchModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None, validators=(V.NullableForeignKey(),))
    received_document_number: Optional[str] = model_field('ReceivedDocumentNumber', 'str', None, validators=(V.StringLength(30),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Optional[Union[E.VatOnPayStatus, int]] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', None)
    vat_reverse_charge_code_id: Union[Optional[int], NullableProperty] = model_field('VatReverseChargeCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)


@register
@dataclass
class ReceivedInvoiceItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    custom_vat_rate: Optional[Decimal] = model_field('CustomVatRate', 'decimal', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class ReceivedInvoiceItemRecountPostModel(ItemRecountPostModel):
    custom_vat_rate: Optional[Decimal] = model_field('CustomVatRate', 'decimal', None)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))


@register
@dataclass
class ReceivedInvoiceRecountPostModel(ValidatableModel):
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["ReceivedInvoiceItemRecountPostModel"]] = model_field('Items', 'list:model:ReceivedInvoiceItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    date_of_taxing: Optional[Union[datetime, date]] = model_field('DateOfTaxing', 'datetime', None, validators=(V.RequiredIf('DateOfReceiving', None), V.DateGreaterOrEqualThan("1753-1-1", True),))
    date_of_receiving: Optional[Union[datetime, date]] = model_field('DateOfReceiving', 'datetime', None, validators=(V.RequiredIf('DateOfTaxing', None), V.DateGreaterOrEqualThan("1753-1-1", True),))


__all__ = ['ReceivedInvoicePostModel', 'ReceivedInvoiceDefaultGetModel', 'ReceivedInvoiceListGetModel', 'ReceivedInvoiceGetModel', 'ReceivedInvoiceItemListGetModel', 'ReceivedInvoiceItemGetModel', 'ReceivedInvoiceItemRecountGetModel', 'ReceivedInvoiceRecountGetModel', 'ReceivedInvoiceItemPatchModel', 'ReceivedInvoicePatchModel', 'ReceivedInvoiceItemPostModel', 'ReceivedInvoiceItemRecountPostModel', 'ReceivedInvoiceRecountPostModel']
