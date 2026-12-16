"""Expand (include) – přepis ExpandModifier / ExpandableEntity.

    api.received_invoice_client.detail(5).include(lambda e: e.items.price_list_item, lambda e: e.partner)
    api.received_invoice_client.detail(5).include("Items.PriceListItem", "Partner")   # totéž
"""

from __future__ import annotations

from typing import Any, Callable, Dict, Optional, Tuple, Union

from .path import PathCollection


class ExpandableEntity:
    """Generované expandy definují `_children = {python_name: (JsonName, ChildExpandClass)}`."""

    _children: Dict[str, Tuple[str, str]] = {}

    def __init__(self, path: str = "") -> None:
        object.__setattr__(self, "_path", path)

    def __getattr__(self, item: str) -> "ExpandableEntity":
        children = type(self)._all_children()
        if item not in children:
            raise AttributeError(f"{type(self).__name__} nemá expand '{item}'. Možnosti: {', '.join(children)}")
        json_name, child_cls_name = children[item]
        from .. import expands

        child_cls = getattr(expands, child_cls_name, ExpandableEntity)
        path = f"{self._path}.{json_name}" if self._path else json_name
        return child_cls(path)

    @classmethod
    def _all_children(cls) -> Dict[str, Tuple[str, str]]:
        out: Dict[str, Tuple[str, str]] = {}
        for klass in reversed(cls.__mro__):
            out.update(klass.__dict__.get("_children", {}))
        return out


IncludeArg = Union[str, Callable[[Any], ExpandableEntity]]


class ExpandModifier:
    def __init__(self, expand_cls: Optional[type]) -> None:
        self._expand_cls = expand_cls
        self._expands = PathCollection()

    def include(self, *items: IncludeArg) -> None:
        for item in items:
            if isinstance(item, str):
                self._expands.add(item)
                continue
            if self._expand_cls is None:
                raise TypeError("Tento detail nepodporuje include.")
            entity = item(self._expand_cls())
            if not isinstance(entity, ExpandableEntity) or not entity._path:
                raise TypeError("Funkce include musí vracet vnořenou entitu, např. lambda e: e.partner")
            self._expands.add(entity._path)

    def get_query_parameters(self) -> Dict[str, str]:
        return {"include": str(self._expands)} if self._expands.any() else {}
