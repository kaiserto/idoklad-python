"""Modely skupiny common – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ItemPrices(IdokladModel):
    total_without_vat: Decimal = model_field('TotalWithoutVat', 'decimal', Decimal(0))
    total_without_vat_hc: Decimal = model_field('TotalWithoutVatHc', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))
    unit_price: Decimal = model_field('UnitPrice', 'decimal', Decimal(0))
    total_vat: Decimal = model_field('TotalVat', 'decimal', Decimal(0))
    total_vat_hc: Decimal = model_field('TotalVatHc', 'decimal', Decimal(0))


@register
@dataclass
class Prices(IdokladModel):
    total_vat: Decimal = model_field('TotalVat', 'decimal', Decimal(0))
    total_vat_hc: Decimal = model_field('TotalVatHc', 'decimal', Decimal(0))
    total_without_vat: Decimal = model_field('TotalWithoutVat', 'decimal', Decimal(0))
    total_without_vat_hc: Decimal = model_field('TotalWithoutVatHc', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))


@register
@dataclass
class CashVoucherPrices(Prices):
    vat_rate_summary: Optional[List["VatRateSummaryItem"]] = model_field('VatRateSummary', 'list:model:VatRateSummaryItem', None)


@register
@dataclass
class DeleteResultModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    is_success: bool = model_field('IsSuccess', 'bool', False)


@register
@dataclass
class NullableExtensions(IdokladModel):
    pass


@register
@dataclass
class NullablePropertyHelper(IdokladModel):
    pass


@register
@dataclass
class InvoiceItemPrices(ItemPrices):
    total_with_vat_before_discount: Decimal = model_field('TotalWithVatBeforeDiscount', 'decimal', Decimal(0))
    total_without_vat_before_discount: Decimal = model_field('TotalWithoutVatBeforeDiscount', 'decimal', Decimal(0))
    total_vat_before_discount: Decimal = model_field('TotalVatBeforeDiscount', 'decimal', Decimal(0))


@register
@dataclass
class InvoicePrices(IdokladModel):
    total_paid: Decimal = model_field('TotalPaid', 'decimal', Decimal(0))
    total_paid_hc: Decimal = model_field('TotalPaidHc', 'decimal', Decimal(0))
    total_vat: Decimal = model_field('TotalVat', 'decimal', Decimal(0))
    total_vat_hc: Decimal = model_field('TotalVatHc', 'decimal', Decimal(0))
    total_without_vat: Decimal = model_field('TotalWithoutVat', 'decimal', Decimal(0))
    total_without_vat_hc: Decimal = model_field('TotalWithoutVatHc', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))
    vat_rate_summary: Optional[List["VatRateSummaryItem"]] = model_field('VatRateSummary', 'list:model:VatRateSummaryItem', None)


@register
@dataclass
class ItemRecountPostModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.Required(),))
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    unit_price: Optional[Decimal] = model_field('UnitPrice', 'decimal', None, validators=(V.Required(),))
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None, validators=(V.Required(),))


@register
@dataclass
class Metadata(IdokladModel):
    date_created: Union[datetime, date] = model_field('DateCreated', 'datetime', None)
    date_last_change: Union[datetime, date] = model_field('DateLastChange', 'datetime', None)
    user_created_id: Optional[int] = model_field('UserCreatedId', 'int', None)
    user_last_change_id: Optional[int] = model_field('UserLastChangeId', 'int', None)


@register
@dataclass
class PairedDocumentGetModel(IdokladModel):
    document_id: int = model_field('DocumentId', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.PairedDocumentType, int] = model_field('DocumentType', 'enum:PairedDocumentType', E.PairedDocumentType.IssuedInvoice)


@register
@dataclass
class PairedDocumentPatchModel(ValidatableModel):
    document_id: Union[Optional[int], NullableProperty] = model_field('DocumentId', 'int', None, nullable_property=True)
    document_type: Union[Optional[Union[E.PairedDocumentType, int]], NullableProperty] = model_field('DocumentType', 'enum:PairedDocumentType', None, nullable_property=True)


@register
@dataclass
class PairedDocumentPostModel(IdokladModel):
    document_id: int = model_field('DocumentId', 'int', 0, validators=(V.RequiredNonDefault(),))
    document_type: Union[E.PairedDocumentType, int] = model_field('DocumentType', 'enum:PairedDocumentType', E.PairedDocumentType.IssuedInvoice)


@register
@dataclass
class PaymentPrices(IdokladModel):
    payment_amount: Decimal = model_field('PaymentAmount', 'decimal', Decimal(0))
    payment_amount_hc: Decimal = model_field('PaymentAmountHc', 'decimal', Decimal(0))


@register
@dataclass
class TaxDocumentItemPrices(IdokladModel):
    total_vat: Decimal = model_field('TotalVat', 'decimal', Decimal(0))
    total_vat_hc: Decimal = model_field('TotalVatHc', 'decimal', Decimal(0))
    total_without_vat: Decimal = model_field('TotalWithoutVat', 'decimal', Decimal(0))
    total_without_vat_hc: Decimal = model_field('TotalWithoutVatHc', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))


@register
@dataclass
class VatRateSummaryItem(IdokladModel):
    total_vat: Decimal = model_field('TotalVat', 'decimal', Decimal(0))
    total_vat_hc: Decimal = model_field('TotalVatHc', 'decimal', Decimal(0))
    total_without_vat: Decimal = model_field('TotalWithoutVat', 'decimal', Decimal(0))
    total_without_vat_hc: Decimal = model_field('TotalWithoutVatHc', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)
    vat_rate: Decimal = model_field('VatRate', 'decimal', Decimal(0))


__all__ = ['ItemPrices', 'Prices', 'CashVoucherPrices', 'DeleteResultModel', 'NullableExtensions', 'NullablePropertyHelper', 'InvoiceItemPrices', 'InvoicePrices', 'ItemRecountPostModel', 'Metadata', 'PairedDocumentGetModel', 'PairedDocumentPatchModel', 'PairedDocumentPostModel', 'PaymentPrices', 'TaxDocumentItemPrices', 'VatRateSummaryItem']
