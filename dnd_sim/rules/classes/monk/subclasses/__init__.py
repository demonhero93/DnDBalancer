"""Subclases del Monje.

Implementadas: Ascendant Dragon (Fizban's), Astral Self (Tasha's),
Drunken Master (Xanathar's).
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
from .drunken_master import (
    DrunkenMasterFeatures,
    apply_drunken_master,
)

__all__ = [
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "AstralSelfFeatures",
    "apply_astral_self",
    "DrunkenMasterFeatures",
    "apply_drunken_master",
]