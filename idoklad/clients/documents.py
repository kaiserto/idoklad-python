"""Klienti dokladů – přepis IssuedInvoiceClient, ReceivedInvoiceClient, … z C# SDK.

Konvence pojmenování (C# -> Python):
    PostAsync -> post, UpdateAsync -> update, DeleteAsync -> delete, DefaultAsync -> default,
    CopyAsync -> copy, RecountAsync -> recount, Detail(id) -> detail(id), List() -> list()
Přetížené metody C# jsou sloučené do jedné s volitelnými parametry; batch varianty
(List<PostModel>) přijímají seznam.
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, List, Optional, Sequence, Union

from ..exceptions import IdokladValidationException
from ..models.base import MODELS
from ..requests.core import BaseList, make_detail, make_list
from .base import BaseClient


def M(name: str) -> type:
    return MODELS[name]


# =========================================================================== prodej
class IssuedInvoiceClient(BaseClient):
    resource_url = "/IssuedInvoices"

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:IssuedInvoiceCopyGetModel")

    def default(self, template_id: Optional[int] = None) -> Any:
        query = {"templateId": template_id} if template_id is not None else None
        return self._default("model:IssuedInvoiceDefaultGetModel", query)

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "IssuedInvoiceDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "IssuedInvoiceList")

    def post(self, model: Any) -> Any:
        _validate_issued_invoice_items(model)
        return self._post(self.resource_url, model, "model:IssuedInvoiceGetModel", M("IssuedInvoicePostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:IssuedInvoiceRecountGetModel",
                          M("IssuedInvoiceRecountPostModel"))

    def recurrence(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Recurrence", "model:RecurringInvoicePostModel")

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:IssuedInvoiceGetModel", M("IssuedInvoicePatchModel"))


def _field(obj: Any, attr: str, json_name: str) -> Any:
    """Hodnota vlastnosti z modelu i z obyčejného dictu (tělo lze předat i jako dict)."""
    if isinstance(obj, dict):
        return obj.get(json_name)
    return getattr(obj, attr, None)


def _validate_issued_invoice_items(model: Any) -> None:
    """IssuedInvoiceClient.ValidatePost z C#."""
    from ..enums import PostIssuedInvoiceItemType as T

    if model is None:
        raise ValueError("model")
    items = _field(model, "items", "Items") or []
    proformas = _field(model, "proforma_invoices", "ProformaInvoices")

    def item_type(i: Any) -> Any:
        value = _field(i, "item_type", "ItemType")
        return T.ItemTypeNormal if value is None else value

    if not proformas:
        if any(item_type(i) != T.ItemTypeNormal for i in items):
            raise IdokladValidationException("Issued invoice can contain only normal items.")
    elif any(item_type(i) not in (T.ItemTypeNormal, T.ItemTypeReduce) for i in items):
        raise IdokladValidationException("Issued invoice can contain only normal or deductive items.")


