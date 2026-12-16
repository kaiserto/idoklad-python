"""Modely skupiny e_invoice_settings – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class EInvoiceSettingsGetModel(IdokladModel):
    id: int = model_field('Id', 'int', 0)
    postman_name: Optional[str] = model_field('PostmanName', 'str', None)
    type: Union[E.AccessPointType, int] = model_field('Type', 'enum:AccessPointType', 0)
    client_id: Optional[str] = model_field('ClientId', 'str', None)
    is_active: bool = model_field('IsActive', 'bool', False)
    is_sending_enabled: bool = model_field('IsSendingEnabled', 'bool', False)
    is_receiving_enabled: bool = model_field('IsReceivingEnabled', 'bool', False)


@register
@dataclass
class EInvoiceSettingsPatchModel(ValidatableModel):
    id: int = model_field('Id', 'int', 0, validators=(V.Required(),))
    client_id: Optional[str] = model_field('ClientId', 'str', None, validators=(V.StringLength(500),))
    client_secret: Optional[str] = model_field('ClientSecret', 'str', None, validators=(V.StringLength(500),))
    is_receiving_enabled: Optional[bool] = model_field('IsReceivingEnabled', 'bool', None)
    is_sending_enabled: Optional[bool] = model_field('IsSendingEnabled', 'bool', None)
    type: Optional[Union[E.AccessPointType, int]] = model_field('Type', 'enum:AccessPointType', None)


@register
@dataclass
class EInvoiceSettingsPostModel(ValidatableModel):
    client_id: Optional[str] = model_field('ClientId', 'str', None, validators=(V.Required(), V.StringLength(500),))
    client_secret: Optional[str] = model_field('ClientSecret', 'str', None, validators=(V.Required(), V.StringLength(500),))
    is_receiving_enabled: bool = model_field('IsReceivingEnabled', 'bool', False, validators=(V.Required(),))
    is_sending_enabled: bool = model_field('IsSendingEnabled', 'bool', False, validators=(V.Required(),))
    type: Union[E.AccessPointType, int] = model_field('Type', 'enum:AccessPointType', 0, validators=(V.Required(),))


__all__ = ['EInvoiceSettingsGetModel', 'EInvoiceSettingsPatchModel', 'EInvoiceSettingsPostModel']
