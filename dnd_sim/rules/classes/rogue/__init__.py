"""Paquete de la clase Rogue (Pícaro): código base + subclases.

:mod:`features` concentra el código base (Sneak Attack, Cunning
Action, Cunning Strike, defensas...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.rogue import apply_rogue``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Assassin. La receta para añadir otra (Arcane Trickster,
Soulknife, Thief...) está en ``docs/clases/rogue.md`` y en ``TODO.md``.
"""
from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .actions import CunningHideAction, SteadyAimAction
from .features import RogueFeatures, apply_rogue
from .subclasses import AssassinFeatures, apply_assassin

#: Registro de la clase Rogue con sus subclases (claves normalizadas).
ROGUE_CLASS = register_class(ClassDef(
    name="rogue",
    apply=apply_rogue,
    subclasses={
        "assassin": SubclassDef(
            name="Assassin", class_name="rogue",
            min_level=3, apply=apply_assassin,
        ),
    },
))

__all__ = ["AssassinFeatures", "CunningHideAction", "ROGUE_CLASS",
           "RogueFeatures", "SteadyAimAction", "apply_assassin",
           "apply_rogue"]
