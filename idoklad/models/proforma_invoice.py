"""Modely skupiny proforma_invoice – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ProformaInvoiceCopyGetModel(IdokladModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None)
    bank_id: Optional[int] = model_field('BankId', 'int', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    delivery_address: Optional["DeliveryDocumentAddressGetModel"] = model_field('DeliveryAddress', 'model:DeliveryDocumentAddressGetModel', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    iban: Optional[str] = model_field('Iban', 'str', None)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    is_proforma_taxed: bool = model_field('IsProformaTaxed', 'bool', False)
    items: Optional[List["ProformaInvoiceItemCopyGetModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemCopyGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    partner_id: int = model_field('PartnerId', 'int', 0)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    swift: Optional[str] = model_field('Swift', 'str', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class ProformaInvoiceItemCopyGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    code: Optional[str] = model_field('Code', 'str', None)
    is_tax_movement: bool = model_field('IsTaxMovement', 'bool', False)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ProformaInvoicePostModel(ValidatableModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None, validators=(V.StringLength(50), V.BankAccountNumber(),))
    bank_id: Optional[int] = model_field('BankId', 'int', None, validators=(V.NullableForeignKey(),))
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None, validators=(V.Required(), V.DateGreaterOrEqualThan("1753-1-1"), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),))
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"),))
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"),))
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),))
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.Required(),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0, validators=(V.Required(),))
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    iban: Optional[str] = model_field('Iban', 'str', None, validators=(V.StringLength(50),))
    is_eet: bool = model_field('IsEet', 'bool', False, validators=(V.Required(),))
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False, validators=(V.Required(),))
    items: Optional[List["ProformaInvoiceItemPostModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemPostModel', None, validators=(V.MinCollectionLength(1),))
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0, validators=(V.RequiredNonDefault(),))
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    partner_id: int = model_field('PartnerId', 'int', 0, validators=(V.RequiredNonDefault(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    sales_order_id: Optional[int] = model_field('SalesOrderId', 'int', None, validators=(V.NullableForeignKey(),))
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None, validators=(V.NullableForeignKey(),))
    swift: Optional[str] = model_field('Swift', 'str', None, validators=(V.StringLength(11),))
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)


@register
@dataclass
class ProformaInvoiceDefaultGetModel(ProformaInvoicePostModel):
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class ProformaInvoiceFromSalesOrderGetModel(IdokladModel):
    account_number: Optional[str] = model_field('AccountNumber', 'str', None)
    bank_id: Optional[int] = model_field('BankId', 'int', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    delivery_address_id: Optional[int] = model_field('DeliveryAddressId', 'int', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    iban: Optional[str] = model_field('Iban', 'str', None)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    items: Optional[List["ProformaInvoiceItemFromSalesOrderGetModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemFromSalesOrderGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    note: Optional[str] = model_field('Note', 'str', None)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    partner_id: int = model_field('PartnerId', 'int', 0)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    sales_order_id: Optional[int] = model_field('SalesOrderId', 'int', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    swift: Optional[str] = model_field('Swift', 'str', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class ProformaInvoiceListGetModel(IdokladModel):
    accounted_by_invoice_id: Optional[int] = model_field('AccountedByInvoiceId', 'int', None)
    attachments: Optional[List["DocumentAttachmentInfo"]] = model_field('Attachments', 'list:model:DocumentAttachmentInfo', None)
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_accounting_event: Union[datetime, date] = model_field('DateOfAccountingEvent', 'datetime', None)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    date_of_last_reminder: Union[datetime, date] = model_field('DateOfLastReminder', 'datetime', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    delivery_address: Optional["DeliveryDocumentAddressGetModel"] = model_field('DeliveryAddress', 'model:DeliveryDocumentAddressGetModel', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None, validators=(V.StringLength(10),))
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_eet: bool = model_field('IsEet', 'bool', False)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    is_proforma_taxed: bool = model_field('IsProformaTaxed', 'bool', False)
    is_sent_to_accountant: bool = model_field('IsSentToAccountant', 'bool', False)
    is_sent_to_purchaser: Union[E.MailSentType, int] = model_field('IsSentToPurchaser', 'enum:MailSentType', E.MailSentType.NotSent)
    issued_tax_document_ids: Optional[List[int]] = model_field('IssuedTaxDocumentIds', 'list:int', None)
    items: Optional[List["ProformaInvoiceItemListGetModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemListGetModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(20),))
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: int = model_field('PartnerId', 'int', 0)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    payment_status: Union[E.PaymentStatus, int] = model_field('PaymentStatus', 'enum:PaymentStatus', E.PaymentStatus.Unpaid)
    prices: Optional["InvoicePrices"] = model_field('Prices', 'model:InvoicePrices', None)
    recurring_invoice_id: Optional[int] = model_field('RecurringInvoiceId', 'int', None)
    sales_order_id: Optional[int] = model_field('SalesOrderId', 'int', None)
    reminder_count: int = model_field('ReminderCount', 'int', 0)
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    tags: Optional[List["TagDocumentListGetModel"]] = model_field('Tags', 'list:model:TagDocumentListGetModel', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)
    vat_regime: Union[E.VatRegime, int] = model_field('VatRegime', 'enum:VatRegime', E.VatRegime.NonVatRegime)


@register
@dataclass
class ProformaInvoiceGetModel(ProformaInvoiceListGetModel):
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)
    constant_symbol: Optional["ConstantSymbolGetModel"] = model_field('ConstantSymbol', 'model:ConstantSymbolGetModel', None)
    sales_pos_equipment: Optional["SalesPosEquipmentGetModel"] = model_field('SalesPosEquipment', 'model:SalesPosEquipmentGetModel', None)
    tags: Optional[List["TagDocumentGetModel"]] = model_field('Tags', 'list:model:TagDocumentGetModel', None)
    items: Optional[List["ProformaInvoiceItemGetModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemGetModel', None)


@register
@dataclass
class ProformaInvoiceItemFromSalesOrderGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    code: Optional[str] = model_field('Code', 'str', None)
    is_tax_movement: bool = model_field('IsTaxMovement', 'bool', False)
    item_type: Union[E.ProformaInvoiceItemType, int] = model_field('ItemType', 'enum:ProformaInvoiceItemType', E.ProformaInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)


@register
@dataclass
class ProformaInvoiceItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    code: Optional[str] = model_field('Code', 'str', None)
    id: int = model_field('Id', 'int', 0)
    is_tax_movement: bool = model_field('IsTaxMovement', 'bool', False)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ProformaInvoiceItemGetModel(ProformaInvoiceItemListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class ProformaInvoiceItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    code: Optional[str] = model_field('Code', 'str', None, validators=(V.StringLength(20),))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None)
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class ProformaInvoicePatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    constant_symbol_id: Optional[int] = model_field('ConstantSymbolId', 'int', None, validators=(V.NullableForeignKey(),))
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    date_of_issue: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfIssue', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True),), nullable_property=True)
    date_of_maturity: Union[Optional[Union[datetime, date]], NullableProperty] = model_field('DateOfMaturity', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", True), V.DateGreaterThanOrEqualThanAnotherDate('DateOfIssue'),), nullable_property=True)
    date_of_payment: Optional[Union[datetime, date]] = model_field('DateOfPayment', 'datetime', None)
    date_of_taxing: Optional[Union[datetime, date]] = model_field('DateOfTaxing', 'datetime', None)
    date_of_vat_application: Optional[Union[datetime, date]] = model_field('DateOfVatApplication', 'datetime', None)
    delivery_address_id: Union[Optional[int], NullableProperty] = model_field('DeliveryAddressId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    description: Optional[str] = model_field('Description', 'str', None, validators=(V.NotEmptyString(),))
    eet_responsibility: Optional[Union[E.EetResponsibility, int]] = model_field('EetResponsibility', 'enum:EetResponsibility', None)
    exchange_rate: Optional[Decimal] = model_field('ExchangeRate', 'decimal', None)
    exchange_rate_amount: Optional[Decimal] = model_field('ExchangeRateAmount', 'decimal', None)
    is_eet: Optional[bool] = model_field('IsEet', 'bool', None)
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None)
    is_income_tax: Optional[bool] = model_field('IsIncomeTax', 'bool', None)
    items: Optional[List["ProformaInvoiceItemPatchModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemPatchModel', None)
    items_text_prefix: Optional[str] = model_field('ItemsTextPrefix', 'str', None)
    items_text_suffix: Optional[str] = model_field('ItemsTextSuffix', 'str', None)
    my_address: Optional["MyDocumentAddressPatchModel"] = model_field('MyAddress', 'model:MyDocumentAddressPatchModel', None)
    note: Optional[str] = model_field('Note', 'str', None)
    order_number: Optional[str] = model_field('OrderNumber', 'str', None, validators=(V.StringLength(25),))
    partner_address: Optional["DocumentAddressPatchModel"] = model_field('PartnerAddress', 'model:DocumentAddressPatchModel', None)
    payment_option_id: Optional[int] = model_field('PaymentOptionId', 'int', None, validators=(V.NullableForeignKey(),))
    partner_id: Optional[int] = model_field('PartnerId', 'int', None, validators=(V.NullableForeignKey(),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    tags: Optional[List[int]] = model_field('Tags', 'list:int', None)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None, validators=(V.StringLength(10),))
    vat_on_pay_status: Optional[Union[E.VatOnPayStatus, int]] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', None)
    vat_reverse_charge_code_id: Optional[int] = model_field('VatReverseChargeCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class ProformaInvoiceItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    code: Optional[str] = model_field('Code', 'str', None, validators=(V.StringLength(20),))
    is_tax_movement: bool = model_field('IsTaxMovement', 'bool', False, validators=(V.Required(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(200),))
    price_list_item_id: Optional[int] = model_field('PriceListItemId', 'int', None, validators=(V.NullableForeignKey(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0), validators=(V.Required(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class AccountProformaInvoicesPutModel(ValidatableModel):
    proforma_ids: Optional[List[int]] = model_field('ProformaIds', 'list:int', None, validators=(V.Required(),))


@register
@dataclass
class ProformaInvoiceItemRecountGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    id: int = model_field('Id', 'int', 0)
    item_type: Union[E.IssuedInvoiceItemType, int] = model_field('ItemType', 'enum:IssuedInvoiceItemType', E.IssuedInvoiceItemType.ItemTypeNormal)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["ItemPrices"] = model_field('Prices', 'model:ItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class ProformaInvoiceItemRecountPostModel(ItemRecountPostModel):
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None, validators=(V.Required(),))


@register
@dataclass
class ProformaInvoiceRecountGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["ProformaInvoiceItemRecountGetModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemRecountGetModel', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["InvoicePrices"] = model_field('Prices', 'model:InvoicePrices', None)


@register
@dataclass
class ProformaInvoiceRecountPostModel(ValidatableModel):
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    items: Optional[List["ProformaInvoiceItemRecountPostModel"]] = model_field('Items', 'list:model:ProformaInvoiceItemRecountPostModel', None, validators=(V.MinCollectionLength(1), V.Required(),))
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1"), V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))


__all__ = ['ProformaInvoiceCopyGetModel', 'ProformaInvoiceItemCopyGetModel', 'ProformaInvoicePostModel', 'ProformaInvoiceDefaultGetModel', 'ProformaInvoiceFromSalesOrderGetModel', 'ProformaInvoiceListGetModel', 'ProformaInvoiceGetModel', 'ProformaInvoiceItemFromSalesOrderGetModel', 'ProformaInvoiceItemListGetModel', 'ProformaInvoiceItemGetModel', 'ProformaInvoiceItemPatchModel', 'ProformaInvoicePatchModel', 'ProformaInvoiceItemPostModel', 'AccountProformaInvoicesPutModel', 'ProformaInvoiceItemRecountGetModel', 'ProformaInvoiceItemRecountPostModel', 'ProformaInvoiceRecountGetModel', 'ProformaInvoiceRecountPostModel']
