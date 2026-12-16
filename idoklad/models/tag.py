"""Modely skupiny tag – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class TagListGetModel(IdokladModel):
    color: Optional[str] = model_field('Color', 'str', None)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)


@register
@dataclass
class TagGetModel(TagListGetModel):
    pass


@register
@dataclass
class TagPatchModel(ValidatableModel):
    color: Optional[str] = model_field('Color', 'str', None, validators=(V.Color(),))
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(50), V.NotEmptyString(),))


@register
@dataclass
class TagPostModel(ValidatableModel):
    color: Optional[str] = model_field('Color', 'str', None, validators=(V.Required(), V.Color(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.Required(allow_empty_strings=False), V.StringLength(50),))


__all__ = ['TagListGetModel', 'TagGetModel', 'TagPatchModel', 'TagPostModel']
