"""Modely skupiny report – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""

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
class ReportImageOption(IdokladModel):
    language: Optional[Union[E.Language, int]] = model_field('Language', 'enum:Language', None)
    resolution: Optional[int] = model_field('Resolution', 'int', None, validators=(V.Range(96, 500),))


@register
@dataclass
class ExtendedReportImageOption(ReportImageOption):
    payment_option: Union[E.PaymentOption, int] = model_field('PaymentOption', 'enum:PaymentOption', E.PaymentOption.WithoutPayment)


@register
@dataclass
class ReportOption(IdokladModel):
    compressed: bool = model_field('Compressed', 'bool', False)
    language: Optional[Union[E.Language, int]] = model_field('Language', 'enum:Language', None)


@register
@dataclass
class ExtendedReportOption(ReportOption):
    payment_option: Union[E.PaymentOption, int] = model_field('PaymentOption', 'enum:PaymentOption', E.PaymentOption.WithoutPayment)


@register
@dataclass
class ReportImageGetModel(IdokladModel):
    content: Optional[str] = model_field('Content', 'str', None)
    name: Optional[str] = model_field('Name', 'str', None)


__all__ = ['ReportImageOption', 'ExtendedReportImageOption', 'ReportOption', 'ExtendedReportOption', 'ReportImageGetModel']
