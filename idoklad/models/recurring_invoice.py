"""Modely skupiny recurring_invoice – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class InvoiceFromRecurringInvoiceGetModel(IdokladModel):
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.RecurringDocumentType, int] = model_field('DocumentType', 'enum:RecurringDocumentType', E.RecurringDocumentType.IssuedInvoice)
    id: int = model_field('Id', 'int', 0)


@register
@dataclass
class InvoiceItemTemplateCopyGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(),))
    item_type: Union[E.RecurringInvoiceItemGetType, int] = model_field('ItemType', 'enum:RecurringInvoiceItemGetType', E.RecurringInvoiceItemGetType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class InvoiceItemTemplateListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.RecurringInvoiceItemGetType, int] = model_field('ItemType', 'enum:RecurringInvoiceItemGetType', E.RecurringInvoiceItemGetType.ItemTypeNormal)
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
class InvoiceItemTemplateGetModel(InvoiceItemTemplateListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class InvoiceTemplateCopyGetModel(IdokladModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0, validators=(V.Required(),))
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.Required(),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99),))
    document_type: Union[E.RecurringDocumentType, int] = model_field('DocumentType', 'enum:RecurringDocumentType', E.RecurringDocumentType.IssuedInvoice, validators=(V.Required(),))
    invoice_maturity: int = model_field('InvoiceMaturity', 'int', 0, validators=(V.Required(),))
    is_constant_variable_symbol: bool = model_field('IsConstantVariableSymbol', 'bool', False)
    is_document_in_vat_on_pay: bool = model_field('IsDocumentInVatOnPay', 'bool', False)
    is_eet: bool = model_field('IsEet', 'bool', False, validators=(V.Required(),))
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False, validators=(V.Required(),))
    e_invoice_channel: Union[E.RecurringEInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:RecurringEInvoiceChannel', E.RecurringEInvoiceChannel.None_, validators=(V.Required(),))
    items: Optional[List["InvoiceItemTemplateCopyGetModel"]] = model_field('Items', 'list:model:InvoiceItemTemplateCopyGetModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0, validators=(V.Required(),))
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(20),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.Required(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    taxing_type: Union[E.TaxingType, int] = model_field('TaxingType', 'enum:TaxingType', E.TaxingType.DayOfIssue)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class InvoiceTemplateListGetModel(IdokladModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None)
    description: Optional[str] = model_field('Description', 'str', None)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    document_type: Union[E.RecurringDocumentType, int] = model_field('DocumentType', 'enum:RecurringDocumentType', E.RecurringDocumentType.IssuedInvoice)
    invoice_maturity: int = model_field('InvoiceMaturity', 'int', 0)
    is_constant_variable_symbol: bool = model_field('IsConstantVariableSymbol', 'bool', False)
    is_document_in_vat_on_pay: bool = model_field('IsDocumentInVatOnPay', 'bool', False)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    e_invoice_channel: Union[E.RecurringEInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:RecurringEInvoiceChannel', E.RecurringEInvoiceChannel.None_)
    items: Optional[List["InvoiceItemTemplateListGetModel"]] = model_field('Items', 'list:model:InvoiceItemTemplateListGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["InvoiceTemplatePrices"] = model_field('Prices', 'model:InvoiceTemplatePrices', None)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    taxing_type: Union[E.TaxingType, int] = model_field('TaxingType', 'enum:TaxingType', E.TaxingType.DayOfIssue)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None)


@register
@dataclass
class InvoiceTemplateGetModel(InvoiceTemplateListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    items: Optional[List["InvoiceItemTemplateGetModel"]] = model_field('Items', 'list:model:InvoiceItemTemplateGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)
    constant_symbol: Optional["ConstantSymbolGetModel"] = model_field('ConstantSymbol', 'model:ConstantSymbolGetModel', None)
    vat_reverse_charge_code: Optional["VatReverseChargeCodeGetModel"] = model_field('VatReverseChargeCode', 'model:VatReverseChargeCodeGetModel', None)


@register
@dataclass
class NextIssueDatesGetModel(IdokladModel):
    next_issue_dates: Optional[List[Union[datetime, date]]] = model_field('NextIssueDates', 'list:datetime', None)


@register
@dataclass
class RecurringInvoiceCopyGetModel(IdokladModel):
    invoice_template: Optional["InvoiceTemplateCopyGetModel"] = model_field('InvoiceTemplate', 'model:InvoiceTemplateCopyGetModel', None)
    recurring_setting: Optional["RecurringSettingPostModel"] = model_field('RecurringSetting', 'model:RecurringSettingPostModel', None)


@register
@dataclass
class RecurringInvoiceListGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    invoice_template: Optional["InvoiceTemplateListGetModel"] = model_field('InvoiceTemplate', 'model:InvoiceTemplateListGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    recurring_setting: Optional["RecurringSettingListGetModel"] = model_field('RecurringSetting', 'model:RecurringSettingListGetModel', None)


@register
@dataclass
class RecurringInvoiceGetModel(RecurringInvoiceListGetModel):
    invoice_template: Optional["InvoiceTemplateGetModel"] = model_field('InvoiceTemplate', 'model:InvoiceTemplateGetModel', None)
    recurring_setting: Optional["RecurringSettingGetModel"] = model_field('RecurringSetting', 'model:RecurringSettingGetModel', None)


@register
@dataclass
class RecurringInvoiceResultGetModel(RecurringInvoiceGetModel):
    created_invoice: Optional["InvoiceFromRecurringInvoiceGetModel"] = model_field('CreatedInvoice', 'model:InvoiceFromRecurringInvoiceGetModel', None)


@register
@dataclass
class RecurringSettingListGetModel(IdokladModel):
    copy_count_actual: Optional[int] = model_field('CopyCountActual', 'int', None)
    copy_count_end: Optional[int] = model_field('CopyCountEnd', 'int', None)
    date_of_end: Optional[Union[datetime, date]] = model_field('DateOfEnd', 'datetime', None)
    date_of_last_issue: Optional[Union[datetime, date]] = model_field('DateOfLastIssue', 'datetime', None)
    date_of_next_issue: Optional[Union[datetime, date]] = model_field('DateOfNextIssue', 'datetime', None)
    is_active: bool = model_field('IsActive', 'bool', False)
    date_of_last_activation: Optional[Union[datetime, date]] = model_field('DateOfLastActivation', 'datetime', None)
    date_of_start: Union[datetime, date] = model_field('DateOfStart', 'datetime', None)
    issue_last_day_of_month: bool = model_field('IssueLastDayOfMonth', 'bool', False)
    recurrence_count: int = model_field('RecurrenceCount', 'int', 0)
    recurrence_type: Union[E.RecurrenceType, int] = model_field('RecurrenceType', 'enum:RecurrenceType', E.RecurrenceType.Days)
    send_to_purchaser: bool = model_field('SendToPurchaser', 'bool', False)
    send_to_supplier: bool = model_field('SendToSupplier', 'bool', False)
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False)
    send_to_other_emails: bool = model_field('SendToOtherEmails', 'bool', False)
    template_name: Optional[str] = model_field('TemplateName', 'str', None)
    type_of_end: Union[E.RecurrenceTypeOfEnd, int] = model_field('TypeOfEnd', 'enum:RecurrenceTypeOfEnd', E.RecurrenceTypeOfEnd.Never)


@register
@dataclass
class RecurringSettingGetModel(RecurringSettingListGetModel):
    pass


@register
@dataclass
class InvoiceTemplatePrices(Prices):
    total_discount_amount: Decimal = model_field('TotalDiscountAmount', 'decimal', Decimal(0))
    total_without_discount: Decimal = model_field('TotalWithoutDiscount', 'decimal', Decimal(0))
    vat_rate_summary: Optional[List["VatRateSummaryItem"]] = model_field('VatRateSummary', 'list:model:VatRateSummaryItem', None)


@register
@dataclass
class InvoiceItemTemplatePatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None)
    id: Optional[int] = model_field('Id', 'int', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.NotEmptyString(),))
    price_list_item_id: Union[Optional[int], NullableProperty] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    unit: Optional[str] = model_field('Unit', 'str', None)
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class InvoiceTemplatePatchModel(ValidatableModel):
    bank_account_id: Optional[int] = model_field('BankAccountId', 'int', None, validators=(V.NullableForeignKey(),))
    constant_symbol_id: Union[Optional[int], NullableProperty] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    delivery_address_id: Union[Optional[int], NullableProperty] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.NotEmptyString(),))
    discount_percentage: Optional[Decimal] = model_field('DiscountPercentage', 'decimal', None)
    document_type: Optional[Union[E.RecurringDocumentType, int]] = model_field('DocumentType', 'enum:RecurringDocumentType', None)
    invoice_maturity: Optional[int] = model_field('InvoiceMaturity', 'int', None)
    is_constant_variable_symbol: Optional[bool] = model_field('IsConstantVariableSymbol', 'bool', None)
    is_document_in_vat_on_pay: Optional[bool] = model_field('IsDocumentInVatOnPay', 'bool', None)
    is_e_invoice: Optional[bool] = model_field('IsEInvoice', 'bool', None)
    e_invoice_channel: Optional[Union[E.RecurringEInvoiceChannel, int]] = model_field('EInvoiceChannel', 'enum:RecurringEInvoiceChannel', None)
    items: Optional[List["InvoiceItemTemplatePatchModel"]] = model_field('Items', 'list:model:InvoiceItemTemplatePatchModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: Optional[int] = model_field('NumericSequenceId', 'int', None, validators=(V.NullableForeignKey(),))
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None, validators=(V.NullableForeignKey(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    taxing_type: Optional[Union[E.TaxingType, int]] = model_field('TaxingType', 'enum:TaxingType', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10), V.RequiredIf('IsConstantVariableSymbol', True),))
    vat_reverse_charge_code_id: Union[Optional[int], NullableProperty] = model_field('VatReverseChargeCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)


@register
@dataclass
class RecurringInvoicePatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    invoice_template: Optional["InvoiceTemplatePatchModel"] = model_field('InvoiceTemplate', 'model:InvoiceTemplatePatchModel', None)
    recurring_setting: Optional["RecurringSettingPatchModel"] = model_field('RecurringSetting', 'model:RecurringSettingPatchModel', None)


@register
@dataclass
class RecurringSettingPatchModel(ValidatableModel):
    copy_count_end: Union[Optional[int], NullableProperty] = model_field('CopyCountEnd', 'int', None, validators=(V.CopyCountEndOnRecurringInvoice('TypeOfEnd'),), nullable_property=True)
    date_of_end: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfEnd', 'datetime', None, validators=(V.DateOfEndOnRecurringInvoice('TypeOfEnd'), V.DateGreaterOrEqualThanToday(),), nullable_property=True)
    issue_last_day_of_month: bool = model_field('IssueLastDayOfMonth', 'bool', False, validators=(V.IssueLastDayOfMonthOnRecurringInvoice('RecurrenceType', 'RecurrenceCount'),))
    recurrence_count: int = model_field('RecurrenceCount', 'int', 0, validators=(V.Range(1, 999), V.Required(),))
    recurrence_type: Union[E.RecurrenceType, int] = model_field('RecurrenceType', 'enum:RecurrenceType', E.RecurrenceType.Days, validators=(V.Required(),))
    send_to_accountant: Optional[bool] = model_field('SendToAccountant', 'bool', None)
    send_to_other_emails: Optional[bool] = model_field('SendToOtherEmails', 'bool', None)
    send_to_purchaser: Optional[bool] = model_field('SendToPurchaser', 'bool', None)
    send_to_supplier: Optional[bool] = model_field('SendToSupplier', 'bool', None)
    template_name: Optional[str] = model_field('TemplateName', 'str', None, validators=(V.NotEmptyString(), V.StringLength(200),))
    type_of_end: Union[E.RecurrenceTypeOfEnd, int] = model_field('TypeOfEnd', 'enum:RecurrenceTypeOfEnd', E.RecurrenceTypeOfEnd.Never, validators=(V.Required(),))


@register
@dataclass
class InvoiceItemTemplatePostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(),))
    item_type: Union[E.RecurringInvoiceItemPostType, int] = model_field('ItemType', 'enum:RecurringInvoiceItemPostType', E.RecurringInvoiceItemPostType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


@register
@dataclass
class InvoiceTemplatePostModel(ValidatableModel):
    bank_account_id: int = model_field('BankAccountId', 'int', 0, validators=(V.RequiredNonDefault(),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),))
    document_type: Union[E.RecurringDocumentType, int] = model_field('DocumentType', 'enum:RecurringDocumentType', E.RecurringDocumentType.IssuedInvoice, validators=(V.Required(),))
    invoice_maturity: int = model_field('InvoiceMaturity', 'int', 0, validators=(V.Required(),))
    is_constant_variable_symbol: bool = model_field('IsConstantVariableSymbol', 'bool', False)
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False, validators=(V.Required(),))
    e_invoice_channel: Union[E.RecurringEInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:RecurringEInvoiceChannel', E.RecurringEInvoiceChannel.None_, validators=(V.Required(),))
    items: Optional[List["InvoiceItemTemplatePostModel"]] = model_field('Items', 'list:model:InvoiceItemTemplatePostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0, validators=(V.RequiredNonDefault(),))
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.RequiredNonDefault(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    taxing_type: Union[E.TaxingType, int] = model_field('TaxingType', 'enum:TaxingType', E.TaxingType.DayOfIssue)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10), V.RequiredIf('IsConstantVariableSymbol', True),))
    is_document_in_vat_on_pay: bool = model_field('IsDocumentInVatOnPay', 'bool', False)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)


@register
@dataclass
class NextIssueDatesPostModel(ValidatableModel):
    copy_count_actual: Optional[int] = model_field('CopyCountActual', 'int', None, validators=(V.CopyCountEndOnRecurringInvoice('TypeOfEnd'),))
    copy_count_end: Optional[int] = model_field('CopyCountEnd', 'int', None, validators=(V.CopyCountEndOnRecurringInvoice('TypeOfEnd'),))
    date_of_end: Optional[Union[datetime, date]] = model_field('DateOfEnd', 'datetime', None, validators=(V.DateOfEndOnRecurringInvoice('TypeOfEnd'),))
    date_of_last_activation: Union[datetime, date] = model_field('DateOfLastActivation', 'datetime', None, validators=(V.Required(),))
    date_of_last_issue: Union[datetime, date] = model_field('DateOfLastIssue', 'datetime', None, validators=(V.Required(),))
    date_of_start: Union[datetime, date] = model_field('DateOfStart', 'datetime', None, validators=(V.Required(),))
    issue_last_day_of_month: bool = model_field('IssueLastDayOfMonth', 'bool', False, validators=(V.IssueLastDayOfMonthOnRecurringInvoice('RecurrenceType', 'RecurrenceCount'),))
    recurrence_count: int = model_field('RecurrenceCount', 'int', 0, validators=(V.Range(1, 999), V.Required(),))
    recurrence_type: Union[E.RecurrenceType, int] = model_field('RecurrenceType', 'enum:RecurrenceType', E.RecurrenceType.Days, validators=(V.Required(),))
    type_of_end: Union[E.RecurrenceTypeOfEnd, int] = model_field('TypeOfEnd', 'enum:RecurrenceTypeOfEnd', E.RecurrenceTypeOfEnd.Never, validators=(V.Required(),))


@register
@dataclass
class RecurringInvoicePostModel(ValidatableModel):
    invoice_template: Optional["InvoiceTemplatePostModel"] = model_field('InvoiceTemplate', 'model:InvoiceTemplatePostModel', None, validators=(V.Required(),))
    recurring_setting: Optional["RecurringSettingPostModel"] = model_field('RecurringSetting', 'model:RecurringSettingPostModel', None, validators=(V.Required(),))


@register
@dataclass
class RecurringSettingPostModel(ValidatableModel):
    copy_count_end: Optional[int] = model_field('CopyCountEnd', 'int', None, validators=(V.CopyCountEndOnRecurringInvoice('TypeOfEnd'),))
    date_of_end: Optional[Union[datetime, date]] = model_field('DateOfEnd', 'datetime', None, validators=(V.DateOfEndOnRecurringInvoice('TypeOfEnd'), V.DateGreaterThanOrEqualThanAnotherDate('DateOfStart'),))
    date_of_start: Union[datetime, date] = model_field('DateOfStart', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThanToday(),))
    issue_last_day_of_month: bool = model_field('IssueLastDayOfMonth', 'bool', False, validators=(V.IssueLastDayOfMonthOnRecurringInvoice('RecurrenceType', 'RecurrenceCount'),))
    recurrence_count: int = model_field('RecurrenceCount', 'int', 0, validators=(V.Range(1, 999), V.Required(),))
    recurrence_type: Union[E.RecurrenceType, int] = model_field('RecurrenceType', 'enum:RecurrenceType', E.RecurrenceType.Days, validators=(V.Required(),))
    send_to_purchaser: bool = model_field('SendToPurchaser', 'bool', False)
    send_to_supplier: bool = model_field('SendToSupplier', 'bool', False)
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False)
    send_to_other_emails: bool = model_field('SendToOtherEmails', 'bool', False)
    template_name: Optional[str] = model_field('TemplateName', 'str', None, validators=(V.Required(), V.StringLength(200),))
    type_of_end: Union[E.RecurrenceTypeOfEnd, int] = model_field('TypeOfEnd', 'enum:RecurrenceTypeOfEnd', E.RecurrenceTypeOfEnd.Never, validators=(V.Required(),))


@register
@dataclass
class InvoiceItemTemplateRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.RecurringInvoiceItemGetType, int] = model_field('ItemType', 'enum:RecurringInvoiceItemGetType', E.RecurringInvoiceItemGetType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["InvoiceItemPrices"] = model_field('Prices', 'model:InvoiceItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class InvoiceItemTemplateRecountPostModel(ItemRecountPostModel):
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))


@register
@dataclass
class InvoiceTemplateRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0))
    items: Optional[List["InvoiceItemTemplateRecountGetModel"]] = model_field('Items', 'list:model:InvoiceItemTemplateRecountGetModel', None)
    prices: Optional["InvoiceTemplatePrices"] = model_field('Prices', 'model:InvoiceTemplatePrices', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)


@register
@dataclass
class InvoiceTemplateRecountPostModel(ValidatableModel):
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_next_issue: Optional[Union[datetime, date]] = model_field('DateOfNextIssue', 'datetime', None)
    discount_percentage: Decimal = model_field('DiscountPercentage', 'decimal', Decimal(0), validators=(V.Range(0.0, 99.99),))
    items: Optional[List["InvoiceItemTemplateRecountPostModel"]] = model_field('Items', 'list:model:InvoiceItemTemplateRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))


__all__ = ['InvoiceFromRecurringInvoiceGetModel', 'InvoiceItemTemplateCopyGetModel', 'InvoiceItemTemplateListGetModel', 'InvoiceItemTemplateGetModel', 'InvoiceTemplateCopyGetModel', 'InvoiceTemplateListGetModel', 'InvoiceTemplateGetModel', 'NextIssueDatesGetModel', 'RecurringInvoiceCopyGetModel', 'RecurringInvoiceListGetModel', 'RecurringInvoiceGetModel', 'RecurringInvoiceResultGetModel', 'RecurringSettingListGetModel', 'RecurringSettingGetModel', 'InvoiceTemplatePrices', 'InvoiceItemTemplatePatchModel', 'InvoiceTemplatePatchModel', 'RecurringInvoicePatchModel', 'RecurringSettingPatchModel', 'InvoiceItemTemplatePostModel', 'InvoiceTemplatePostModel', 'NextIssueDatesPostModel', 'RecurringInvoicePostModel', 'RecurringSettingPostModel', 'InvoiceItemTemplateRecountGetModel', 'InvoiceItemTemplateRecountPostModel', 'InvoiceTemplateRecountGetModel', 'InvoiceTemplateRecountPostModel']
