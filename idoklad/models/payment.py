"""Modely skupiny payment – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register


@register
@dataclass
class PaymentBaseGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)


@register
@dataclass
class PurchaseDocumentPaymentForReceivedInvoiceGetModel(PaymentBaseGetModel):
    bank_statement: Optional["BankStatementGetModel"] = model_field('BankStatement', 'model:BankStatementGetModel', None)
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    cash_voucher: Optional["CashVoucherGetModel"] = model_field('CashVoucher', 'model:CashVoucherGetModel', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    received_invoice: Optional["ReceivedInvoiceGetModel"] = model_field('ReceivedInvoice', 'model:ReceivedInvoiceGetModel', None)
    received_invoice_id: int = model_field('ReceivedInvoiceId', 'int', 0)


@register
@dataclass
class PurchaseDocumentPaymentForReceivedReceiptGetModel(PaymentBaseGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    received_invoice: Optional["ReceivedInvoiceGetModel"] = model_field('ReceivedInvoice', 'model:ReceivedInvoiceGetModel', None)
    received_invoice_id: int = model_field('ReceivedInvoiceId', 'int', 0)


@register
@dataclass
class PurchaseDocumentPaymentListGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    paid_document: Optional["PaidPurchaseDocument"] = model_field('PaidDocument', 'model:PaidPurchaseDocument', None)
    payment_document: Optional["PaymentDocument"] = model_field('PaymentDocument', 'model:PaymentDocument', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)


@register
@dataclass
class PaidPurchaseDocument(IdokladModel):
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.PurchasePaymentForDocumentType, int] = model_field('DocumentType', 'enum:PurchasePaymentForDocumentType', 0)
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)


@register
@dataclass
class SalesDocumentPaymentBaseGetModel(PaymentBaseGetModel):
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    eet_status: Union[E.EetStatus, int] = model_field('EetStatus', 'enum:EetStatus', E.EetStatus.None_)
    is_eet: bool = model_field('IsEet', 'bool', False)


@register
@dataclass
class SalesDocumentPaymentForCreditNoteGetModel(SalesDocumentPaymentBaseGetModel):
    bank_statement: Optional["BankStatementGetModel"] = model_field('BankStatement', 'model:BankStatementGetModel', None)
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    cash_voucher: Optional["CashVoucherGetModel"] = model_field('CashVoucher', 'model:CashVoucherGetModel', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    credit_note: Optional["CreditNoteGetModel"] = model_field('CreditNote', 'model:CreditNoteGetModel', None)
    credit_note_id: int = model_field('CreditNoteId', 'int', 0)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)


@register
@dataclass
class SalesDocumentPaymentForIssuedInvoiceGetModel(SalesDocumentPaymentBaseGetModel):
    bank_statement: Optional["BankStatementGetModel"] = model_field('BankStatement', 'model:BankStatementGetModel', None)
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    cash_voucher: Optional["CashVoucherGetModel"] = model_field('CashVoucher', 'model:CashVoucherGetModel', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    is_confirmation_sent: bool = model_field('IsConfirmationSent', 'bool', False)
    issued_invoice: Optional["IssuedInvoiceGetModel"] = model_field('IssuedInvoice', 'model:IssuedInvoiceGetModel', None)
    issued_invoice_id: int = model_field('IssuedInvoiceId', 'int', 0)
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)


@register
@dataclass
class SalesDocumentPaymentForProformaInvoiceGetModel(SalesDocumentPaymentBaseGetModel):
    accounted_by_invoice: Optional["IssuedInvoiceGetModel"] = model_field('AccountedByInvoice', 'model:IssuedInvoiceGetModel', None)
    accounted_by_invoice_id: Optional[int] = model_field('AccountedByInvoiceId', 'int', None)
    bank_statement: Optional["BankStatementGetModel"] = model_field('BankStatement', 'model:BankStatementGetModel', None)
    bank_statement_id: Optional[int] = model_field('BankStatementId', 'int', None)
    cash_voucher: Optional["CashVoucherGetModel"] = model_field('CashVoucher', 'model:CashVoucherGetModel', None)
    cash_voucher_id: Optional[int] = model_field('CashVoucherId', 'int', None)
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    is_accounted: bool = model_field('IsAccounted', 'bool', False)
    is_confirmation_sent: bool = model_field('IsConfirmationSent', 'bool', False)
    issued_tax_document: Optional["IssuedTaxDocumentGetModel"] = model_field('IssuedTaxDocument', 'model:IssuedTaxDocumentGetModel', None)
    issued_tax_document_id: Optional[int] = model_field('IssuedTaxDocumentId', 'int', None)
    proforma_invoice: Optional["ProformaInvoiceGetModel"] = model_field('ProformaInvoice', 'model:ProformaInvoiceGetModel', None)
    proforma_invoice_id: int = model_field('ProformaInvoiceId', 'int', 0)


@register
@dataclass
class SalesDocumentPaymentForSalesReceiptGetModel(SalesDocumentPaymentBaseGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    sales_receipt: Optional["SalesReceiptGetModel"] = model_field('SalesReceipt', 'model:SalesReceiptGetModel', None)
    sales_receipt_id: int = model_field('SalesReceiptId', 'int', 0)


@register
@dataclass
class SalesDocumentPaymentListGetModel(IdokladModel):
    accounted_by_invoice_id: Optional[int] = model_field('AccountedByInvoiceId', 'int', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    eet_responsibility: Union[E.EetResponsibility, int] = model_field('EetResponsibility', 'enum:EetResponsibility', E.EetResponsibility.Idoklad)
    eet_status: Union[E.EetStatus, int] = model_field('EetStatus', 'enum:EetStatus', E.EetStatus.None_)
    id: int = model_field('Id', 'int', 0)
    is_accounted: bool = model_field('IsAccounted', 'bool', False)
    is_confirmation_sent: bool = model_field('IsConfirmationSent', 'bool', False)
    is_eet: bool = model_field('IsEet', 'bool', False)
    issued_tax_document_id: Optional[int] = model_field('IssuedTaxDocumentId', 'int', None)
    paid_document: Optional["PaidDocument"] = model_field('PaidDocument', 'model:PaidDocument', None)
    payment_document: Optional["PaymentDocument"] = model_field('PaymentDocument', 'model:PaymentDocument', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)


@register
@dataclass
class PaidDocument(IdokladModel):
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.ApiSalesPaymentForDocumentType, int] = model_field('DocumentType', 'enum:ApiSalesPaymentForDocumentType', E.ApiSalesPaymentForDocumentType.IssuedInvoice)
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    is_income_tax: bool = model_field('IsIncomeTax', 'bool', False)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    vat_on_pay_status: Union[E.VatOnPayStatus, int] = model_field('VatOnPayStatus', 'enum:VatOnPayStatus', E.VatOnPayStatus.Disabled)


@register
@dataclass
class PaymentDocument(IdokladModel):
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.ApiSalesPaymentDocumentType, int] = model_field('DocumentType', 'enum:ApiSalesPaymentDocumentType', 0)
    id: int = model_field('Id', 'int', 0)


@register
@dataclass
class PaymentIssuedDocumentPaymentGetModel(IdokladModel):
    registered_sale: Optional["RegisteredSaleGetModel"] = model_field('RegisteredSale', 'model:RegisteredSaleGetModel', None)


__all__ = ['PaymentBaseGetModel', 'PurchaseDocumentPaymentForReceivedInvoiceGetModel', 'PurchaseDocumentPaymentForReceivedReceiptGetModel', 'PurchaseDocumentPaymentListGetModel', 'PaidPurchaseDocument', 'SalesDocumentPaymentBaseGetModel', 'SalesDocumentPaymentForCreditNoteGetModel', 'SalesDocumentPaymentForIssuedInvoiceGetModel', 'SalesDocumentPaymentForProformaInvoiceGetModel', 'SalesDocumentPaymentForSalesReceiptGetModel', 'SalesDocumentPaymentListGetModel', 'PaidDocument', 'PaymentDocument', 'PaymentIssuedDocumentPaymentGetModel']
