"""Testy vnitřních vrstev: validátory, filtry/řazení, transport, opakování, chybové stavy, konfigurace, serializace.

Spuštění:  python3 -m unittest tests.test_internals -v
"""

from __future__ import annotations

import base64
import datetime as dt
import http.server
import inspect
import json
import os
import sys
import tempfile
import threading
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from idoklad import (  # noqa: E402
    ApiBatchResult,
    ApiResult,
    DokladApiBuilder,
    DokladConfiguration,
    IdokladAuthenticationException,
    IdokladAuthorizationException,
    IdokladSdkException,
    IdokladServerException,
    IdokladTransportException,
    IdokladUnavailableException,
    IdokladValidationException,
    load_dotenv,
)
from idoklad import enums as E  # noqa: E402
from idoklad import models as M  # noqa: E402
from idoklad import validation as V  # noqa: E402
from idoklad.authentication import ClientCredentialsAuthentication, process_token_response  # noqa: E402
from idoklad.context import ApiContext  # noqa: E402
from idoklad.exceptions import status_hint  # noqa: E402
from idoklad.models.base import (  # noqa: E402
    NullableProperty,
    format_datetime,
    from_json_value,
    parse_datetime,
    to_json_value,
)
from idoklad.requests import filters as F  # noqa: E402
from idoklad.requests import sorts as S  # noqa: E402
from idoklad.requests.modifiers import filters as FI  # noqa: E402
from idoklad.requests.modifiers.path import PathCollection, PathItem  # noqa: E402
from idoklad.requests.modifiers.select import SelectModifier  # noqa: E402
from idoklad.requests.modifiers.sort import SortModifier  # noqa: E402
from idoklad.response import Page  # noqa: E402
from idoklad.transport import HttpResponse, UrllibTransport  # noqa: E402
from test_client import FakeTransport, fail, make_api, ok  # noqa: E402

META = {"json": "Field"}


class FakeModel:
    """Minimální model pro validátory, které čtou jiné vlastnosti přes get_json."""

    def __init__(self, **values):
        self.values = values

    def get_json(self, name):
        return self.values.get(name)


def check(validator, value, model=None, meta=META):
    return validator(value, model or FakeModel(), meta)


