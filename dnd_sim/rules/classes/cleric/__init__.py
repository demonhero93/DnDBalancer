"""Paquete de la clase Cleric (Clérigo): código base + subclases.

:mod:`features` concentra el código base (Spellcasting, Divine Order,
Channel Divinity...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.cleric import apply_cleric``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Life Domain (PHB 2024), Light Domain (PHB 2024),
Arcana Domain (SCAG 2014), Forge Domain (XGE 2014), Grave Domain (XGE 2014 / TCE 2021).
La receta para añadir otra está en ``docs/receta_subclase_cleric.md`` y en
``TODO.md``.
"""

from __future__ import annotations

from dnd_sim.core.classes.cleric import _proficiency_bonus

from ....core.classes import (
    cleric_cantrips_known,
    cleric_prepared_spells,
)
from ....core.spellcasting import SpellcastingDef
from ..base import ClassDef, SubclassDef, register_class
from .features import ClericFeatures, apply_cleric
from .subclasses import (
    ArcanaFeatures,
    ForgeFeatures,
    GraveFeatures,
    LifeFeatures,
    LightFeatures,
    OrderFeatures,
    PeaceFeatures,
    TrickeryFeatures,
    TwilightFeatures,
    WarFeatures,
    apply_arcana,
    apply_forge,
    apply_grave,
    apply_life,
    apply_light,
    apply_order,
    apply_peace,
    apply_trickery,
    apply_twilight,
    apply_war,
)

#: Definición de lanzamiento del Clérigo (PHB 2024): completo, SAB, lista ``cleric``.
CLERIC_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="wis",
    lista_clase="cleric",
    trucos_conocidos={nivel: cleric_cantrips_known(nivel) for nivel in range(1, 21)},
    preparados={nivel: cleric_prepared_spells(nivel) for nivel in range(1, 21)},
    escuelas=None,
    min_level=1,
)

#: Registro de la clase Cleric con sus subclases (claves normalizadas).
CLERIC_CLASS = register_class(
    ClassDef(
        name="cleric",
        apply=apply_cleric,
        subclasses={
            "life": SubclassDef(
                name="Life Domain",
                class_name="cleric",
                apply=apply_life,
                min_level=3,
            ),
            "light": SubclassDef(
                name="Light Domain",
                class_name="cleric",
                apply=apply_light,
                min_level=3,
            ),
            "arcana": SubclassDef(
                name="Arcana Domain",
                class_name="cleric",
                apply=apply_arcana,
                min_level=3,
            ),
            "forge": SubclassDef(
                name="Forge Domain",
                class_name="cleric",
                apply=apply_forge,
                min_level=3,
            ),
            "grave": SubclassDef(
                name="Grave Domain",
                class_name="cleric",
                apply=apply_grave,
                min_level=3,
            ),
            "order": SubclassDef(
                name="Order Domain",
                class_name="cleric",
                apply=apply_order,
                min_level=3,
            ),
            "trickery": SubclassDef(
                name="Trickery Domain",
                class_name="cleric",
                apply=apply_trickery,
                min_level=3,
            ),
            "peace": SubclassDef(
                name="Peace Domain",
                class_name="cleric",
                apply=apply_peace,
                min_level=3,
            ),
            "twilight": SubclassDef(
                name="Twilight Domain",
                class_name="cleric",
                apply=apply_twilight,
                min_level=3,
            ),
            "war": SubclassDef(
                name="War Domain",
                class_name="cleric",
                apply=apply_war,
                min_level=3,
            ),
        },
        spellcasting=CLERIC_SPELLS,
    )
)

__all__ = [
    "CLERIC_CLASS",
    "ClericFeatures",
    "apply_cleric",
    "LifeFeatures",
    "apply_life",
    "LightFeatures",
    "apply_light",
    "ArcanaFeatures",
    "apply_arcana",
    "ForgeFeatures",
    "apply_forge",
    "GraveFeatures",
    "apply_grave",
    "OrderFeatures",
    "apply_order",
    "PeaceFeatures",
    "apply_peace",
    "TwilightFeatures",
    "apply_twilight",
    "TrickeryFeatures",
    "apply_trickery",
    "WarFeatures",
    "apply_war",
    "_proficiency_bonus",
]
