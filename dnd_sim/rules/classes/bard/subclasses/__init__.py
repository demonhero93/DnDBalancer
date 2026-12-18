"""Subclases de Bardo (Colleges) - PHB 2024 / TCE 2020/2021 / XGE 2017.

College of Lore, College of Valor, College of Creation, College of Dance,
College of Eloquence, College of Glamour, College of Spirits, College of Swords,
College of Whispers.
"""

from __future__ import annotations

from .creation import AnimatedObject, CreationFeatures, apply_creation
from .dance import DanceFeatures, apply_dance
from .eloquence import EloquenceFeatures, apply_eloquence
from .glamour import GlamourFeatures, apply_glamour
from .lore import LoreFeatures, apply_lore
from .spirits import SpiritsFeatures, apply_spirits
from .swords import SwordsFeatures, apply_swords
from .valor import ValorFeatures, apply_valor
from .whispers import WhispersFeatures, apply_whispers

__all__ = [
    "LoreFeatures",
    "apply_lore",
    "ValorFeatures",
    "apply_valor",
    "CreationFeatures",
    "apply_creation",
    "AnimatedObject",
    "DanceFeatures",
    "apply_dance",
    "EloquenceFeatures",
    "apply_eloquence",
    "GlamourFeatures",
    "apply_glamour",
    "SpiritsFeatures",
    "apply_spirits",
    "SwordsFeatures",
    "apply_swords",
    "WhispersFeatures",
    "apply_whispers",
]
