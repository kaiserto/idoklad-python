"""Klienti jednotlivých endpointů – přepis IdokladSdk.Clients."""

from .base import BaseClient
from .raw import RawClient
from .documents import (
    CreditNoteClient, InboxClient, IssuedDocumentPaymentClient, IssuedDocumentTemplateClient, IssuedInvoiceClient,
    IssuedTaxDocumentClient, ProformaInvoiceClient, ReceivedDocumentPaymentsClient, ReceivedDocumentsClient,
    ReceivedInvoiceClient, ReceivedReceiptClient, RecurringInvoiceClient, RegisteredSaleClient, SalesOfficeClient,
    SalesOrderClient, SalesPosEquipmentClient, SalesReceiptClient,
)
from .other import (
    AccountClient, AttachmentClient, BankAccountClient, BankClient, BankStatementClient, BatchClient, CashRegisterClient,
    CashVoucherClient, ConstantSymbolClient, ContactClient, CountryClient, CurrencyClient, DocumentPaymentClient,
    EDocumentClient, EInvoiceSettingsClient, ExchangeRateClient, LogClient, MailClient, MeasureCodeClient,
    NotificationClient, NumericSequenceClient, PaymentOptionClient, PriceListItemClient, ReportClient, StatisticsClient,
    StockMovementClient, SystemClient, TagClient, UnpairedDocumentClient, VatCodeClient, VatRateClient,
    VatReverseChargeCodeClient, WebhookClient,
)

__all__ = [n for n in dir() if n.endswith("Client")]
