"""Modely skupiny e_document – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class EInvoicePreviewResult(IdokladModel):
    html: Optional[str] = model_field('Html', 'str', None)


@register
@dataclass
class EInvoiceSendModel(ValidatableModel):
    attachment_ids: Optional[List[int]] = model_field('AttachmentIds', 'list:int', default_factory=list)
    delivery_mode: Union[E.EInvoiceDeliveryMode, int] = model_field('DeliveryMode', 'enum:EInvoiceDeliveryMode', E.EInvoiceDeliveryMode.DigitalPostman, validators=(V.Range(0, 1),))
    document_id: int = model_field('DocumentId', 'int', 0, validators=(V.RequiredNonDefault(),))
    email_body: Optional[str] = model_field('EmailBody', 'str', None)
    email_subject: Optional[str] = model_field('EmailSubject', 'str', None)
    method: Optional[Union[E.EInvoiceSendMethod, int]] = model_field('Method', 'enum:EInvoiceSendMethod', None, validators=(V.Range(0, 1),))
    other_recipients: Optional[List[str]] = model_field('OtherRecipients', 'list:str', default_factory=list, validators=(V.CollectionRange(0, 5), V.EmailCollection(),))
    send_to_accountant: bool = model_field('SendToAccountant', 'bool', False)
    send_to_partner: bool = model_field('SendToPartner', 'bool', False)
    send_to_self: bool = model_field('SendToSelf', 'bool', False)
    send_attachments: Optional[bool] = model_field('SendAttachments', 'bool', None)
    send_document_pdf: Optional[bool] = model_field('SendDocumentPdf', 'bool', None)


@register
@dataclass
class EInvoiceSendResult(IdokladModel):
    is_success: bool = model_field('IsSuccess', 'bool', False)
    message: Optional[str] = model_field('Message', 'str', None)


__all__ = ['EInvoicePreviewResult', 'EInvoiceSendModel', 'EInvoiceSendResult']
