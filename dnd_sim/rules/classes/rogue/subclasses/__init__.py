"""Subclases del Pícaro.

Implementadas: Assassin (PHB 2024), Inquisitive (XGE), Mastermind (XGE),
Phantom (TCE) y Scout (XGE). La receta para añadir otra (Arcane Trickster,
Soulknife, Thief...) está en ``docs/receta_subclase_rogue.md``.
"""
from __future__ import annotations

from .assassin import ASSASSIN_TOOLS, AssassinFeatures, apply_assassin
from .inquisitive import (InquisitiveFeatures, InsightfulFightingAction,
                          apply_inquisitive)
from .mastermind import (MASTERMIND_TOOLS, MastermindFeatures,
                         apply_mastermind)
from .phantom import (PhantomFeatures, apply_phantom)
from .scout import ScoutFeatures, apply_scout

__all__ = ["ASSASSIN_TOOLS", "AssassinFeatures", "InquisitiveFeatures",
           "InsightfulFightingAction", "MASTERMIND_TOOLS",
           "MastermindFeatures", "PhantomFeatures", "ScoutFeatures",
           "apply_assassin", "apply_inquisitive", "apply_mastermind",
           "apply_phantom", "apply_scout"]
