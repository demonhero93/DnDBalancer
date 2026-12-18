"""Paquete de la clase Wizard (Mago): código base + subclases.

:mod:`features` concentra el código base (Spellcasting, Arcane Recovery,
Spell Mastery, Signature Spells...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.wizard import apply_wizard``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: 7 Escuelas de Magia (PHB 2024) + Bladesinger (TCE) +
Order of Scribes (TCE) + War Magic (XGE).
"""

from __future__ import annotations

from ....core.classes import (
    wizard_cantrips_known,
    wizard_prepared_spells,
)
from ....core.spellcasting import SpellcastingDef
from ..base import ClassDef, SubclassDef, register_class
from .features import WizardFeatures, _añadir_hechizos_escuela, apply_wizard
from .subclasses import (
    AbjurationFeatures,
    BladesingerFeatures,
    DivinationFeatures,
    EnchantmentFeatures,
    EvocationFeatures,
    IllusionFeatures,
    NecromancyFeatures,
    ScribesFeatures,
    TransmutationFeatures,
    WarMagicFeatures,
    apply_abjuration,
    apply_bladesinger,
    apply_divination,
    apply_enchantment,
    apply_evocation,
    apply_illusion,
    apply_necromancy,
    apply_scribes,
    apply_transmutation,
    apply_war,
)

#: Definición de lanzamiento del Mago (PHB 2024): completo, INT, lista ``wizard``.
WIZARD_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="int",
    lista_clase="wizard",
    trucos_conocidos={nivel: wizard_cantrips_known(nivel) for nivel in range(1, 21)},
    preparados={nivel: wizard_prepared_spells(nivel) for nivel in range(1, 21)},
    escuelas=None,
    min_level=1,
)

#: Registro de la clase Wizard con sus subclases (claves normalizadas).
WIZARD_CLASS = register_class(
    ClassDef(
        name="wizard",
        apply=apply_wizard,
        subclasses={
            "abjuration": SubclassDef(
                name="Abjuration School",
                class_name="wizard",
                apply=apply_abjuration,
                min_level=2,
            ),
            "divination": SubclassDef(
                name="Divination School",
                class_name="wizard",
                apply=apply_divination,
                min_level=2,
            ),
            "enchantment": SubclassDef(
                name="Enchantment School",
                class_name="wizard",
                apply=apply_enchantment,
                min_level=2,
            ),
            "evocation": SubclassDef(
                name="Evocation School",
                class_name="wizard",
                apply=apply_evocation,
                min_level=2,
            ),
            "illusion": SubclassDef(
                name="Illusion School",
                class_name="wizard",
                apply=apply_illusion,
                min_level=2,
            ),
            "necromancy": SubclassDef(
                name="Necromancy School",
                class_name="wizard",
                apply=apply_necromancy,
                min_level=2,
            ),
            "transmutation": SubclassDef(
                name="Transmutation School",
                class_name="wizard",
                apply=apply_transmutation,
                min_level=2,
            ),
            "bladesinger": SubclassDef(
                name="Bladesinger",
                class_name="wizard",
                apply=apply_bladesinger,
                min_level=2,
            ),
            "scribes": SubclassDef(
                name="Order of Scribes",
                class_name="wizard",
                apply=apply_scribes,
                min_level=2,
            ),
            "war": SubclassDef(
                name="War Magic",
                class_name="wizard",
                apply=apply_war,
                min_level=2,
            ),
        },
        spellcasting=WIZARD_SPELLS,
    )
)

__all__ = [
    "WIZARD_CLASS",
    "WizardFeatures",
    "apply_wizard",
    "_añadir_hechizos_escuela",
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
