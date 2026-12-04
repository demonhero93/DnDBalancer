"""Subclases del Pícaro.

Implementadas: Assassin (PHB 2024), Inquisitive (XGE), Mastermind (XGE),
Phantom (TCE), Scout (XGE), Soulknife (PHB 2024) y Swashbuckler (XGE).
La receta para añadir otra (Arcane Trickster, Thief...) está en
``docs/receta_subclase_rogue.md``.
"""
from __future__ import annotations

from .assassin import ASSASSIN_TOOLS, AssassinFeatures, apply_assassin
from .inquisitive import (InquisitiveFeatures, InsightfulFightingAction,
                          apply_inquisitive)
from .mastermind import (MASTERMIND_TOOLS, MastermindFeatures,
                         apply_mastermind)
from .phantom import (PhantomFeatures, apply_phantom)
from .scout import ScoutFeatures, apply_scout
from .soulknife import SoulknifeFeatures, apply_soulknife
from .swashbuckler import SwashbucklerFeatures, apply_swashbuckler

__all__ = ["ASSASSIN_TOOLS", "AssassinFeatures", "InquisitiveFeatures",
           "InsightfulFightingAction", "MASTERMIND_TOOLS",
           "MastermindFeatures", "PhantomFeatures", "ScoutFeatures",
           "SoulknifeFeatures", "SwashbucklerFeatures",
           "apply_assassin", "apply_inquisitive", "apply_mastermind",
           "apply_phantom", "apply_scout", "apply_soulknife",
           "apply_swashbuckler"]
