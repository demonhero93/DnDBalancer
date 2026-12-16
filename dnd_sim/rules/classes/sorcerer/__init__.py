"""Paquete de la clase Sorcerer (Hechicero): código base + subclases.

:mod:`features` concentra el código base (Spellcasting, Font of Magic,
Metamagic, Sorcerous Restoration...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.sorcerer import apply_sorcerer``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases (Orígenes Hechiceros): Draconic Bloodline, Wild Magic, Aberrant Mind,
Clockwork Soul, Divine Soul, Shadow Magic, Storm Sorcery.
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from ....core.spellcasting import SpellcastingDef
from ....core.classes.sorcerer import (
    sorcerer_cantrips_known,
    sorcerer_prepared_spells,
    SORCERY_POINTS_BY_LEVEL,
    sorcery_points_max,
    METAMAGIC_COSTS,
    METAMAGIC_KNOWN,
    metamagic_known_count,
    SPELL_SLOT_COST,
    max_creatable_slot_level,
    slot_to_sorcery_points,
    sorcerous_restoration_points,
    SORCERER_FEATURES,
    SORCERER_SKILLS,
    SORCERER_SAVES,
    SORCERER_SUBCLASS_LEVEL,
    SORCERER_SUBCLASS_FEATURE_LEVELS,
    DRACONIC_FIRE_SPELLS,
    ABERRANT_MIND_PSIONIC_SPELLS,
    CLOCKWORK_SOUL_SPELLS,
    DIVINE_SOUL_AFFINITY_SPELLS,
    SHADOW_MAGIC_SPELLS,
    STORM_SORCERY_SPELLS,
    WILD_MAGIC_SURGE_TABLE,
    WILD_MAGIC_SURGE_D100,
    SORCERER_SPELLS as CORE_SORCERER_SPELLS,
)
from .features import SorcererFeatures, apply_sorcerer, _añadir_hechizos_origen
from .actions import FontOfMagicAction, MetamagicAction
from .subclasses import (DraconicFeatures, apply_draconic,
                         WildMagicFeatures, apply_wild_magic,
                         AberrantMindFeatures, apply_aberrant_mind,
                         ClockworkSoulFeatures, apply_clockwork_soul,
                         DivineSoulFeatures, apply_divine_soul,
                         ShadowMagicFeatures, apply_shadow_magic,
                         StormSorceryFeatures, apply_storm_sorcery)

#: Definición de lanzamiento del Hechicero (PHB 2024): completo, CHA, lista ``sorcerer``.
SORCERER_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="cha",
    lista_clase="sorcerer",
    trucos_conocidos={
        nivel: sorcerer_cantrips_known(nivel)
        for nivel in range(1, 21)
    },
    preparados={
        nivel: sorcerer_prepared_spells(nivel)
        for nivel in range(1, 21)
    },
    escuelas=None,
    min_level=1,
)

#: Registro de la clase Sorcerer con sus subclases (claves normalizadas).
SORCERER_CLASS = register_class(ClassDef(
    name="sorcerer",
    apply=apply_sorcerer,
    subclasses={
        "draconic": SubclassDef(
            name="Draconic Bloodline",
            class_name="sorcerer",
            min_level=3,
            apply=apply_draconic,
        ),
        "wild_magic": SubclassDef(
            name="Wild Magic",
            class_name="sorcerer",
            min_level=3,
            apply=apply_wild_magic,
        ),
        "aberrant_mind": SubclassDef(
            name="Aberrant Mind",
            class_name="sorcerer",
            min_level=3,
            apply=apply_aberrant_mind,
        ),
        "clockwork_soul": SubclassDef(
            name="Clockwork Soul",
            class_name="sorcerer",
            min_level=3,
            apply=apply_clockwork_soul,
        ),
        "divine_soul": SubclassDef(
            name="Divine Soul",
            class_name="sorcerer",
            min_level=3,
            apply=apply_divine_soul,
        ),
        "shadow_magic": SubclassDef(
            name="Shadow Magic",
            class_name="sorcerer",
            min_level=3,
            apply=apply_shadow_magic,
        ),
        "storm_sorcery": SubclassDef(
            name="Storm Sorcery",
            class_name="sorcerer",
            min_level=3,
            apply=apply_storm_sorcery,
        ),
    },
    spellcasting=SORCERER_SPELLS,
))

__all__ = ["SORCERER_CLASS", "SorcererFeatures", "apply_sorcerer", "SORCERER_SPELLS",
           "_añadir_hechizos_origen",
           "FontOfMagicAction", "MetamagicAction",
           "DraconicFeatures", "apply_draconic",
           "WildMagicFeatures", "apply_wild_magic",
           "AberrantMindFeatures", "apply_aberrant_mind",
           "ClockworkSoulFeatures", "apply_clockwork_soul",
           "DivineSoulFeatures", "apply_divine_soul",
           "ShadowMagicFeatures", "apply_shadow_magic",
           "StormSorceryFeatures", "apply_storm_sorcery",
           # Core symbols re-exported
           "sorcerer_cantrips_known", "sorcerer_prepared_spells",
           "SORCERY_POINTS_BY_LEVEL", "sorcery_points_max",
           "METAMAGIC_COSTS", "METAMAGIC_KNOWN", "metamagic_known_count",
           "SPELL_SLOT_COST", "max_creatable_slot_level", "slot_to_sorcery_points",
           "sorcerous_restoration_points",
           "SORCERER_FEATURES",
           "SORCERER_SKILLS", "SORCERER_SAVES",
           "SORCERER_SUBCLASS_LEVEL", "SORCERER_SUBCLASS_FEATURE_LEVELS",
           "DRACONIC_FIRE_SPELLS", "ABERRANT_MIND_PSIONIC_SPELLS",
           "CLOCKWORK_SOUL_SPELLS", "DIVINE_SOUL_AFFINITY_SPELLS",
           "SHADOW_MAGIC_SPELLS", "STORM_SORCERY_SPELLS",
           "WILD_MAGIC_SURGE_TABLE", "WILD_MAGIC_SURGE_D100",
           "SORCERER_SPELLS as CORE_SORCERER_SPELLS",
           "SORCERER_SPELLS"]