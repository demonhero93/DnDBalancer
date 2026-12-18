"""Registro de subclases de Paladín (PHB 2024 + XGTE).

Subclases PHB 2024: Oath of Devotion, Oath of the Ancients, Oath of Vengeance,
Oath of the Crown, Oath of Glory, Oath of the Watchers.
Subclases XGTE: Oath of Conquest, Oath of Redemption.
"""

from collections.abc import Callable
from typing import Any

from .ancients import AncientsFeatures, apply_ancients
from .conquest import ConquestFeatures, apply_conquest
from .crown import CrownFeatures, apply_crown
from .devotion import DevotionFeatures, apply_devotion
from .glory import GloryFeatures, apply_glory
from .redemption import RedemptionFeatures, apply_redemption
from .vengeance import VengeanceFeatures, apply_vengeance
from .watchers import WatchersFeatures, apply_watchers

# Mapa nombre -> factory(pj, level)
_PALADIN_SUBCLASSES: dict[str, Callable[[Any, int], Any]] = {
    "devotion": apply_devotion,
    "ancients": apply_ancients,
    "vengeance": apply_vengeance,
    "crown": apply_crown,
    "glory": apply_glory,
    "watchers": apply_watchers,
    "conquest": apply_conquest,
    "redemption": apply_redemption,
}


def register_paladin_subclass(name: str, factory: Callable[[Any, int], Any]) -> None:
    """Registra una subclase de Paladín."""
    _PALADIN_SUBCLASSES[name.lower()] = factory


def get_paladin_subclass(name: str) -> Callable[[Any, int], Any] | None:
    """Obtiene la factory de una subclase por nombre."""
    return _PALADIN_SUBCLASSES.get(name.lower())


__all__ = [
    "AncientsFeatures",
    "apply_ancients",
    "ConquestFeatures",
    "apply_conquest",
    "CrownFeatures",
    "apply_crown",
    "DevotionFeatures",
    "apply_devotion",
    "GloryFeatures",
    "apply_glory",
    "RedemptionFeatures",
    "apply_redemption",
    "VengeanceFeatures",
    "apply_vengeance",
    "WatchersFeatures",
    "apply_watchers",
    "register_paladin_subclass",
    "get_paladin_subclass",
]
