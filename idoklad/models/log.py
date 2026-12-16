"""Modely skupiny log – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class LogGetModel(IdokladModel):
    action_type: Union[E.LogActionType, int] = model_field('ActionType', 'enum:LogActionType', 0)
    entity_type: Union[E.LogEntityType, int] = model_field('EntityType', 'enum:LogEntityType', E.LogEntityType.IssuedInvoice)
    date_of_action: Union[datetime, date] = model_field('DateOfAction', 'datetime', None)
    id: int = model_field('Id', 'int', 0)


__all__ = ['LogGetModel']
