"""DokladApi a DokladApiBuilder – vstupní bod knihovny (obdoba IdokladSdk.DokladApi / Builder.DokladApiBuilder).

    from idoklad import DokladApiBuilder

    api = (DokladApiBuilder("MojeAplikace", "1.0.0")
           .add_client_credentials_authentication(client_id, client_secret)   # application_id volitelně
           .build())
    page = api.received_invoice_client.list().page_size(50).get()

    # nebo z .env (IDOKLAD_CLIENT_ID, IDOKLAD_CLIENT_SECRET, volitelně IDOKLAD_APPLICATION_ID, …)
    api = DokladApi.from_env()
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, Optional, Union

from . import clients as C
from .authentication import ClientCredentialsAuthentication
from .config import find_dotenv, load_dotenv
from .configuration import DEFAULT_API_URL, DEFAULT_IDENTITY_SERVER_URL, DokladConfiguration
from .context import ApiContext

# název property -> třída klienta (stejné pořadí a názvy jako DokladApi v C#, jen snake_case)
_CLIENTS: Dict[str, type] = {
    "account_client": C.AccountClient,
    "attachment_client": C.AttachmentClient,
    "bank_account_client": C.BankAccountClient,
    "bank_client": C.BankClient,
    "bank_statement_client": C.BankStatementClient,
    "batch_client": C.BatchClient,
    "cash_register_client": C.CashRegisterClient,
    "cash_voucher_client": C.CashVoucherClient,
    "constant_symbol_client": C.ConstantSymbolClient,
    "contact_client": C.ContactClient,
    "country_client": C.CountryClient,
    "credit_note_client": C.CreditNoteClient,
    "currency_client": C.CurrencyClient,
    "document_payment_client": C.DocumentPaymentClient,
    "e_document_client": C.EDocumentClient,
    "e_invoice_settings_client": C.EInvoiceSettingsClient,
    "exchange_rate_client": C.ExchangeRateClient,
    "inbox_client": C.InboxClient,
    "issued_document_payment_client": C.IssuedDocumentPaymentClient,
    "issued_document_template_client": C.IssuedDocumentTemplateClient,
    "issued_invoice_client": C.IssuedInvoiceClient,
    "issued_tax_document_client": C.IssuedTaxDocumentClient,
    "log_client": C.LogClient,
    "mail_client": C.MailClient,
    "measure_code_client": C.MeasureCodeClient,
    "notification_client": C.NotificationClient,
    "numeric_sequence_client": C.NumericSequenceClient,
    "payment_option_client": C.PaymentOptionClient,
    "price_list_item_client": C.PriceListItemClient,
    "proforma_invoice_client": C.ProformaInvoiceClient,
    "raw_client": C.RawClient,  # rozšíření: obecné volání libovolného endpointu (alias api.raw)
    "received_document_payments_client": C.ReceivedDocumentPaymentsClient,
    "received_documents_client": C.ReceivedDocumentsClient,
    "received_invoice_client": C.ReceivedInvoiceClient,
    "received_receipt_client": C.ReceivedReceiptClient,
    "recurring_invoice_client": C.RecurringInvoiceClient,
    "registered_sale_client": C.RegisteredSaleClient,
    "report_client": C.ReportClient,
    "sales_office_client": C.SalesOfficeClient,
    "sales_order_client": C.SalesOrderClient,
    "sales_pos_equipment_client": C.SalesPosEquipmentClient,
    "sales_receipt_client": C.SalesReceiptClient,
    "statistics_client": C.StatisticsClient,
    "stock_movement_client": C.StockMovementClient,
    "system_client": C.SystemClient,
    "tag_client": C.TagClient,
    "unpaired_document_client": C.UnpairedDocumentClient,
    "vat_code_client": C.VatCodeClient,
    "vat_rate_client": C.VatRateClient,
    "vat_reverse_charge_code_client": C.VatReverseChargeCodeClient,
    "webhook_client": C.WebhookClient,
}


class DokladApi:
    """Kontejner všech klientů. Klienti se vytvářejí líně a sdílejí jeden ApiContext (token, hlavičky)."""

    def __init__(self, api_context: ApiContext) -> None:
        if api_context is None:
            raise ValueError("api_context")
        self.api_context = api_context
        self._clients: Dict[str, Any] = {}

    def __getattr__(self, name: str) -> Any:
        cls = _CLIENTS.get(name)
        if cls is None:
            raise AttributeError(name)
        client = self._clients.get(name)
        if client is None:
            client = self._clients[name] = cls(self.api_context)
        return client

    def __dir__(self):  # pro doplňování v IDE/REPL
        return sorted(set(super().__dir__()) | set(_CLIENTS))

    @property
    def raw(self) -> "C.RawClient":
        """Obecné volání libovolného endpointu: api.raw.get("Contacts", {"pageSize": 5})."""
        return self.raw_client

    @property
    def client_names(self):
        return list(_CLIENTS)

    def set_language(self, language: Any) -> "DokladApi":
        self.api_context.set_language(language)
        return self

    @classmethod
    def from_env(cls, env_file: Union[str, Path, None] = ".env", *, app_name: str = "idoklad-python",
                 app_version: str = "1.0.0", **context_kwargs: Any) -> "DokladApi":
        """Sestaví API z proměnných prostředí (a souboru .env, pokud existuje).

        Výchozí `.env` se hledá v aktuální složce a pak v nadřazených složkách.

        IDOKLAD_CLIENT_ID, IDOKLAD_CLIENT_SECRET – povinné
        IDOKLAD_APPLICATION_ID – volitelné; je-li zadané, použije se token endpoint v2
        IDOKLAD_SCOPE (idoklad_api), IDOKLAD_API_URL, IDOKLAD_IDENTITY_URL – volitelné
        """
        if env_file:
            path = Path(env_file)
            if not path.is_file() and not path.is_absolute() and len(path.parts) == 1:
                path = find_dotenv(path.name) or path   # .env v nadřazené složce (např. kořen workspace)
            load_dotenv(path)
        client_id = os.environ.get("IDOKLAD_CLIENT_ID", "")
        secret = os.environ.get("IDOKLAD_CLIENT_SECRET", "")
        if not client_id or not secret:
            raise ValueError("Chybí IDOKLAD_CLIENT_ID nebo IDOKLAD_CLIENT_SECRET (prostředí / .env).")
        return (DokladApiBuilder(app_name, app_version)
                .add_client_credentials_authentication(client_id, secret, os.environ.get("IDOKLAD_APPLICATION_ID") or None,
                                                       scope=os.environ.get("IDOKLAD_SCOPE") or "idoklad_api")
                .add_custom_api_urls(os.environ.get("IDOKLAD_API_URL") or DEFAULT_API_URL,
                                     os.environ.get("IDOKLAD_IDENTITY_URL") or DEFAULT_IDENTITY_SERVER_URL)
                .build(**context_kwargs))


class DokladApiBuilder:
    def __init__(self, app_name: str, app_version: str) -> None:
        self.app_name = app_name
        self.app_version = app_version
        self._auth: Optional[ClientCredentialsAuthentication] = None
        self._configuration = DokladConfiguration()

    def add_client_credentials_authentication(self, client_id: str, client_secret: str,
                                              application_id: Optional[str] = None, *,
                                              scope: str = "idoklad_api") -> "DokladApiBuilder":
        self._auth = ClientCredentialsAuthentication(client_id, client_secret, application_id, scope=scope)
        return self

    def add_custom_api_urls(self, api_url: str, identity_server_url: str = DEFAULT_IDENTITY_SERVER_URL) -> "DokladApiBuilder":
        self._configuration = DokladConfiguration(api_url, identity_server_url)
        return self

    def build(self, **context_kwargs: Any) -> DokladApi:
        """context_kwargs: transport, timeout, max_retries, backoff, sleep (viz ApiContext)."""
        if self._auth is None:
            raise ValueError("Authentication has to be set (add_client_credentials_authentication).")
        ctx = ApiContext(self.app_name, self.app_version, self._auth, self._configuration, **context_kwargs)
        return DokladApi(ctx)
