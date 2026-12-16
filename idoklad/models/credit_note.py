"""Modely skupiny credit_note – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class CreditNoteListGetModel(IdokladModel):
    document_type: Union[E.CorrectedDocumentType, int] = model_field('DocumentType', 'enum:CorrectedDocumentType', 0)
    credited_document_type: Union[E.CorrectedDocumentType, int] = model_field('CreditedDocumentType', 'enum:CorrectedDocumentType', 0)
    e_invoice_channel: Union[E.EInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:EInvoiceChannel', E.EInvoiceChannel.None_)
    e_invoice_status: Union[E.EInvoiceStatus, int] = model_field('EInvoiceStatus', 'enum:EInvoiceStatus', E.EInvoiceStatus.Default)
    e_invoice_state: Union[E.EInvoiceState, int] = model_field('EInvoiceState', 'enum:EInvoiceState', E.EInvoiceState.NotApplicable)
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    attachments: Optional[List["DocumentAttachmentInfo"]] = model_field('Attachments', 'list:model:DocumentAttachmentInfo', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    credited_invoice_id: int = model_field('CreditedInvoiceId', 'int', 0)
    credit_note_reason: Optional[str] = model_field('CreditNoteReason', 'str', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_accounting_event: Union[datetime, date] = model_field('DateOfAccountingEvent', 'datetime', None)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    date_of_last_reminder: Union[datetime, date] = model_field('DateOfLastReminder', 'datetime', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None)
    date_of_taxing_credited_invoice: Union[datetime, date] = model_field('DateOfTaxingCreditedInvoice', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    date_of_vat_claim: Optional[Union[datetime, date]] = model_field('DateOfVatClaim', 'datetime', None)
    delivery_address: Optional["DeliveryDocumentAddressGetModel"] = model_field('DeliveryAddress', 'model:DeliveryDocumentAddressGetModel', None)
    description: Optional[str] = model_field('Description', 'str', None)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    discount_type: Union[E.DiscountType, int] = model_field('DiscountType', 'enum:DiscountType', E.DiscountType.None_)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None, validators=(V.StringLength(10),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    has_vat_regime_oss: bool = model_field('HasVatRegimeOss', 'bool', False)
    id: int = model_field('Id', 'int', 0)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    is_sent_to_accountant: bool = model_field('IsSentToAccountant', 'bool', False)
    is_sent_to_purchaser: Union[E.MailSentType, int] = model_field('IsSentToPurchaser', 'enum:MailSentType', E.MailSentType.NotSent)
    items: Optional[List["CreditNoteItemListGetModel"]] = model_field('Items', 'list:model:CreditNoteItemListGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    note_for_credit_note: Optional[str] = model_field('NoteForCreditNote', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(20),))
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: int = model_field('PartnerId', 'int', 0)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    payment_status: Union[E.PaymentStatus, int] = model_field('PaymentStatus', 'enum:PaymentStatus', E.PaymentStatus.Unpaid)
    prices: Optional["IssuedInvoicePrices"] = model_field('Prices', 'model:IssuedInvoicePrices', None)
    reminder_count: int = model_field('ReminderCount', 'int', 0)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class CreditNoteGetModel(CreditNoteListGetModel):
    date_created_e_document: Optional[Union[datetime, date]] = model_field('DateCreatedEDocument', 'datetime', None)
    constant_symbol: Optional["ConstantSymbolGetModel"] = model_field('ConstantSymbol', 'model:ConstantSymbolGetModel', None)
    credited_invoice: Optional["IssuedInvoiceGetModel"] = model_field('CreditedInvoice', 'model:IssuedInvoiceGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    items: Optional[List["CreditNoteItemGetModel"]] = model_field('Items', 'list:model:CreditNoteItemGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)
    vat_reverse_charge_code: Optional["VatReverseChargeCodeGetModel"] = model_field('VatReverseChargeCode', 'model:VatReverseChargeCodeGetModel', None)
    vat_rate_periods: Optional[List[Union[datetime, date]]] = model_field('VatRatePeriods', 'list:datetime', None)


@register
@dataclass
class CreditNoteItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    code: Optional[str] = model_field('Code', 'str', None)
    discount_name: Optional[str] = model_field('DiscountName', 'str', None)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    is_tax_movement: bool = model_field('IsTaxMovement', 'bool', False)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    prices: Optional["InvoiceItemPrices"] = model_field('Prices', 'model:InvoiceItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class CreditNoteItemGetModel(CreditNoteItemListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class CreditNoteItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    code: Optional[str] = model_field('Code', 'str', None, validators=(V.StringLength(20),))
    discount_name: Optional[str] = model_field('DiscountName', 'str', None, validators=(V.StringLength(200),))
    discount_percentage: Union[Optional[Decimal], NullableProperty] = model_field('DiscountPercentage', 'decimal', None, validators=(V.NullableRange(0.0, 99.99),), nullable_property=True)
    id: int = model_field('Id', 'int', 0)
    is_tax_movement: Optional[bool] = model_field('IsTaxMovement', 'bool', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    price_list_item_id: Union[Optional[int], NullableProperty] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None, validators=(V.RequiredIfHasValue('VatRate'),))
    vat_rate: Optional[Decimal] = model_field('VatRate', 'decimal', None)


@register
@dataclass
class CreditNotePatchModel(ValidatableModel):
    is_e_invoice: Optional[bool] = model_field('IsEInvoice', 'bool', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),))
    credit_note_reason: Optional[str] = model_field('CreditNoteReason', 'str', None, validators=(V.NotEmptyString(),))
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_issue: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),), nullable_property=True)
    date_of_maturity: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfMaturity', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),), nullable_property=True)
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    date_of_taxing: Optional[Union[datetime, date]] = model_field('DateOfTaxing', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    date_of_vat_application: Optional[Union[datetime, date]] = model_field('DateOfVatApplication', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))
    date_of_vat_claim: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfVatClaim', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),), nullable_property=True)
    delivery_address_id: Union[Optional[int], NullableProperty] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.NotEmptyString(),))
    discount_percentage: Optional[Decimal] = model_field('DiscountPercentage', 'decimal', None, validators=(V.Range(0.0, 99.99),))
    eet_responsibility: Optional[Union[E.EetResponsibility, int]] = model_field('EetResponsibility', 'enum:EetResponsibility', None)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    is_eet: Optional[bool] = model_field('IsEet', 'bool', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["CreditNoteItemPatchModel"]] = model_field('Items', 'list:model:CreditNoteItemPatchModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    my_address: Optional["MyDocumentAddressPatchModel"] = model_field('MyAddress', 'model:MyDocumentAddressPatchModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    note_for_credit_note: Optional[str] = model_field('NoteForCreditNote', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_address: Optional["DocumentAddressPatchModel"] = model_field('PartnerAddress', 'model:DocumentAddressPatchModel', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None, validators=(V.NullableForeignKey(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Optional[Union[E.VatOnPayStatus, int]] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', None)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class CreditNotePostModel(ValidatableModel):
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    credited_invoice_id: int = model_field('CreditedInvoiceId', 'int', 0, validators=(V.Required(),))
    credit_note_reason: Optional[str] = model_field('CreditNoteReason', 'str', None, validators=(V.Required(allow_empty_strings=False),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.Required(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),))
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_vat_claim: Optional[Union[datetime, date]] = model_field('DateOfVatClaim', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    has_vat_regime_oss: bool = model_field('HasVatRegimeOss', 'bool', False)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    is_eet: bool = model_field('IsEet', 'bool', False, validators=(V.Required(),))
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.Required(),))
    items: Optional[List["CreditNoteItemPostModel"]] = model_field('Items', 'list:model:CreditNoteItemPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    note_for_credit_note: Optional[str] = model_field('NoteForCreditNote', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0, validators=(V.Required(),))
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.Required(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class CreditNoteDefaultGetModel(CreditNotePostModel):
    document_type: Union[E.CorrectedDocumentType, int] = model_field('DocumentType', 'enum:CorrectedDocumentType', 0)
    date_of_taxing_credited_invoice: Union[datetime, date] = model_field('DateOfTaxingCreditedInvoice', 'datetime', None)
    discount_type: Union[E.DiscountType, int] = model_field('DiscountType', 'enum:DiscountType', E.DiscountType.None_)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)
    vat_rate_periods: Optional[List[Union[datetime, date]]] = model_field('VatRatePeriods', 'list:datetime', None)


@register
@dataclass
class CreditNoteItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    code: Optional[str] = model_field('Code', 'str', None, validators=(V.StringLength(20),))
    discount_name: Optional[str] = model_field('DiscountName', 'str', None, validators=(V.StringLength(200),))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99), V.Required(),))
    is_tax_movement: bool = model_field('IsTaxMovement', 'bool', False, validators=(V.Required(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))
    vat_rate: Optional[Decimal] = model_field('VatRate', 'decimal', None)


@register
@dataclass
class CreditNoteOffsetPutModel(ValidatableModel):
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),))


@register
@dataclass
class CreditNoteItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["InvoiceItemPrices"] = model_field('Prices', 'model:InvoiceItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class CreditNoteItemRecountPostModel(ItemRecountPostModel):
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99), V.Required(),))
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))
    vat_rate: Optional[Decimal] = model_field('VatRate', 'decimal', None)


@register
@dataclass
class CreditNoteRecountGetModel(IdokladModel):
    document_type: Union[E.CorrectedDocumentType, int] = model_field('DocumentType', 'enum:CorrectedDocumentType', 0)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    discount_type: Union[E.DiscountType, int] = model_field('DiscountType', 'enum:DiscountType', E.DiscountType.None_)
    items: Optional[List["CreditNoteItemRecountGetModel"]] = model_field('Items', 'list:model:CreditNoteItemRecountGetModel', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["IssuedInvoicePrices"] = model_field('Prices', 'model:IssuedInvoicePrices', None)


@register
@dataclass
class CreditNoteRecountPostModel(ValidatableModel):
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    has_vat_regime_oss: bool = model_field('HasVatRegimeOss', 'bool', False)
    items: Optional[List["CreditNoteItemRecountPostModel"]] = model_field('Items', 'list:model:CreditNoteItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"), V.Required(),))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    vat_rate_country_id: Optional[int] = model_field('VatRateCountryId', 'int', None)
    vat_rate_periods: Optional[List[Union[datetime, date]]] = model_field('VatRatePeriods', 'list:datetime', None)


__all__ = ['CreditNoteListGetModel', 'CreditNoteGetModel', 'CreditNoteItemListGetModel', 'CreditNoteItemGetModel', 'CreditNoteItemPatchModel', 'CreditNotePatchModel', 'CreditNotePostModel', 'CreditNoteDefaultGetModel', 'CreditNoteItemPostModel', 'CreditNoteOffsetPutModel', 'CreditNoteItemRecountGetModel', 'CreditNoteItemRecountPostModel', 'CreditNoteRecountGetModel', 'CreditNoteRecountPostModel']
