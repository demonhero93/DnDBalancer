"""Subclases del Pícaro.

Implementadas: Assassin (PHB 2024) e Inquisitive (XGE). La receta para
añadir otra (Arcane Trickster, Soulknife, Thief...) está en
``docs/clases/rogue.md``.
"""
from __future__ import annotations

from .assassin import ASSASSIN_TOOLS, AssassinFeatures, apply_assassin
from .inquisitive import (InquisitiveFeatures, InsightfulFightingAction,
                          apply_inquisitive)

__all__ = ["ASSASSIN_TOOLS", "AssassinFeatures", "InquisitiveFeatures",
           "InsightfulFightingAction", "apply_assassin", "apply_inquisitive"]
