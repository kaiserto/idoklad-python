"""Modely skupiny received_document – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ReceivedDocumentListGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    currency_symbol: Optional[str] = model_field('CurrencySymbol', 'str', None)
    description: Optional[str] = model_field('Description', 'str', None)
    date_of_receiving: Union[datetime, date] = model_field('DateOfReceiving', 'datetime', None)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.InboxAttachmentDocumentType, int] = model_field('DocumentType', 'enum:InboxAttachmentDocumentType', 0)
    partner_name: Optional[str] = model_field('PartnerName', 'str', None)
    partner_id: Optional[int] = model_field('PartnerId', 'int', None)
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)


__all__ = ['ReceivedDocumentListGetModel']
