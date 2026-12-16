"""Modely skupiny tag_document – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class TagDocumentListGetModel(IdokladModel):
    tag_id: int = model_field('TagId', 'int', 0)


@register
@dataclass
class TagDocumentGetModel(TagDocumentListGetModel):
    tag: Optional["TagGetModel"] = model_field('Tag', 'model:TagGetModel', None)


__all__ = ['TagDocumentListGetModel', 'TagDocumentGetModel']
