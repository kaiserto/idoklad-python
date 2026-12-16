"""Modely skupiny stock_movement – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class StockMovementListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    date_of_movement: Union[datetime, date] = model_field('DateOfMovement', 'datetime', None)
    id: int = model_field('Id', 'int', 0)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    note: Optional[str] = model_field('Note', 'str', None)
    price_list_item_id: int = model_field('PriceListItemId', 'int', 0)


@register
@dataclass
class StockMovementGetModel(StockMovementListGetModel):
    price_list_item: Optional["PriceListItemGetModel"] = model_field('PriceListItem', 'model:PriceListItemGetModel', None)


@register
@dataclass
class StockMovementPatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    note: Optional[str] = model_field('Note', 'str', None, validators=(V.StringLength(100),))


@register
@dataclass
class StockMovementPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.CannotEqual(0, 'The amount must be either positive or negative.'), V.Required(),))
    date_of_movement: Union[datetime, date] = model_field('DateOfMovement', 'datetime', None, validators=(V.Required(),))
    note: Optional[str] = model_field('Note', 'str', None, validators=(V.StringLength(100),))
    price_list_item_id: int = model_field('PriceListItemId', 'int', 0, validators=(V.RequiredNonDefault(),))


__all__ = ['StockMovementListGetModel', 'StockMovementGetModel', 'StockMovementPatchModel', 'StockMovementPostModel']
