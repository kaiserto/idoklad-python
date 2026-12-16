# idoklad – Python knihovna pro iDoklad API v3

- Python ≥ 3.8, **bez externích závislostí** (jen standardní knihovna)
- klienti pro všechny endpointy API, typované modely, enumy, filtry a validace
- fluent API: `api.contact_client.list().filter(...).sort(...).page_size(100).get()`
- metody vracejí rovnou data, při chybě vyhodí výjimku (s českým vysvětlením)

Dokumentace iDoklad API: [česky](https://api.idoklad.cz/Help/v3/cs/) · [anglicky](https://api.idoklad.cz/Help/v3/en/)

**iDoklad** je online fakturace a účetnictví od Seyfor (dříve Solitea) – [idoklad.cz](https://www.idoklad.cz/) · [idoklad.sk](https://www.idoklad.sk/)

---

## Obsah

1. [Instalace](#1-instalace)
2. [Přihlášení](#2-přihlášení)
3. [Rychlý start](#3-rychlý-start)
4. [Seznamy: filtrování, řazení, stránkování](#4-seznamy-filtrování-řazení-stránkování)
5. [Detail: include a select](#5-detail-include-a-select)
6. [Zakládání, úpravy, mazání](#6-zakládání-úpravy-mazání)
7. [Hromadné operace (batch)](#7-hromadné-operace-batch)
8. [Přílohy](#8-přílohy)
9. [PDF, e-maily a další klienti](#9-pdf-e-maily-a-další-klienti)
10. [Obecné volání libovolného endpointu](#10-obecné-volání-libovolného-endpointu)
11. [Chyby a výjimky](#11-chyby-a-výjimky)
12. [Limity API a opakování požadavků](#12-limity-api-a-opakování-požadavků)
13. [Nastavení, logování, vlastní transport](#13-nastavení-logování-vlastní-transport)
14. [Datové typy](#14-datové-typy)
15. [Přehled klientů](#15-přehled-klientů)
16. [Struktura projektu a testy](#16-struktura-projektu-a-testy)

---

## 1. Instalace

Z GitHubu (konkrétní verze podle tagu):

```bash
pip install "git+https://github.com/kaiserto/idoklad-python.git@v0.2.0"
```

nebo jako závislost v `pyproject.toml` jiného projektu:

```toml
dependencies = ["idoklad @ git+https://github.com/kaiserto/idoklad-python.git@v0.2.0"]
```

Pro vývoj knihovny (editovatelná instalace – změny v kódu se projeví hned):

```bash
git clone https://github.com/kaiserto/idoklad-python.git
pip install -e "./idoklad-python[dev]"
```

## 2. Přihlášení

iDoklad používá OAuth2. Knihovna podporuje **client credentials flow** – přihlášení pod vlastním účtem, vhodné pro
skripty a server-to-server integrace.

| Údaj | Kde ho získat | Povinné |
|---|---|---|
| Client ID, Client Secret | iDoklad → Nastavení → Aplikace → záložka **API** | ano |
| Application ID | registrace aplikace na [Developer portálu](https://developer.idoklad.cz) | viz níže |

**Application ID:** podle dokumentace je od 17. 9. 2024 pro client credentials vyžadováno. Knihovna podporuje obě cesty:

- s `application_id` → token endpoint `https://identity.idoklad.cz/server/v2/connect/token`,
- bez něj → starší `https://identity.idoklad.cz/server/connect/token`, který zatím funguje i bez Application ID.

Pro dlouhodobý provoz doporučujeme aplikaci zaregistrovat a Application ID doplnit – kód se tím nemění.

### Z `.env` (doporučeno)

Zkopíruj `.env.example` do `.env` a vyplň (soubor se hledá v aktuální složce a pak v nadřazených):

```ini
IDOKLAD_CLIENT_ID=...
IDOKLAD_CLIENT_SECRET=...
# volitelné
IDOKLAD_APPLICATION_ID=
IDOKLAD_SCOPE=idoklad_api
IDOKLAD_API_URL=https://api.idoklad.cz/v3
IDOKLAD_IDENTITY_URL=https://identity.idoklad.cz/
```

```python
from idoklad import DokladApi

api = DokladApi.from_env()   # načte .env (pokud existuje) a proměnné prostředí
api = DokladApi.from_env("/cesta/k/.env")
```

`.env` je v `.gitignore` – nikdy ho necommituj. Hodnoty, které už jsou v prostředí, se z `.env` nepřepisují.

### Builderem

```python
from idoklad import DokladApiBuilder

api = (DokladApiBuilder("MojeAplikace", "1.0.0")        # X-App, X-App-Version hlavičky
       .add_client_credentials_authentication(client_id, client_secret, application_id=None)
       .build())
```

Token se získá při prvním požadavku, drží se v paměti a obnoví se minutu před vypršením (a také po HTTP 401).
Jedna instance `DokladApi` slouží pro všechny endpointy – klienti se vytvářejí líně a sdílejí token.

> **Nepodporováno:** authorization code flow (přihlášení cizího uživatele přes přihlašovací okno iDokladu)
> a PIN flow (EET zařízení); v případě potřeby je lze doplnit.

## 3. Rychlý start

```python
from idoklad import DokladApi

api = DokladApi.from_env()

# detail vystavené faktury
invoice = api.issued_invoice_client.detail(123456).get()
print(invoice.document_number, invoice.prices.total_with_vat)

# seznam kontaktů (první stránka, 20 záznamů)
page = api.contact_client.list().get()
print(page.total_items, [c.company_name for c in page.items])
```

Metody vracejí rovnou data, nebo při chybě vyhodí výjimku (viz [Chyby](#11-chyby-a-výjimky)).

## 4. Seznamy: filtrování, řazení, stránkování

```python
from datetime import datetime, timedelta

page = (api.contact_client.list()
        .filter(lambda f: f.company_name.contains("company"))
        .filter(lambda f: f.date_last_change.is_greater_than(datetime.utcnow() - timedelta(minutes=10)))
        .sort(lambda s: s.id.asc())
        .page_size(100)
        .page(1)
        .get())

page.items          # list modelů (např. ContactListGetModel)
page.total_items    # celkový počet záznamů
page.total_pages
```

Filtrovat a řadit lze jen podle vlastností, které podporuje server – závisí na typu entity (např. `ReceivedInvoiceFilter`
v [idoklad/requests/filters.py](idoklad/requests/filters.py)). Neexistující vlastnost vyhodí `AttributeError` už na
straně klienta.

### Operátory filtru

| Python | API | Typy | Poznámka |
|---|---|---|---|
| `f.x.is_equal(v)` | `eq` | všechny | text se kóduje do base64 |
| `f.x.is_not_equal(v)` | `!eq` | všechny | |
| `f.x.is_greater_than(v)` | `gt` | čísla, datum | |
| `f.x.is_greater_than_or_equal(v)` | `gte` | čísla, datum | |
| `f.x.is_lower_than(v)` | `lt` | čísla, datum | |
| `f.x.is_lower_than_or_equal(v)` | `lte` | čísla, datum | |
| `f.x.contains(v)` | `ct` | text, Id | u Id lze předat seznam: `f.id.contains([1, 2, 3])` |
| `f.x.not_contains(v)` | `!ct` | text | |
| `f.company_name.semantic_search(v)` | `ss` | text | sémantické hledání (jen některé vlastnosti, např. název firmy) |
| `f.tag_ids.contains([854, 855])` | `ct` | štítky | entita musí mít **všechny** uvedené štítky |

### Kombinace podmínek

```python
# více volání .filter() = AND
api.received_invoice_client.list().filter(lambda f: f.date_of_issue.is_greater_than_or_equal(datetime(2026, 1, 1))) \
                                  .filter(lambda f: f.payment_status.is_equal(E.PaymentStatus.Unpaid))

# OR / AND v jednom výrazu – operátory | a & (Python `and` / `or` nelze použít)
api.received_invoice_client.list().filter(
    lambda f: (f.nick_name.contains("ČEZ") | f.nick_name.contains("innogy")) & f.currency_id.is_equal(1))
```

### Řazení a stránkování

```python
.sort(lambda s: s.date_of_issue.desc(), lambda s: s.id.asc())   # více klíčů
.page_size(200)   # výchozí 20, maximum 200
.page(3)          # číslováno od 1
```

### Všechny stránky

`iterate()` projde všechny stránky (výchozí velikost stránky 200 = co nejméně volání).

```python
for contact in api.contact_client.list().filter(lambda f: f.company_name.contains("s.r.o.")).iterate():
    ...
```

### Jen vybrané sloupce (`select`)

Méně dat = rychlejší odpověď. Vnořené vlastnosti se oddělují tečkou.

```python
page = api.received_invoice_client.list().select("Id", "DocumentNumber", "PartnerAddress.NickName").get()
```

## 5. Detail: include a select

`include` přidá do odpovědi navázané entity – ušetří samostatná volání. Funguje **jen u detailu** (u seznamů API vrací 400).

```python
contact = (api.contact_client.detail(contact_id)
           .include(lambda c: c.bank, lambda c: c.country.currency)   # nebo řetězci: "Bank", "Country.Currency"
           .get())

print(contact.bank.name if contact.bank else "",
      contact.country.currency.name if contact.country and contact.country.currency else "")

invoice = api.received_invoice_client.detail(42).include("Partner", "Items.PriceListItem").select("Id", "Items").get()
```

`select(...)` omezí odpověď jen na vybrané vlastnosti.

## 6. Zakládání, úpravy, mazání

### Založení – přes výchozí model

`default()` vrátí model předvyplněný podle nastavení agendy (číselná řada, další číslo dokladu, měna, platební metoda,
datumy…). Doplníš jen to, co chybí, a pošleš `post()`.

```python
from decimal import Decimal
from idoklad import models as M, enums as E

model = api.received_invoice_client.default()            # ReceivedInvoiceDefaultGetModel
model.partner_id = 10
model.description = "Služby za 12/2026"
model.received_document_number = "2026-0815"            # číslo dokladu dodavatele
model.items = [M.ReceivedInvoiceItemPostModel(
    name="Služby", amount=Decimal(1), unit_price=Decimal(1210),
    price_type=E.PriceType.WithVat, vat_rate_type=E.VatRateType.Basic)]

created = api.received_invoice_client.post(model)        # -> ReceivedInvoiceGetModel
print(created.id, created.document_number)
```

`post()` přijme Default model i Post model (převod dělá knihovna sama). Před odesláním se model
**validuje** (povinná pole, délky, rozsahy, IČO, DIČ, IBAN, e-maily…). Nevalidní model se
neodešle a vyhodí `IdokladValidationException`:

```python
result = model.validate()
if not result.is_valid:
    for name, prop in result.invalid_properties.items():
        print(name, prop.errors)        # např. Items[0].Name ['The Name field is required.']
```

### Úprava – PATCH

Posílají se **jen vyplněné** vlastnosti (ostatní zůstanou beze změny). Explicitní `null` přes `NullableProperty`.

```python
from idoklad.models.base import NullableProperty

api.received_invoice_client.update(M.ReceivedInvoicePatchModel(id=created.id, note="Zaplaceno kartou"))
api.received_invoice_client.update(M.ReceivedInvoicePatchModel(id=created.id, date_of_issue=NullableProperty(None)))
```

### Kopie a mazání

```python
copy = api.received_invoice_client.copy(created.id)      # Default model podle existujícího dokladu
api.received_invoice_client.delete(created.id)           # -> True
api.price_list_item_client.delete(5, delete_if_referenced=False)
```

## 7. Hromadné operace (batch)

Některé klienti přijmou místo jednoho modelu seznam (1–50 položek) – odešle se jediný požadavek.

```python
items = [M.PriceListItemPostModel(name=f"Položka {i}", ...) for i in range(10)]
created = api.price_list_item_client.post(items)          # -> list modelů
api.price_list_item_client.delete([1, 2, 3])

# označení dokladů jako exportovaných
api.batch_client.update([M.UpdateExportedModel(id=1, entity_type=E.ExportableEntityType.IssuedInvoice,
                                               exported=E.ExportedState.Exported)])
```

Pokud část položek selže, vyhodí se `IdokladSdkException` s `api_batch_result` (výsledky jednotlivých položek).

## 8. Přílohy

Limity API: **max. 5 MB na soubor, max. 5 příloh na doklad**. Název souboru nesmí obsahovat `\ / " : ? * < > |`.

```python
# nahrání ze souboru
api.attachment_client.upload_file(invoice_id, E.AttachmentDocumentType.ReceivedInvoice, "faktura.pdf")

# nahrání z paměti
api.attachment_client.upload(M.AttachmentUploadModel(
    document_id=invoice_id, document_type=E.AttachmentDocumentType.ReceivedInvoice,
    file_name="faktura.pdf", file_bytes=pdf_bytes))

# stažení všech příloh dokladu (file_bytes jsou bajty)
for a in api.attachment_client.get_for_document(invoice_id, E.AttachmentDocumentType.ReceivedInvoice):
    Path(a.file_name).write_bytes(a.file_bytes)

api.attachment_client.delete(attachment_id)
```

Pozn.: webové rozhraní iDokladu zobrazuje velikost v celých KB – soubor pod 1 KB ukáže jako „0 KB“.

## 9. PDF, e-maily a další klienti

```python
import base64

# PDF faktury (base64)
pdf = api.report_client.issued_invoice.detail(invoice_id).get(M.ExtendedReportOption(language=E.Language.Cz))
Path("faktura.pdf").write_bytes(base64.b64decode(pdf))

# odeslání faktury e-mailem partnerovi
api.mail_client.issued_invoice_email.send(M.IssuedInvoiceEmailSettings(document_id=invoice_id, send_to_partner=True))

# jazyk odpovědí API (texty chyb, číselníky)
api.set_language(E.Language.Cz)

# platby, banka, pokladna
api.document_payment_client.purchases.list().get()
api.bank_statement_client.list().get()

# číselníky
api.currency_client.list().page_size(200).get()
api.system_client.code_books().get()
```

Kompletní přehled je v [kapitole 15](#15-přehled-klientů).

## 10. Obecné volání libovolného endpointu

Hodí se pro endpointy, které knihovna ještě nemá, nebo pro rychlé pokusy. Chová se stejně jako
ostatní klienti (token, hlavičky, opakování, výjimky). Vrací obsah `Data` z odpovědi API.

```python
data = api.raw.get("ReceivedInvoices", {"pageSize": 5})                       # dict
page = api.raw.get("Contacts", {"pageSize": 5}, model=M.ContactListGetModel)  # Page s modely
contact = api.raw.get("Contacts/7", model=M.ContactGetModel)                  # model
api.raw.post("Tags", {"Name": "agent"})
api.raw.patch("Contacts", {"Id": 7, "Note": "VIP"})
api.raw.delete("Tags/5")
api.raw.put_file("Attachments/42/ReceivedInvoice", "f.pdf", pdf_bytes)
```

Cesta může být `Contacts`, `/v3/Contacts` i celá URL. Tělo může být `dict` nebo model (model se validuje).

## 11. Chyby a výjimky

Každá chyba API vyhodí výjimku. Zpráva obsahuje HTTP kód, zprávu z API a **české vysvětlení**:

```
HTTP 404: ReceivedInvoice with id 1 was not found. [záznam nebyl nalezen – špatné Id nebo neexistující endpoint]
```

```python
from idoklad import (IdokladSdkException, IdokladNotFoundException, IdokladBadRequestException,
                     IdokladValidationException, IdokladAuthenticationException, IdokladBaseException)

try:
    api.contact_client.detail(1).get()
except IdokladNotFoundException:
    ...
except IdokladValidationException as e:        # model neprošel validací (nic se neodeslalo)
    print(e.invalid_properties)
except IdokladSdkException as e:               # API vrátilo chybu
    print(e.status_code, e.error_code, e.hint, e.api_result.message)
except IdokladBaseException:                   # cokoli z knihovny
    ...
```

### Hierarchie

```
IdokladBaseException
├── IdokladSdkException                API vrátilo neúspěch; .api_result, .status_code, .error_code, .hint
│   ├── IdokladBadRequestException       400
│   ├── IdokladPaymentRequiredException  402
│   ├── IdokladForbiddenException        403
│   ├── IdokladNotFoundException         404
│   ├── IdokladTooManyRequestsException  429
│   └── IdokladServerException           5xx
├── IdokladUnavailableException        503 – odstávka iDokladu
├── IdokladAuthorizationException      401
├── IdokladAuthenticationException     nepodařilo se získat token (s radou, co zkontrolovat)
├── IdokladTransportException          síťová chyba
└── IdokladValidationException         lokální validace modelu (zároveň ValueError)
```

### HTTP kódy

| Kód | Význam | Co dělat |
|---|---|---|
| 200 | OK | |
| 400 | špatný formát / validační chyba | detail je ve zprávě API |
| 401 | nepřihlášený uživatel | knihovna jednou obnoví token; pak zkontroluj Client ID / Secret |
| 402 | operace vyžaduje vyšší předplatné | |
| 403 | přístup odepřen | přihlas se do webového iDokladu a vyřeš přechod na nižší předplatné |
| 404 | záznam nenalezen | špatné Id nebo endpoint |
| 429 | překročen limit volání | knihovna čeká a opakuje (viz [Limity](#12-limity-api-a-opakování-požadavků)) |
| 500 | interní chyba iDokladu | pokud přetrvává, pošli podpoře iDokladu celý požadavek |
| 503 | odstávka | zkus později |

### Vlastní handler

Volá se po každé odpovědi, **před** vyhozením výjimky – hodí se pro jednotné logování nebo vlastní zpracování chyb.

```python
def handle(result):            # idoklad.ApiResult
    if result.status_code == 403:
        notify_admin("iDoklad: nutný ruční zásah ve webovém rozhraní")

api.api_context.api_result_handler = handle
api.api_context.api_batch_result_handler = lambda batch: ...
```

## 12. Limity API a opakování požadavků

| Tarif | Měsíční limit |
|---|---|
| Oblíbený | 7 500 požadavků (CZ agendy) |
| Prémiový | 75 000 požadavků |

Navíc platí **200 požadavků za minutu**; při překročení API vrací 429. Zbývající měsíční kvótu uvidíš v iDokladu →
Nastavení → Aplikace → API.

Knihovna automaticky:

- při **429** počká (podle `Retry-After`, jinak 1 s, 2 s, 4 s…) a požadavek zopakuje,
- při **502/503/504** opakuje jen bezpečné požadavky (GET, DELETE),
- při **401** jednou obnoví token.

Jak šetřit volání:

- `page_size(200)` a `iterate()` místo mnoha malých stránek,
- `select(...)` pro jen potřebné sloupce, `include(...)` místo dalších detailů,
- filtr na serveru (např. hledání dodavatele podle IČO) místo stahování všeho,
- `default()` místo samostatného dohledávání číselné řady a platební metody,
- dávky (batch) pro více záznamů najednou.

## 13. Nastavení, logování, vlastní transport

```python
api = (DokladApiBuilder("MojeAplikace", "1.0.0")
       .add_client_credentials_authentication(client_id, client_secret)
       .add_custom_api_urls("https://api.idoklad.cz", "https://identity.idoklad.cz/")   # např. testovací prostředí
       .build(timeout=30, max_retries=3, backoff=1.0))
```

### Logování

Knihovna loguje přes standardní `logging` pod jménem `idoklad` (každý požadavek na úrovni DEBUG, opakování na WARNING).
Tajné údaje ani token se nelogují.

```python
import logging
logging.basicConfig()
logging.getLogger("idoklad").setLevel(logging.DEBUG)
# DEBUG:idoklad:GET https://api.idoklad.cz/v3/Contacts?page=1&pageSize=20 -> 200 (182 ms)
```

### Vlastní transport

Transport je libovolný objekt s metodou `send(...)` vracející `HttpResponse` – lze tak
přidat proxy, vlastní logování nebo falešné odpovědi v testech.

```python
from idoklad.transport import UrllibTransport

class LoggingTransport(UrllibTransport):
    def send(self, method, url, *, headers, body=None, timeout=30.0):
        resp = super().send(method, url, headers=headers, body=body, timeout=timeout)
        print(method, url, resp.status)
        return resp

api = DokladApi.from_env(transport=LoggingTransport())
```

## 14. Datové typy

| API (JSON) | Python |
|---|---|
| desetinná čísla | `decimal.Decimal` (bez zaokrouhlovacích chyb) |
| datum a čas | `datetime` (prázdné datum `1753-01-01` → `None`) |
| enum | `IntEnum` s názvy podle API (`E.VatRateType.Basic`, `E.Language.Cz`; hodnota `None` → `None_`) |
| entita | dataclass model (`M.ContactGetModel`, …), vlastnosti v `snake_case` |
| neznámé pole z API | uloží se do `model.extra` (nic se neztratí) |

```python
c = M.ContactGetModel.from_dict({"Id": 1, "CompanyName": "Firma"})
c.to_dict()                  # zpět do JSON tvaru (názvy jako v API)
c.to_dict(patch=True)        # jen vyplněné vlastnosti
```

## 15. Přehled klientů

Všechny jsou dostupné jako `api.<název>`.

| Oblast | Klienti |
|---|---|
| Prodej | `issued_invoice_client`, `proforma_invoice_client`, `credit_note_client`, `issued_tax_document_client`, `sales_order_client`, `sales_receipt_client`, `recurring_invoice_client`, `issued_document_template_client`, `issued_document_payment_client` |
| Nákup | `received_invoice_client`, `received_receipt_client`, `received_documents_client`, `received_document_payments_client`, `inbox_client` |
| Platby | `document_payment_client` (`.purchases`, `.sales`), `bank_statement_client`, `cash_voucher_client`, `unpaired_document_client` |
| Adresář, ceník, sklad | `contact_client`, `price_list_item_client`, `stock_movement_client`, `tag_client` |
| Banka a pokladna | `bank_account_client`, `cash_register_client` |
| Dokumenty | `attachment_client`, `report_client` (PDF, obrázky), `mail_client`, `e_document_client`, `e_invoice_settings_client` |
| Účet | `account_client` (`.agendas`, `.users`, `.subscriptions`), `numeric_sequence_client`, `notification_client`, `webhook_client`, `log_client`, `statistics_client`, `batch_client` |
| EET / pokladní zařízení | `registered_sale_client`, `sales_office_client`, `sales_pos_equipment_client` |
| Číselníky | `bank_client`, `constant_symbol_client`, `country_client`, `currency_client`, `exchange_rate_client`, `measure_code_client`, `payment_option_client`, `vat_code_client`, `vat_rate_client`, `vat_reverse_charge_code_client`, `system_client` |
| Rozšíření | `raw` (obecné volání) |

## 16. Struktura projektu a testy

| Soubor | Obsah |
|---|---|
| `idoklad/api.py` | `DokladApi`, `DokladApiBuilder` |
| `idoklad/clients/` | klienti endpointů + `raw.py` (obecné volání) |
| `idoklad/requests/` | fluent List/Detail, filtry, řazení, include, select |
| `idoklad/models/` | dataclass modely – **generované** |
| `idoklad/enums.py` | enumy – **generované** |
| `idoklad/validation.py` | validační pravidla modelů |
| `idoklad/exceptions.py` | výjimky a české texty chyb |
| `idoklad/authentication.py`, `context.py`, `configuration.py` | přihlášení, sdílený kontext, URL |

Generované soubory se neupravují ručně.

Testy:

```bash
python3 -m unittest discover -s tests -v     # offline, bez sítě (falešný transport)
python3 examples/smoke_test.py               # živě proti iDokladu, pouze čtení
```

| Soubor | Co testuje |
|---|---|
| `tests/test_client.py` | přihlášení, seznamy, detail, zápis, přílohy, opakování, `api.raw`, české texty chyb |
| `tests/test_api_routes.py` | **každou veřejnou metodu každého klienta** (~300 volání) – HTTP metodu, cestu a query parametry |
| `tests/test_internals.py` | validátory, všechny filtry a řazení, transport proti lokálnímu HTTP serveru, chybové stavy, dávky, serializaci |

Pokrytí kódu (měřeno nástrojem [coverage](https://coverage.readthedocs.io/)):

```bash
pip install coverage
coverage run --source=idoklad -m unittest discover -s tests
coverage report
```

## Licence

[MIT](LICENSE)
