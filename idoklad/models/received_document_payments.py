"""Modely skupiny received_document_payments – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ReceivedDocumentPaymentListGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None)
    date_of_vat_application: Union[datetime, date] = model_field('DateOfVatApplication', 'datetime', None)
    exchange_rate: Decimal = model_field('ExchangeRate', 'decimal', Decimal(0))
    exchange_rate_amount: Decimal = model_field('ExchangeRateAmount', 'decimal', Decimal(0))
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)
    id: int = model_field('Id', 'int', 0)
    invoice_document_number: Optional[str] = model_field('InvoiceDocumentNumber', 'str', None)
    invoice_id: int = model_field('InvoiceId', 'int', 0)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    partner: Optional[str] = model_field('Partner', 'str', None)
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0)
    payment_document: Optional["ReceivedPaymentDocument"] = model_field('PaymentDocument', 'model:ReceivedPaymentDocument', None)
    prices: Optional["PaymentPrices"] = model_field('Prices', 'model:PaymentPrices', None)


@register
@dataclass
class ReceivedDocumentPaymentGetModel(ReceivedDocumentPaymentListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)
    invoice: Optional["ReceivedInvoiceGetModel"] = model_field('Invoice', 'model:ReceivedInvoiceGetModel', None)
    payment_option: Optional["PaymentOptionGetModel"] = model_field('PaymentOption', 'model:PaymentOptionGetModel', None)


@register
@dataclass
class ReceivedDocumentPaymentPostModel(ValidatableModel):
    date_of_payment: Union[datetime, date] = model_field('DateOfPayment', 'datetime', None, validators=(V.Required(),))
    date_of_vat_application: Optional[Union[datetime, date]] = model_field('DateOfVatApplication', 'datetime', None)
    invoice_id: int = model_field('InvoiceId', 'int', 0, validators=(V.RequiredNonDefault(),))
    payment_amount: Decimal = model_field('PaymentAmount', 'decimal', Decimal(0), validators=(V.Required(),))
    payment_option_id: int = model_field('PaymentOptionId', 'int', 0, validators=(V.RequiredNonDefault(),))


@register
@dataclass
class ReceivedPaymentDocument(IdokladModel):
    document_type: Union[E.ApiPurchasesPaymentDocumentType, int] = model_field('DocumentType', 'enum:ApiPurchasesPaymentDocumentType', 0)
    id: int = model_field('Id', 'int', 0)


__all__ = ['ReceivedDocumentPaymentListGetModel', 'ReceivedDocumentPaymentGetModel', 'ReceivedDocumentPaymentPostModel', 'ReceivedPaymentDocument']
