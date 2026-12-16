"""Modely skupiny issued_tax_document – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class IssuedTaxDocumentListGetModel(IdokladModel):
    corrected_document_id: Optional[int] = model_field('CorrectedDocumentId', 'int', None)
    e_invoice_channel: Union[E.EInvoiceChannel, int] = model_field('EInvoiceChannel', 'enum:EInvoiceChannel', E.EInvoiceChannel.None_)
    e_invoice_status: Union[E.EInvoiceStatus, int] = model_field('EInvoiceStatus', 'enum:EInvoiceStatus', E.EInvoiceStatus.Default)
    e_invoice_state: Union[E.EInvoiceState, int] = model_field('EInvoiceState', 'enum:EInvoiceState', E.EInvoiceState.NotApplicable)
    is_e_invoice: bool = model_field('IsEInvoice', 'bool', False)
    accounted_by_invoice_id: Optional[int] = model_field('AccountedByInvoiceId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_accounting_event: Union[datetime, date] = model_field('DateOfAccountingEvent', 'datetime', None)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    date_of_taxing: Union[datetime, date] = model_field('DateOfTaxing', 'datetime', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_sent_to_accountant: bool = model_field('IsSentToAccountant', 'bool', False)
    is_sent_to_partner: Union[E.MailSentType, int] = model_field('IsSentToPartner', 'enum:MailSentType', E.MailSentType.NotSent)
    items: Optional[List["IssuedTaxDocumentItemGetModel"]] = model_field('Items', 'list:model:IssuedTaxDocumentItemGetModel', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    my_address: Optional["DocumentAddressModel"] = model_field('MyAddress', 'model:DocumentAddressModel', None)
    partner_address: Optional["DocumentAddressModel"] = model_field('PartnerAddress', 'model:DocumentAddressModel', None)
    partner_id: int = model_field('PartnerId', 'int', 0)
    payment_id: int = model_field('PaymentId', 'int', 0)
    prices: Optional["TaxDocumentItemPrices"] = model_field('Prices', 'model:TaxDocumentItemPrices', None)
    proforma_invoice_id: int = model_field('ProformaInvoiceId', 'int', 0)
    report_language: Union[E.Language, int] = model_field('ReportLanguage', 'enum:Language', 0)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)


@register
@dataclass
class IssuedTaxDocumentGetModel(IssuedTaxDocumentListGetModel):
    date_created_e_document: Optional[Union[datetime, date]] = model_field('DateCreatedEDocument', 'datetime', None)
    accounted_by_invoice: Optional["IssuedInvoiceGetModel"] = model_field('AccountedByInvoice', 'model:IssuedInvoiceGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    partner: Optional["ContactGetModel"] = model_field('Partner', 'model:ContactGetModel', None)
    payment: Optional["IssuedDocumentPaymentGetModel"] = model_field('Payment', 'model:IssuedDocumentPaymentGetModel', None)
    proforma_invoice: Optional["IssuedInvoiceGetModel"] = model_field('ProformaInvoice', 'model:IssuedInvoiceGetModel', None)


@register
@dataclass
class IssuedTaxDocumentItemGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    prices: Optional["TaxDocumentItemPrices"] = model_field('Prices', 'model:TaxDocumentItemPrices', None)
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    vat_code: Optional["VatCodeGetModel"] = model_field('VatCode', 'model:VatCodeGetModel', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class IssuedTaxDocumentItemPatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.NotEmptyString(), V.StringLength(200),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class IssuedTaxDocumentPatchModel(ValidatableModel):
    is_e_invoice: Optional[bool] = model_field('IsEInvoice', 'bool', None)
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    date_of_issue: Optional[Union[datetime, date]] = model_field('DateOfIssue', 'datetime', None)
    items: Optional[List["IssuedTaxDocumentItemPatchModel"]] = model_field('Items', 'list:model:IssuedTaxDocumentItemPatchModel', None)


@register
@dataclass
class IssuedTaxDocumentItemPostModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(), V.StringLength(200),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))


@register
@dataclass
class IssuedTaxDocumentPostModel(ValidatableModel):
    is_e_invoice: Optional[bool] = model_field('IsEInvoice', 'bool', None)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None, validators=(V.Required(),))
    items: Optional[List["IssuedTaxDocumentItemPostModel"]] = model_field('Items', 'list:model:IssuedTaxDocumentItemPostModel', None, validators=(V.Required(),))
    payment_id: Optional[int] = model_field('PaymentId', 'int', None, validators=(V.RequiredIf('CorrectedDocumentId', None),))
    corrected_document_id: Optional[int] = model_field('CorrectedDocumentId', 'int', None, validators=(V.RequiredIf('PaymentId', None), V.Range(1, 2147483647),))


__all__ = ['IssuedTaxDocumentListGetModel', 'IssuedTaxDocumentGetModel', 'IssuedTaxDocumentItemGetModel', 'IssuedTaxDocumentItemPatchModel', 'IssuedTaxDocumentPatchModel', 'IssuedTaxDocumentItemPostModel', 'IssuedTaxDocumentPostModel']
