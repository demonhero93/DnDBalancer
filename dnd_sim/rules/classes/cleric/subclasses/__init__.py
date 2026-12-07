"""Subclases del Clérigo (Dominios): registro de dominios implementados.

Dominios PHB 2024: Life, Light, Trickery, War, Knowledge, Nature, Tempest, etc.
Cada uno se añade siguiendo ``docs/receta_subclase_cleric.md``.
"""
from __future__ import annotations

from .life import LifeFeatures, apply_life

__all__ = [
    "LifeFeatures",
    "apply_life",
]