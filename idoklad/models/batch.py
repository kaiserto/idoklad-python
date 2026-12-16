"""Modely skupiny batch – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class UpdateExportedModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0)
    entity_type: Union[E.ExportableEntityType, int] = model_field('EntityType', 'enum:ExportableEntityType', E.ExportableEntityType.CashVoucher)
    exported: Union[E.ExportedState, int] = model_field('Exported', 'enum:ExportedState', E.ExportedState.NotExported)


__all__ = ['UpdateExportedModel']
