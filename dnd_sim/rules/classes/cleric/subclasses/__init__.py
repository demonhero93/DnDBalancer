"""Subclases del Clérigo (Dominios): registro de dominios implementados.

Dominios PHB 2024: Life, Light, Trickery, War, Knowledge, Nature, Tempest, etc.
Dominio SCAG 2014: Arcana (sin versión 2024).
Dominio XGE 2014: Forge (sin versión 2024), Grave (XGE 2014 / TCE 2021).
Cada uno se añade siguiendo ``docs/receta_subclase_cleric.md``.
"""
from __future__ import annotations

from .life import LifeFeatures, apply_life
from .light import LightFeatures, apply_light
from .arcana import ArcanaFeatures, apply_arcana
from .forge import ForgeFeatures, apply_forge
from .grave import GraveFeatures, apply_grave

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
]