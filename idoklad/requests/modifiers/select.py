"""Select – omezení vrácených vlastností (parametr select), přepis SelectModifier.

V C# se cesty berou z výrazu selektoru; v Pythonu se zadávají názvy vlastností z API:
    .select("Id", "DocumentNumber", "Items.Name")  ->  select=Id,DocumentNumber,Items(Name)
"""

from __future__ import annotations

from typing import Dict, Optional, Type

from .path import PathCollection


class SelectModifier:
    def __init__(self, model_cls: Optional[Type] = None) -> None:
        self._model_cls = model_cls
        self._selects = PathCollection()

    def _is_valid(self, path: str) -> bool:
        if self._model_cls is None or not hasattr(self._model_cls, "json_fields"):
            return True
        return path.split(".", 1)[0] in self._model_cls.json_fields()

    def select(self, *paths: str) -> None:
        for p in paths:
            if not self._is_valid(p):
                raise ValueError(f"Vlastnost '{p.split('.', 1)[0]}' v modelu {self._model_cls.__name__} neexistuje.")
            self._selects.add(p)

    def select_model(self, model_cls: Type) -> None:
        """Obdoba Get<TCustomResult>() – vybere všechny vlastnosti zadaného modelu."""
        for name in model_cls.json_fields():
            if self._is_valid(name):
                self._selects.add(name)

    def get_query_parameters(self) -> Dict[str, str]:
        return {"select": str(self._selects)} if self._selects.any() else {}
