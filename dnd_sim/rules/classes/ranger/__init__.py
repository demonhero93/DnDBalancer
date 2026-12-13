"""Paquete de la clase Ranger: código base + registro de sus subclases.

:mod:`features` concentra el código base (Favored Enemy, Spellcasting...). Este
``__init__`` reexporta la API de siempre (``from
dnd_sim.rules.classes.ranger import apply_ranger`` sigue igual) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base`.
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .features import RangerFeatures, apply_ranger
from .subclasses import (
    register_ranger_subclass,
    get_ranger_subclass,
)
from .subclasses import (
    apply_beast_master,
    apply_hunter,
    apply_drakewarden,
)
from ....core.classes.ranger import make_ranger_spellcasting_def

# Subclases PHB 2024 (se registran al importar sus módulos)
from .subclasses import beast_master  # noqa: F401
from .subclasses import hunter  # noqa: F401
# Subclase Fizban's (no PHB 2024)
from .subclasses import drakewarden  # noqa: F401

#: Definición de lanzamiento del Ranger (PHB 2024): half caster, WIS, lista ``ranger``.
from ....core.spellcasting import SpellcastingDef
from ....core.classes import (
    ranger_prepared_spells,
    ranger_extra_attacks_for,
)

RANGER_SPELLS = SpellcastingDef(
    progresion="half",
    caracteristica="wis",
    lista_clase="ranger",
    trucos_conocidos={},
    preparados={
        nivel: ranger_prepared_spells(nivel)
        for nivel in range(1, 21)
    },
    escuelas=None,
    min_level=2,
)

#: Registro de la clase Ranger con sus subclases (claves normalizadas).
RANGER_CLASS = register_class(ClassDef(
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
    },
    spellcasting=RANGER_SPELLS,
))

__all__ = ["RANGER_CLASS", "RangerFeatures", "apply_ranger",
           "register_ranger_subclass", "get_ranger_subclass",
           "apply_beast_master", "apply_hunter", "apply_drakewarden",
           "RANGER_SPELLS"]