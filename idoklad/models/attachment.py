"""Modely skupiny attachment – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Union

from .. import enums as E
from .. import validation as V
from .base import IdokladModel, NullableProperty, model_field, register


@register
@dataclass
class AttachmentGetModel(IdokladModel):
    file_name: Optional[str] = model_field('FileName', 'str', None)
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)
    id: int = model_field('Id', 'int', 0)


@register
@dataclass
class AttachmentUploadModel(IdokladModel):
    file_name: Optional[str] = model_field('FileName', 'str', None)
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)
    document_id: int = model_field('DocumentId', 'int', 0)
    document_type: Union[E.AttachmentDocumentType, int] = model_field('DocumentType', 'enum:AttachmentDocumentType', E.AttachmentDocumentType.IssuedInvoice)


@register
@dataclass
class DocumentAttachmentInfo(IdokladModel):
    file_name: Optional[str] = model_field('FileName', 'str', None)
    id: int = model_field('Id', 'int', 0)


@register
@dataclass
class EmbeddedAttachmentModel(IdokladModel):
    document_reference_id: Optional[str] = model_field('DocumentReferenceId', 'str', None)
    occurrence_index: int = model_field('OccurrenceIndex', 'int', 0)
    file_name: Optional[str] = model_field('FileName', 'str', None)
    mime_code: Optional[str] = model_field('MimeCode', 'str', None)
    is_read_only: bool = model_field('IsReadOnly', 'bool', False)


@register
@dataclass
class PeppolAttachmentValidationModel(IdokladModel):
    errors: Optional[List["PeppolErrorModel"]] = model_field('Errors', 'list:model:PeppolErrorModel', None)
    is_valid: bool = model_field('IsValid', 'bool', False)


@register
@dataclass
class PeppolErrorModel(IdokladModel):
    location: Optional[str] = model_field('Location', 'str', None)
    message: Optional[str] = model_field('Message', 'str', None)
    rule_id: Optional[str] = model_field('RuleId', 'str', None)
    stage: Union[E.ApiPeppolValidationStage, int] = model_field('Stage', 'enum:ApiPeppolValidationStage', E.ApiPeppolValidationStage.Unknown)


__all__ = ['AttachmentGetModel', 'AttachmentUploadModel', 'DocumentAttachmentInfo', 'EmbeddedAttachmentModel', 'PeppolAttachmentValidationModel', 'PeppolErrorModel']