# =============================================================================== validátory
class ValidatorTests(unittest.TestCase):
    def test_required_and_strings(self):
        self.assertIsNotNone(check(V.Required(), None))
        self.assertIsNotNone(check(V.Required(), ""))
        self.assertIsNone(check(V.Required(allow_empty_strings=True), ""))
        self.assertIsNone(check(V.Required(), "x"))
        self.assertIsNotNone(check(V.StringLength(3), "abcd"))
        self.assertIsNotNone(check(V.StringLength(5, minimum_length=2), "a"))
        self.assertIsNone(check(V.StringLength(5), "abc"))
        self.assertIsNotNone(check(V.NotEmptyString(), "  "))
        self.assertIsNone(check(V.NotEmptyString(), None))

    def test_ranges(self):
        self.assertIsNotNone(check(V.Range(1, 10), 11))
        self.assertIsNone(check(V.Range(1, 10), 5))
        self.assertIsNone(check(V.NullableRange(1, 10), None))
        self.assertIsNotNone(check(V.MinValue(1), 0))
        self.assertIsNotNone(check(V.RequiredNonDefault(), 0))
        self.assertIsNone(check(V.RequiredNonDefault(), 3))
        self.assertIsNone(check(V.DecimalRange(), Decimal("12.5")))
        self.assertIsNotNone(check(V.CannotEqual(0), 0))
        self.assertIsNone(check(V.NullableForeignKey(), None))
        self.assertIsNotNone(check(V.NullableForeignKey(), 0))
        self.assertIsNone(check(V.Range(0, 10), E.VatRateType.Basic))  # enum se porovnává hodnotou

    def test_custom_error_message(self):
        self.assertEqual(check(V.StringLength(1, error_message="moc dlouhé"), "abc"), "moc dlouhé")
        self.assertEqual(check(V.Range(1, 2, error_message="mimo rozsah"), 5), "mimo rozsah")
        self.assertEqual(check(V.Email(error_message="špatný e-mail"), "x"), "špatný e-mail")
        months = FakeModel(RecurrenceType=E.RecurrenceType.Months, RecurrenceCount=2)
        self.assertIsNotNone(check(V.IssueLastDayOfMonthOnRecurringInvoice("RecurrenceType", "RecurrenceCount"), True, months))

    def test_formats(self):
        self.assertIsNone(check(V.Email(), "a@b.cz"))
        self.assertIsNotNone(check(V.Email(), "spatne"))
        self.assertIsNone(check(V.EmailCollection(), ["a@b.cz", "c@d.cz"]))
        self.assertIsNotNone(check(V.EmailCollection(), ["a@b.cz", "x"]))
        self.assertIsNone(check(V.Color(), "#00ff00"))
        self.assertIsNotNone(check(V.Color(), "green"))
        self.assertIsNone(check(V.BankAccountNumber(), "19-2000145399"))
        self.assertIsNone(check(V.Iban(), "CZ65 0800 0000 1920 0014 5399"))
        self.assertIsNotNone(check(V.Iban(), "CZ65 0800 0000 1920 0014 5398"))
        self.assertIsNone(check(V.VatIdentificationNumber(), "CZ12345678"))
        self.assertIsNone(check(V.VatIdentificationNumberSk(), "2020000015"))  # dělitelné 11
        self.assertIsNotNone(check(V.VatIdentificationNumberSk(), "2020000016"))
        self.assertIsNone(check(V.RegularExpression(r"\d+"), "123"))
        self.assertIsNotNone(check(V.RegularExpression(r"\d+"), "12a"))

    def test_dates(self):
        self.assertIsNone(check(V.DateGreaterOrEqualThan("1753-1-1"), dt.datetime(2026, 1, 1)))
        self.assertIsNotNone(check(V.DateGreaterOrEqualThan("2000-1-1"), dt.date(1999, 1, 1)))
        self.assertIsNone(check(V.DateGreaterOrEqualThan("2000-1-1", allow_null=True), None))
        self.assertIsNotNone(check(V.DateGreaterOrEqualThanToday(), dt.datetime(2000, 1, 1)))
        self.assertIsNone(check(V.DateGreaterOrEqualThanToday(), dt.datetime.utcnow() + dt.timedelta(days=2)))
        model = FakeModel(DateOfIssue=dt.datetime(2026, 2, 1))
        rule = V.DateGreaterThanOrEqualThanAnotherDate("DateOfIssue")
        self.assertIsNotNone(check(rule, dt.datetime(2026, 1, 1), model))
        self.assertIsNone(check(rule, dt.datetime(2026, 3, 1), model))

    def test_conditional(self):
        model = FakeModel(Kind=1)
        self.assertIsNotNone(check(V.RequiredIf("Kind", 1), None, model))
        self.assertIsNone(check(V.RequiredIf("Kind", 2), None, model))
        self.assertIsNotNone(check(V.RequiredIfHasValue("Kind"), None, model))
        self.assertIsNotNone(check(V.NullIf("Kind", 1), 5, model))
        self.assertIsNone(check(V.NullIf("Kind", 1), None, model))
        self.assertIsNotNone(check(V.NullOrEmptyStringIf("Kind", 1), "x", model))
        self.assertIsNone(check(V.NullOrEmptyStringIf("Kind", 1), "", model))
        self.assertIsNotNone(check(V.DecimalZeroOrDefaultIf("Kind", 1), Decimal("1.5"), model))
        self.assertIsNone(check(V.DecimalZeroOrDefaultIf("Kind", 1), Decimal(0), model))
        self.assertIsNotNone(check(V.CannotEqualIf(True, "Kind", 1), True, model))
        self.assertIsNone(check(V.CannotEqualIf(True, "Kind", 2), True, model))
        self.assertIsNone(check(V.DecimalGreaterThanZero(), Decimal(-1)))

    def test_collections(self):
        self.assertIsNotNone(check(V.CollectionRange(1, 2), []))
        self.assertIsNotNone(check(V.CollectionRange(0, 2), [1, 2, 3]))
        self.assertIsNone(check(V.CollectionRange(0, 2, allow_null=True), None))
        self.assertIsNotNone(check(V.MinCollectionLength(1), []))
        self.assertIsNone(check(V.MinCollectionLength(1), [1]))

    def test_identification_number(self):
        self.assertEqual(V.identification_number_validation("25596641"), "Ok")
        self.assertEqual(V.identification_number_validation("25596642"), "CheckFailed")
        self.assertEqual(V.identification_number_validation("abc"), "BadFormat")
        self.assertEqual(V.identification_number_validation(""), "NoValue")
        post = V.IdentificationNumberPost("HasNo")
        self.assertIsNone(check(post, "25596641", FakeModel(HasNo=False)))
        self.assertIsNotNone(check(post, "25596642", FakeModel(HasNo=False)))
        self.assertIsNotNone(check(post, "", FakeModel(HasNo=False)))
        self.assertIsNotNone(check(post, "25596641", FakeModel(HasNo=True)))
        patch = V.IdentificationNumberPatch("HasNo")
        self.assertIsNone(check(patch, None, FakeModel()))
        self.assertIsNotNone(check(patch, "25596641", FakeModel()))  # jen jedno z dvojice
        self.assertIsNone(check(patch, "25596641", FakeModel(HasNo=False)))
        self.assertIsNotNone(check(patch, "x", FakeModel(HasNo=True)))
        self.assertIsNotNone(check(patch, "", FakeModel(HasNo=False)))
        self.assertIsNotNone(check(patch, "11111111", FakeModel(HasNo=False)))

    def test_numeric_sequence_and_files(self):
        rule = V.NumericSequenceNumberFormat("LastNumber")
        self.assertIsNone(check(rule, "FV{RRRR}{NNN}", FakeModel(LastNumber=5)))
        self.assertIsNotNone(check(rule, "BEZ-CISLA", FakeModel(LastNumber=5)))
        self.assertIsNotNone(check(rule, "PREDLOUHY-FORMAT-{N}", FakeModel(LastNumber=5)))
        self.assertIsNone(check(rule, None))
        self.assertEqual(V.number_generator("{RR}{MM}{DD}{NNNN}", dt.datetime(2026, 3, 4), 7), "2603040007")
        self.assertEqual(V.replace_date_values("{RRRR}-{M}-{D}", dt.datetime(2026, 3, 4)), "2026-3-4")
        self.assertIsNone(check(V.LogoAndSignatureExtension(), "logo.PNG"))
        self.assertIsNotNone(check(V.LogoAndSignatureExtension(), "logo.bmp"))

    def test_received_invoice_rules(self):
        rule = V.ReceivedInvoiceRequiredId(allow_zero_for_tax_document=True)
        self.assertIsNotNone(check(rule, 0, FakeModel()))
        self.assertIsNone(check(rule, 0, FakeModel(InboxId=3)))
        self.assertIsNone(check(rule, 0, FakeModel(DocumentType=E.ReceivedDocumentType.ReceivedTaxDocument)))
        maturity = V.ReceivedInvoiceMaturityDate()
        self.assertIsNone(check(maturity, dt.datetime(2026, 1, 1), FakeModel(InboxId=1)))
        self.assertIsNotNone(check(maturity, dt.datetime(2026, 1, 1), FakeModel(DateOfIssue=dt.datetime(2026, 2, 1))))

    def test_recurring_invoice_rules(self):
        after = FakeModel(TypeOfEnd=E.RecurrenceTypeOfEnd.AfterNumberCreated)
        on_date = FakeModel(TypeOfEnd=E.RecurrenceTypeOfEnd.OnSpecificDate)
        meta = {"json": "X", "nullable_property": True}
        self.assertIsNotNone(check(V.CopyCountEndOnRecurringInvoice("TypeOfEnd"), NullableProperty(None), after, meta))
        self.assertIsNone(check(V.CopyCountEndOnRecurringInvoice("TypeOfEnd"), None, after, meta))  # nenastaveno
        self.assertIsNotNone(check(V.DateOfEndOnRecurringInvoice("TypeOfEnd"), NullableProperty(None), on_date, meta))
        self.assertIsNone(check(V.DateOfEndOnRecurringInvoice("TypeOfEnd"), dt.datetime(2030, 1, 1), on_date, meta))
        last_day = V.IssueLastDayOfMonthOnRecurringInvoice("RecurrenceType", "RecurrenceCount")
        self.assertIsNone(check(last_day, False))
        self.assertIsNotNone(check(last_day, True, FakeModel(RecurrenceType=E.RecurrenceType.Days, RecurrenceCount=1)))

    def test_model_validation_nested(self):
        inv = M.ReceivedInvoicePostModel(items=[M.ReceivedInvoiceItemPostModel(name="")])
        res = inv.validate()
        self.assertFalse(res.is_valid)
        self.assertIn("Items[0].Name", res.invalid_properties)
        self.assertIn("Description", res.invalid_properties)


