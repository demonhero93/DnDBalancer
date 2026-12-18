"""Paquete de la clase Monk (Monje): código base + subclases.

:mod:`features` concentra el código base (Martial Arts, Unarmored
Defense, Monk's Focus...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.monk import apply_monk``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Ascendant Dragon (Fizban's), Astral Self (Tasha's),
Drunken Master (Xanathar's), Warrior of the Elements (PHB 2024),
Way of the Kensei (Xanathar's), Way of the Long Death (SCAG),
Warrior of Mercy (PHB 2024), Warrior of the Open Hand (PHB 2024),
Warrior of Shadow (PHB 2024), Way of the Sun Soul (SCAG/XGE).
La receta para añadir otra está en ``docs/receta_subclase_monk.md`` y en
``TODO.md``.
"""

from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .actions import MartialArtsBonusAction
from .features import MonkFeatures, apply_monk
from .subclasses import (
    AscendantDragonFeatures,
    AstralSelfFeatures,
    DrunkenMasterFeatures,
    ElementsFeatures,
    KenseiFeatures,
    LongDeathFeatures,
    MercyFeatures,
    OpenHandFeatures,
    ShadowFeatures,
    SunSoulFeatures,
    apply_ascendant_dragon,
    apply_astral_self,
    apply_drunken_master,
    apply_elements,
    apply_kensei,
    apply_long_death,
    apply_mercy,
    apply_open_hand,
    apply_shadow,
    apply_sun_soul,
)

#: Registro de la clase Monk con sus subclases (claves normalizadas).
MONK_CLASS = register_class(
    ClassDef(
        name="monk",
        apply=apply_monk,
        subclasses={
            "ascendant_dragon": SubclassDef(
                name="Ascendant Dragon",
                class_name="monk",
                min_level=3,
                apply=apply_ascendant_dragon,
            ),
            "astral_self": SubclassDef(
                name="Astral Self",
                class_name="monk",
                min_level=3,
                apply=apply_astral_self,
            ),
            "drunken_master": SubclassDef(
                name="Drunken Master",
                class_name="monk",
                min_level=3,
                apply=apply_drunken_master,
            ),
            "elements": SubclassDef(
                name="Warrior of the Elements",
                class_name="monk",
                min_level=3,
                apply=apply_elements,
            ),
            "kensei": SubclassDef(
                name="Kensei",
                class_name="monk",
                min_level=3,
                apply=apply_kensei,
            ),
            "long_death": SubclassDef(
                name="Long Death",
                class_name="monk",
                min_level=3,
                apply=apply_long_death,
            ),
            "mercy": SubclassDef(
                name="Warrior of Mercy",
                class_name="monk",
                min_level=3,
                apply=apply_mercy,
            ),
            "open_hand": SubclassDef(
                name="Warrior of the Open Hand",
                class_name="monk",
                min_level=3,
                apply=apply_open_hand,
            ),
            "shadow": SubclassDef(
                name="Warrior of Shadow",
                class_name="monk",
                min_level=3,
                apply=apply_shadow,
            ),
            "sun_soul": SubclassDef(
                name="Way of the Sun Soul",
                class_name="monk",
                min_level=3,
                apply=apply_sun_soul,
            ),
        },
    )
)

__all__ = [
    "MONK_CLASS",
    "MonkFeatures",
    "MartialArtsBonusAction",
    "apply_monk",
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "AstralSelfFeatures",
    "apply_astral_self",
    "DrunkenMasterFeatures",
    "apply_drunken_master",
    "ElementsFeatures",
    "apply_elements",
    "KenseiFeatures",
    "apply_kensei",
    "LongDeathFeatures",
    "apply_long_death",
    "MercyFeatures",
    "apply_mercy",
    "OpenHandFeatures",
    "apply_open_hand",
    "ShadowFeatures",
    "apply_shadow",
    "SunSoulFeatures",
    "apply_sun_soul",
]
