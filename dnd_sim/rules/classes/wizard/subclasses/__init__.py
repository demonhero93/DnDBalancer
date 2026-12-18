"""Subclases del Mago (Escuelas) - PHB 2024 / TCE.

Registro de escuelas implementadas:
- Abjuration (Abjuración)
- Divination (Adivinación)
- Enchantment (Encantamiento)
- Evocation (Evocación)
- Illusion (Ilusión)
- Necromancy (Nigromancia)
- Transmutation (Transmutación)
- Bladesinger (Bladesinging) - TCE p76
- Order of Scribes - TCE p77
- War Magic - XGE p59
"""

from __future__ import annotations

from .abjuration import AbjurationFeatures, apply_abjuration
from .bladesinger import BladesingerFeatures, apply_bladesinger
from .divination import DivinationFeatures, apply_divination
from .enchantment import EnchantmentFeatures, apply_enchantment
from .evocation import EvocationFeatures, apply_evocation
from .illusion import IllusionFeatures, apply_illusion
from .necromancy import NecromancyFeatures, apply_necromancy
from .scribes import ScribesFeatures, apply_scribes
from .transmutation import TransmutationFeatures, apply_transmutation
from .war import WarMagicFeatures, apply_war

__all__ = [
    "AbjurationFeatures",
    "apply_abjuration",
    "BladesingerFeatures",
    "apply_bladesinger",
    "DivinationFeatures",
    "apply_divination",
    "EnchantmentFeatures",
    "apply_enchantment",
    "EvocationFeatures",
    "apply_evocation",
    "IllusionFeatures",
    "apply_illusion",
    "NecromancyFeatures",
    "apply_necromancy",
    "ScribesFeatures",
    "apply_scribes",
    "TransmutationFeatures",
    "apply_transmutation",
    "WarMagicFeatures",
    "apply_war",
]
