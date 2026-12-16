"""Modely skupiny email – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register
from .base_models import ValidatableModel


@register
@dataclass
class EmailSettings(ValidatableModel):
    document_id: int = model_field('DocumentId', 'int', 0, validators=(V.RequiredNonDefault(),))
    email_body: Optional[str] = model_field('EmailBody', 'str', None)
    email_subject: Optional[str] = model_field('EmailSubject', 'str', None)
    other_recipients: Optional[List[str]] = model_field('OtherRecipients', 'list:str', default_factory=list, validators=(V.CollectionRange(0, 5), V.EmailCollection(error_message='OtherRecipients have to contain valid email adresses.'),))
    report_language: Optional[Union[E.Language, int]] = model_field('ReportLanguage', 'enum:Language', None)
    send_attachment: bool = model_field('SendAttachment', 'bool', True)


@register
@dataclass
class CreditNoteEmailSettings(EmailSettings):
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))
    send_type: Optional[Union[E.SendType, int]] = model_field('Method', 'enum:SendType', None)


@register
@dataclass
class EmailSendResult(IdokladModel):
    not_sent: Optional[List[str]] = model_field('NotSent', 'list:str', default_factory=list)
    sent: Optional[List[str]] = model_field('Sent', 'list:str', default_factory=list)


@register
@dataclass
class IssuedInvoiceEmailSettings(EmailSettings):
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))
    send_type: Optional[Union[E.SendType, int]] = model_field('Method', 'enum:SendType', None)


@register
@dataclass
class IssuedTaxDocumentEmailSettings(EmailSettings):
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))


@register
@dataclass
class ProformaInvoiceEmailSettings(EmailSettings):
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))
    send_type: Optional[Union[E.SendType, int]] = model_field('Method', 'enum:SendType', None)


@register
@dataclass
class ReceivedInvoiceEmailSettings(EmailSettings):
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))


@register
@dataclass
class RemindersEmailSettings(EmailSettings):
    document_type: Union[E.RemindersDocumentType, int] = model_field('DocumentType', 'enum:RemindersDocumentType', E.RemindersDocumentType.IssuedInvoice)
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))
    send_attachment: bool = model_field('SendAttachment', 'bool', False)


@register
@dataclass
class SalesOrderEmailSettings(EmailSettings):
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))


@register
@dataclass
class SalesReceiptEmailSettings(EmailSettings):
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False, validators=(V.Required(),))
    send_to_partner: bool = model_field('SendToPartner', 'bool', False, validators=(V.Required(),))
    send_to_self: bool = model_field('SendToSelf', 'bool', False, validators=(V.Required(),))
    send_type: Optional[Union[E.SendType, int]] = model_field('Method', 'enum:SendType', None)
    send_attachment: bool = model_field('SendAttachment', 'bool', False)


__all__ = ['EmailSettings', 'CreditNoteEmailSettings', 'EmailSendResult', 'IssuedInvoiceEmailSettings', 'IssuedTaxDocumentEmailSettings', 'ProformaInvoiceEmailSettings', 'ReceivedInvoiceEmailSettings', 'RemindersEmailSettings', 'SalesOrderEmailSettings', 'SalesReceiptEmailSettings']
