"""Registro de subclases de Ranger (PHB 2024)."""

from typing import Any, Callable

# Mapa nombre -> factory(pj, level)
_RANGER_SUBCLASSES: dict[str, Callable[[Any, int], Any]] = {}


def register_ranger_subclass(name: str, factory: Callable[[Any, int], Any]) -> None:
    """Registra una subclase de Ranger."""
    _RANGER_SUBCLASSES[name.lower()] = factory


def get_ranger_subclass(name: str) -> Callable[[Any, int], Any] | None:
    """Obtiene la factory de una subclase por nombre."""
    return _RANGER_SUBCLASSES.get(name.lower())


__all__ = [
    "register_ranger_subclass",
    "get_ranger_subclass",
]