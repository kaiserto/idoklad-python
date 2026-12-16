"""Filtry – přepis IdokladSdk.Requests.Core.Modifiers.Filters.

    api.received_invoice_client.list() \
        .filter(lambda f: f.date_of_issue.is_greater_than(date(2026, 1, 1))) \
        .filter(lambda f: f.variable_symbol.is_equal("2026001") | f.description.contains("nájem"))

Formát odpovídá C# SDK: (Name~op~value), složené ((a)~and~(b)); textové hodnoty
u eq/!eq/ct/!ct/ss se kódují base64 ("op:base64"), data jako yyyy-MM-dd HH:mm:ss.fff,
enumy názvem členu, bool malými písmeny, None jako null.
"""

from __future__ import annotations

import base64
import datetime as dt
from enum import Enum
from typing import Any, Callable, Dict, Iterable, Optional, Union

NONE = 0
BASE64 = 1


def _enum_name(value: Enum) -> str:
    name = value.name
    return name[:-1] if name.endswith("_") else name


def format_filter_value(value: Any, coding: int = NONE) -> str:
    if isinstance(value, dt.datetime):
        if value.tzinfo is not None:
            value = value.astimezone(dt.timezone.utc).replace(tzinfo=None)
        return value.strftime("%Y-%m-%d %H:%M:%S.") + f"{value.microsecond // 1000:03d}"
    if isinstance(value, dt.date):
        return value.strftime("%Y-%m-%d 00:00:00.000")
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, Enum):
        return _enum_name(value)
    if isinstance(value, str) and coding == BASE64:
        return base64.b64encode(value.encode("utf-8")).decode("ascii")
    return str(value)


class FilterExpressionBase:
    def __and__(self, other: "FilterExpressionBase") -> "ComplexFilterExpression":
        return ComplexFilterExpression(self, other, "and")

    def __or__(self, other: "FilterExpressionBase") -> "ComplexFilterExpression":
        return ComplexFilterExpression(self, other, "or")

    def __bool__(self) -> bool:  # jako C# operator true/false – nelze použít `and`/`or`, jen & a |
        raise TypeError("Filtry spojujte operátory & a |, ne and/or.")


class FilterExpression(FilterExpressionBase):
    def __init__(self, name: str, operator: str, value: Any, coding: int = NONE) -> None:
        self.name, self.operator, self.value, self.coding = name, operator, value, coding

    def __str__(self) -> str:
        op = self.operator if self.coding == NONE else f"{self.operator}:base64"
        return f"({self.name}~{op}~{format_filter_value(self.value, self.coding)})"

    __repr__ = __str__


class ComplexFilterExpression(FilterExpressionBase):
    def __init__(self, first: FilterExpressionBase, second: FilterExpressionBase, logical_operator: str) -> None:
        self.first, self.second, self.logical_operator = first, second, logical_operator

    def __str__(self) -> str:
        return f"({self.first}~{self.logical_operator}~{self.second})"

    __repr__ = __str__


def _coding(value: Any) -> int:
    return BASE64 if isinstance(value, str) and value else NONE


class FilterItemBase:
    def __init__(self, name: str) -> None:
        self.name = name


class FilterItem(FilterItemBase):
    def is_equal(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "eq", value, _coding(value))

    def is_not_equal(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "!eq", value, _coding(value))


class CompareFilterItem(FilterItem):
    def is_greater_than(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "gt", value)

    def is_greater_than_or_equal(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "gte", value)

    def is_lower_than(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "lt", value)

    def is_lower_than_or_equal(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "lte", value)


class ContainFilterItem(FilterItem):
    def contains(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "ct", value, _coding(value))

    def not_contains(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "!ct", value, _coding(value))


class SemanticSearchFilterItem(ContainFilterItem):
    def semantic_search(self, value: Any) -> FilterExpression:
        return FilterExpression(self.name, "ss", value, _coding(value))


def _ids(value: Union[int, Iterable[int]]) -> Union[int, str]:
    if isinstance(value, int):
        return value
    return ",".join(str(int(v)) for v in value)


class ContainIdFilterItem(CompareFilterItem):
    def contains(self, ids: Union[int, Iterable[int]]) -> FilterExpression:
        return FilterExpression(self.name, "ct", _ids(ids))


class NullableContainIdFilterItem(ContainIdFilterItem):
    def is_equal(self, value: Optional[int]) -> FilterExpression:
        return FilterExpression(self.name, "eq", value)

    def is_not_equal(self, value: Optional[int]) -> FilterExpression:
        return FilterExpression(self.name, "!eq", value)


class ContainArrayFilterItem(FilterItem):
    def contains(self, ids: Union[int, Iterable[int]]) -> FilterExpression:
        return FilterExpression(self.name, "ct", _ids(ids))


class ContainTagIdFilterItem(FilterItemBase):
    def contains(self, ids: Union[int, Iterable[int]]) -> FilterExpression:
        return FilterExpression(self.name, "ct", _ids(ids))


class FilterBase:
    """Základ generovaných filtrů (idoklad.requests.filters)."""


class FilterModifier:
    """Více volání filter() se spojí přes AND (jako FilterModifier v C#)."""

    def __init__(self, filter_cls: Optional[type]) -> None:
        self._filter_cls = filter_cls
        self._expr: Optional[FilterExpressionBase] = None

    def filter(self, fn: Callable[[Any], FilterExpressionBase]) -> None:
        if fn is None:
            raise ValueError("filter nesmí být None")
        if self._filter_cls is None:
            raise TypeError("Tento seznam nepodporuje filtrování.")
        expr = fn(self._filter_cls())
        if not isinstance(expr, FilterExpressionBase):
            raise TypeError("Funkce filtru musí vracet výraz filtru (např. f.id.is_equal(1)).")
        self._expr = expr if self._expr is None else ComplexFilterExpression(self._expr, expr, "and")

    def get_query_parameters(self) -> Dict[str, str]:
        return {"filter": str(self._expr)} if self._expr is not None else {}
