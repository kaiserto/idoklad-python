"""Řazení – přepis IdokladSdk.Requests.Core.Modifiers.Sort.

    .sort(lambda s: s.date_of_issue.desc(), lambda s: s.id.asc())   ->  sort=DateOfIssue~Desc|Id~Asc
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional


class SortExpression:
    def __init__(self, property_name: str, direction: str) -> None:
        self.property_name, self.direction = property_name, direction

    def __str__(self) -> str:
        return f"{self.property_name}~{self.direction}"


class SortItem:
    def __init__(self, name: str) -> None:
        self.name = name

    def asc(self) -> SortExpression:
        return SortExpression(self.name, "Asc")

    def desc(self) -> SortExpression:
        return SortExpression(self.name, "Desc")


class SortBase:
    """Základ generovaných tříd řazení (idoklad.requests.sorts)."""


class SortModifier:
    def __init__(self, sort_cls: Optional[type]) -> None:
        self._sort_cls = sort_cls
        self._sorts: List[SortExpression] = []

    def sort(self, *fns: Callable[[Any], SortExpression]) -> None:
        if self._sort_cls is None:
            raise TypeError("Tento seznam nepodporuje řazení.")
        obj = self._sort_cls()
        for fn in fns:
            expr = fn(obj)
            if any(s.property_name == expr.property_name for s in self._sorts):
                raise ValueError(f"Sort for {expr.property_name} is already defined")
            self._sorts.append(expr)

    def get_query_parameters(self) -> Dict[str, str]:
        return {"sort": "|".join(str(s) for s in self._sorts)} if self._sorts else {}
