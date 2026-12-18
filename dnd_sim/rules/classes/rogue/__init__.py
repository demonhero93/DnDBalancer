"""Paquete de la clase Rogue (Pícaro): código base + subclases.

:mod:`features` concentra el código base (Sneak Attack, Cunning
Action, Cunning Strike, defensas...). Este ``__init__`` reexporta la
API (``from dnd_sim.rules.classes.rogue import apply_rogue``) y
declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: Assassin, Inquisitive, Mastermind, Phantom, Scout,
Soulknife, Swashbuckler y Thief. La receta
para añadir otra (Arcane Trickster...) está en
``docs/receta_subclase_rogue.md`` y en ``TODO.md``.
"""

from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .actions import CunningHideAction, SteadyAimAction
from .features import RogueFeatures, apply_rogue
from .subclasses import (
    ARCANE_TRICKSTER_SPELLS,
    ArcaneTricksterFeatures,
    AssassinFeatures,
    InquisitiveFeatures,
    InsightfulFightingAction,
    MastermindFeatures,
    PhantomFeatures,
    ScoutFeatures,
    SoulknifeFeatures,
    SwashbucklerFeatures,
    ThiefFeatures,
    apply_arcane_trickster,
    apply_assassin,
    apply_inquisitive,
    apply_mastermind,
    apply_phantom,
    apply_scout,
    apply_soulknife,
    apply_swashbuckler,
    apply_thief,
)

#: Registro de la clase Rogue con sus subclases (claves normalizadas).
ROGUE_CLASS = register_class(
    ClassDef(
        name="rogue",
        apply=apply_rogue,
        subclasses={
            "arcane_trickster": SubclassDef(
                name="Arcane Trickster",
                class_name="rogue",
                min_level=3,
                apply=apply_arcane_trickster,
                spellcasting=ARCANE_TRICKSTER_SPELLS,
            ),
            "assassin": SubclassDef(
                name="Assassin",
                class_name="rogue",
                min_level=3,
                apply=apply_assassin,
            ),
            "inquisitive": SubclassDef(
                name="Inquisitive",
                class_name="rogue",
                min_level=3,
                apply=apply_inquisitive,
            ),
            "mastermind": SubclassDef(
                name="Mastermind",
                class_name="rogue",
                min_level=3,
                apply=apply_mastermind,
            ),
            "phantom": SubclassDef(
                name="Phantom",
                class_name="rogue",
                min_level=3,
                apply=apply_phantom,
            ),
            "scout": SubclassDef(
                name="Scout",
                class_name="rogue",
                min_level=3,
                apply=apply_scout,
            ),
            "soulknife": SubclassDef(
                name="Soulknife",
                class_name="rogue",
                min_level=3,
                apply=apply_soulknife,
            ),
            "swashbuckler": SubclassDef(
                name="Swashbuckler",
                class_name="rogue",
                min_level=3,
                apply=apply_swashbuckler,
            ),
            "thief": SubclassDef(
                name="Thief",
                class_name="rogue",
                min_level=3,
                apply=apply_thief,
            ),
        },
    )
)

__all__ = [
    "ARCANE_TRICKSTER_SPELLS",
    "ArcaneTricksterFeatures",
    "AssassinFeatures",
    "CunningHideAction",
    "InquisitiveFeatures",
    "InsightfulFightingAction",
    "MastermindFeatures",
    "PhantomFeatures",
    "ROGUE_CLASS",
    "RogueFeatures",
    "ScoutFeatures",
    "SoulknifeFeatures",
    "SteadyAimAction",
    "SwashbucklerFeatures",
    "ThiefFeatures",
    "apply_arcane_trickster",
    "apply_assassin",
    "apply_inquisitive",
    "apply_mastermind",
    "apply_phantom",
    "apply_rogue",
    "apply_scout",
    "apply_soulknife",
    "apply_swashbuckler",
    "apply_thief",
]
