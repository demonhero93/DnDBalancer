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
from ....core.spellcasting import SpellcastingDef
from ....core.classes import (
    warlock_cantrips_known,
    warlock_prepared_spells,
)
from .features import WarlockFeatures, apply_warlock
from .subclasses import (
    ArchfeyFeatures, apply_archfey,
    CelestialFeatures, apply_celestial,
    FiendFeatures, apply_fiend,
    FathomlessFeatures, apply_fathomless,
    GenieFeatures, apply_genie,
    GreatOldOneFeatures, apply_great_old_one,
    HexbladeFeatures, apply_hexblade,
)

#: Definición de lanzamiento del Brujo (PHB 2024): completo, CHA, lista ``warlock``.
WARLOCK_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="cha",
    lista_clase="warlock",
    trucos_conocidos={
        nivel: warlock_cantrips_known(nivel)
        for nivel in range(1, 21)
    },
    preparados={
        nivel: warlock_prepared_spells(nivel)
        for nivel in range(1, 21)
    },
    escuelas=None,
    min_level=1,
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
]
