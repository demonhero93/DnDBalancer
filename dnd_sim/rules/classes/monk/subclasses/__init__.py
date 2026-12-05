"""Subclases del Monje.

Implementadas: Ascendant Dragon (Fizban's), Astral Self (Tasha's).
La receta para añadir otra está en ``docs/receta_subclase_monk.md``.
"""
from __future__ import annotations

from .ascendant_dragon import (
    AscendantDragonFeatures,
    apply_ascendant_dragon,
)
from .astral_self import (
    AstralSelfFeatures,
    apply_astral_self,
)

__all__ = [
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "AstralSelfFeatures",
    "apply_astral_self",
]