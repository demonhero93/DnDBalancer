"""Subclases del Monje.

Implementadas: Ascendant Dragon (Fizban's). La receta
para añadir otra está en ``docs/receta_subclase_monk.md``.
"""
from __future__ import annotations

from .ascendant_dragon import (
    AscendantDragonFeatures,
    apply_ascendant_dragon,
)

__all__ = [
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
]