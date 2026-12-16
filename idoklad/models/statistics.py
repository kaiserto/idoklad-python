"""Modely skupiny statistics – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class AgendaSummaryGetModel(IdokladModel):
    bank_statements: int = model_field('BankStatements', 'int', 0)
    cash_vouchers: int = model_field('CashVouchers', 'int', 0)
    contacts: int = model_field('Contacts', 'int', 0)
    credit_notes: int = model_field('CreditNotes', 'int', 0)
    issued_invoices: int = model_field('IssuedInvoices', 'int', 0)
    issued_tax_documents: int = model_field('IssuedTaxDocuments', 'int', 0)
    price_list_items: int = model_field('PriceListItems', 'int', 0)
    proforma_invoices: int = model_field('ProformaInvoices', 'int', 0)
    received_invoices: int = model_field('ReceivedInvoices', 'int', 0)
    received_credit_notes: int = model_field('ReceivedCreditNotes', 'int', 0)
    received_proforma_invoices: int = model_field('ReceivedProformaInvoices', 'int', 0)
    received_tax_documents: int = model_field('ReceivedTaxDocuments', 'int', 0)
    recurring_invoices: int = model_field('RecurringInvoices', 'int', 0)
    registered_sales: int = model_field('RegisteredSales', 'int', 0)
    sales_orders: int = model_field('SalesOrders', 'int', 0)
    sales_receipts: int = model_field('SalesReceipts', 'int', 0)
    received_receipts: int = model_field('ReceivedReceipts', 'int', 0)


@register
@dataclass
class ContactStatisticGetModel(IdokladModel):
    issued_invoice_total_with_vat: Decimal = model_field('IssuedInvoiceTotalWithVat', 'decimal', Decimal(0))
    issued_invoice_count: int = model_field('IssuedInvoiceCount', 'int', 0)
    issued_invoice_unpaid_count: int = model_field('IssuedInvoiceUnpaidCount', 'int', 0)
    issued_invoice_paid_count: int = model_field('IssuedInvoicePaidCount', 'int', 0)
    issued_invoice_after_maturity_count: int = model_field('IssuedInvoiceAfterMaturityCount', 'int', 0)


@register
@dataclass
class DashboardVatSummaryGetModel(IdokladModel):
    vat_out_last_period: Decimal = model_field('VatOutLastPeriod', 'decimal', Decimal(0))
    vat_out_this_period: Decimal = model_field('VatOutThisPeriod', 'decimal', Decimal(0))
    vat_in_last_period: Decimal = model_field('VatInLastPeriod', 'decimal', Decimal(0))
    vat_in_this_period: Decimal = model_field('VatInThisPeriod', 'decimal', Decimal(0))
    difference_this_period: Decimal = model_field('DifferenceThisPeriod', 'decimal', Decimal(0))
    difference_last_period: Decimal = model_field('DifferenceLastPeriod', 'decimal', Decimal(0))


@register
@dataclass
class DebtIntervalsGetModel(IdokladModel):
    entry: Optional[List["DebtIntervalsItemGetModel"]] = model_field('Entry', 'list:model:DebtIntervalsItemGetModel', None)
    issue: Optional[List["DebtIntervalsItemGetModel"]] = model_field('Issue', 'list:model:DebtIntervalsItemGetModel', None)


@register
@dataclass
class DebtIntervalsItemGetModel(IdokladModel):
    interval: Union[E.DebtInterval, int] = model_field('Interval', 'enum:DebtInterval', 0)
    interval_description: Optional[str] = model_field('IntervalDescription', 'str', None)
    total_debt: Decimal = model_field('TotalDebt', 'decimal', Decimal(0))


@register
@dataclass
class InvoicingForPeriodGetModel(IdokladModel):
    issued_invoices: Optional[List["InvoicingForPeriodPricesGetModel"]] = model_field('IssuedInvoices', 'list:model:InvoicingForPeriodPricesGetModel', None)
    received_invoices: Optional[List["InvoicingForPeriodPricesGetModel"]] = model_field('ReceivedInvoices', 'list:model:InvoicingForPeriodPricesGetModel', None)


@register
@dataclass
class InvoicingForPeriodPricesGetModel(IdokladModel):
    numeric_period: int = model_field('NumericPeriod', 'int', 0)
    period: Optional[str] = model_field('Period', 'str', None)
    total_paid: Decimal = model_field('TotalPaid', 'decimal', Decimal(0))
    total_unpaid: Decimal = model_field('TotalUnpaid', 'decimal', Decimal(0))
    total_without_vat: Decimal = model_field('TotalWithoutVat', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))


@register
@dataclass
class InvoicingForYearGetModel(IdokladModel):
    issued_invoices: Optional["InvoicingForYearPricesGetModel"] = model_field('IssuedInvoices', 'model:InvoicingForYearPricesGetModel', None)
    received_invoices: Optional["InvoicingForYearPricesGetModel"] = model_field('ReceivedInvoices', 'model:InvoicingForYearPricesGetModel', None)


@register
@dataclass
class InvoicingForYearPricesGetModel(IdokladModel):
    paid: Decimal = model_field('Paid', 'decimal', Decimal(0))
    total_with_vat: Decimal = model_field('TotalWithVat', 'decimal', Decimal(0))
    without_vat: Decimal = model_field('WithoutVat', 'decimal', Decimal(0))


@register
@dataclass
class QuarterSummaryGetModel(IdokladModel):
    billed: Decimal = model_field('Billed', 'decimal', Decimal(0))
    rank: int = model_field('Rank', 'int', 0)
    title: Optional[str] = model_field('Title', 'str', None)
    total_paid: Decimal = model_field('TotalPaid', 'decimal', Decimal(0))
    total_proforma: Decimal = model_field('TotalProforma', 'decimal', Decimal(0))
    total_un_paid: Decimal = model_field('TotalUnPaid', 'decimal', Decimal(0))


@register
@dataclass
class StatisticsFilterModel(IdokladModel):
    include_credit_note: bool = model_field('IncludeCreditNote', 'bool', True)
    include_issued_invoice: bool = model_field('IncludeIssuedInvoice', 'bool', True)
    include_received_invoice: bool = model_field('IncludeReceivedInvoice', 'bool', True)
    include_sales_receipt: bool = model_field('IncludeSalesReceipt', 'bool', True)
    include_received_receipt: bool = model_field('IncludeReceivedReceipt', 'bool', True)
    periods_count: int = model_field('PeriodsCount', 'int', 6, validators=(V.MinValue(1),))


@register
@dataclass
class TopDebtorGetModel(IdokladModel):
    name: Optional[str] = model_field('Name', 'str', None)
    partner_contact_id: int = model_field('PartnerContactId', 'int', 0)
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))


@register
@dataclass
class TopPartnerGetModel(IdokladModel):
    name: Optional[str] = model_field('Name', 'str', None)
    partner_contact_id: int = model_field('PartnerContactId', 'int', 0)
    total_with_vat_hc: Decimal = model_field('TotalWithVatHc', 'decimal', Decimal(0))


@register
@dataclass
class VatPayerProgressGetModel(IdokladModel):
    date_from: Union[datetime, date] = model_field('DateFrom', 'datetime', None)
    date_to: Union[datetime, date] = model_field('DateTo', 'datetime', None)
    total_sale_hc: Decimal = model_field('TotalSaleHc', 'decimal', Decimal(0))
    vat_payer_limit: Decimal = model_field('VatPayerLimit', 'decimal', Decimal(0))
    vat_payer_limit_immediately: Decimal = model_field('VatPayerLimitImmediately', 'decimal', Decimal(0))


__all__ = ['AgendaSummaryGetModel', 'ContactStatisticGetModel', 'DashboardVatSummaryGetModel', 'DebtIntervalsGetModel', 'DebtIntervalsItemGetModel', 'InvoicingForPeriodGetModel', 'InvoicingForPeriodPricesGetModel', 'InvoicingForYearGetModel', 'InvoicingForYearPricesGetModel', 'QuarterSummaryGetModel', 'StatisticsFilterModel', 'TopDebtorGetModel', 'TopPartnerGetModel', 'VatPayerProgressGetModel']
