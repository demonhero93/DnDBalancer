"""Subclases del Pícaro (PHB 2024).

Implementada: Assassin. La receta para añadir otra (Arcane Trickster,
Soulknife, Thief...) está en ``docs/clases/rogue.md``.
"""
from __future__ import annotations

from .assassin import ASSASSIN_TOOLS, AssassinFeatures, apply_assassin

__all__ = ["ASSASSIN_TOOLS", "AssassinFeatures", "apply_assassin"]