# =============================================================================== filtry a řazení
def _filter_classes():
    return [c for _, c in inspect.getmembers(F, inspect.isclass) if issubclass(c, FI.FilterBase) and c is not FI.FilterBase]


class FilterSortTests(unittest.TestCase):
    def test_every_generated_filter_item_produces_expression(self):
        samples = {
            FI.SemanticSearchFilterItem: lambda i: [i.semantic_search("x"), i.contains("x"), i.not_contains("x")],
            FI.ContainFilterItem: lambda i: [i.contains("x"), i.not_contains("x"), i.is_equal("x")],
            FI.NullableContainIdFilterItem: lambda i: [i.is_equal(None), i.is_not_equal(None), i.contains([1, 2])],
            FI.ContainIdFilterItem: lambda i: [i.contains(1), i.contains([1, 2]), i.is_lower_than(5)],
            FI.CompareFilterItem: lambda i: [i.is_greater_than(1), i.is_greater_than_or_equal(dt.datetime(2026, 1, 1)),
                                            i.is_lower_than(dt.date(2026, 1, 1)), i.is_lower_than_or_equal(3)],
            FI.ContainArrayFilterItem: lambda i: [i.contains([1, 2])],
            FI.ContainTagIdFilterItem: lambda i: [i.contains([1, 2])],
            FI.FilterItem: lambda i: [i.is_equal(True), i.is_not_equal(E.ExportedState.Exported)],
        }
        classes = _filter_classes()
        self.assertGreater(len(classes), 40)
        count = 0
        for cls in classes:
            for name, item in vars(cls()).items():
                for kind, fn in samples.items():
                    if isinstance(item, kind):
                        for expr in fn(item):
                            self.assertTrue(str(expr).startswith("("), f"{cls.__name__}.{name}")
                            count += 1
                        break
        self.assertGreater(count, 500)

    def test_filter_value_formats(self):
        item = FI.FilterItem("X")
        self.assertEqual(str(item.is_equal(None)), "(X~eq~null)")
        self.assertEqual(str(item.is_equal(False)), "(X~eq~false)")
        self.assertEqual(str(item.is_equal(5)), "(X~eq~5)")
        self.assertEqual(str(item.is_equal(E.VatRateType.Basic)), "(X~eq~Basic)")
        self.assertEqual(str(item.is_equal("a b")), f"(X~eq:base64~{base64.b64encode(b'a b').decode()})")
        self.assertEqual(str(FI.ContainIdFilterItem("Id").contains([1, 2])), "(Id~ct~1,2)")
        self.assertEqual(str(FI.CompareFilterItem("D").is_lower_than(dt.date(2026, 1, 2))), "(D~lt~2026-01-02 00:00:00.000)")
        complex_ = (item.is_equal(1) | item.is_equal(2)) & item.is_not_equal(3)
        self.assertEqual(str(complex_), "(((X~eq~1)~or~(X~eq~2))~and~(X~!eq~3))")
        with self.assertRaises(TypeError):
            bool(item.is_equal(1))

    def test_every_generated_sort_item(self):
        classes = [c for _, c in inspect.getmembers(S, inspect.isclass) if c.__module__ == S.__name__]
        self.assertGreater(len(classes), 20)
        for cls in classes:
            for name, item in vars(cls()).items():
                self.assertIn("~Asc", str(item.asc()), f"{cls.__name__}.{name}")
                self.assertIn("~Desc", str(item.desc()))

    def test_sort_modifier(self):
        mod = SortModifier(S.IdSort)
        mod.sort(lambda s: s.id.desc())
        self.assertEqual(mod.get_query_parameters(), {"sort": "Id~Desc"})
        with self.assertRaises(ValueError):
            mod.sort(lambda s: s.id.asc())
        self.assertEqual(SortModifier(None).get_query_parameters(), {})

    def test_select_and_paths(self):
        sel = SelectModifier(M.ContactGetModel)
        sel.select("Id", "Country.Name", "Country.Code")
        self.assertEqual(sel.get_query_parameters(), {"select": "Id,Country(Name,Code)"})
        with self.assertRaises(ValueError):
            sel.select("Neexistuje")
        sel2 = SelectModifier(M.ContactGetModel)
        sel2.select_model(M.TagGetModel)
        self.assertIn("Id", sel2.get_query_parameters()["select"])
        self.assertEqual(SelectModifier(None).get_query_parameters(), {})
        with self.assertRaises(ValueError):
            PathItem("")
        with self.assertRaises(ValueError):
            PathCollection().add(None)


