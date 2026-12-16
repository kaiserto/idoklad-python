# Pravidla projektu – knihovna `idoklad` (iDoklad API v3 pro Python)

Veřejná knihovna (MIT) na https://github.com/kaiserto/idoklad-python. Fluent API, dataclass modely s validací,
výjimka hned při chybě. Komentáře, docstringy, hlášky a commity jsou **česky**.

## Příkazy

Spouštěj z kořene workspace `idoklad-agent/` (sdílené `.venv`, knihovna nainstalovaná jako editovatelná):

```bash
.venv/bin/python -m unittest discover -s idoklad-python/tests          # všechny testy (offline)
.venv/bin/python -m unittest tests.test_api_routes -v                  # z idoklad-python/: jen trasy
.venv/bin/python -m coverage run --source=idoklad-python/idoklad -m unittest discover -s idoklad-python/tests
.venv/bin/python -m coverage report --omit="*/models/*,*/enums.py,*/requests/filters.py,*/requests/sorts.py,*/requests/expands.py,*/requests/registry.py"
python3 tools/generate_from_sdk.py /cesta/k/IdokladSdk                 # přegenerování (viz níže)
```

Ověření proti živému API: `examples/smoke_test.py` – jen na výslovnou žádost (spotřebovává měsíční limit volání).

## Struktura

```
idoklad/
  api.py              DokladApi (klienti přes __getattr__ podle _CLIENTS), DokladApiBuilder, from_env
  context.py          ApiContext: URL, jazyk, max_retries, SDK_VERSION (= __version__)
  authentication.py   client credentials (token endpoint s i bez application_id), české hlášky přihlášení
  transport.py        UrllibTransport + HttpResponse – jediné místo se sítí (stdlib urllib)
  clients/
    base.py           BaseClient: _get/_post/_patch/_put/_delete/_put_file/_default/_*_batch, opakování 429/5xx
    documents.py      doklady (vydané/přijaté faktury, dobropisy, platby, …)
    other.py          kontakty, číselníky, přílohy, účet/agendy, reporty, …
    raw.py            RawClient – obecné volání libovolného endpointu (api.raw)
  requests/core.py    BaseList / BaseDetail (filter, sort, page_size, select, include, get, iterate)
  requests/modifiers/ filtry, řazení, select, expand (ručně psané jádro)
  exceptions.py       hierarchie výjimek + STATUS_HINTS_CS (české nápovědy k HTTP stavům)
  validation.py       validátory modelů (Required, StringLength, Range, IČO, IBAN, …)
  models/base.py      IdokladModel: from_dict, to_dict, convert, validate, NullableProperty, MODELS
  config.py           load_dotenv, find_dotenv (.env v aktuální nebo nadřazené složce)
tests/                test_client.py, test_api_routes.py, test_internals.py
tools/generate_from_sdk.py
examples/smoke_test.py
```

### Generovaný kód – NEUPRAVOVAT RUČNĚ

`idoklad/enums.py`, `idoklad/models/*.py` (kromě `models/base.py`), `idoklad/requests/{filters,sorts,expands,registry}.py`
jsou vygenerované z C# SDK (Solitea/IdokladSdk) skriptem `tools/generate_from_sdk.py`; hlavička souboru to uvádí.
Oprava se dělá v generátoru a pak se kód přegeneruje (`git clone --depth 1 https://github.com/Solitea/IdokladSdk.git`).
Ručně psané jsou klienti, `requests/core.py`, `requests/modifiers/`, `models/base.py`, `validation.py` a jádro.

## Zvyklosti v kódu

- **Python ≥ 3.8, jen standardní knihovna** – žádné runtime závislosti (`dependencies = []`). Žádné `match`,
  `X | Y`, `list[int]` mimo anotace, `dict | dict` apod. Typy přes `typing` (`Optional`, `List`, `Dict`);
  v modulech s anotacemi `from __future__ import annotations`. Syntaxi ověř na 3.8 (pyenv 3.8.20 ve `.venv`).
- **Klienti zrcadlí C# SDK** (`PostAsync` → `post`, `Detail(id)` → `detail(id)`, `List()` → `list()`).
  Přetížené C# metody = jedna metoda s volitelnými parametry; batch varianty berou seznam.
  Metoda klienta je jednořádková nad `BaseClient`, typ výsledku se předává řetězcem:
  ```python
  def copy(self, id: int) -> Any:
      return self._get(f"{self.resource_url}/{id}/Copy", "model:IssuedInvoiceCopyGetModel")
  def post(self, model: Any) -> Any:
      return self._post(self.resource_url, model, "model:XGetModel", M("XPostModel"))
  ```
  Specifikace typu (`parse_data` v `clients/base.py`): `"bool"`, `"str"`, `"any"`, `"model:<Název>"`,
  `"list:model:<Název>"`, `"page:model:<Název>"`.
  Modely se dohledávají podle jména přes `MODELS` / `M("…")`, ne importem třídy.