class ProformaInvoiceClient(BaseClient):
    resource_url = "/ProformaInvoices"

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:ProformaInvoiceCopyGetModel")

    def default(self, template_id: Optional[int] = None) -> Any:
        query = {"templateId": template_id} if template_id is not None else None
        return self._default("model:ProformaInvoiceDefaultGetModel", query)

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "ProformaInvoiceDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "ProformaInvoiceList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:ProformaInvoiceGetModel", M("ProformaInvoicePostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:ProformaInvoiceRecountGetModel",
                          M("ProformaInvoiceRecountPostModel"))

    def recurrence(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Recurrence", "model:RecurringInvoicePostModel")

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:ProformaInvoiceGetModel", M("ProformaInvoicePatchModel"))

    def get_invoice_for_account(self, id: int, date_for_accounting: Optional[date] = None) -> Any:
        query = {"dateForAccounting": date_for_accounting.strftime("%Y-%m-%d")} if date_for_accounting else None
        return self._get(f"{self.resource_url}/{id}/Account", "model:IssuedInvoiceDefaultGetModel", query)

    def account(self, id: int) -> Any:
        return self._put(f"{self.resource_url}/{id}/Account", None, "model:IssuedInvoiceGetModel")

    def account_multiple_proforma_invoices(self, model: Any) -> Any:
        return self._put(f"{self.resource_url}/Account", model, "model:IssuedInvoiceGetModel",
                         M("AccountProformaInvoicesPutModel"))


class CreditNoteClient(BaseClient):
    resource_url = "/CreditNotes"

    def default(self, id: int) -> Any:
        """Výchozí dobropis k faktuře vydané s daným Id."""
        return self._default("model:CreditNoteDefaultGetModel", id=id)

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "CreditNoteDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "CreditNoteList")

    def offset(self, model_or_id: Any, model: Any = None) -> Any:
        """offset(post_model) -> POST /CreditNotes/Offset; offset(id, put_model=None) -> PUT /CreditNotes/{id}/Offset."""
        if isinstance(model_or_id, int):
            put_model = model if model is not None else M("CreditNoteOffsetPutModel")()
            return self._put(f"{self.resource_url}/{model_or_id}/Offset", put_model, "model:CreditNoteGetModel",
                             M("CreditNoteOffsetPutModel"))
        return self._post(f"{self.resource_url}/Offset", model_or_id, "model:CreditNoteGetModel", M("CreditNotePostModel"))

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:CreditNoteGetModel", M("CreditNotePostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:CreditNoteRecountGetModel",
                          M("CreditNoteRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:CreditNoteGetModel", M("CreditNotePatchModel"))


class IssuedTaxDocumentClient(BaseClient):
    resource_url = "/IssuedTaxDocuments"

    def default(self, id: int) -> Any:
        return self._default("model:IssuedTaxDocumentGetModel", id=id)

    def default_from_issued_tax_document(self, issued_tax_document_id: int) -> Any:
        return self._get(f"{self.resource_url}/DefaultFromIssuedTaxDocument/{issued_tax_document_id}",
                         "model:IssuedTaxDocumentGetModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "IssuedTaxDocumentDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "IssuedTaxDocumentList")

    def post(self, model_or_payment_id: Any) -> Any:
        """post(payment_id) -> POST /IssuedTaxDocuments/{id}; post(model) -> POST /IssuedTaxDocuments."""
        if isinstance(model_or_payment_id, int):
            return self._post(f"{self.resource_url}/{model_or_payment_id}", None, "model:IssuedTaxDocumentGetModel")
        return self._post(self.resource_url, model_or_payment_id, "model:IssuedTaxDocumentGetModel",
                          M("IssuedTaxDocumentPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:IssuedTaxDocumentGetModel", M("IssuedTaxDocumentPatchModel"))


class SalesOrderClient(BaseClient):
    resource_url = "/SalesOrders"

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:SalesOrderCopyGetModel")

    def default(self, template_id: Optional[int] = None) -> Any:
        query = {"templateId": template_id} if template_id is not None else None
        return self._default("model:SalesOrderDefaultGetModel", query)

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "SalesOrderDetail", id)

    def get_issued_invoice(self, sales_order_id: int) -> Any:
        return self._get(f"{self.resource_url}/{sales_order_id}/IssuedInvoice", "model:IssuedInvoiceFromSalesOrderGetModel")

    def get_proforma_invoice(self, sales_order_id: int) -> Any:
        return self._get(f"{self.resource_url}/{sales_order_id}/ProformaInvoice",
                         "model:ProformaInvoiceFromSalesOrderGetModel")

    def list(self) -> BaseList:
        return make_list(self, "SalesOrderList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:SalesOrderGetModel", M("SalesOrderPostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:SalesOrderRecountGetModel",
                          M("SalesOrderRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:SalesOrderGetModel", M("SalesOrderPatchModel"))


class SalesReceiptClient(BaseClient):
    resource_url = "/SalesReceipts"

    def default(self) -> Any:
        return self._default("model:SalesReceiptDefaultGetModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "SalesReceiptDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "SalesReceiptList")

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:SalesReceiptCopyGetModel")

    def post(self, model: Any) -> Any:
        """Jeden model, nebo seznam (batch, max. 50)."""
        if isinstance(model, (list, tuple)):
            return self._post_batch(self.batch_url, model, "model:SalesReceiptGetModel", M("SalesReceiptPostModel"))
        return self._post(self.resource_url, model, "model:SalesReceiptGetModel", M("SalesReceiptPostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:SalesReceiptRecountGetModel",
                          M("SalesReceiptRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:SalesReceiptGetModel", M("SalesReceiptPatchModel"))


class RecurringInvoiceClient(BaseClient):
    resource_url = "/RecurringInvoices"

    def default(self) -> Any:
        return self._default("model:RecurringInvoicePostModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "RecurringInvoiceDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "RecurringInvoiceList")

    def next_issue_dates(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/NextIssueDates", model, "model:NextIssueDatesGetModel",
                          M("NextIssueDatesPostModel"))

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:RecurringInvoiceResultGetModel", M("RecurringInvoicePostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:InvoiceTemplateRecountGetModel",
                          M("InvoiceTemplateRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:RecurringInvoiceGetModel", M("RecurringInvoicePatchModel"))

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:RecurringInvoiceCopyGetModel")


class IssuedDocumentTemplateClient(BaseClient):
    resource_url = "/IssuedDocumentTemplates"

    def default(self) -> Any:
        return self._default("model:IssuedDocumentTemplatePostModel")

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "IssuedDocumentTemplateDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "IssuedDocumentTemplateList")

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:IssuedDocumentTemplateGetModel",
                          M("IssuedDocumentTemplatePostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:IssuedDocumentTemplateRecountGetModel",
                          M("IssuedDocumentTemplateRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:IssuedDocumentTemplateGetModel",
                           M("IssuedDocumentTemplatePatchModel"))

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:IssuedDocumentTemplateCopyGetModel")


class IssuedDocumentPaymentClient(BaseClient):
    resource_url = "/IssuedDocumentPayments"

    def default(self, id: int) -> Any:
        return self._default("model:IssuedDocumentPaymentPostModel", id=id)

    def delete(self, id_or_ids: Union[int, Sequence[int]]) -> Any:
        """delete(id) -> bool; delete([id, …]) -> výsledky batch smazání."""
        if isinstance(id_or_ids, int):
            return self._delete(f"{self.resource_url}/{id_or_ids}")
        return self._delete_batch(self.batch_url, list(id_or_ids))

    def detail(self, id: int):
        return make_detail(self, "IssuedDocumentPaymentDetail", id)

    def fully_unpay(self, invoice_id: int) -> bool:
        return self._put(f"{self.resource_url}/FullyUnpay/{invoice_id}", None, "bool")

    def fully_pay(self, invoice_id: int, date_of_payment: Optional[datetime] = None,
                  sales_pos_equipment_id: Optional[int] = None, is_eet: Optional[bool] = None) -> bool:
        query = {}
        if is_eet is not None:
            query["isEet"] = "true" if is_eet else "false"
        if date_of_payment is not None:
            query["dateOfPayment"] = _date_format(date_of_payment)
        if sales_pos_equipment_id is not None:
            query["salesPosEquipmentId"] = sales_pos_equipment_id
        return self._put(f"{self.resource_url}/FullyPay/{invoice_id}", None, "bool", query=query or None)

    def list(self) -> BaseList:
        return make_list(self, "IssuedDocumentPaymentList")

    def payments_for_issued_tax_document(self) -> BaseList:
        return make_list(self, "PaymentsForIssuedTaxDocumentList")

    def post(self, model: Any) -> Any:
        if isinstance(model, (list, tuple)):
            return self._post_batch(self.batch_url, model, "model:IssuedDocumentPaymentGetModel",
                                    M("IssuedDocumentPaymentPostModel"))
        return self._post(self.resource_url, model, "model:IssuedDocumentPaymentGetModel",
                          M("IssuedDocumentPaymentPostModel"))


class RegisteredSaleClient(BaseClient):
    resource_url = "/RegisteredSales"

    def default(self) -> Any:
        return self._default("model:RegisteredSalePostModel")

    def detail(self, type: Any, id: int):
        d = make_detail(self, "RegisteredSaleDetail", id)
        d._detail_url = lambda: f"{self.resource_url}/{_name(type)}/{id}"  # type: ignore[method-assign]
        return d

    def list(self) -> BaseList:
        return make_list(self, "RegisteredSaleList")

    def post(self, type: Any, id: int, model: Any) -> Any:
        return self._post(f"{self.resource_url}/{_name(type)}/{id}", model, "model:RegisteredSaleGetModel",
                          M("RegisteredSalePostModel"))

    def register(self, type: Any, id: int) -> Any:
        return self._put(f"{self.resource_url}/{_name(type)}/{id}", None, "model:RegisterSaleResultGetModel")

    def cancel(self, type: Any, id: int) -> Any:
        return self._delete(f"{self.resource_url}/{_name(type)}/{id}", "model:RegisterSaleResultGetModel")


class SalesOfficeClient(BaseClient):
    resource_url = "/SalesOffices"

    def detail(self, id: int):
        return make_detail(self, "SalesOfficeDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "SalesOfficeList")


class SalesPosEquipmentClient(BaseClient):
    resource_url = "/SalesPosEquipments"

    def detail(self, id: int):
        return make_detail(self, "SalesPosEquipmentDetail", id)

    def info(self):
        d = make_detail(self, "SalesPosEquipmentDetail", None)
        d._detail_url = lambda: f"{self.resource_url}/Info"  # type: ignore[method-assign]
        return d

    def list(self) -> BaseList:
        return make_list(self, "SalesPosEquipmentList")


# =========================================================================== nákup
class ReceivedInvoiceClient(BaseClient):
    resource_url = "/ReceivedInvoices"

    def copy(self, id: int) -> Any:
        return self._get(f"{self.resource_url}/{id}/Copy", "model:ReceivedInvoiceDefaultGetModel")

    def default(self, document_type: Any = None, inbox_id: Optional[int] = None) -> Any:
        """default(); default(ReceivedDocumentType.X); default(inbox_id=…); default(X, inbox_id=…)."""
        query = {}
        if inbox_id is not None:
            query["inboxId"] = inbox_id
        if document_type is not None:
            query["documentType"] = int(document_type)
        return self._default("model:ReceivedInvoiceDefaultGetModel", query or None)

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def detail(self, id: int):
        return make_detail(self, "ReceivedInvoiceDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "ReceivedInvoiceList")

    def post(self, model: Any) -> Any:
        """Přijme ReceivedInvoicePostModel i ReceivedInvoiceDefaultGetModel (z default()/copy())."""
        return self._post(self.resource_url, model, "model:ReceivedInvoiceGetModel", M("ReceivedInvoicePostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:ReceivedInvoiceRecountGetModel",
                          M("ReceivedInvoiceRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:ReceivedInvoiceGetModel", M("ReceivedInvoicePatchModel"))


class ReceivedReceiptClient(BaseClient):
    resource_url = "/ReceivedReceipts"

    def default(self, inbox_id: Optional[int] = None) -> Any:
        query = {"inboxId": inbox_id} if inbox_id is not None else None
        return self._default("model:ReceivedReceiptDefaultGetModel", query)

    def delete(self, id: int) -> bool:
        return self._delete(f"{self.resource_url}/{id}")

    def list(self) -> BaseList:
        return make_list(self, "ReceivedReceiptList")

    def detail(self, id: int):
        return make_detail(self, "ReceivedReceiptDetail", id)

    def post(self, model: Any) -> Any:
        return self._post(self.resource_url, model, "model:ReceivedReceiptGetModel", M("ReceivedReceiptPostModel"))

    def recount(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/Recount", model, "model:ReceivedReceiptRecountGetModel",
                          M("ReceivedReceiptRecountPostModel"))

    def update(self, model: Any) -> Any:
        return self._patch(self.resource_url, model, "model:ReceivedReceiptGetModel", M("ReceivedReceiptPatchModel"))


class ReceivedDocumentsClient(BaseClient):
    resource_url = "/ReceivedDocuments"

    def list(self) -> BaseList:
        return make_list(self, "ReceivedDocumentList")


class ReceivedDocumentPaymentsClient(BaseClient):
    resource_url = "/ReceivedDocumentPayments"

    def default(self, id: int) -> Any:
        return self._default("model:ReceivedDocumentPaymentPostModel", id=id)

    def delete(self, id_or_ids: Union[int, Sequence[int]]) -> Any:
        if isinstance(id_or_ids, int):
            return self._delete(f"{self.resource_url}/{id_or_ids}")
        return self._delete_batch(self.batch_url, list(id_or_ids))

    def detail(self, id: int):
        return make_detail(self, "ReceivedDocumentPaymentDetail", id)

    def fully_pay(self, invoice_id: int, date_of_payment: Optional[datetime] = None) -> bool:
        query = {"dateOfPayment": _date_format(date_of_payment)} if date_of_payment is not None else None
        return self._put(f"{self.resource_url}/FullyPay/{invoice_id}", None, "bool", query=query)

    def fully_unpay(self, invoice_id: int) -> bool:
        return self._put(f"{self.resource_url}/FullyUnpay/{invoice_id}", None, "bool")

    def list(self) -> BaseList:
        return make_list(self, "ReceivedDocumentPaymentList")

    def post(self, model: Any) -> Any:
        if isinstance(model, (list, tuple)):
            return self._post_batch(self.batch_url, model, "model:ReceivedDocumentPaymentGetModel",
                                    M("ReceivedDocumentPaymentPostModel"))
        return self._post(self.resource_url, model, "model:ReceivedDocumentPaymentGetModel",
                          M("ReceivedDocumentPaymentPostModel"))


class InboxClient(BaseClient):
    resource_url = "/Inbox"

    def attach_document(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/AttachDocument", model, "model:InboxDetailGetModel",
                          M("InboxAttachDocumentPostModel"))

    def delete(self, id: int, delete_attachment: bool = False) -> bool:
        return self._delete(f"{self.resource_url}/{id}", "bool", {"deleteAttachment": delete_attachment})

    def detach_document(self, model: Any) -> Any:
        return self._post(f"{self.resource_url}/DetachDocument", model, "model:InboxDetailGetModel",
                          M("InboxDetachDocumentPostModel"))

    def detail(self, id: int):
        return make_detail(self, "InboxDetail", id)

    def list(self) -> BaseList:
        return make_list(self, "InboxList")

    def post(self, model: Any) -> List[Any]:
        return self._post(self.resource_url, model, "list:model:InboxListGetModel", M("InboxPostModel"))

    def register(self) -> Any:
        return self._put(f"{self.resource_url}/Register", None, "model:InboxSettingsGetModel")

    def request_ai_review(self, model: Any) -> bool:
        return self._post(f"{self.resource_url}/AIReview", model, "bool", M("InboxAIReviewPostModel"))


# =========================================================================== helpers
def _date_format(value: Any) -> str:
    """Constants.DateFormat = yyyy-MM-dd HH:mm:ss.fff"""
    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S.") + f"{value.microsecond // 1000:03d}"
    if isinstance(value, date):
        return value.strftime("%Y-%m-%d 00:00:00.000")
    return str(value)


def _name(value: Any) -> str:
    name = getattr(value, "name", None)
    if name is None:
        return str(value)
    return name[:-1] if name.endswith("_") else name
