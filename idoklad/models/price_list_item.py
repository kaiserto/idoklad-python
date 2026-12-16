"""Modely skupiny price_list_item – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class PriceListItemListGetModel(IdokladModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0))
    bar_code: Optional[str] = model_field('BarCode', 'str', None)
    code: Optional[str] = model_field('Code', 'str', None)
    currency_id: int = model_field('CurrencyId', 'int', 0)
    id: int = model_field('Id', 'int', 0)
    is_stock_item: bool = model_field('IsStockItem', 'bool', False)
    metadata: Optional["Metadata"] = model_field('Metadata', 'model:Metadata', None)
    name: Optional[str] = model_field('Name', 'str', None)
    price: Decimal = model_field('Price', 'decimal', Decimal(0))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat)
    stock_balance: Decimal = model_field('StockBalance', 'decimal', Decimal(0))
    unit: Optional[str] = model_field('Unit', 'str', None)
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None)
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1)


@register
@dataclass
class PriceListItemGetModel(PriceListItemListGetModel):
    currency: Optional["CurrencyGetModel"] = model_field('Currency', 'model:CurrencyGetModel', None)


@register
@dataclass
class PriceListItemPatchModel(ValidatableModel):
    amount: Optional[Decimal] = model_field('Amount', 'decimal', None, validators=(V.DecimalRange(),))
    bar_code: Optional[str] = model_field('BarCode', 'str', None, validators=(V.StringLength(20),))
    code: Optional[str] = model_field('Code', 'str', None, validators=(V.StringLength(20),))
    currency_id: Optional[int] = model_field('CurrencyId', 'int', None, validators=(V.NullableForeignKey(),))
    id: int = model_field('Id', 'int', 0, validators=(V.RequiredNonDefault(),))
    is_stock_item: Optional[bool] = model_field('IsStockItem', 'bool', None)
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.NotEmptyString(),))
    price: Optional[Decimal] = model_field('Price', 'decimal', None)
    price_type: Optional[Union[E.PriceType, int]] = model_field('PriceType', 'enum:PriceType', None)
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    vat_code_id: Union[Optional[int], NullableProperty] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),), nullable_property=True)
    vat_rate_type: Optional[Union[E.VatRateType, int]] = model_field('VatRateType', 'enum:VatRateType', None)


@register
@dataclass
class PriceListItemPostModel(ValidatableModel):
    amount: Decimal = model_field('Amount', 'decimal', Decimal(0), validators=(V.Required(), V.DecimalRange(),))
    bar_code: Optional[str] = model_field('BarCode', 'str', None, validators=(V.StringLength(20),))
    code: Optional[str] = model_field('Code', 'str', None, validators=(V.StringLength(20),))
    currency_id: int = model_field('CurrencyId', 'int', 0, validators=(V.RequiredNonDefault(),))
    initial_date_stock_balance: Optional[Union[datetime, date]] = model_field('InitialDateStockBalance', 'datetime', None, validators=(V.DateGreaterOrEqualThan("1753-1-1", allow_null=True),))
    initial_stock_balance: Optional[Decimal] = model_field('InitialStockBalance', 'decimal', None)
    is_stock_item: bool = model_field('IsStockItem', 'bool', False, validators=(V.Required(),))
    name: Optional[str] = model_field('Name', 'str', None, validators=(V.StringLength(200), V.Required(),))
    price: Decimal = model_field('Price', 'decimal', Decimal(0), validators=(V.Required(),))
    price_type: Union[E.PriceType, int] = model_field('PriceType', 'enum:PriceType', E.PriceType.WithVat, validators=(V.Required(),))
    unit: Optional[str] = model_field('Unit', 'str', None, validators=(V.StringLength(20),))
    vat_code_id: Optional[int] = model_field('VatCodeId', 'int', None, validators=(V.NullableForeignKey(),))
    vat_rate_type: Union[E.VatRateType, int] = model_field('VatRateType', 'enum:VatRateType', E.VatRateType.Reduced1, validators=(V.Required(),))


__all__ = ['PriceListItemListGetModel', 'PriceListItemGetModel', 'PriceListItemPatchModel', 'PriceListItemPostModel']
