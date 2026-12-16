"""PathCollection / PathItem – skládání cest pro include a select: "Items(PriceListItem),Partner"."""

from __future__ import annotations

from typing import List


class PathItem:
    def __init__(self, path: str) -> None:
        if not path:
            raise ValueError("Path should not be empty.")
        head, _, rest = path.partition(".")
        self.property_name = head
        self._paths = PathCollection()
        if rest:
            self._paths.add(rest)

    def add(self, name: str) -> None:
        self._paths.add(name)

    def __str__(self) -> str:
        if not self._paths.any():
            return self.property_name
        return f"{self.property_name}({self._paths})"


class PathCollection:
    def __init__(self) -> None:
        self._paths: List[PathItem] = []

    def add(self, path: str) -> None:
        if path is None:
            raise ValueError("path")
        head, _, rest = path.partition(".")
        existing = next((p for p in self._paths if p.property_name == head), None)
        if existing is not None:
            if rest:
                existing.add(rest)
        else:
            self._paths.append(PathItem(path))

    def any(self) -> bool:
        return bool(self._paths)

    def __str__(self) -> str:
        return ",".join(str(p) for p in self._paths)
