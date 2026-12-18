"""Subclases del Clérigo (Dominios): registro de dominios implementados.

Dominios PHB 2024: Life, Light, Trickery, War, Knowledge, Nature, Tempest, etc.
Dominio SCAG 2014: Arcana (sin versión 2024).
Dominio XGE 2014: Forge (sin versión 2024), Grave (XGE 2014 / TCE 2021).
Dominio TCoE 2021: Order, Peace, Twilight (sin versión 2024).
Cada uno se añade siguiendo ``docs/receta_subclase_cleric.md``.
"""

from __future__ import annotations

from .arcana import ArcanaFeatures, apply_arcana
from .forge import ForgeFeatures, apply_forge
from .grave import GraveFeatures, apply_grave
from .life import LifeFeatures, apply_life
from .light import LightFeatures, apply_light
from .order import OrderFeatures, apply_order
from .peace import PeaceFeatures, apply_peace
from .trickery import TrickeryFeatures, apply_trickery
from .twilight import TwilightFeatures, apply_twilight
from .war import WarFeatures, apply_war

__all__ = [
    "LifeFeatures",
    "apply_life",
    "LightFeatures",
    "apply_light",
    "ArcanaFeatures",
    "apply_arcana",
    "ForgeFeatures",
    "apply_forge",
    "GraveFeatures",
    "apply_grave",
    "OrderFeatures",
    "apply_order",
    "PeaceFeatures",
    "apply_peace",
    "TrickeryFeatures",
    "apply_trickery",
    "TwilightFeatures",
    "apply_twilight",
    "WarFeatures",
    "apply_war",
]
