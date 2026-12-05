"""Paquete de la clase Monk (Monje): código base + subclases.

:mod:`features` concentra el código base (Martial Arts, Unarmored
Defense, Monk's Focus...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.monk import apply_monk``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Ascendant Dragon (Fizban's), Astral Self (Tasha's),
Drunken Master (Xanathar's).
La receta para añadir otra está en ``docs/receta_subclase_monk.md`` y en
``TODO.md``.
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .actions import MartialArtsBonusAction
from .features import MonkFeatures, apply_monk
from .subclasses import (
    AscendantDragonFeatures,
    apply_ascendant_dragon,
    AstralSelfFeatures,
    apply_astral_self,
    DrunkenMasterFeatures,
    apply_drunken_master,
)

#: Registro de la clase Monk con sus subclases (claves normalizadas).
MONK_CLASS = register_class(ClassDef(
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
    },
))

__all__ = ["MONK_CLASS", "MonkFeatures", "MartialArtsBonusAction",
           "apply_monk", "AscendantDragonFeatures", "apply_ascendant_dragon",
           "AstralSelfFeatures", "apply_astral_self",
           "DrunkenMasterFeatures", "apply_drunken_master"]