# =============================================================================== transport (lokální HTTP server)
class _Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args):  # ticho
        pass

    def _reply(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        if "/missing" in self.path:
            payload, status = {"Data": None, "IsSuccess": False, "Message": "nenalezeno", "StatusCode": 404, "ErrorCode": 0}, 404
        else:
            payload = {"Data": {"method": self.command, "path": self.path, "body": body.decode(),
                                "auth": self.headers.get("Authorization")},
                       "IsSuccess": True, "Message": "", "StatusCode": 200, "ErrorCode": 0}
            status = 200
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    do_GET = do_POST = do_PATCH = do_PUT = do_DELETE = _reply


class TransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_urllib_transport_success_and_http_error(self):
        t = UrllibTransport()
        resp = t.send("POST", self.base + "/x", headers={"Content-Type": "application/json"}, body=b'{"a":1}', timeout=5)
        self.assertEqual(resp.status, 200)
        self.assertEqual(json.loads(resp.body)["Data"]["body"], '{"a":1}')
        self.assertEqual(resp.header("content-type"), "application/json")
        err = t.send("GET", self.base + "/missing", headers={}, timeout=5)
        self.assertEqual(err.status, 404)

    def test_network_error(self):
        with self.assertRaises(IdokladTransportException):
            UrllibTransport().send("GET", "http://127.0.0.1:9/nic", headers={}, timeout=2)

    def test_full_stack_against_local_server(self):
        class TokenTransport(UrllibTransport):
            def send(self, method, url, **kw):
                if "connect/token" in url:
                    return HttpResponse(200, b'{"access_token":"local","expires_in":3600}')
                return super().send(method, url, **kw)

        api = (DokladApiBuilder("T", "1").add_client_credentials_authentication("c", "s")
               .add_custom_api_urls(self.base, self.base).build(transport=TokenTransport()))
        data = api.raw.patch("Contacts", {"Id": 1, "Note": "ž"})
        self.assertEqual(data["method"], "PATCH")
        self.assertEqual(data["path"], "/v3/Contacts")
        self.assertEqual(data["auth"], "Bearer local")
        self.assertEqual(json.loads(data["body"]), {"Id": 1, "Note": "ž"})
        with self.assertRaises(IdokladSdkException):
            api.raw.get("/missing")


# =============================================================================== HTTP vrstva klienta
class ClientHttpTests(unittest.TestCase):
    def test_retry_502_for_get_only(self):
        api, t = make_api(HttpResponse(502, b""), ok({"Items": [], "TotalItems": 0, "TotalPages": 0}))
        api.contact_client.list().get()
        self.assertEqual(len(t.calls), 2)
        api, t = make_api(HttpResponse(502, b""))
        with self.assertRaises(IdokladServerException):
            api.contact_client.post({})
        self.assertEqual(len(t.calls), 1)

    def test_503_unavailable(self):
        api, _ = make_api(HttpResponse(503, b"maintenance"))
        with self.assertRaises(IdokladUnavailableException):
            api.contact_client.post({})

    def test_retry_after_invalid_header_uses_backoff(self):
        api, t = make_api(HttpResponse(429, b"", {"Retry-After": "zitra"}), ok({"Id": 1}))
        api.contact_client.detail(1).get()
        self.assertEqual(len(t.calls), 2)

    def test_non_envelope_responses(self):
        api, _ = make_api(HttpResponse(200, b"<html>"))
        with self.assertRaises(IdokladValidationException):
            api.contact_client.detail(1).get()
        api, _ = make_api(HttpResponse(401, b""), HttpResponse(401, b""))
        with self.assertRaises(IdokladAuthorizationException):
            api.contact_client.detail(1).get()
        api, _ = make_api(HttpResponse(500, b"boom"))
        with self.assertRaises(IdokladServerException) as cm:
            api.contact_client.detail(1).get()
        self.assertIn("podporu", str(cm.exception))

    def test_unknown_error_code_kept(self):
        api, _ = make_api(fail(400, "x", error_code=987654))
        with self.assertRaises(IdokladSdkException) as cm:
            api.contact_client.detail(1).get()
        self.assertEqual(cm.exception.error_code, 987654)

    def test_batch_partial_and_failure(self):
        good = {"Data": {"Id": 1}, "IsSuccess": True, "StatusCode": 200, "Message": "", "ErrorCode": 0}
        bad = {"Data": None, "IsSuccess": False, "StatusCode": 400, "Message": "chyba položky", "ErrorCode": 0}
        api, _ = make_api(HttpResponse(200, json.dumps({"Results": [good, bad]}).encode()))
        with self.assertRaises(IdokladSdkException) as cm:
            api.price_list_item_client.post([{}, {}])
        self.assertIn("chyba položky", str(cm.exception))
        self.assertEqual(len(cm.exception.api_batch_result.results), 2)
        api, _ = make_api(fail(400, "celé špatně"))
        with self.assertRaises(IdokladSdkException):
            api.price_list_item_client.post([{}])
        api, _ = make_api(HttpResponse(503, b""))
        with self.assertRaises(IdokladUnavailableException):
            api.price_list_item_client.post([{}])
        api, _ = make_api(HttpResponse(200, b"[]"))
        with self.assertRaises(IdokladValidationException):
            api.price_list_item_client.post([{}])
        api, _ = make_api()
        with self.assertRaises(IdokladValidationException):
            api.price_list_item_client.post([{}] * 51)

    def test_batch_result_partial_accepted(self):
        good = ApiResult({"Id": 1}, True, "", 200, 0)
        bad = ApiResult(None, False, "x", 400, 0)
        batch = ApiBatchResult([good, bad])
        self.assertEqual(batch.status, E.BatchResultType.PartialSuccess)
        self.assertEqual(batch.check_result(accept_partial_success=True), [{"Id": 1}, None])
        self.assertEqual(ApiBatchResult([bad]).status, E.BatchResultType.Failure)

    def test_result_handlers_called(self):
        seen = []
        api, _ = make_api(fail(404, "nic"))
        api.api_context.api_result_handler = seen.append
        with self.assertRaises(IdokladSdkException):
            api.contact_client.detail(1).get()
        self.assertEqual(seen[0].status_code, 404)
        batch_seen = []
        good = {"Data": {"Id": 1}, "IsSuccess": True, "StatusCode": 200, "Message": "", "ErrorCode": 0}
        api, _ = make_api(HttpResponse(200, json.dumps({"Results": [good]}).encode()))
        api.api_context.api_batch_result_handler = batch_seen.append
        api.price_list_item_client.post([{}])
        self.assertEqual(len(batch_seen), 1)

    def test_page_iteration_protocol(self):
        page = Page([1, 2], 2, 1)
        self.assertEqual(list(page), [1, 2])
        self.assertEqual(len(page), 2)

    def test_detail_select_and_list_select_validation(self):
        api, t = make_api(ok({"Id": 1, "CompanyName": "X"}))
        api.contact_client.detail(1).select("Id", "CompanyName").get()
        self.assertEqual(t.last_query()["select"], "Id,CompanyName")
        with self.assertRaises(ValueError):
            api.contact_client.list().select("Neexistuje")


# =============================================================================== přihlášení, kontext, konfigurace
class AuthContextConfigTests(unittest.TestCase):
    def test_credentials_required(self):
        with self.assertRaises(ValueError):
            ClientCredentialsAuthentication("", "s")
        with self.assertRaises(ValueError):
            ClientCredentialsAuthentication("c", " ")
        with self.assertRaises(ValueError):
            DokladApiBuilder("T", "1").build()

    def test_token_responses(self):
        with self.assertRaises(IdokladUnavailableException):
            process_token_response(HttpResponse(503, b""))
        with self.assertRaises(IdokladAuthorizationException):
            process_token_response(HttpResponse(401, b""))
        with self.assertRaises(IdokladAuthenticationException) as cm:
            process_token_response(HttpResponse(200, b'{"error":"invalid_grant"}'))
        self.assertIn("prošlé", str(cm.exception))
        with self.assertRaises(IdokladAuthenticationException):
            process_token_response(HttpResponse(500, b"not json"))
        with self.assertRaises(IdokladAuthenticationException) as cm:
            process_token_response(HttpResponse(400, b'{"error":"invalid_scope"}'))
        self.assertIn("idoklad_api", str(cm.exception))
        token = process_token_response(HttpResponse(200, b'{"access_token":"a","expires_in":10,"refresh_token":"r"}'))
        self.assertEqual((token.access_token, token.refresh_token), ("a", "r"))

    def test_context_validation_and_language(self):
        auth = ClientCredentialsAuthentication("c", "s")
        with self.assertRaises(ValueError):
            ApiContext("", "1", auth)
        with self.assertRaises(ValueError):
            ApiContext("a", "", auth)
        with self.assertRaises(ValueError):
            ApiContext("a", "1", None)
        ctx = ApiContext("a", "1", auth, transport=FakeTransport())
        for lang, header in ((E.Language.Sk, "sk-SK"), (E.Language.De, "de-DE"), (E.Language.En, "en-US")):
            ctx.set_language(lang)
            self.assertEqual(ctx.headers["Accept-Language"], header)

    def test_token_claims(self):
        payload = base64.urlsafe_b64encode(json.dumps({"agenda_id": "42"}).encode()).decode().rstrip("=")

        class JwtTransport(FakeTransport):
            def send(self, method, url, **kw):
                return HttpResponse(200, json.dumps({"access_token": f"h.{payload}.s", "expires_in": 3600}).encode())

        ctx = ApiContext("a", "1", ClientCredentialsAuthentication("c", "s"), transport=JwtTransport())
        self.assertEqual(ctx.token_claims, {"agenda_id": "42"})

        class BadJwt(FakeTransport):
            def send(self, method, url, **kw):
                return HttpResponse(200, b'{"access_token":"neni-jwt","expires_in":3600}')

        ctx = ApiContext("a", "1", ClientCredentialsAuthentication("c", "s"), transport=BadJwt())
        self.assertEqual(ctx.token_claims, {})

    def test_configuration(self):
        with self.assertRaises(ValueError):
            DokladConfiguration("")
        with self.assertRaises(ValueError):
            DokladConfiguration("ftp://x")
        cfg = DokladConfiguration("https://api.example.cz/v3/", "https://id.example.cz")
        self.assertEqual(cfg.api_url, "https://api.example.cz/v3")
        self.assertEqual(cfg.legacy_token_url, "https://id.example.cz/server/connect/token")
        self.assertIn("api.example.cz", repr(cfg))

    def test_load_dotenv_variants(self):
        self.assertFalse(load_dotenv("/neexistujici/.env"))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ".env"
            p.write_text("export IDOKLAD_TEST_A='jedna'\nbez_rovnitka\nIDOKLAD_TEST_B=dve\n")
            os.environ["IDOKLAD_TEST_B"] = "puvodni"
            try:
                self.assertTrue(load_dotenv(p))
                self.assertEqual(os.environ["IDOKLAD_TEST_A"], "jedna")
                self.assertEqual(os.environ["IDOKLAD_TEST_B"], "puvodni")  # nepřepisuje
                load_dotenv(p, override=True)
                self.assertEqual(os.environ["IDOKLAD_TEST_B"], "dve")
            finally:
                os.environ.pop("IDOKLAD_TEST_A", None)
                os.environ.pop("IDOKLAD_TEST_B", None)

    def test_api_misc(self):
        api, _ = make_api()
        with self.assertRaises(AttributeError):
            api.neexistujici_client  # noqa: B018
        self.assertIn("contact_client", dir(api))
        self.assertIs(api.set_language(E.Language.Cz), api)

    def test_exception_texts(self):
        self.assertIsNone(status_hint(None))
        self.assertIsNone(status_hint(418))
        self.assertIn("podporu", status_hint(599))
        self.assertEqual(str(IdokladSdkException(message="vlastní")), "vlastní")
        self.assertIn("nedostupný", str(IdokladUnavailableException()))
        exc = IdokladValidationException({"Name": M.PropertyValidationResult("Name", ["chybí"])}) \
            if hasattr(M, "PropertyValidationResult") else IdokladValidationException("x")
        self.assertTrue(str(exc))


# =============================================================================== serializace modelů
class SerializationTests(unittest.TestCase):
    def test_datetimes(self):
        utc = dt.datetime(2026, 1, 2, 3, 4, 5, 678000, tzinfo=dt.timezone(dt.timedelta(hours=1)))
        self.assertEqual(format_datetime(utc), "2026-01-02T02:04:05.678")
        self.assertEqual(format_datetime(dt.date(2026, 1, 2)), "2026-01-02T00:00:00.000")
        self.assertEqual(parse_datetime("2026-01-02T03:04:05Z"), dt.datetime(2026, 1, 2, 3, 4, 5))
        self.assertEqual(parse_datetime("2026-01-02T03:04:05+02:00"), dt.datetime(2026, 1, 2, 1, 4, 5))
        self.assertEqual(parse_datetime("2026-01-02T03:04:05.1234567"), dt.datetime(2026, 1, 2, 3, 4, 5, 123456))
        self.assertEqual(parse_datetime("2026-01-02"), dt.datetime(2026, 1, 2))
        self.assertIsNone(parse_datetime("0001-01-01T00:00:00"))
        self.assertEqual(parse_datetime("neni datum"), "neni datum")

    def test_values(self):
        self.assertEqual(to_json_value([b"ab", {"x": E.VatRateType.Basic}, {1, 2}.__class__([1])]),
                         [base64.b64encode(b"ab").decode(), {"x": E.VatRateType.Basic.value}, [1]])
        self.assertEqual(to_json_value(NullableProperty(None)), None)
        self.assertEqual(from_json_value("bytes", base64.b64encode(b"x").decode()), b"x")
        self.assertEqual(from_json_value("decimal", 1.5), Decimal("1.5"))
        self.assertEqual(from_json_value("enum:VatRateType", 999), 999)  # neznámá hodnota zůstane číslem
        self.assertEqual(from_json_value("list:int", [1, 2]), [1, 2])
        self.assertEqual(from_json_value("any", {"a": 1}), {"a": 1})

    def test_nullable_property(self):
        a = NullableProperty(5)
        self.assertTrue(a.is_set)
        self.assertEqual(a, NullableProperty(5))
        self.assertEqual(a, 5)
        self.assertEqual(hash(a), hash(5))
        self.assertIn("5", repr(a))

    def test_convert_nested(self):
        default = M.ReceivedInvoiceDefaultGetModel.from_dict({
            "Items": [{"Name": "a", "Amount": 1, "UnitPrice": 5}], "PartnerAddress": {"NickName": "X"}})
        post = default.convert(M.ReceivedInvoicePostModel)
        self.assertIsInstance(post.items[0], M.ReceivedInvoiceItemPostModel)
        self.assertEqual(post.items[0].name, "a")

    def test_from_dict_roundtrip_with_patch(self):
        m = M.ContactPatchModel(id=1, company_name="Firma", email=NullableProperty(None)) \
            if "Email" in M.ContactPatchModel.json_fields() else M.ContactPatchModel(id=1, company_name="Firma")
        d = m.to_dict(patch=True)
        self.assertEqual(d["Id"], 1)
        self.assertEqual(d["CompanyName"], "Firma")


if __name__ == "__main__":
    unittest.main()
