"""Modely skupiny base_models – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ValidatableModel(IdokladModel):
    pass


@register
@dataclass
class File(IdokladModel):
    file_name: Optional[str] = model_field('FileName', 'str', None)
    file_bytes: Optional[bytes] = model_field('FileBytes', 'bytes', None)


__all__ = ['ValidatableModel', 'File']
