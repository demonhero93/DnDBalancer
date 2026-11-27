"""Paquete de la clase Rogue (Pícaro): código base + subclases.

:mod:`features` concentra el código base (Sneak Attack, Cunning
Action, Cunning Strike, defensas...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.rogue import apply_rogue``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: de momento NINGUNA. La receta para añadir una (Arcane
Trickster, Assassin, Soulknife, Thief...) está en
``docs/clases/rogue.md`` y en ``TODO.md``.
"""
from __future__ import annotations

from ..base import ClassDef, register_class
from .actions import CunningHideAction, SteadyAimAction
from .features import RogueFeatures, apply_rogue

#: Registro de la clase Rogue con sus subclases (claves normalizadas).
ROGUE_CLASS = register_class(ClassDef(
    name="rogue",
    apply=apply_rogue,
    subclasses={},
))

__all__ = ["CunningHideAction", "ROGUE_CLASS", "RogueFeatures",
           "SteadyAimAction", "apply_rogue"]
