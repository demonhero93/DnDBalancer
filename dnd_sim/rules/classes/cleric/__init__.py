"""Paquete de la clase Cleric (Clérigo): código base + subclases.

:mod:`features` concentra el código base (Spellcasting, Divine Order,
Channel Divinity...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.cleric import apply_cleric``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Life Domain (PHB 2024). Light, Trickery, War pendientes.
La receta para añadir otra está en ``docs/receta_subclase_cleric.md`` y en
``TODO.md``.
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from ....core.spellcasting import SpellcastingDef
from ....core.classes import (
    cleric_cantrips_known,
    cleric_prepared_spells,
)
from .features import ClericFeatures, apply_cleric
from .subclasses import LifeFeatures, apply_life

#: Definición de lanzamiento del Clérigo (PHB 2024): completo, SAB, lista ``cleric``.
CLERIC_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="wis",
    lista_clase="cleric",
    trucos_conocidos={
        nivel: cleric_cantrips_known(nivel)
        for nivel in range(1, 21)
    },
    preparados={
        nivel: cleric_prepared_spells(nivel)
        for nivel in range(1, 21)
    },
    escuelas=None,
    min_level=1,
)

#: Registro de la clase Cleric con sus subclases (claves normalizadas).
CLERIC_CLASS = register_class(ClassDef(
    name="cleric",
    apply=apply_cleric,
    subclasses={
        "life": SubclassDef(
            name="Life Domain",
            class_name="cleric",
            apply=apply_life,
            min_level=3,
        ),
    },
    spellcasting=CLERIC_SPELLS,
))

__all__ = ["CLERIC_CLASS", "ClericFeatures", "apply_cleric", "LifeFeatures", "apply_life"]