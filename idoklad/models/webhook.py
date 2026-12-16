"""Modely skupiny webhook – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class AgendaWebhookSettingsGetModel(IdokladModel):
    action_type: Union[E.WebhookActionType, int] = model_field('ActionType', 'enum:WebhookActionType', 0)
    public_id: str = model_field('PublicId', 'str', None)
    entity_type: Union[E.WebhookEntityType, int] = model_field('EntityType', 'enum:WebhookEntityType', E.WebhookEntityType.IssuedInvoice)
    id: int = model_field('Id', 'int', 0)


@register
@dataclass
class AgendaWebhookSettingsPostModel(ValidatableModel):
    action_type: Union[E.WebhookActionType, int] = model_field('ActionType', 'enum:WebhookActionType', 0, validators=(V.Required(),))
    entity_type: Union[E.WebhookEntityType, int] = model_field('EntityType', 'enum:WebhookEntityType', E.WebhookEntityType.IssuedInvoice, validators=(V.Required(),))
    public_id: str = model_field('PublicId', 'str', None, validators=(V.Required(),))


__all__ = ['AgendaWebhookSettingsGetModel', 'AgendaWebhookSettingsPostModel']
