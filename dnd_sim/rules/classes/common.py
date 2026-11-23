"""Utilidades puras compartidas por las clases y sus subclases.

Las clases importan aquí solo operaciones comunes sobre traits, contexto,
tamaño y combatientes; el módulo no depende de Barbarian ni de Fighter.
"""
from __future__ import annotations

from typing import Any

_TAMANOS = ("tiny", "small", "medium", "large", "huge", "gargantuan")


def _de(actor: Any, clase: type) -> Any:
    """Primer trait de ``clase`` que lleve ``actor`` (o None)."""
    for trait in getattr(actor, "traits", None) or []:
        if isinstance(trait, clase):
            return trait
    return None


def _orden_tamano(valor: Any) -> int:
    """Orden PHB de un tamaño; acepta un combatiente o un nombre."""
    tamano = str(getattr(valor, "size", valor) or "medium").strip().lower()
    if tamano not in _TAMANOS:
        return _TAMANOS.index("medium")
    return _TAMANOS.index(tamano)


def _contexto(args: tuple, kwargs: dict) -> Any:
    ctx = kwargs.get("context") or kwargs.get("ctx")
    if ctx is None:
        for arg in args:
            if hasattr(arg, "actor") and hasattr(arg, "rng"):
                return arg
    return ctx


def _cobertura(rng: Any, probabilidad: float) -> bool:
    """Decide cobertura abstracta sin consumir RNG en los extremos."""
    if probabilidad <= 0.0:
        return False
    if probabilidad >= 1.0:
        return True
    if rng is None:
        return True
    return rng.random() < probabilidad


def _es_aliado_vivo(owner: Any, criatura: Any) -> bool:
    """Aliado vivo distinto del dueño y no hostil, sin cobertura."""
    if criatura is None or criatura is owner:
        return False
    if not getattr(criatura, "alive", True):
        return False
    hostil = getattr(owner, "is_hostile_to", None)
    if hostil is not None and hostil(criatura):
        return False
    return True


def _armas_propias(criatura: Any) -> tuple:
    """Armas propias: attacks, o weapons junto a dynamic_weapons."""
    ataques = list(getattr(criatura, "attacks", None) or []) or (
        list(getattr(criatura, "weapons", None) or [])
        + list(getattr(criatura, "dynamic_weapons", None) or []))
    return tuple(ataques)
