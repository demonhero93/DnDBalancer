"""Utilidades comunes para la clase Bardo y subclases.

Centraliza patrones repetidos: encadenamiento de hooks, acceso a BardFeatures,
cálculo de dados de inspiración, etc.
"""

from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from typing import TYPE_CHECKING, Any, ParamSpec, TypeVar

if TYPE_CHECKING:
    from .features import BardFeatures

P = ParamSpec("P")
R = TypeVar("R")


def get_bard_features(actor: Any) -> BardFeatures | None:
    """Obtiene el rasgo BardFeatures del actor (o None)."""
    # Import local para evitar importación circular
    from .features import BardFeatures as _BardFeatures

    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, _BardFeatures):
            return trait
    return None


def get_bardic_inspiration_die(bard_features: BardFeatures | None) -> str:
    """Obtiene el dado de inspiración barda desde BardFeatures.

    BardFeatures siempre tiene el método bardic_inspiration_die() desde level 1.
    """
    if bard_features is None:
        return "1d6"
    return bard_features.bardic_inspiration_die()


def chain_hook(
    target_obj: Any,
    hook_name: str,
    new_fn: Callable[P, R],
    *,
    first_wins: bool = True,
) -> None:
    """Encadena una función hook en target_obj.

    Args:
        target_obj: Objeto donde encadenar (ej. rasgo_base BardFeatures)
        hook_name: Nombre del atributo hook (ej. "cutting_words_reduce")
        new_fn: Nueva función a encadenar
        first_wins: Si True, la función original se ejecuta primero y su
            resultado no-None gana. Si False, la nueva se ejecuta primero.
    """
    original = getattr(target_obj, hook_name, None)
    if original is None:
        setattr(target_obj, hook_name, new_fn)
        return

    if first_wins:

        @wraps(original)
        def chained(*args: P.args, **kwargs: P.kwargs) -> R | None:
            res = original(*args, **kwargs)
            if res is not None:
                return res
            return new_fn(*args, **kwargs)
    else:

        @wraps(new_fn)
        def chained(*args: P.args, **kwargs: P.kwargs) -> R | None:
            res = new_fn(*args, **kwargs)
            if res is not None:
                return res
            return original(*args, **kwargs)

    setattr(target_obj, hook_name, chained)


def chain_hook_void(
    target_obj: Any,
    hook_name: str,
    new_fn: Callable[P, None],
) -> None:
    """Encadena un hook que no retorna valor (void).

    Ambas funciones se ejecutan siempre (original primero).
    """
    original = getattr(target_obj, hook_name, None)
    if original is None:
        setattr(target_obj, hook_name, new_fn)
        return

    def chained(*args: P.args, **kwargs: P.kwargs) -> None:
        original(*args, **kwargs)
        new_fn(*args, **kwargs)

    setattr(target_obj, hook_name, chained)


def chain_hook_any(
    target_obj: Any,
    hook_name: str,
    new_fn: Callable[P, bool],
) -> None:
    """Encadena un hook que retorna bool (True = handled).

    La original se ejecuta primero; si retorna True, la nueva no se ejecuta.
    """
    original = getattr(target_obj, hook_name, None)
    if original is None:
        setattr(target_obj, hook_name, new_fn)
        return

    def chained(*args: P.args, **kwargs: P.kwargs) -> bool:
        if original(*args, **kwargs):
            return True
        return new_fn(*args, **kwargs)

    setattr(target_obj, hook_name, chained)


__all__ = [
    "get_bard_features",
    "get_bardic_inspiration_die",
    "chain_hook",
    "chain_hook_void",
    "chain_hook_any",
]
