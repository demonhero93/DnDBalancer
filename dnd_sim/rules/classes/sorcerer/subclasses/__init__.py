"""Subclases de Sorcerer (Orígenes Hechiceros)."""
from __future__ import annotations

from .draconic import DraconicFeatures, apply_draconic, DRAGON_ANCESTORS, DRACONIC_SPELLS_BY_DAMAGE
from .wild_magic import WildMagicFeatures, apply_wild_magic
from .aberrant_mind import AberrantMindFeatures, apply_aberrant_mind, ABERRANT_MIND_PSIONIC_SPELLS
from .clockwork_soul import ClockworkSoulFeatures, apply_clockwork_soul, CLOCKWORK_SOUL_SPELLS
from .divine_soul import DivineSoulFeatures, apply_divine_soul, DIVINE_SOUL_AFFINITY_SPELLS
from .shadow_magic import ShadowMagicFeatures, apply_shadow_magic, SHADOW_MAGIC_SPELLS
from .storm_sorcery import StormSorceryFeatures, apply_storm_sorcery, STORM_SORCERY_SPELLS

__all__ = [
    "DraconicFeatures", "apply_draconic", "DRAGON_ANCESTORS", "DRACONIC_SPELLS_BY_DAMAGE",
    "WildMagicFeatures", "apply_wild_magic",
    "AberrantMindFeatures", "apply_aberrant_mind", "ABERRANT_MIND_PSIONIC_SPELLS",
    "ClockworkSoulFeatures", "apply_clockwork_soul", "CLOCKWORK_SOUL_SPELLS",
    "DivineSoulFeatures", "apply_divine_soul", "DIVINE_SOUL_AFFINITY_SPELLS",
    "ShadowMagicFeatures", "apply_shadow_magic", "SHADOW_MAGIC_SPELLS",
    "StormSorceryFeatures", "apply_storm_sorcery", "STORM_SORCERY_SPELLS",
]