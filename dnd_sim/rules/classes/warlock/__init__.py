"""Paquete de la clase Brujo (Warlock): código base + subclases.

:mod:`features` concentra el código base (Pact Magic, Eldritch Invocations,
Pact Boon...). Este ``__init__`` reexporta la API
(``from dnd_sim.rules.classes.warlock import apply_warlock``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Archfey, Fiend, Great Old One, Hexblade, Celestial, Fathomless (PHB 2024 / TCE).
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from ....core.classes import (
    warlock_cantrips_known,
    warlock_prepared_spells,
)
from ....core.classes.warlock import WARLOCK_SPELLS
from .features import WarlockFeatures, apply_warlock
from .subclasses import (
    ArchfeyFeatures, apply_archfey,
    CelestialFeatures, apply_celestial,
    FiendFeatures, apply_fiend,
    FathomlessFeatures, apply_fathomless,
    GenieFeatures, apply_genie,
    GreatOldOneFeatures, apply_great_old_one,
    HexbladeFeatures, apply_hexblade,
    UndeadFeatures, apply_undead,
    UndyingFeatures, apply_undying,
)

#: Registro de la clase Brujo con sus subclases (claves normalizadas).
WARLOCK_CLASS = register_class(ClassDef(
    name="warlock",
    apply=apply_warlock,
    subclasses={
        "archfey": SubclassDef(
            name="Archfey",
            class_name="warlock",
            min_level=1,
            apply=apply_archfey,
        ),
        "fiend": SubclassDef(
            name="Fiend",
            class_name="warlock",
            min_level=1,
            apply=apply_fiend,
        ),
        "great_old_one": SubclassDef(
            name="Great Old One",
            class_name="warlock",
            min_level=1,
            apply=apply_great_old_one,
        ),
        "hexblade": SubclassDef(
            name="Hexblade",
            class_name="warlock",
            min_level=1,
            apply=apply_hexblade,
        ),
        "celestial": SubclassDef(
            name="Celestial",
            class_name="warlock",
            min_level=1,
            apply=apply_celestial,
        ),
        "fathomless": SubclassDef(
            name="Fathomless",
            class_name="warlock",
            min_level=1,
            apply=apply_fathomless,
        ),
        "genie": SubclassDef(
            name="Genie",
            class_name="warlock",
            min_level=1,
            apply=apply_genie,
        ),
        "undead": SubclassDef(
            name="Undead",
            class_name="warlock",
            min_level=3,
            apply=apply_undead,
        ),
        "undying": SubclassDef(
            name="Undying",
            class_name="warlock",
            min_level=1,
            apply=apply_undying,
        ),
    },
    spellcasting=WARLOCK_SPELLS,
))

__all__ = [
    "WARLOCK_CLASS", "WarlockFeatures", "apply_warlock",
    "ArchfeyFeatures", "apply_archfey",
    "CelestialFeatures", "apply_celestial",
    "FiendFeatures", "apply_fiend",
    "FathomlessFeatures", "apply_fathomless",
    "GenieFeatures", "apply_genie",
    "GreatOldOneFeatures", "apply_great_old_one",
    "HexbladeFeatures", "apply_hexblade",
    "UndeadFeatures", "apply_undead",
    "UndyingFeatures", "apply_undying",
]