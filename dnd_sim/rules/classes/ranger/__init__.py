"""Paquete de la clase Ranger: código base + registro de sus subclases.

:mod:`features` concentra el código base (Favored Enemy, Spellcasting...). Este
``__init__`` reexporta la API de siempre (``from
dnd_sim.rules.classes.ranger import apply_ranger`` sigue igual) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base`.
"""

from __future__ import annotations

from ....core.classes import (
    ranger_prepared_spells,
)

#: Definición de lanzamiento del Ranger (PHB 2024): half caster, WIS, lista ``ranger``.
from ....core.spellcasting import SpellcastingDef
from ..base import ClassDef, SubclassDef, register_class
from .features import RangerFeatures, apply_ranger

# Subclases PHB 2024 (se registran al importar sus módulos)
# Subclases Xanathar's / PHB 2024
from .subclasses import (
    apply_beast_master,
    apply_drakewarden,
    apply_horizon_walker,
    apply_hunter,
    beast_master,  # noqa: F401
    drakewarden,  # noqa: F401 (Fizban's)
    fey_wanderer,  # noqa: F401
    get_ranger_subclass,
    gloom_stalker,  # noqa: F401
    horizon_walker,  # noqa: F401
    hunter,  # noqa: F401
    register_ranger_subclass,
)

RANGER_SPELLS = SpellcastingDef(
    progresion="half",
    caracteristica="wis",
    lista_clase="ranger",
    trucos_conocidos={},
    preparados={nivel: ranger_prepared_spells(nivel) for nivel in range(1, 21)},
    escuelas=None,
    min_level=2,
)

#: Registro de la clase Ranger con sus subclases (claves normalizadas).
RANGER_CLASS = register_class(
    ClassDef(
        name="ranger",
        apply=apply_ranger,
        subclasses={
            "beast_master": SubclassDef(
                name="Beast Master",
                class_name="ranger",
                apply=apply_beast_master,
                min_level=3,
            ),
            "hunter": SubclassDef(
                name="Hunter",
                class_name="ranger",
                apply=apply_hunter,
                min_level=3,
            ),
            "drakewarden": SubclassDef(
                name="Drakewarden (Ranger, Fizban's)",
                class_name="ranger",
                apply=apply_drakewarden,
                min_level=3,
            ),
            "horizon_walker": SubclassDef(
                name="Horizon Walker",
                class_name="ranger",
                apply=apply_horizon_walker,
                min_level=3,
            ),
        },
        spellcasting=RANGER_SPELLS,
    )
)

__all__ = [
    "RANGER_CLASS",
    "RangerFeatures",
    "apply_ranger",
    "register_ranger_subclass",
    "get_ranger_subclass",
    "apply_beast_master",
    "apply_hunter",
    "apply_drakewarden",
    "apply_fey_wanderer",
    "apply_gloom_stalker",
    "apply_horizon_walker",
    "RANGER_SPELLS",
]
