"""Modely skupiny issued_document_template – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
from .common import Prices


@register
@dataclass
class IssuedDocumentTemplateCopyGetModel(IdokladModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None)
    description: Optional[str] = model_field('Description', 'str', None)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    document_type: Union[E.IssuedDocumentTemplateType, int] = model_field('DocumentType', 'enum:IssuedDocumentTemplateType', E.IssuedDocumentTemplateType.IssuedInvoice)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    invoice_maturity: Optional[int] = model_field('InvoiceMaturity', 'int', None)
    is_constant_exchange_rate: bool = model_field('IsConstantExchangeRate', 'bool', False)
    is_constant_variable_symbol: bool = model_field('IsConstantVariableSymbol', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["IssuedDocumentTemplateItemCopyGetModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateItemCopyGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    name: Optional[str] = model_field('Name', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    validity_days: Optional[int] = model_field('ValidityDays', 'int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class IssuedDocumentTemplateItemCopyGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    item_type: Union[E.IssuedDocumentTemplateItemGetType, int] = model_field('ItemType', 'enum:IssuedDocumentTemplateItemGetType', E.IssuedDocumentTemplateItemGetType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class IssuedDocumentTemplateListGetModel(IdokladModel):
    bank_account_id: Optional[int] = model_field('BankAccountId', 'int', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None)
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None)
    description: Optional[str] = model_field('Description', 'str', None)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    document_type: Union[E.IssuedDocumentTemplateType, int] = model_field('DocumentType', 'enum:IssuedDocumentTemplateType', E.IssuedDocumentTemplateType.IssuedInvoice)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0)
    invoice_maturity: Optional[int] = model_field('InvoiceMaturity', 'int', None)
    is_constant_exchange_rate: bool = model_field('IsConstantExchangeRate', 'bool', False)
    is_constant_variable_symbol: bool = model_field('IsConstantVariableSymbol', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["IssuedDocumentTemplateListItemGetModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateListItemGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)
    numeric_sequence_id: Optional[int] = model_field('NumericSequenceId', 'int', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None)
    prices: Optional["TemplatePrices"] = model_field('Prices', 'model:TemplatePrices', None)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    validity_days: Optional[int] = model_field('ValidityDays', 'int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class IssuedDocumentTemplateGetModel(IssuedDocumentTemplateListGetModel):
    bank_account: Optional["BankAccountGetModel"] = model_field('BankAccount', 'model:BankAccountGetModel', None)
    constant_symbol: Optional["ConstantSymbolGetModel"] = model_field('ConstantSymbol', 'model:ConstantSymbolGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    delivery_address: Optional["DeliveryAddressGetModel"] = model_field('DeliveryAddress', 'model:DeliveryAddressGetModel', None)
    numeric_sequence: Optional["NumericSequenceGetModel"] = model_field('NumericSequence', 'model:NumericSequenceGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)
    vat_reverse_charge_code: Optional["VatReverseChargeCodeGetModel"] = model_field('VatReverseChargeCode', 'model:VatReverseChargeCodeGetModel', None)
    items: Optional[List["IssuedDocumentTemplateItemGetModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateItemGetModel', None)


@register
@dataclass
class IssuedDocumentTemplateListItemGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.IssuedDocumentTemplateItemGetType, int] = model_field('ItemType', 'enum:IssuedDocumentTemplateItemGetType', E.IssuedDocumentTemplateItemGetType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    prices: Optional["InvoiceItemPrices"] = model_field('Prices', 'model:InvoiceItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class IssuedDocumentTemplateItemGetModel(IssuedDocumentTemplateListItemGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)
    vat_code: Optional["VatCodeGetModel"] = model_field('VatCode', 'model:VatCodeGetModel', None)


@register
@dataclass
class IssuedDocumentTemplateItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    item_type: Optional[Union[E.PostIssuedInvoiceItemType, int]] = model_field('ItemType', 'enum:PostIssuedInvoiceItemType', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class IssuedDocumentTemplatePatchModel(ValidatableModel):
    bank_account_id: Optional[int] = model_field('BankAccountId', 'int', None)
    constant_symbol_id: Union[Optional[int], NullableProperty] = model_field('ConstantSymbolId', 'int', None, validators=(V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice),), nullable_property=True)
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None)
    delivery_address_id: Union[Optional[int], NullableProperty] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    description: Optional[str] = model_field('Description', 'str', None)
    discount_percentage: Union[Optional[Decimal], NullableProperty] = model_field('DiscountPercentage', 'decimal', None, validators=(V.NullableRange(0.0, 99.99), V.DecimalZeroOrDefaultIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder),), nullable_property=True)
    document_type: Union[Optional[Union[E.IssuedDocumentTemplateType, int]], NullableProperty] = model_field('DocumentType', 'enum:IssuedDocumentTemplateType', None, nullable_property=True)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    invoice_maturity: Union[Optional[int], NullableProperty] = model_field('InvoiceMaturity', 'int', None, validators=(V.NullIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice),), nullable_property=True)
    is_constant_exchange_rate: Optional[bool] = model_field('IsConstantExchangeRate', 'bool', None)
    is_constant_variable_symbol: Union[Optional[bool], NullableProperty] = model_field('IsConstantVariableSymbol', 'bool', None, validators=(V.CannotEqualIf(True, 'DocumentType', E.IssuedDocumentTemplateType.SalesOrder),), nullable_property=True)
    is_income_tax: Union[Optional[bool], NullableProperty] = model_field('IsIncomeTax', 'bool', None, validators=(V.CannotEqualIf(True, 'DocumentType', E.IssuedDocumentTemplateType.SalesOrder),), nullable_property=True)
    items: Optional[List["IssuedDocumentTemplateItemPatchModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateItemPatchModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    numeric_sequence_id: Optional[int] = model_field('NumericSequenceId', 'int', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_id: Union[Optional[int], NullableProperty] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None)
    report_language: Union[Optional[Union[E.Language, int]], NullableProperty] = model_field('ReportLanguage', 'enum:Language', None, validators=(V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice),), nullable_property=True)
    validity_days: Union[Optional[int], NullableProperty] = model_field('ValidityDays', 'int', None, validators=(V.NullIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.NullIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder),), nullable_property=True)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10), V.RequiredIf('IsConstantVariableSymbol', True), V.NullOrEmptyStringIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder),))
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class IssuedDocumentTemplateItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(),))
    item_type: Union[E.PostIssuedInvoiceItemType, int] = model_field('ItemType', 'enum:PostIssuedInvoiceItemType', E.PostIssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=True), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class IssuedDocumentTemplatePostModel(ValidatableModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0, validators=(V.Required(),))
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None, validators=(V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.Required(),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(allow_empty_strings=True),))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99), V.DecimalZeroOrDefaultIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder),))
    document_type: Union[E.IssuedDocumentTemplateType, int] = model_field('DocumentType', 'enum:IssuedDocumentTemplateType', E.IssuedDocumentTemplateType.IssuedInvoice, validators=(V.Required(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    invoice_maturity: Optional[int] = model_field('InvoiceMaturity', 'int', None, validators=(V.NullIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice),))
    is_constant_exchange_rate: bool = model_field('IsConstantExchangeRate', 'bool', False)
    is_constant_variable_symbol: bool = model_field('IsConstantVariableSymbol', 'bool', False, validators=(V.CannotEqualIf(True, 'DocumentType', E.IssuedDocumentTemplateType.SalesOrder),))
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.CannotEqualIf(True, 'DocumentType', E.IssuedDocumentTemplateType.SalesOrder),))
    items: Optional[List["IssuedDocumentTemplateItemPostModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateItemPostModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None, validators=(V.Required(allow_empty_strings=True),))
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None, validators=(V.Required(allow_empty_strings=True),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(), V.StringLength(200),))
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0, validators=(V.Required(),))
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25), V.Required(allow_empty_strings=True),))
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.Required(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None, validators=(V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice),))
    validity_days: Optional[int] = model_field('ValidityDays', 'int', None, validators=(V.NullIf('DocumentType', E.IssuedDocumentTemplateType.IssuedInvoice), V.NullIf('DocumentType', E.IssuedDocumentTemplateType.ProformaInvoice), V.RequiredIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder),))
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10), V.RequiredIf('IsConstantVariableSymbol', True), V.NullOrEmptyStringIf('DocumentType', E.IssuedDocumentTemplateType.SalesOrder),))
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class IssuedDocumentTemplateItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["InvoiceItemPrices"] = model_field('Prices', 'model:InvoiceItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class IssuedDocumentTemplateItemRecountPostModel(ItemRecountPostModel):
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))


@register
@dataclass
class IssuedDocumentTemplateRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    document_type: Union[E.IssuedDocumentTemplateType, int] = model_field('DocumentType', 'enum:IssuedDocumentTemplateType', E.IssuedDocumentTemplateType.IssuedInvoice)
    items: Optional[List["IssuedDocumentTemplateItemRecountGetModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateItemRecountGetModel', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["TemplatePrices"] = model_field('Prices', 'model:TemplatePrices', None)


@register
@dataclass
class IssuedDocumentTemplateRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99),))
    document_type: Union[E.IssuedDocumentTemplateType, int] = model_field('DocumentType', 'enum:IssuedDocumentTemplateType', E.IssuedDocumentTemplateType.IssuedInvoice)
    items: Optional[List["IssuedDocumentTemplateItemRecountPostModel"]] = model_field('Items', 'list:model:IssuedDocumentTemplateItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)


@register
@dataclass
class TemplatePrices(Prices):
    total_discount_amount: Decimal = model_field('TotalDiscountAmount', 'decimal', Decimal(0))
    total_without_discount: Decimal = model_field('TotalWithoutDiscount', 'decimal', Decimal(0))


__all__ = ['IssuedDocumentTemplateCopyGetModel', 'IssuedDocumentTemplateItemCopyGetModel', 'IssuedDocumentTemplateListGetModel', 'IssuedDocumentTemplateGetModel', 'IssuedDocumentTemplateListItemGetModel', 'IssuedDocumentTemplateItemGetModel', 'IssuedDocumentTemplateItemPatchModel', 'IssuedDocumentTemplatePatchModel', 'IssuedDocumentTemplateItemPostModel', 'IssuedDocumentTemplatePostModel', 'IssuedDocumentTemplateItemRecountGetModel', 'IssuedDocumentTemplateItemRecountPostModel', 'IssuedDocumentTemplateRecountGetModel', 'IssuedDocumentTemplateRecountPostModel', 'TemplatePrices']
