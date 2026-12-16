"""Načtení .env bez externích závislostí."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional, Union


def load_dotenv(path: Union[str, Path] = ".env", *, override: bool = False) -> bool:
    """Načte KEY=VALUE z .env do os.environ. Vrací False, pokud soubor neexistuje.

    Hodnoty, které už v prostředí jsou, se nepřepisují (pokud override=False).
    """
    p = Path(path)
    if not p.is_file():
        return False
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        if line.startswith("export "):
            line = line[7:]
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if override or key not in os.environ:
            os.environ[key] = value
    return True


def find_dotenv(name: str = ".env", start: Union[str, Path, None] = None) -> Optional[Path]:
    """Najde soubor .env v zadané (nebo aktuální) složce či v nejbližší nadřazené složce."""
    folder = Path(start or Path.cwd()).resolve()
    for d in (folder, *folder.parents):
        candidate = d / name
        if candidate.is_file():
            return candidate
    return None
