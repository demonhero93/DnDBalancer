"""Paquete de la clase Monk (Monje): código base + subclases.

:mod:`features` concentra el código base (Martial Arts, Unarmored
Defense, Monk's Focus...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.monk import apply_monk``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: (pendientes - ver TODO.md). La receta
para añadir otra está en ``docs/receta_subclase_monk.md`` y en
``TODO.md``.
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .actions import MartialArtsBonusAction
from .features import MonkFeatures, apply_monk

#: Registro de la clase Monk con sus subclases (claves normalizadas).
MONK_CLASS = register_class(ClassDef(
    name="monk",
    apply=apply_monk,
    subclasses={},
))

__all__ = ["MONK_CLASS", "MonkFeatures", "MartialArtsBonusAction",
           "apply_monk"]