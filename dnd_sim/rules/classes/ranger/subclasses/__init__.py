"""Registro de subclases de Ranger (PHB 2024)."""

from collections.abc import Callable
from typing import Any

# Mapa nombre -> factory(pj, level)
_RANGER_SUBCLASSES: dict[str, Callable[[Any, int], Any]] = {}


def register_ranger_subclass(name: str, factory: Callable[[Any, int], Any]) -> None:
    """Registra una subclase de Ranger."""
    _RANGER_SUBCLASSES[name.lower()] = factory


def get_ranger_subclass(name: str) -> Callable[[Any, int], Any] | None:
    """Obtiene la factory de una subclase por nombre."""
    return _RANGER_SUBCLASSES.get(name.lower())


# Re-exportar las funciones apply para uso en ranger/__init__.py
from .beast_master import apply_beast_master  # noqa: E402
from .drakewarden import apply_drakewarden  # noqa: E402
from .fey_wanderer import apply_fey_wanderer  # noqa: E402
from .gloom_stalker import apply_gloom_stalker  # noqa: E402
from .hollow_warden import apply_hollow_warden  # noqa: E402
from .horizon_walker import apply_horizon_walker  # noqa: E402
from .hunter import apply_hunter  # noqa: E402
from .monster_slayer import apply_monster_slayer  # noqa: E402
from .swarmkeeper import apply_swarmkeeper  # noqa: E402

__all__ = [
    "register_ranger_subclass",
    "get_ranger_subclass",
    "apply_beast_master",
    "apply_hunter",
    "apply_drakewarden",
    "apply_fey_wanderer",
    "apply_gloom_stalker",
    "apply_hollow_warden",
    "apply_horizon_walker",
    "apply_monster_slayer",
    "apply_swarmkeeper",
]
