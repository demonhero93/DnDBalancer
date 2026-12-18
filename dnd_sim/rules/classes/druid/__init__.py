"""Paquete de la clase Druid (Druida): código base + subclases.

:mod:`features` concentra el código base (Spellcasting, Wild Shape,
Wild Companion, Timeless Body, Beast Spells, Archdruid). Este
``__init__`` reexporta la API (``from dnd_sim.rules.classes.druid import apply_druid``)
y declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Circle of the Land (PHB 2024), Circle of the Moon (PHB 2024),
Circle of the Sea (PHB 2024), Circle of the Stars (PHB 2024),
Circle of Spores (PHB 2024), Circle of the Dreams (XGE),
Circle of the Shepherd (XGE), Circle of the Wildfire (TCE).
"""

from __future__ import annotations

from dnd_sim.core.classes import (
    druid_cantrips_known,
    druid_prepared_spells,
)
from dnd_sim.core.spellcasting import SpellcastingDef
from dnd_sim.rules.classes.base import ClassDef, SubclassDef, register_class

from .features import DruidFeatures, apply_druid
from .subclasses import (
    DreamsFeatures,
    LandFeatures,
    MoonFeatures,
    SeaFeatures,
    ShepherdFeatures,
    SporesFeatures,
    StarsFeatures,
    WildfireFeatures,
    apply_dreams,
    apply_land,
    apply_moon,
    apply_sea,
    apply_shepherd,
    apply_spores,
    apply_stars,
    apply_wildfire,
)

#: Definición de lanzamiento del Druida (PHB 2024): completo, SAB, lista ``druid``.
DRUID_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="wis",
    lista_clase="druid",
    trucos_conocidos={nivel: druid_cantrips_known(nivel) for nivel in range(1, 21)},
    preparados={nivel: druid_prepared_spells(nivel) for nivel in range(1, 21)},
    escuelas=None,
    min_level=1,
)

#: Registro de la clase Druid con sus subclases (claves normalizadas).
DRUID_CLASS = register_class(
    ClassDef(
        name="druid",
        apply=apply_druid,
        subclasses={
            "land": SubclassDef(
                name="Circle of the Land",
                class_name="druid",
                apply=apply_land,
                min_level=3,
            ),
            "moon": SubclassDef(
                name="Circle of the Moon",
                class_name="druid",
                apply=apply_moon,
                min_level=3,
            ),
            "sea": SubclassDef(
                name="Circle of the Sea",
                class_name="druid",
                apply=apply_sea,
                min_level=3,
            ),
            "stars": SubclassDef(
                name="Circle of the Stars",
                class_name="druid",
                apply=apply_stars,
                min_level=3,
            ),
            "spores": SubclassDef(
                name="Circle of Spores",
                class_name="druid",
                apply=apply_spores,
                min_level=3,
            ),
            "dreams": SubclassDef(
                name="Circle of the Dreams",
                class_name="druid",
                apply=apply_dreams,
                min_level=3,
            ),
            "shepherd": SubclassDef(
                name="Circle of the Shepherd",
                class_name="druid",
                apply=apply_shepherd,
                min_level=3,
            ),
            "wildfire": SubclassDef(
                name="Circle of the Wildfire",
                class_name="druid",
                apply=apply_wildfire,
                min_level=3,
            ),
        },
        spellcasting=DRUID_SPELLS,
    )
)

__all__ = [
    "DRUID_CLASS",
    "DruidFeatures",
    "apply_druid",
    "LandFeatures",
    "apply_land",
    "MoonFeatures",
    "apply_moon",
    "SeaFeatures",
    "apply_sea",
    "StarsFeatures",
    "apply_stars",
    "SporesFeatures",
    "apply_spores",
    "DreamsFeatures",
    "apply_dreams",
    "ShepherdFeatures",
    "apply_shepherd",
    "WildfireFeatures",
    "apply_wildfire",
]
