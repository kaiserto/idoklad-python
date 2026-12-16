"""Modely skupiny unpaired_document – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class UnpairedDocumentListGetModel(IdokladModel):
    currency_id: int = model_field('CurrencyId', 'int', 0)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    date_of_issue: Union[datetime, date] = model_field('DateOfIssue', 'datetime', None)
    date_of_maturity: Union[datetime, date] = model_field('DateOfMaturity', 'datetime', None)
    description: Optional[str] = model_field('Description', 'str', None)
    id: int = model_field('Id', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.PairedDocumentType, int] = model_field('DocumentType', 'enum:PairedDocumentType', E.PairedDocumentType.IssuedInvoice)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    payment_status: Union[E.PaymentStatus, int] = model_field('PaymentStatus', 'enum:PaymentStatus', E.PaymentStatus.Unpaid)
    total_amount_remaining_to_pay: Decimal = model_field('TotalAmountRemainingToPay', 'decimal', Decimal(0))
    total_paid: Decimal = model_field('TotalPaid', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)


__all__ = ['UnpairedDocumentListGetModel']
