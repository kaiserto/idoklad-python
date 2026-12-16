"""Modely skupiny sales_pos_equipment – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class SalesPosEquipmentListGetModel(IdokladModel):
    cash_register_id: Optional[int] = model_field('CashRegisterId', 'int', None)
    designation: Optional[str] = model_field('Designation', 'str', None)
    id: int = model_field('Id', 'int', 0)
    is_registered_eet: bool = model_field('IsRegisteredEet', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)
    sales_office_id: Optional[int] = model_field('SalesOfficeId', 'int', None)
    sales_pos_equipment_type: Union[E.SalesPosEquipmentType, int] = model_field('SalesPosEquipmentType', 'enum:SalesPosEquipmentType', E.SalesPosEquipmentType.CashRegister)


@register
@dataclass
class SalesPosEquipmentGetModel(SalesPosEquipmentListGetModel):
    cash_register: Optional["CashRegisterGetModel"] = model_field('CashRegister', 'model:CashRegisterGetModel', None)
    sales_office: Optional["SalesOfficeGetModel"] = model_field('SalesOffice', 'model:SalesOfficeGetModel', None)


@register
@dataclass
class SalesPosEquipmentInfoModel(IdokladModel):
    designation: Optional[str] = model_field('Designation', 'str', None)
    id: int = model_field('Id', 'int', 0)
    name: Optional[str] = model_field('Name', 'str', None)
    numeric_sequence: Optional["NumericSequenceGetModel"] = model_field('NumericSequence', 'model:NumericSequenceGetModel', None)
    sales_office_id: Optional[int] = model_field('SalesOfficeId', 'int', None)


__all__ = ['SalesPosEquipmentListGetModel', 'SalesPosEquipmentGetModel', 'SalesPosEquipmentInfoModel']
