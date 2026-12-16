"""Ostatní klienti – přepis ContactClient, AttachmentClient, BankStatementClient, AccountClient, MailClient,
ReportClient, StatisticsClient, … a read-only číselníků z C# SDK."""

from __future__ import annotations

import mimetypes  # noqa: F401  (ponecháno pro případné rozšíření)
from datetime import date, datetime
from pathlib import Path
from typing import Any, List, Optional, Sequence, Union

from ..exceptions import IdokladValidationException
from ..models.base import MODELS
from ..requests.core import BaseList, BaseListCore, make_detail, make_list
from .base import BaseClient, query_value
from .documents import _date_format, _name


def M(name: str) -> type:
    return MODELS[name]


# =========================================================================== adresář, ceník, sklad, štítky
class ContactClient(BaseClient):
    resource_url = "/Contacts"

    def detail(self, id: int):
        return make_detail(self, "ContactDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "ContactList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:ContactGetModel", M("ContactPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:ContactGetModel", M("ContactPatchModel"))

    def default(self) -> Any:
        return self._default("model:ContactPostModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")


class PriceListItemClient(BaseClient):
    resource_url = "/PriceListItems"

    def default(self) -> Any:
        return self._default("model:PriceListItemPostModel")

    def delete(self, id_or_ids: Union[int, Sequence[int]], delete_if_referenced: bool = True) -> Any:
        if isinstance(id_or_ids, int):
            return self._delete(f"{self.resource_url}/{id_or_ids}/{query_value(delete_if_referenced)}")
        return self._delete_batch(f"{self.batch_url}/{query_value(delete_if_referenced)}", list(id_or_ids))

    def detail(self, id: int):
        return make_detail(self, "PriceListItemDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "PriceListItemList")

    def post(self, model: Any) -> Any:
        if isinstance(model, (list, tuple)):
            return self._post_batch(self.batch_url, model, "model:PriceListItemGetModel", M("PriceListItemPostModel"))
        return self._post(self.resource_url, model, "model:PriceListItemGetModel", M("PriceListItemPostModel"))

    def update(self, model: Any) -> Any:
        if isinstance(model, (list, tuple)):
            return self._patch_batch(self.batch_url, model, "model:PriceListItemGetModel", M("PriceListItemPatchModel"))
        return self._patch(self.resource_url, model, "model:PriceListItemGetModel", M("PriceListItemPatchModel"))


class StockMovementClient(BaseClient):
    resource_url = "/StockMovements"

    def default(self, price_list_item_id: int) -> Any:
        return self._get(f"{self.resource_url}/Default/{price_list_item_id}", "model:StockMovementPostModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "StockMovementDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "StockMovementList")

    def post(self, model: Any) -> Any:
        if isinstance(model, (list, tuple)):
            return self._post_batch(self.batch_url, model, "model:StockMovementGetModel", M("StockMovementPostModel"))
        return self._post(self.resource_url, model, "model:StockMovementGetModel", M("StockMovementPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:StockMovementGetModel", M("StockMovementPatchModel"))


class TagClient(BaseClient):
    resource_url = "/Tags"

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def list(self) -> BaseList:
        return make_list(self, "TagList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:TagGetModel", M("TagPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:TagGetModel", M("TagPatchModel"))


# =========================================================================== přílohy
_UNSUPPORTED_FILENAME_CHARS = set('\\/":?*<>|“')


class AttachmentClient(BaseClient):
    resource_url = "/Attachments/"

    def get(self, attachment_id: int, compressed: bool = False) -> Any:
        """Stáhne přílohu (FileBytes jsou dekódované bajty)."""
        return self._get(f"{self.resource_url}{attachment_id}", "model:AttachmentGetModel", {"compressed": compressed})

    def get_for_document(self, document_id: int, document_type: Any, compressed: bool = False) -> List[Any]:
        """Obdoba GetAsync(documentId, documentType, compressed) – všechny přílohy dokladu."""
        return self._get(f"{self.resource_url}{document_id}/{_name(document_type)}/{query_value(compressed)}",
                         "list:model:AttachmentGetModel")

    def validate_peppol(self, attachment_id: int) -> Any:
        return self._get(f"{self.resource_url}ValidatePeppol/{attachment_id}", "model:PeppolAttachmentValidationModel")

    def get_peppol_attachments(self, attachment_id: int) -> Any:
        return self._get(f"{self.resource_url}PeppolAttachments/{attachment_id}", "model:AttachmentGetModel")

    def upload(self, model: Any) -> bool:
        """Nahraje přílohu (AttachmentUploadModel: document_id, document_type, file_name, file_bytes).

        Pohodlnější varianta: upload_file(document_id, document_type, path).
        """
        if model is None:
            raise ValueError("model")
        if any(ch in _UNSUPPORTED_FILENAME_CHARS for ch in (model.file_name or "")):
            raise IdokladValidationException("File name contains one or more unsupported characters")
        resource = f"{self.resource_url}{model.document_id}/{_name(model.document_type)}"
        return self._put_file(resource, model.file_name, model.file_bytes or b"", "bool")

    def upload_file(self, document_id: int, document_type: Any, path: Union[str, Path],
                    file_name: Optional[str] = None) -> bool:
        """Rozšíření: nahraje soubor z disku."""
        p = Path(path)
        model = M("AttachmentUploadModel")(file_name=file_name or p.name, file_bytes=p.read_bytes(),
                                           document_id=document_id, document_type=document_type)
        return self.upload(model)

    def delete(self, attachment_id_or_document_id: int, document_type: Any = None) -> bool:
        """delete(attachment_id) nebo delete(document_id, document_type) – smaže všechny přílohy dokladu."""
        if document_type is None:
            return self._delete(f"{self.resource_url}{attachment_id_or_document_id}")
        return self._delete(f"{self.resource_url}{attachment_id_or_document_id}/{_name(document_type)}")


# =========================================================================== banka, pokladna
class BankAccountClient(BaseClient):
    resource_url = "/BankAccounts"

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "BankAccountDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "BankAccountList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:BankAccountGetModel", M("BankAccountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:BankAccountGetModel", M("BankAccountPatchModel"))


class BankStatementClient(BaseClient):
    resource_url = "/BankStatements"

    def default(self, movement_type_or_document_type: Any, document_id: Optional[int] = None) -> Any:
        """default(MovementType.X) nebo default(PairedDocumentType.X, document_id)."""
        if document_id is None:
            return self._get(f"{self.resource_url}/Default/{_name(movement_type_or_document_type)}",
                             "model:BankStatementDefaultGetModel")
        return self._get(f"{self.resource_url}/Default/{_name(movement_type_or_document_type)}/{document_id}",
                         "model:BankStatementDefaultGetModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "BankStatementDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "BankStatementList")

    def notifications(self, previous_notification_id: Optional[int] = None) -> List[Any]:
        return self._get(f"{self.resource_url}/BankMailHistory", "list:model:BankMailNotificationHistoryGetModel",
                         {"previousNotificationId": previous_notification_id if previous_notification_id is not None else ""})

    def pair(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Pair", model, "model:BankStatementPairingResult",
                          M("BankStatementPairingPostModel"))

    def pair_with_document(self, model: Any) -> bool:
        return self._post(f"{self.resource_url}/PairWithDocument", model, "bool", M("BankStatementPairDocumentPostModel"))

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:BankStatementGetModel", M("BankStatementPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:BankStatementGetModel", M("BankStatementPatchModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:BankStatementRecountGetModel",
                          M("BankStatementRecountPostModel"))


class CashRegisterClient(BaseClient):
    resource_url = "/CashRegisters"

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "CashRegisterDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "CashRegisterList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:CashRegisterGetModel", M("CashRegisterPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:CashRegisterGetModel", M("CashRegisterPatchModel"))


class CashVoucherClient(BaseClient):
    resource_url = "/CashVouchers"

    def default(self, movement_type_or_document_type: Any, document_id: Optional[int] = None) -> Any:
        if document_id is None:
            return self._get(f"{self.resource_url}/Default/{_name(movement_type_or_document_type)}",
                             "model:CashVoucherDefaultGetModel")
        return self._get(f"{self.resource_url}/Default/{_name(movement_type_or_document_type)}/{document_id}",
                         "model:CashVoucherDefaultGetModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "CashVoucherDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "CashVoucherList")

    def pair_with_document(self, model: Any) -> bool:
        return self._post(f"{self.resource_url}/PairWithDocument", model, "bool", M("CashVoucherPairPostModel"))

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:CashVoucherGetModel", M("CashVoucherPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:CashVoucherGetModel", M("CashVoucherPatchModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:CashVoucherRecountGetModel",
                          M("CashVoucherRecountPostModel"))


class UnpairedDocumentClient(BaseClient):
    resource_url = "/UnpairedDocuments"

    def list(self, movement_type: Any, pairing_document_type: Any) -> BaseList:
        return make_list(self, "UnpairedDocumentList", list_name=f"{_name(movement_type)}/{_name(pairing_document_type)}")


class _PaymentsList(BaseList):
    """PurchasesDocumentPaymentList / SalesDocumentPaymentList – get(type) volá {ListName}/Get/{type}."""

    def get(self, type: Any = None) -> Any:  # type: ignore[override]
        from .. import enums

        if type is None:
            type = enums.DocumentPaymentPurchaseType.All if self.list_name == "Purchase" else enums.DocumentPaymentSalesType.All
        return self.client._get(f"{self.resource_url}/Get/{_name(type)}", self._spec, self.get_query_parameters())


class _PaymentDetailFactory:
    def __init__(self, client: "DocumentPaymentClient", detail_names: dict) -> None:
        self._client = client
        self._detail_names = detail_names


class PurchasesDocumentPayment:
    def __init__(self, client: "DocumentPaymentClient") -> None:
        self._client = client

    def get_received_invoice_payment(self, id: int):
        return make_detail(self._client, "ReceivedInvoicePaymentDetail", id)

    def get_received_receipt_payment(self, id: int):
        return make_detail(self._client, "ReceivedReceiptPaymentDetail", id)

    def list(self) -> _PaymentsList:
        return _PaymentsList.from_registry(self._client, "PurchasesDocumentPaymentList")  # type: ignore[return-value]


class SalesDocumentPayment:
    def __init__(self, client: "DocumentPaymentClient") -> None:
        self._client = client

    def get_credit_note_payment(self, id: int):
        return make_detail(self._client, "CreditNotePaymentDetail", id)

    def get_issued_invoice_payment(self, id: int):
        return make_detail(self._client, "IssuedInvoicePaymentDetail", id)

    def get_proforma_invoice_payment(self, id: int):
        return make_detail(self._client, "ProformaInvoicePaymentDetail", id)

    def get_sales_receipt_payment(self, id: int):
        return make_detail(self._client, "SalesReceiptPaymentDetail", id)

    def list(self) -> _PaymentsList:
        return _PaymentsList.from_registry(self._client, "SalesDocumentPaymentList")  # type: ignore[return-value]


class DocumentPaymentClient(BaseClient):
    resource_url = "/DocumentPayments"

    @property
    def purchases(self) -> PurchasesDocumentPayment:
        return PurchasesDocumentPayment(self)

    @property
    def sales(self) -> SalesDocumentPayment:
        return SalesDocumentPayment(self)


# =========================================================================== účet
class Agendas:
    def __init__(self, client: "AccountClient") -> None:
        self._client = client
        base = client.resource_url
        self._current = f"{base}/CurrentAgenda"

    def current(self):
        return make_detail(self._client, "AgendaCurrentDetail")

    def delete_logo(self) -> bool:
        return self._client._delete(f"{self._current}/Logo")

    def delete_request(self, model: Any) -> bool:
        return self._client._post(f"{self._client.resource_url}/Agendas/DeleteRequest", model, "bool",
                                  M("AgendaDeleteRequestPostModel"))

    def delete_signature(self) -> bool:
        return self._client._delete(f"{self._current}/Signature")

    def detail(self, id: int):
        return make_detail(self._client, "AgendaDetail", id)

    def generate_bank_statement_mail(self) -> str:
        return self._client._post(f"{self._current}/GenerateBankStatementMail", None, "str")

    def get_logo(self) -> Any:
        return self._client._get(f"{self._current}/Logo", "model:LogoGetModel")

    def get_signature(self) -> Any:
        return self._client._get(f"{self._current}/Signature", "model:SignatureGetModel")

    def list(self) -> BaseList:
        return make_list(self._client, "AgendaList")

    def update(self, model: Any) -> Any:
        return self._client._patch(self._current, model, "model:AgendaGetModel", M("AgendaPatchModel"))

    def upload_logo(self, model: Any) -> bool:
        if model is None:
            raise ValueError("model")
        return self._client._put_file(f"{self._current}/Logo", model.file_name, model.file_bytes, "bool",
                                      {"highResolution": model.high_resolution})

    def upload_signature(self, model: Any) -> bool:
        if model is None:
            raise ValueError("model")
        return self._client._put_file(f"{self._current}/Signature", model.file_name, model.file_bytes, "bool")

    def request_company_info_change(self, model: Any) -> Any:
        if model is None:
            raise ValueError("model")
        return self._client._post(f"{self._current}/CompanyInfoChangeRequest", model, "model:RequestCompanyInfoResponseModel",
                                  M("RequestCompanyInfoChangePostModel"))


class Subscription:
    def __init__(self, client: "AccountClient") -> None:
        self._client = client

    def list(self) -> BaseList:
        return make_list(self._client, "SubscriptionList")


class Users:
    def __init__(self, client: "AccountClient") -> None:
        self._client = client

    def current(self):
        return make_detail(self._client, "UserCurrentDetail")

    def detail(self, id: int):
        return make_detail(self._client, "UserDetail", id)

    def list(self) -> BaseList:
        return make_list(self._client, "UserList")

    def update(self, model: Any) -> Any:
        return self._client._patch(f"{self._client.resource_url}/CurrentUser", model, "model:UserGetModel",
                                   M("UserPatchModel"))

    def delete(self, id: int) -> bool:
        return self._client._delete(f"{self._client.resource_url}/Users/{id}")


class AccountClient(BaseClient):
    resource_url = "/Account"

    @property
    def agendas(self) -> Agendas:
        return Agendas(self)

    @property
    def subscriptions(self) -> Subscription:
        return Subscription(self)

    @property
    def users(self) -> Users:
        return Users(self)


# =========================================================================== batch, logy, notifikace, číselné řady
class BatchClient(BaseClient):
    resource_url = "/Batch"

    def update(self, models: Sequence[Any]) -> List[Any]:
        """Nastavení stavu exportováno (UpdateExportedModel) pro více dokladů."""
        return self._put_batch(f"{self.resource_url}/Exported", list(models), "model:UpdateExportedModel",
                               M("UpdateExportedModel"))


class LogClient(BaseClient):
    resource_url = "/Logs"

    def list(self, entity_id: Optional[int] = None, entity_type: Any = None) -> BaseList:
        if entity_id is None:
            return make_list(self, "LogList")
        return make_list(self, "LogEntityList", list_name=f"{entity_id}/{_name(entity_type)}")


class NotificationClient(BaseClient):
    resource_url = "/Notifications"

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def list(self) -> BaseList:
        return make_list(self, "NotificationList")

    def get_new_notification_count(self) -> Any:
        return self._get(f"{self.resource_url}/New", "model:NewNotificationsCountGetModel")

    def change_status(self, models: Sequence[Any]) -> List[Any]:
        return self._put_batch(f"{self.resource_url}/Status", list(models), "model:NotificationChangeStatusGetModel",
                               M("NotificationPutModel"))


class NumericSequenceClient(BaseClient):
    resource_url = "/NumericSequences"

    def detail(self, id: int, year: Optional[int] = None):
        d = make_detail(self, "NumericSequenceDetail", id)
        d._detail_url = lambda: f"{self.resource_url}/{id}?year={'' if year is None else year}"  # type: ignore[method-assign]
        return d

    def list(self) -> BaseList:
        return make_list(self, "NumericSequenceList")

    def get_document_number(self, document_type: Any, date_: Optional[date] = None,
                            document_serial_number: Optional[int] = None, numeric_sequence_id: Optional[int] = None) -> Any:
        query = {}
        if date_ is not None:
            query["date"] = date_.strftime("%Y-%m-%d")
        if document_serial_number is not None:
            query["documentSerialNumber"] = document_serial_number
        if numeric_sequence_id is not None:
            query["numericSequenceId"] = numeric_sequence_id
        return self._get(f"{self.resource_url}/DocumentNumbers/{_name(document_type)}", "model:DocumentNumbersGetModel",
                         query or None)

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:NumericSequenceGetModel", M("NumericSequencePatchModel"))


# =========================================================================== e-maily
def _has_recipients(settings: Any) -> bool:
    from .documents import _field

    flags = (("send_to_accountant", "SendToAccountant"), ("send_to_partner", "SendToPartner"), ("send_to_self", "SendToSelf"))
    return any(bool(_field(settings, a, j)) for a, j in flags) or bool(_field(settings, "other_recipients", "OtherRecipients"))


class Email:
    document_type = ""
    settings_model = ""

    def __init__(self, client: "MailClient") -> None:
        if client is None:
            raise ValueError("client")
        self.client = client

    def send(self, settings: Any) -> Any:
        if settings is None:
            raise ValueError("settings")
        if not _has_recipients(settings):
            raise IdokladValidationException("Email has to have at least one recipient.")
        url = f"{self.client.resource_url}/{self.document_type}/Send"
        return self.client._post(url, settings, "model:EmailSendResult", M(self.settings_model) if self.settings_model else None)


def _email(name: str, doc_type: str, settings: str) -> type:
    return type(name, (Email,), {"document_type": doc_type, "settings_model": settings})


CreditNoteEmail = _email("CreditNoteEmail", "CreditNote", "CreditNoteEmailSettings")
IssuedInvoiceEmail = _email("IssuedInvoiceEmail", "IssuedInvoice", "IssuedInvoiceEmailSettings")
IssuedTaxDocumentEmail = _email("IssuedTaxDocumentEmail", "IssuedTaxDocument", "IssuedTaxDocumentEmailSettings")
ProformaInvoiceEmail = _email("ProformaInvoiceEmail", "ProformaInvoice", "ProformaInvoiceEmailSettings")
ReceivedInvoiceEmail = _email("ReceivedInvoiceEmail", "ReceivedInvoice", "ReceivedInvoiceEmailSettings")
RemindersEmail = _email("RemindersEmail", "Reminders", "RemindersEmailSettings")
SalesOrderEmail = _email("SalesOrderEmail", "SalesOrder", "SalesOrderEmailSettings")
SalesReceiptMail = _email("SalesReceiptMail", "SalesReceipt", "SalesReceiptEmailSettings")


class IssuedDocumentPaymentConfirmationEmail(Email):
    document_type = "IssuedDocumentPayments"

    def send(self, id: int) -> bool:  # type: ignore[override]
        return self.client._post(f"{self.client.resource_url}/{self.document_type}/SendConfirmation/{id}", None, "bool")


class MailClient(BaseClient):
    resource_url = "/Mails"

    credit_note_email = property(lambda self: CreditNoteEmail(self))
    issued_invoice_email = property(lambda self: IssuedInvoiceEmail(self))
    issued_tax_document_email = property(lambda self: IssuedTaxDocumentEmail(self))
    issued_document_payment_confirmation_email = property(lambda self: IssuedDocumentPaymentConfirmationEmail(self))
    proforma_invoice_email = property(lambda self: ProformaInvoiceEmail(self))
    received_invoice_email = property(lambda self: ReceivedInvoiceEmail(self))
    reminders_email = property(lambda self: RemindersEmail(self))
    sales_order_email = property(lambda self: SalesOrderEmail(self))
    sales_receipt_email = property(lambda self: SalesReceiptMail(self))


# =========================================================================== e-faktury
class EDocumentClient(BaseClient):
    resource_url = "/EDocuments"

    def download(self, id: int, document_type: Any) -> str:
        from ..enums import PeppolDocumentType

        if int(document_type) not in {m.value for m in PeppolDocumentType}:
            raise ValueError("document_type")
        return self._get(f"{self.resource_url}/{id}/Download", "str", {"documentType": int(document_type)})

    def send_issued_invoice(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/IssuedInvoice/Send", model, "model:EInvoiceSendResult", M("EInvoiceSendModel"))

    def send_credit_note(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/CreditNote/Send", model, "model:EInvoiceSendResult", M("EInvoiceSendModel"))

    def send_issued_tax_document(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/IssuedTaxDocument/Send", model, "model:EInvoiceSendResult",
                          M("EInvoiceSendModel"))

    def preview(self, attachment_id: int) -> Any:
        return self._get(f"{self.resource_url}/{attachment_id}/Preview", "model:EInvoicePreviewResult")


class EInvoiceSettingsClient(BaseClient):
    resource_url = "/EInvoiceSettings"

    def get(self) -> List[Any]:
        return self._get(self.resource_url, "list:model:EInvoiceSettingsGetModel")

    def post(self, model: Any) -> bool:
        return self._post(self.resource_url, model, "bool", M("EInvoiceSettingsPostModel"))

    def update(self, model: Any) -> bool:
        return self._patch(self.resource_url, model, "bool", M("EInvoiceSettingsPatchModel"))

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")


# =========================================================================== reporty (PDF, obrázky)
class _ReportBaseDetail:
    def __init__(self, id: int, client: "ReportClient", document_type: Any) -> None:
        self.client, self.id, self.document_type = client, id, document_type

    @staticmethod
    def _query(option: Any, image: bool) -> dict:
        q: dict = {}
        if option is not None:
            if not image:
                q["compressed"] = query_value(bool(getattr(option, "compressed", False)))
            if getattr(option, "language", None) is not None:
                q["language"] = _name(option.language)
            if image and getattr(option, "resolution", None) is not None:
                q["resolution"] = option.resolution
        return q

    def _resource(self, option: Any, image: bool) -> str:
        from ..enums import PaymentOption

        kind = "Image" if image else "Pdf"
        po = getattr(option, "payment_option", PaymentOption.WithoutPayment) if option is not None else PaymentOption.WithoutPayment
        if po != PaymentOption.WithoutPayment:
            kind += "WithPayments"
        return f"{self.client.resource_url}{_name(self.document_type)}/{self.id}/{kind}"

    def _get(self, resource: str, option: Any) -> str:
        return self.client._get(resource, "str", self._query(option, False) or None)

    def _get_image(self, resource: str, option: Any) -> List[Any]:
        return self.client._get(resource, "list:model:ReportImageGetModel", self._query(option, True) or None)


class ReportDetail(_ReportBaseDetail):
    def get(self, option: Any = None) -> str:
        """PDF jako base64 řetězec (ReportOption: language, compressed)."""
        opt = None if option is None else M("ExtendedReportOption")(compressed=option.compressed, language=option.language)
        return self._get(self._resource(opt, False), opt)

    def get_image(self, option: Any = None) -> List[Any]:
        # pozn.: C# SDK zde resolution zahazuje; posíláme ho, aby nastavení rozlišení fungovalo
        opt = None if option is None else M("ExtendedReportImageOption")(language=option.language,
                                                                          resolution=option.resolution)
        return self._get_image(self._resource(opt, True), opt)


class IssuedInvoiceDetailReport(_ReportBaseDetail):
    def get(self, option: Any = None) -> str:
        """ExtendedReportOption: language, compressed, payment_option (s úhradami)."""
        return self._get(self._resource(option, False), option)

    def get_image(self, option: Any = None) -> List[Any]:
        return self._get_image(self._resource(option, True), option)


class _InvoiceAttachedReportDetail(_ReportBaseDetail):
    suffix = ""

    def __init__(self, invoice_id: int, client: "ReportClient", invoice_document_type: Any) -> None:
        super().__init__(0, client, None)
        self.invoice_id, self.invoice_document_type = invoice_id, invoice_document_type

    def _base(self) -> str:
        return f"{self.client.resource_url}{_name(self.invoice_document_type)}/{self.invoice_id}/{self.suffix}"

    def get(self, option: Any = None) -> str:
        opt = None if option is None else M("ExtendedReportOption")(compressed=option.compressed, language=option.language)
        return self._get(self._base() + "Pdf", opt)

    def get_image(self, option: Any = None) -> List[Any]:
        opt = None if option is None else M("ExtendedReportImageOption")(language=option.language,
                                                                          resolution=option.resolution)
        return self._get_image(self._base() + "Image", opt)


class CashVoucherReportDetail(_InvoiceAttachedReportDetail):
    suffix = "CashVoucher"


class BankStatementReportDetail(_InvoiceAttachedReportDetail):
    suffix = "BankStatement"


class BaseReportList(BaseListCore):
    """Hromadný PDF/obrázkový report podle filtru (BaseReportList v C#)."""

    def __init__(self, client: "ReportClient", document_type: Any, filter: Optional[str], sort: Optional[str]) -> None:
        super().__init__(client, filter=filter, sort=sort)
        self.document_type = document_type

    def get_query_parameters(self) -> dict:
        params: dict = {}
        params.update(self._filter.get_query_parameters())
        params.update(self._sort.get_query_parameters())
        return params

    def get(self, language: Any) -> str:
        resource = f"{self.client.resource_url}{_name(self.document_type)}/Pdf/List/{_name(language)}"
        return self.client._get(resource, "str", self.get_query_parameters() or None)

    def get_image(self, options: Any) -> List[Any]:
        q = self.get_query_parameters()
        if getattr(options, "language", None) is not None:
            q["language"] = _name(options.language)
        if getattr(options, "resolution", None) is not None:
            q["resolution"] = options.resolution
        resource = f"{self.client.resource_url}{_name(self.document_type)}/Image/List/"
        return self.client._get(resource, "list:model:ReportImageGetModel", q or None)


class Report:
    list_spec: Optional[tuple] = None  # (filter, sort)

    def __init__(self, client: "ReportClient", document_type: Any) -> None:
        self.client, self.document_type = client, document_type

    def detail(self, id: int) -> ReportDetail:
        return ReportDetail(id, self.client, self.document_type)

    def list(self) -> BaseReportList:
        if self.list_spec is None:
            raise AttributeError("Tento report nemá List().")
        return BaseReportList(self.client, self.document_type, *self.list_spec)


class CashVoucherReport(Report):
    list_spec = ("CashVoucherFilter", "IdSort")

    def detail_for_invoice(self, invoice_id: int, document_type: Any) -> CashVoucherReportDetail:
        return CashVoucherReportDetail(invoice_id, self.client, document_type)


class BankStatementReport(Report):
    list_spec = ("BankStatementReportFilter", "BankStatementReportSort")

    def detail_for_invoice(self, invoice_id: int, document_type: Any) -> BankStatementReportDetail:
        return BankStatementReportDetail(invoice_id, self.client, document_type)


class IssuedInvoiceReport(Report):
    list_spec = ("IssuedInvoiceFilter", "IssuedInvoiceSort")

    def detail(self, id: int) -> IssuedInvoiceDetailReport:  # type: ignore[override]
        return IssuedInvoiceDetailReport(id, self.client, self.document_type)


class ReceivedInvoiceReport(Report):
    list_spec = ("ReceivedInvoiceFilter", "ReceivedInvoiceSort")


class SalesReceiptReport(Report):
    list_spec = ("SalesReceiptFilter", "SalesReceiptSort")


class ReportClient(BaseClient):
    resource_url = "/Reports/"

    def _rt(self, name: str) -> Any:
        from ..enums import ReportDocumentType

        return ReportDocumentType[name]

    cash_voucher = property(lambda self: CashVoucherReport(self, self._rt("CashVoucher")))
    bank_statement = property(lambda self: BankStatementReport(self, self._rt("BankStatement")))
    credit_note = property(lambda self: IssuedInvoiceReport(self, self._rt("CreditNote")))
    issued_invoice = property(lambda self: IssuedInvoiceReport(self, self._rt("IssuedInvoice")))
    issued_tax_document = property(lambda self: Report(self, self._rt("IssuedTaxDocument")))
    proforma_invoice = property(lambda self: IssuedInvoiceReport(self, self._rt("ProformaInvoice")))
    received_invoice = property(lambda self: ReceivedInvoiceReport(self, self._rt("ReceivedInvoice")))
    sales_order = property(lambda self: Report(self, self._rt("SalesOrder")))
    sales_receipt = property(lambda self: SalesReceiptReport(self, self._rt("SalesReceipt")))


# =========================================================================== statistiky
class StatisticsClient(BaseClient):
    resource_url = "/Statistics"

    def invoicing_for_period(self, period_type: Any, filter_model: Any = None) -> Any:
        query = {"PeriodType": _name(period_type)}
        if filter_model is not None:
            for json_name, f in filter_model.json_fields().items():
                query[json_name] = query_value(getattr(filter_model, f.name))
        return self._get(f"{self.resource_url}/InvoicingForPeriod", "model:InvoicingForPeriodGetModel", query)

    def invoicing_for_year(self, year_type: Any) -> Any:
        return self._get(f"{self.resource_url}/InvoicingForYear", "model:InvoicingForYearGetModel", {"YearType": _name(year_type)})

    def quarter_summary(self) -> List[Any]:
        return self._get(f"{self.resource_url}/QuarterSummary", "list:model:QuarterSummaryGetModel")

    def top_partners(self, count: Optional[int] = None) -> List[Any]:
        return self._get(f"{self.resource_url}/TopPartners", "list:model:TopPartnerGetModel", {"count": count})

    def agenda_summary(self) -> Any:
        return self._get(f"{self.resource_url}/AgendaSummary", "model:AgendaSummaryGetModel")

    def statistic_for_contact(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/StatisticForContact/{id}", "model:ContactStatisticGetModel")

    def debt_intervals(self) -> Any:
        return self._get(f"{self.resource_url}/DebtIntervals", "model:DebtIntervalsGetModel")

    def top_debtors(self, count: Optional[int] = None) -> List[Any]:
        return self._get(f"{self.resource_url}/TopDebtors", "list:model:TopDebtorGetModel", {"count": count})

    def vat_payer_progress(self) -> Any:
        return self._get(f"{self.resource_url}/VatPayerProgress", "model:VatPayerProgressGetModel")

    def vat_totals(self, vat_period: Any, is_vat_on_pay: bool) -> Any:
        return self._get(f"{self.resource_url}/VatTotals", "model:DashboardVatSummaryGetModel",
                         {"VatPeriod": _name(vat_period), "isVatOnPay": is_vat_on_pay})


# =========================================================================== webhooky
class WebhookClient(BaseClient):
    resource_url = "/Webhooks"

    def detail(self, id: int):
        return make_detail(self, "WebhookDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "WebhookList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:AgendaWebhookSettingsGetModel", M("AgendaWebhookSettingsPostModel"))

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")


# =========================================================================== číselníky (read-only)
class _ReadOnlyClient(BaseClient):
    list_name = ""
    detail_name = ""

    def detail(self, id: int):
        return make_detail(self, self.detail_name, id)

    def list(self) -> BaseList:
        return make_list(self, self.list_name)


def _readonly(name: str, url: str, prefix: str) -> type:
    return type(name, (_ReadOnlyClient,), {"resource_url": url, "list_name": f"{prefix}List", "detail_name": f"{prefix}Detail"})


BankClient = _readonly("BankClient", "/Banks", "Bank")
ConstantSymbolClient = _readonly("ConstantSymbolClient", "/ConstantSymbols", "ConstantSymbol")
CountryClient = _readonly("CountryClient", "/Countries", "Country")
CurrencyClient = _readonly("CurrencyClient", "/Currencies", "Currency")
ExchangeRateClient = _readonly("ExchangeRateClient", "/ExchangeRates", "ExchangeRate")
MeasureCodeClient = _readonly("MeasureCodeClient", "/MeasureCodes", "MeasureCode")
PaymentOptionClient = _readonly("PaymentOptionClient", "/PaymentOptions", "PaymentOption")
VatCodeClient = _readonly("VatCodeClient", "/VatCodes", "VatCode")
VatRateClient = _readonly("VatRateClient", "/VatRates", "VatRate")
VatReverseChargeCodeClient = _readonly("VatReverseChargeCodeClient", "/VatReverseChargeCodes", "VatReverseChargeCode")


class SystemClient(BaseClient):
    resource_url = "/System"

    def code_books(self, include_vector_data: bool = False):
        d = make_detail(self, "CodeBooksDetail")
        base_q = d.get_query_parameters
        d.get_query_parameters = lambda: {**base_q(), "includeVectorData": include_vector_data}  # type: ignore[method-assign]
        return d

    def code_books_changes(self, last_check: datetime):
        d = make_detail(self, "CodeBooksChangesDetail")
        base_q = d.get_query_parameters
        d.get_query_parameters = lambda: {**base_q(), "lastCheck": _date_format(last_check)}  # type: ignore[method-assign]
        return d
