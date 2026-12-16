"""Živý READ-ONLY test proti iDoklad API – nic nezapisuje.

    python3 examples/smoke_test.py              # .env se hledá v aktuální a nadřazených složkách
    python3 examples/smoke_test.py cesta/.env
"""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from idoklad import DokladApi  # noqa: E402
from idoklad.enums import Language  # noqa: E402


def main() -> None:
    env_file = sys.argv[1] if len(sys.argv) > 1 else ".env"
    api = DokladApi.from_env(env_file, app_name="idoklad-smoke-test", app_version="0.2.0")
    api.set_language(Language.Cz)
    auth = api.api_context.authentication
    print(f"token endpoint: {auth.token_url()}")
    api.api_context.get_token()
    print("token OK")

    agenda = api.account_client.agendas.current().get()
    print(f"agenda: {agenda.id}")

    page = (api.received_invoice_client.list()
            .filter(lambda f: f.date_of_issue.is_greater_than_or_equal(datetime(2025, 1, 1)))
            .sort(lambda s: s.date_of_issue.desc())
            .page_size(5)
            .get())
    print(f"přijaté faktury od 2025: {page.total_items} (stránek {page.total_pages})")
    for inv in page.items:
        nick = inv.partner_address.nick_name if inv.partner_address else "?"
        print(f"  {inv.id:>8}  {inv.document_number:<12} {inv.date_of_issue:%Y-%m-%d}  {nick}  {inv.prices.total_with_vat if inv.prices else ''}")

    if page.items:
        first = page.items[0]
        detail = api.received_invoice_client.detail(first.id).include(lambda e: e.partner).get()
        print(f"detail {detail.id}: {len(detail.items or [])} položek, partner={getattr(detail.partner, 'company_name', None)}")
        attachments = api.attachment_client.get_for_document(first.id, "ReceivedInvoice")
        print(f"přílohy: {len(attachments)}")

    found = api.received_invoice_client.list().filter(lambda f: f.nick_name.contains("a")).page_size(1).get()
    print(f"filtr NickName obsahuje 'a': {found.total_items}")

    contacts = api.contact_client.list().select("Id", "CompanyName").page_size(3).get()
    print(f"kontakty: {contacts.total_items}; první: {[c.company_name for c in contacts.items]}")
    currencies = api.currency_client.list().page_size(200).get()
    print(f"měny: {currencies.total_items}")
    print(f"default přijaté faktury: měna {api.received_invoice_client.default().currency_id}")
    print("OK – vše jen čteno.")


if __name__ == "__main__":
    main()
