"""Modely skupiny inbox – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class AgendaInboxGetModel(IdokladModel):
    has_inbox: bool = model_field('HasInbox', 'bool', False)
    has_active_external_emails: bool = model_field('HasActiveExternalEmails', 'bool', False)
    inbox_email: Optional[str] = model_field('InboxEmail', 'str', None)
    has_unpaid_proforma_for_ai_credits: bool = model_field('HasUnpaidProformaForAiCredits', 'bool', False)


@register
@dataclass
class InboxAttachmentGetModel(IdokladModel):
    attachment_file_original_name: Optional[str] = model_field('AttachmentFileOriginalName', 'str', None)
    attachment_id: int = model_field('AttachmentId', 'int', 0)
    attachment_size: int = model_field('AttachmentSize', 'int', 0)
    storage_type: Union[E.AttachmentStorageType, int] = model_field('StorageType', 'enum:AttachmentStorageType', E.AttachmentStorageType.None_)
    storage_url: Optional[str] = model_field('StorageUrl', 'str', None)


@register
@dataclass
class InboxAttachmentListGetModel(IdokladModel):
    file_original_name: Optional[str] = model_field('FileOriginalName', 'str', None)
    id: int = model_field('Id', 'int', 0)
    is_unsupported: bool = model_field('IsUnsupported', 'bool', False)


@register
@dataclass
class InboxDetailGetModel(IdokladModel):
    ai_review_status: Union[E.InboxAttachmentAiReviewStatus, int] = model_field('AiReviewStatus', 'enum:InboxAttachmentAiReviewStatus', E.InboxAttachmentAiReviewStatus.NotReviewedByAi)
    attachment: Optional["InboxAttachmentGetModel"] = model_field('Attachment', 'model:InboxAttachmentGetModel', None)
    date_of_processing: Optional[Union[datetime, date]] = model_field('DateOfProcessing', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    inbox_request: Optional["InboxRequestDetailGetModel"] = model_field('InboxRequest', 'model:InboxRequestDetailGetModel', None)
    is_source_attachment: bool = model_field('IsSourceAttachment', 'bool', False)
    mined_data: Optional["InboxMinedDataGetModel"] = model_field('MinedData', 'model:InboxMinedDataGetModel', None)
    percentage_of_data_read: int = model_field('PercentageOfDataRead', 'int', 0)
    processed_document: Optional["InboxProcessedDocumentGetModel"] = model_field('ProcessedDocument', 'model:InboxProcessedDocumentGetModel', None)
    type: Union[E.InboxAttachmentType, int] = model_field('Type', 'enum:InboxAttachmentType', E.InboxAttachmentType.None_)
    status: Union[E.InboxAttachmentStatus, int] = model_field('Status', 'enum:InboxAttachmentStatus', E.InboxAttachmentStatus.InSeyforInboxProcessing)


@register
@dataclass
class InboxListGetModel(IdokladModel):
    ai_review_status: Union[E.InboxAttachmentAiReviewStatus, int] = model_field('AiReviewStatus', 'enum:InboxAttachmentAiReviewStatus', E.InboxAttachmentAiReviewStatus.NotReviewedByAi)
    attachment: Optional["InboxAttachmentListGetModel"] = model_field('Attachment', 'model:InboxAttachmentListGetModel', None)
    date_of_processing: Union[datetime, date] = model_field('DateOfProcessing', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    inbox_request: Optional["InboxRequestListGetModel"] = model_field('InboxRequest', 'model:InboxRequestListGetModel', None)
    percentage_of_read_data: int = model_field('PercentageOfReadData', 'int', 0)
    processed_document: Optional["InboxProcessedDocumentGetModel"] = model_field('ProcessedDocument', 'model:InboxProcessedDocumentGetModel', None)
    type: Union[E.InboxAttachmentType, int] = model_field('Type', 'enum:InboxAttachmentType', E.InboxAttachmentType.None_)
    status: Union[E.InboxAttachmentStatus, int] = model_field('Status', 'enum:InboxAttachmentStatus', E.InboxAttachmentStatus.InSeyforInboxProcessing)


@register
@dataclass
class InboxMinedDataGetModel(IdokladModel):
    document_data: Optional[str] = model_field('DocumentData', 'str', None)
    document_id: int = model_field('DocumentId', 'int', 0)
    mining_source_state: Union[E.MiningSourceState, int] = model_field('MiningSourceState', 'enum:MiningSourceState', E.MiningSourceState.None_)
    mining_source_type: Union[E.MiningSourceType, int] = model_field('MiningSourceType', 'enum:MiningSourceType', E.MiningSourceType.Isdoc)


@register
@dataclass
class InboxProcessedDocumentGetModel(IdokladModel):
    document_id: int = model_field('DocumentId', 'int', 0)
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_type: Union[E.InboxAttachmentDocumentType, int] = model_field('DocumentType', 'enum:InboxAttachmentDocumentType', 0)


@register
@dataclass
class InboxRequestListGetModel(IdokladModel):
    date_of_receiving: Union[datetime, date] = model_field('DateOfReceiving', 'datetime', None)
    inbox_request_id: int = model_field('InboxRequestId', 'int', 0)
    inbox_request_type: Union[E.InboxRequestType, int] = model_field('InboxRequestType', 'enum:InboxRequestType', E.InboxRequestType.InboxEmail)
    send_email: Optional[str] = model_field('SendEmail', 'str', None)
    send_name: Optional[str] = model_field('SendName', 'str', None)
    subject: Optional[str] = model_field('Subject', 'str', None)


@register
@dataclass
class InboxRequestDetailGetModel(InboxRequestListGetModel):
    body: Optional[str] = model_field('Body', 'str', None)


@register
@dataclass
class InboxSettingsGetModel(IdokladModel):
    has_active_external_emails: bool = model_field('HasActiveExternalEmails', 'bool', False)
    inbox_email: Optional[str] = model_field('InboxEmail', 'str', None)


@register
@dataclass
class AgendaInboxPatchModel(IdokladModel):
    has_active_external_emails: bool = model_field('HasActiveExternalEmails', 'bool', False)


@register
@dataclass
class InboxAIReviewPostModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(), V.RequiredNonDefault(),))


@register
@dataclass
class InboxAttachDocumentPostModel(ValidatableModel):
    document_id: int = model_field('DocumentId', 'int', 0, validators=(V.Required(), V.RequiredNonDefault(),))
    document_type: Union[E.InboxAttachmentDocumentType, int] = model_field('DocumentType', 'enum:InboxAttachmentDocumentType', 0, validators=(V.Required(),))
    id: int = model_field('Id', 'int', 0, validators=(V.Required(), V.RequiredNonDefault(),))


@register
@dataclass
class InboxAttachmentPostModel(ValidatableModel):
    data: Optional[str] = model_field('Data', 'str', None, validators=(V.Required(),))
    file_name: Optional[str] = model_field('FileName', 'str', None, validators=(V.Required(),))


@register
@dataclass
class InboxDetachDocumentPostModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(), V.RequiredNonDefault(),))


@register
@dataclass
class InboxPostModel(ValidatableModel):
    attachments: Optional[List["InboxAttachmentPostModel"]] = model_field('Attachments', 'list:model:InboxAttachmentPostModel', None, validators=(V.Required(), V.MinCollectionLength(1),))


__all__ = ['AgendaInboxGetModel', 'InboxAttachmentGetModel', 'InboxAttachmentListGetModel', 'InboxDetailGetModel', 'InboxListGetModel', 'InboxMinedDataGetModel', 'InboxProcessedDocumentGetModel', 'InboxRequestListGetModel', 'InboxRequestDetailGetModel', 'InboxSettingsGetModel', 'AgendaInboxPatchModel', 'InboxAIReviewPostModel', 'InboxAttachDocumentPostModel', 'InboxAttachmentPostModel', 'InboxDetachDocumentPostModel', 'InboxPostModel']
