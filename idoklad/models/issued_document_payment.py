"""Modely skupiny issued_document_payment – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class IssuedDocumentPaymentListGetModel(IdokladModel):
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    document_type: Union[E.DocumentType, int] = model_field('DocumentType', 'enum:DocumentType', E.DocumentType.IssuedInvoice)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    eet_status: Union[E.EetStatus, int] = model_field('EetStatus', 'enum:EetStatus', E.EetStatus.None_)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    invoice_document_number: Optional[str] = model_field('InvoiceDocumentNumber', 'str', None)
    invoice_id: int = model_field('InvoiceId', 'int', 0)
    is_confirmation_sent: bool = model_field('IsConfirmationSent', 'bool', False)
    is_eet: bool = model_field('IsEet', 'bool', False)
    issued_tax_document_id: Optional[int] = model_field('IssuedTaxDocumentId', 'int', None)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    partner: Optional[str] = model_field('Partner', 'str', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)
    registered_sale: Optional["RegisteredSaleGetModel"] = model_field('RegisteredSale', 'model:RegisteredSaleGetModel', None)


@register
@dataclass
class IssuedDocumentPaymentGetModel(IssuedDocumentPaymentListGetModel):
    bank_statement: Optional["BankStatementGetModel"] = model_field('BankStatement', 'model:BankStatementGetModel', None)
    cash_voucher: Optional["CashVoucherGetModel"] = model_field('CashVoucher', 'model:CashVoucherGetModel', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    invoice: Optional["IssuedInvoiceGetModel"] = model_field('Invoice', 'model:IssuedInvoiceGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)


@register
@dataclass
class IssuedDocumentPaymentPostModel(ValidatableModel):
    create_issued_tax_document: bool = model_field('CreateIssuedTaxDocument', 'bool', False)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None, validators=(V.Required(),))
    date_of_vat_application: Optional[Union[datetime, date]] = model_field('DateOfVatApplication', 'datetime', None)
    electronic_records_of_sales: Optional["ElectronicRecordsOfSalesPostModel"] = model_field('ElectronicRecordsOfSales', 'model:ElectronicRecordsOfSalesPostModel', None)
    invoice_id: int = model_field('InvoiceId', 'int', 0, validators=(V.RequiredNonDefault(),))
    payment_amount: Decimal = model_field('PaymentAmount', 'decimal', Decimal(0), validators=(V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))
    sales_pos_equipment_id: Optional[int] = model_field('SalesPosEquipmentId', 'int', None, validators=(V.NullableForeignKey(),))
    send_payment_confirmation: Optional[bool] = model_field('SendPaymentConfirmation', 'bool', None)


@register
@dataclass
class PaymentsForIssuedTaxDocumentGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    id: int = model_field('Id', 'int', 0)
    identification_number: Optional[str] = model_field('IdentificationNumber', 'str', None)
    invoice_id: int = model_field('InvoiceId', 'int', 0)
    partner_id: int = model_field('PartnerId', 'int', 0)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)
    vat_identification_number: Optional[str] = model_field('VatIdentificationNumber', 'str', None)


__all__ = ['IssuedDocumentPaymentListGetModel', 'IssuedDocumentPaymentGetModel', 'IssuedDocumentPaymentPostModel', 'PaymentsForIssuedTaxDocumentGetModel']
