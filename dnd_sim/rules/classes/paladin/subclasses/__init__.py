"""Registro de subclases de Paladín (PHB 2024)."""

from typing import Any, Callable

# Mapa nombre -> factory(pj, level)
_PALADIN_SUBCLASSES: dict[str, Callable[[Any, int], Any]] = {}


def register_paladin_subclass(name: str, factory: Callable[[Any, int], Any]) -> None:
    """Registra una subclase de Paladín."""
    _PALADIN_SUBCLASSES[name.lower()] = factory


def get_paladin_subclass(name: str) -> Callable[[Any, int], Any] | None:
    """Obtiene la factory de una subclase por nombre."""
    return _PALADIN_SUBCLASSES.get(name.lower())


__all__ = [
    "register_paladin_subclass",
    "get_paladin_subclass",
]