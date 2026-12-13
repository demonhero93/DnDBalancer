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

# Subclases PHB 2024 (se registran al importar sus módulos)
from .subclasses import beast_master  # noqa: F401
from .subclasses import hunter  # noqa: F401
# Subclase Fizban's (no PHB 2024)
from .subclasses import drakewarden  # noqa: F401

#: Registro de la clase Ranger con sus subclases (claves normalizadas).
RANGER_CLASS = register_class(ClassDef(
    name="ranger",
    apply=apply_ranger,
    subclasses={
        # Se poblarán vía register_ranger_subclass al importar submódulos
    },
))

__all__ = ["RANGER_CLASS", "RangerFeatures", "apply_ranger",
           "register_ranger_subclass", "get_ranger_subclass"]