- Model předaný do `_post/_patch/_put` se automaticky převede (`convert`) na cílový Post/Patch model a **zvaliduje**
  (chyba → `IdokladValidationException`). Klienti musí přijímat i obyčejný `dict` – pro přístup k polím
  modelu nebo dictu používej `_field(obj, attr, json_name)` z `clients/documents.py`.
- **Rozšíření oproti C# SDK** (např. `upload_file`, `api.raw`, `find_dotenv`) označ v docstringu „Rozšíření: …“.
  Odchylku od chování SDK okomentuj (`# pozn.: C# SDK zde …`).
- Nový klient: třída v `clients/documents.py` nebo `clients/other.py`, export v `clients/__init__.py`,
  záznam v `_CLIENTS` v `api.py` (název `<něco>_client`).
- Chyby API → výjimky z `exceptions.py` podle HTTP stavu; uživatelské texty česky (`STATUS_HINTS_CS`,
  `_AUTH_HINTS_CS`). Validátory přijímají `error_message`.
- Filtry: textové hodnoty se posílají jako `~op:base64~`, složené `((a)~and~(b))`; řazení `Name~Asc|Name~Desc`.
- Síť jen přes transport (injektovatelný v `build(transport=…, sleep=…)`), takže vše jde testovat bez sítě.

## Testy

- `unittest`, bez sítě: `FakeTransport` + `make_api()` + `ok()/fail()` v `tests/test_client.py`
  (token endpoint obsluhuje sám). Transport proti lokálnímu `http.server` je v `test_internals.py`.
- `tests/test_api_routes.py`: tabulka `ROUTES` (volání, HTTP metoda, cesta, query, batch) pro **každou veřejnou
  metodu každého klienta**; `test_every_client_is_covered` selže, když klient v tabulce chybí.
  Novou metodu klienta vždy doplň do `ROUTES`.
- Pokrytí ručně psaného kódu držet nad 80 % (aktuálně ~97 %).
- Testovací data jen smyšlená (IČO s platným kontrolním součtem, ukázkové IBANy) – žádné skutečné údaje.

## Pravidla repozitáře

- Repozitář je **veřejný**: nikdy do něj nedávat `.env`, přístupové údaje, ani osobní/agendové údaje uživatele
  (jméno, adresa, vlastní IČO/DIČ, skutečná čísla faktur, data dodavatelů). `.env` leží v kořeni workspace mimo repo.
- README ani jiná dokumentace pro uživatele **nezmiňuje C# SDK** (port, poděkování apod.). V kódu a v tomto
  souboru je zmínka v pořádku – SDK je zdroj pravdy pro generátor.
- Verze: `version` v `pyproject.toml` a `SDK_VERSION` v `idoklad/context.py` měnit společně; vydání = anotovaný
  tag `vX.Y.Z`. Helpery (`../idoklad-helpers`) se na knihovnu odkazují přes tag v jejich `pyproject.toml`.
- Commit, push a tagy jen na výslovnou žádost uživatele. Commit zprávy česky.
- **Žádné zmínky o AI agentech a asistentech** (jejich názvy, trailery `Co-Authored-By: …`, „Generated with …“)
  – v commitech, PR, tazích, kódu, komentářích, README ani jinde.
  Jediná výjimka: soubor `CLAUDE.md` v kořeni, který obsahuje jen `@AGENTS.md` (načtení těchto pravidel);
  pravidla se píší výhradně sem do `AGENTS.md`.
- Volání živého iDoklad API šetřit (měsíční limit tarifu, 200 volání/min). Zápisy do skutečné agendy
  (vytvoření/smazání dokladů, kontaktů, plateb) jen se souhlasem uživatele.

## Workspace

```
idoklad-agent/
├── .env               přístupové údaje (IDOKLAD_CLIENT_ID, IDOKLAD_CLIENT_SECRET, volitelně IDOKLAD_APPLICATION_ID)
├── .venv/             společné prostředí (dev-setup.sh)
├── idoklad-python/    tato knihovna (veřejné repo)
└── idoklad-helpers/   helpery nad knihovnou – vkládání přijatých faktur (soukromé repo)
```
Změna knihovny se v helperech projeví hned (editovatelná instalace); po změně API knihovny spusť i testy helperů.
