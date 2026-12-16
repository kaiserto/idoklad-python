"""Offline testy knihovny – bez sítě, s falešným transportem.

Spuštění:  python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import base64
import json
import os
import sys
import tempfile
import unittest
import urllib.parse
from datetime import datetime
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from idoklad import (  # noqa: E402
    DokladApi,
    DokladApiBuilder,
    IdokladAuthenticationException,
    IdokladBadRequestException,
    IdokladNotFoundException,
    IdokladSdkException,
    IdokladTooManyRequestsException,
    IdokladValidationException,
    load_dotenv,
)
from idoklad import enums as E  # noqa: E402
from idoklad import models as M  # noqa: E402
from idoklad.models.base import NullableProperty  # noqa: E402
from idoklad.transport import HttpResponse  # noqa: E402


def envelope(data, status=200, success=True, message="", error_code=0):
    return {"Data": data, "IsSuccess": success, "Message": message, "StatusCode": status, "ErrorCode": error_code}


def ok(data, status=200):
    return HttpResponse(status, json.dumps(envelope(data, status)).encode())


def fail(status, message="chyba", error_code=0):
    return HttpResponse(status, json.dumps(envelope(None, status, False, message, error_code)).encode())


class FakeTransport:
    """Vrací připravené odpovědi; token endpoint obsluhuje automaticky."""

    def __init__(self, *responses, token_status=200):
        self.responses = list(responses)
        self.calls = []
        self.token_calls = []
        self.token_status = token_status

    def send(self, method, url, *, headers, body=None, timeout=30):
        if "connect/token" in url:
            self.token_calls.append({"url": url, "body": urllib.parse.parse_qs(body.decode())})
            if self.token_status != 200:
                return HttpResponse(self.token_status, b'{"error":"invalid_client"}')
            return HttpResponse(200, json.dumps({"access_token": f"tok-{len(self.token_calls)}", "expires_in": 3600}).encode())
        self.calls.append({"method": method, "url": url, "headers": headers, "body": body})
        return self.responses.pop(0)

    @property
    def last(self):
        return self.calls[-1]

    def last_path(self):
        return urllib.parse.urlsplit(self.last["url"]).path

    def last_query(self):
        return dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(self.last["url"]).query))

    def last_json(self):
        return json.loads(self.last["body"])


def make_api(*responses, application_id=None, **kw):
    transport = FakeTransport(*responses, **{k: v for k, v in kw.items() if k == "token_status"})
    api = (DokladApiBuilder("TestApp", "1.2.3")
           .add_client_credentials_authentication("cid", "secret", application_id)
           .build(transport=transport, sleep=lambda s: None))
    return api, transport


def b64(s):
    return base64.b64encode(s.encode()).decode()


PAGE = {"Items": [{"Id": 1, "DocumentNumber": "PF-1", "PartnerAddress": {"NickName": "Dodavatel s.r.o."},
                   "DateOfIssue": "2026-03-01T00:00:00", "DateOfPayment": "1753-01-01T00:00:00",
                   "Prices": {"TotalWithVat": 1210.5}, "UnknownField": 7}],
        "TotalItems": 1, "TotalPages": 1}


class AuthTests(unittest.TestCase):
    def test_legacy_endpoint_without_application_id(self):
        api, t = make_api(ok(PAGE))
        api.received_invoice_client.list().get()
        self.assertTrue(t.token_calls[0]["url"].endswith("/server/connect/token"))
        self.assertNotIn("application_id", t.token_calls[0]["body"])

    def test_v2_endpoint_with_application_id(self):
        api, t = make_api(ok(PAGE), application_id="app-1")
        api.received_invoice_client.list().get()
        self.assertTrue(t.token_calls[0]["url"].endswith("/server/v2/connect/token"))
        self.assertEqual(t.token_calls[0]["body"]["application_id"], ["app-1"])

    def test_headers(self):
        api, t = make_api(ok(PAGE))
        api.set_language(E.Language.Cz)
        api.contact_client.list().get()
        h = t.last["headers"]
        self.assertEqual(h["Authorization"], "Bearer tok-1")
        self.assertEqual(h["X-App"], "TestApp")
        self.assertEqual(h["X-App-Version"], "1.2.3")
        self.assertEqual(h["Accept-Language"], "cs-CZ")

    def test_token_reused_and_refreshed_on_401(self):
        api, t = make_api(ok(PAGE), HttpResponse(401, b""), ok(PAGE))
        api.contact_client.list().get()
        api.contact_client.list().get()
        self.assertEqual(len(t.token_calls), 2)  # 1× na začátku, 1× po 401

    def test_bad_credentials(self):
        api, _ = make_api(token_status=400)
        with self.assertRaises(IdokladAuthenticationException):
            api.contact_client.list().get()

    def test_secret_not_in_repr(self):
        api, _ = make_api()
        self.assertNotIn("secret", repr(api.api_context.authentication))


class ListTests(unittest.TestCase):
    def test_filter_sort_paging(self):
        api, t = make_api(ok(PAGE))
        page = (api.received_invoice_client.list()
                .filter(lambda f: f.date_of_issue.is_greater_than_or_equal(datetime(2026, 1, 1)))
                .filter(lambda f: f.document_number.contains("PF") | f.description.contains("x"))
                .sort(lambda s: s.date_of_issue.desc(), lambda s: s.id.asc())
                .page(2).page_size(50)
                .get())
        self.assertEqual(t.last_path(), "/v3/ReceivedInvoices")
        q = t.last_query()
        self.assertEqual(q["page"], "2")
        self.assertEqual(q["pageSize"], "50")
        self.assertEqual(q["filter"],
                         f"((DateOfIssue~gte~2026-01-01 00:00:00.000)~and~((DocumentNumber~ct:base64~{b64('PF')})~or~(Description~ct:base64~{b64('x')})))")
        self.assertEqual(q["sort"], "DateOfIssue~Desc|Id~Asc")
        self.assertEqual(page.total_items, 1)
        inv = page.items[0]
        self.assertIsInstance(inv, M.ReceivedInvoiceListGetModel)
        self.assertEqual(inv.partner_address.nick_name, "Dodavatel s.r.o.")
        self.assertIsNone(inv.date_of_payment)  # 1753-01-01 = bez data
        self.assertEqual(inv.prices.total_with_vat, Decimal("1210.5"))
        self.assertEqual(inv.extra, {"UnknownField": 7})

    def test_enum_and_bool_filter(self):
        api, t = make_api(ok(PAGE))
        api.received_invoice_client.list().filter(
            lambda f: f.document_type.is_equal(E.ReceivedDocumentType.ReceivedInvoice) & f.is_e_invoice.is_equal(False)).get()
        self.assertEqual(t.last_query()["filter"], "((DocumentType~eq~ReceivedInvoice)~and~(IsEInvoice~eq~false))")

    def test_unknown_filter_property(self):
        api, _ = make_api()
        with self.assertRaises(AttributeError):
            api.received_invoice_client.list().filter(lambda f: f.neexistuje.is_equal(1))

    def test_select(self):
        api, t = make_api(ok(PAGE))
        api.received_invoice_client.list().select("Id", "DocumentNumber").get()
        self.assertEqual(t.last_query()["select"], "Id,DocumentNumber")

    def test_iterate_pages(self):
        p1 = {"Items": [{"Id": 1}, {"Id": 2}], "TotalItems": 3, "TotalPages": 2}
        p2 = {"Items": [{"Id": 3}], "TotalItems": 3, "TotalPages": 2}
        api, t = make_api(ok(p1), ok(p2))
        ids = [c.id for c in api.contact_client.list().iterate(page_size=2)]
        self.assertEqual(ids, [1, 2, 3])
        self.assertEqual(len(t.calls), 2)

    def test_page_size_limit(self):
        api, t = make_api(ok(PAGE))
        api.contact_client.list().page_size(200).get()
        self.assertEqual(t.last_query()["pageSize"], "200")


class DetailTests(unittest.TestCase):
    def test_detail_include(self):
        api, t = make_api(ok({"Id": 5, "DocumentNumber": "PF-5", "Items": []}))
        inv = api.received_invoice_client.detail(5).include(lambda e: e.partner, "Items.PriceListItem").get()
        self.assertEqual(t.last_path(), "/v3/ReceivedInvoices/5")
        self.assertEqual(t.last_query()["include"], "Partner,Items(PriceListItem)")
        self.assertIsInstance(inv, M.ReceivedInvoiceGetModel)

    def test_detail_invalid_id(self):
        api, _ = make_api()
        with self.assertRaises(ValueError):
            api.received_invoice_client.detail(0)

    def test_not_found(self):
        api, _ = make_api(fail(404, "Not found"))
        with self.assertRaises(IdokladNotFoundException) as cm:
            api.contact_client.detail(999).get()
        self.assertEqual(cm.exception.status_code, 404)

    def test_current_agenda(self):
        api, t = make_api(ok({"Id": 1}))
        api.account_client.agendas.current().get()
        self.assertEqual(t.last_path(), "/v3/Account/CurrentAgenda")

    def test_document_payment_detail(self):
        api, t = make_api(ok({"Id": 7}))
        api.document_payment_client.sales.get_credit_note_payment(7).get()
        self.assertEqual(t.last_path(), "/v3/DocumentPayments/Sales/Get/CreditNote/7")

    def test_document_payment_list(self):
        api, t = make_api(ok({"Items": [], "TotalItems": 0, "TotalPages": 0}))
        api.document_payment_client.purchases.list().get()
        self.assertEqual(t.last_path(), "/v3/DocumentPayments/Purchase/Get/All")


def valid_invoice():
    return M.ReceivedInvoicePostModel(
        partner_id=10, payment_option_id=1, currency_id=1, description="Služby",
        date_of_receiving=datetime(2026, 3, 1), date_of_maturity=datetime(2026, 3, 15), document_serial_number=1,
        items=[M.ReceivedInvoiceItemPostModel(name="Služby", amount=Decimal(1), unit_price=Decimal(100))],
    )


class WriteTests(unittest.TestCase):
    def test_post_valid(self):
        api, t = make_api(ok({"Id": 99, "DocumentNumber": "PF-99"}))
        res = api.received_invoice_client.post(valid_invoice())
        self.assertEqual(res.id, 99)
        self.assertEqual(t.last["method"], "POST")
        body = t.last_json()
        self.assertEqual(body["PartnerId"], 10)
        self.assertEqual(body["DateOfMaturity"], "2026-03-15T00:00:00.000")
        self.assertEqual(body["Items"][0]["UnitPrice"], 100)
        self.assertIn("Note", body)  # POST posílá všechny vlastnosti

    def test_post_invalid_raises_before_request(self):
        api, t = make_api()
        model = valid_invoice()
        model.description = None
        model.items = []
        with self.assertRaises(IdokladValidationException) as cm:
            api.received_invoice_client.post(model)
        self.assertEqual(t.calls, [])
        names = set(cm.exception.invalid_properties)
        self.assertIn("Description", names)
        self.assertIn("Items", names)

    def test_post_from_default_model(self):
        default = M.ReceivedInvoiceDefaultGetModel.from_dict({
            "PartnerId": 10, "PaymentOptionId": 1, "CurrencyId": 1, "Description": "x",
            "DateOfReceiving": "2026-03-01T00:00:00", "DateOfMaturity": "2026-03-10T00:00:00", "DocumentSerialNumber": 3,
            "Items": [{"Name": "a", "Amount": 1, "UnitPrice": 5}], "SomethingReadOnly": 1})
        api, t = make_api(ok({"Id": 1}))
        api.received_invoice_client.post(default)
        body = t.last_json()
        self.assertNotIn("SomethingReadOnly", body)
        self.assertEqual(body["DocumentSerialNumber"], 3)

    def test_patch_sends_only_set_fields(self):
        api, t = make_api(ok({"Id": 5}))
        api.received_invoice_client.update(M.ReceivedInvoicePatchModel(id=5, description="Nový popis"))
        self.assertEqual(t.last["method"], "PATCH")
        self.assertEqual(t.last_path(), "/v3/ReceivedInvoices")
        self.assertEqual(t.last_json(), {"Id": 5, "Description": "Nový popis"})

    def test_patch_explicit_null(self):
        api, t = make_api(ok({"Id": 5}))
        api.received_invoice_client.update(M.ReceivedInvoicePatchModel(id=5, date_of_issue=NullableProperty(None)))
        self.assertEqual(t.last_json(), {"Id": 5, "DateOfIssue": None})

    def test_delete(self):
        api, t = make_api(ok(True))
        self.assertTrue(api.received_invoice_client.delete(5))
        self.assertEqual((t.last["method"], t.last_path()), ("DELETE", "/v3/ReceivedInvoices/5"))

    def test_price_list_item_delete(self):
        api, t = make_api(ok(True))
        api.price_list_item_client.delete(5, delete_if_referenced=False)
        self.assertEqual(t.last_path(), "/v3/PriceListItems/5/False")

    def test_default_with_document_type(self):
        api, t = make_api(ok({"Id": 0}))
        api.received_invoice_client.default(E.ReceivedDocumentType.ReceivedInvoice)
        self.assertEqual(t.last_path(), "/v3/ReceivedInvoices/Default")
        self.assertIn("documentType", t.last_query())

    def test_bad_request_message(self):
        api, _ = make_api(fail(400, "Partner neexistuje", 1234))
        with self.assertRaises(IdokladBadRequestException) as cm:
            api.received_invoice_client.post(valid_invoice())
        self.assertIn("Partner neexistuje", str(cm.exception))
        self.assertEqual(cm.exception.error_code, 1234)
        self.assertIsInstance(cm.exception, IdokladSdkException)


class AttachmentTests(unittest.TestCase):
    def test_upload_multipart(self):
        api, t = make_api(ok(True))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "faktura.pdf"
            p.write_bytes(b"%PDF-1.4 test")
            self.assertTrue(api.attachment_client.upload_file(42, E.AttachmentDocumentType.ReceivedInvoice, p))
        self.assertEqual((t.last["method"], t.last_path()), ("PUT", "/v3/Attachments/42/ReceivedInvoice"))
        self.assertIn("multipart/form-data", t.last["headers"]["Content-Type"])
        self.assertIn(b'name="file"; filename="faktura.pdf"', t.last["body"])
        self.assertIn(b"%PDF-1.4 test", t.last["body"])

    def test_upload_invalid_filename(self):
        api, t = make_api()
        model = M.AttachmentUploadModel(file_name="a:b.pdf", file_bytes=b"x", document_id=1,
                                        document_type=E.AttachmentDocumentType.ReceivedInvoice)
        with self.assertRaises(IdokladValidationException):
            api.attachment_client.upload(model)
        self.assertEqual(t.calls, [])


class RetryTests(unittest.TestCase):
    def test_429_retry_then_success(self):
        api, t = make_api(HttpResponse(429, b"", {"Retry-After": "1"}), ok(PAGE))
        self.assertEqual(api.contact_client.list().get().total_items, 1)
        self.assertEqual(len(t.calls), 2)

    def test_429_exhausted(self):
        api, _ = make_api(*[fail(429, "Too many")] * 4)
        with self.assertRaises(IdokladTooManyRequestsException):
            api.contact_client.list().get()


class ValidationTests(unittest.TestCase):
    def test_contact_ico_and_email(self):
        c = M.ContactPostModel(company_name="Firma", identification_number="12345679", email="nevalidni",
                               country_id=1)
        res = c.validate()
        self.assertFalse(res.is_valid)
        self.assertIn("Email", res.invalid_properties)

    def test_email_collection_error_message(self):
        s = M.IssuedInvoiceEmailSettings(document_id=1, other_recipients=["spatne"])
        res = s.validate()
        self.assertIn("OtherRecipients", res.invalid_properties)
        self.assertIn("valid email", res.invalid_properties["OtherRecipients"].errors[0])

    def test_all_models_roundtrip(self):
        for name, cls in M.MODELS.items():
            m = cls()
            m.validate()
            cls.from_dict(m.to_dict())


class EnvTests(unittest.TestCase):
    def test_load_dotenv_and_from_env(self):
        keys = ("IDOKLAD_CLIENT_ID", "IDOKLAD_CLIENT_SECRET", "IDOKLAD_APPLICATION_ID")
        saved = {k: os.environ.pop(k, None) for k in keys}
        try:
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / ".env"
                p.write_text('# komentář\nIDOKLAD_CLIENT_ID=abc\nIDOKLAD_CLIENT_SECRET="s3cr3t"\nIDOKLAD_APPLICATION_ID=\n')
                api = DokladApi.from_env(p, transport=FakeTransport())
            self.assertEqual(os.environ["IDOKLAD_CLIENT_ID"], "abc")
            self.assertIsNone(api.api_context.authentication.application_id)
        finally:
            for k, v in saved.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

    def test_missing_credentials(self):
        saved = {k: os.environ.pop(k, None) for k in ("IDOKLAD_CLIENT_ID", "IDOKLAD_CLIENT_SECRET")}
        try:
            with self.assertRaises(ValueError):
                DokladApi.from_env(None)
        finally:
            for k, v in saved.items():
                if v is not None:
                    os.environ[k] = v

    def test_all_clients_constructible(self):
        api, _ = make_api()
        for name in api.client_names:
            self.assertIsNotNone(getattr(api, name))
        self.assertIs(api.contact_client, api.contact_client)


class RawClientTests(unittest.TestCase):
    def test_get_dict(self):
        api, t = make_api(ok({"Items": [{"Id": 1, "Price": 1.5}], "TotalItems": 1, "TotalPages": 1}))
        data = api.raw.get("/v3/ReceivedInvoices", {"pageSize": 5})
        self.assertEqual(t.last_path(), "/v3/ReceivedInvoices")
        self.assertEqual(t.last_query()["pageSize"], "5")
        self.assertEqual(data["Items"][0]["Price"], Decimal("1.5"))

    def test_get_page_into_model(self):
        api, _ = make_api(ok({"Items": [{"Id": 1, "CompanyName": "Firma"}], "TotalItems": 1, "TotalPages": 1}))
        page = api.raw.get("Contacts", model=M.ContactListGetModel)
        self.assertEqual(page.items[0].company_name, "Firma")
        self.assertEqual(page.total_items, 1)

    def test_get_detail_into_model(self):
        api, t = make_api(ok({"Id": 7, "CompanyName": "X"}))
        c = api.raw.get("Contacts/7", model=M.ContactGetModel)
        self.assertEqual((c.id, t.last_path()), (7, "/v3/Contacts/7"))

    def test_post_dict_and_patch_model(self):
        api, t = make_api(ok({"Id": 3}), ok({"Id": 5}))
        api.raw.post("Tags", {"Name": "agent"})
        self.assertEqual((t.last["method"], t.last_json()), ("POST", {"Name": "agent"}))
        api.raw.patch("ReceivedInvoices", M.ReceivedInvoicePatchModel(id=5, note="x"))
        self.assertEqual(t.last_json(), {"Id": 5, "Note": "x"})

    def test_full_url_and_delete(self):
        api, t = make_api(ok(True))
        self.assertTrue(api.raw.delete("https://api.idoklad.cz/v3/Tags/5"))
        self.assertEqual((t.last["method"], t.last_path()), ("DELETE", "/v3/Tags/5"))

    def test_error_raises(self):
        api, _ = make_api(fail(404, "Not found"))
        with self.assertRaises(IdokladNotFoundException):
            api.raw.get("Neexistuje")


class CzechMessageTests(unittest.TestCase):
    def test_status_hints(self):
        cases = {402: "předplatné", 403: "nižší předplatné", 404: "nebyl nalezen", 429: "limit", 500: "podporu"}
        for status, text in cases.items():
            api, _ = make_api(*[fail(status, "msg")] * 4)
            with self.assertRaises(IdokladSdkException) as cm:
                api.contact_client.list().get()
            self.assertIn(text, str(cm.exception))
            self.assertIn(text, cm.exception.hint)

    def test_missing_application_id_hint(self):
        transport = FakeTransport()
        transport.send = lambda *a, **k: HttpResponse(
            400, json.dumps({"error": "invalid_request", "error_description": "Missing parameter application_id."}).encode())
        api = (DokladApiBuilder("T", "1").add_client_credentials_authentication("c", "s", "app")
               .build(transport=transport))
        with self.assertRaises(IdokladAuthenticationException) as cm:
            api.contact_client.list().get()
        self.assertIn("IDOKLAD_APPLICATION_ID", str(cm.exception))

    def test_invalid_client_hint(self):
        api, _ = make_api(token_status=400)
        with self.assertRaises(IdokladAuthenticationException) as cm:
            api.contact_client.list().get()
        self.assertIn("Client Secret", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
