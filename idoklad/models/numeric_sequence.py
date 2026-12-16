"""Modely skupiny numeric_sequence – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class DocumentNumbersGetModel(IdokladModel):
    unique: Optional["DocumentNumbersItemGetModel"] = model_field('Unique', 'model:DocumentNumbersItemGetModel', None)
    custom: Optional["DocumentNumbersItemGetModel"] = model_field('Custom', 'model:DocumentNumbersItemGetModel', None)


@register
@dataclass
class DocumentNumbersItemGetModel(IdokladModel):
    document_number: Optional[str] = model_field('DocumentNumber', 'str', None)
    document_serial_number: int = model_field('DocumentSerialNumber', 'int', 0)
    is_unique: bool = model_field('IsUnique', 'bool', True)
    numeric_sequence_id: int = model_field('NumericSequenceId', 'int', 0)
    variable_symbol: Optional[str] = model_field('VariableSymbol', 'str', None)


@register
@dataclass
class NumericSequenceGetModel(IdokladModel):
    document_type: Union[E.NumericSequenceDocumentType, int] = model_field('DocumentType', 'enum:NumericSequenceDocumentType', E.NumericSequenceDocumentType.IssuedInvoice)
    id: int = model_field('Id', 'int', 0)
    is_default: bool = model_field('IsDefault', 'bool', False)
    last_number: int = model_field('LastNumber', 'int', 0)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)
    number_format: Optional[str] = model_field('NumberFormat', 'str', None)
    year: int = model_field('Year', 'int', 0)


@register
@dataclass
class NumericSequencePatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    is_default: Optional[bool] = model_field('IsDefault', 'bool', None)
    last_number: Optional[int] = model_field('LastNumber', 'int', None, validators=(V.Range(0, 2147483647),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(100), V.NotEmptyString(),))
    number_format: Optional[str] = model_field('NumberFormat', 'str', None, validators=(V.NumericSequenceNumberFormat('LastNumber'),))
    year: Optional[int] = model_field('Year', 'int', None)


__all__ = ['DocumentNumbersGetModel', 'DocumentNumbersItemGetModel', 'NumericSequenceGetModel', 'NumericSequencePatchModel']
