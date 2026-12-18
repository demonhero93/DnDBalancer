"""Subclases de Sorcerer (Orígenes Hechiceros)."""

from __future__ import annotations

from .aberrant_mind import ABERRANT_MIND_PSIONIC_SPELLS, AberrantMindFeatures, apply_aberrant_mind
from .clockwork_soul import CLOCKWORK_SOUL_SPELLS, ClockworkSoulFeatures, apply_clockwork_soul
from .divine_soul import DIVINE_SOUL_AFFINITY_SPELLS, DivineSoulFeatures, apply_divine_soul
from .draconic import DRACONIC_SPELLS_BY_DAMAGE, DRAGON_ANCESTORS, DraconicFeatures, apply_draconic
from .shadow_magic import SHADOW_MAGIC_SPELLS, ShadowMagicFeatures, apply_shadow_magic
from .storm_sorcery import STORM_SORCERY_SPELLS, StormSorceryFeatures, apply_storm_sorcery
from .wild_magic import WildMagicFeatures, apply_wild_magic

__all__ = [
    "DraconicFeatures",
    "apply_draconic",
    "DRAGON_ANCESTORS",
    "DRACONIC_SPELLS_BY_DAMAGE",
    "WildMagicFeatures",
    "apply_wild_magic",
    "AberrantMindFeatures",
    "apply_aberrant_mind",
    "ABERRANT_MIND_PSIONIC_SPELLS",
    "ClockworkSoulFeatures",
    "apply_clockwork_soul",
    "CLOCKWORK_SOUL_SPELLS",
    "DivineSoulFeatures",
    "apply_divine_soul",
    "DIVINE_SOUL_AFFINITY_SPELLS",
    "ShadowMagicFeatures",
    "apply_shadow_magic",
    "SHADOW_MAGIC_SPELLS",
    "StormSorceryFeatures",
    "apply_storm_sorcery",
    "STORM_SORCERY_SPELLS",
]
