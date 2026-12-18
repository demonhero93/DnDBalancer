"""Paquete de la clase Fighter (Guerrero): código base + sus subclases.

:mod:`features` concentra el código base (Second Wind, Action Surge,
Extra Attack...). Este ``__init__`` reexporta la API (``from
dnd_sim.rules.classes.fighter import apply_fighter``) y declara la
clase en el registro genérico de :mod:`dnd_sim.rules.classes.base` con
su tabla de subclases (Arcane Archer, Battle Master, Cavalier,
Champion, Eldritch Knight, Psi Warrior, Rune Knight y Samurai; ver
``TODO.md`` para la receta).
"""

from __future__ import annotations

from ..base import ClassDef, SubclassDef, register_class
from .actions import ActionSurgeAction, SecondWindAction
from .features import FighterFeatures, apply_fighter
from .subclasses import (
    ARCANE_SHOTS,
    ELDRITCH_KNIGHT_SPELLS,
    ArcaneArcherFeatures,
    BattleMasterFeatures,
    CavalierFeatures,
    ChampionFeatures,
    EldritchKnightFeatures,
    PsiWarriorFeatures,
    RuneKnightFeatures,
    SamuraiFeatures,
    apply_arcane_archer,
    apply_battle_master,
    apply_cavalier,
    apply_champion,
    apply_eldritch_knight,
    apply_psi_warrior,
    apply_rune_knight,
    apply_samurai,
)

#: Registro de la clase Fighter con sus subclases (claves normalizadas).
FIGHTER_CLASS = register_class(
    ClassDef(
        name="fighter",
        apply=apply_fighter,
        subclasses={
            "arcane_archer": SubclassDef(
                name="Arcane Archer",
                class_name="fighter",
                min_level=3,
                apply=apply_arcane_archer,
            ),
            "battle_master": SubclassDef(
                name="Battle Master",
                class_name="fighter",
                min_level=3,
                apply=apply_battle_master,
            ),
            "cavalier": SubclassDef(
                name="Cavalier",
                class_name="fighter",
                min_level=3,
                apply=apply_cavalier,
            ),
            "champion": SubclassDef(
                name="Champion",
                class_name="fighter",
                min_level=3,
                apply=apply_champion,
            ),
            "eldritch_knight": SubclassDef(
                name="Eldritch Knight",
                class_name="fighter",
                min_level=3,
                apply=apply_eldritch_knight,
                spellcasting=ELDRITCH_KNIGHT_SPELLS,
            ),
            "psi_warrior": SubclassDef(
                name="Psi Warrior",
                class_name="fighter",
                min_level=3,
                apply=apply_psi_warrior,
            ),
            "rune_knight": SubclassDef(
                name="Rune Knight",
                class_name="fighter",
                min_level=3,
                apply=apply_rune_knight,
            ),
            "samurai": SubclassDef(
                name="Samurai",
                class_name="fighter",
                min_level=3,
                apply=apply_samurai,
            ),
        },
    )
)

__all__ = [
    "ActionSurgeAction",
    "ARCANE_SHOTS",
    "ArcaneArcherFeatures",
    "BattleMasterFeatures",
    "CavalierFeatures",
    "ChampionFeatures",
    "ELDRITCH_KNIGHT_SPELLS",
    "EldritchKnightFeatures",
    "FIGHTER_CLASS",
    "FighterFeatures",
    "PsiWarriorFeatures",
    "RuneKnightFeatures",
    "SamuraiFeatures",
    "SecondWindAction",
    "apply_arcane_archer",
    "apply_battle_master",
    "apply_cavalier",
    "apply_champion",
    "apply_eldritch_knight",
    "apply_fighter",
    "apply_psi_warrior",
    "apply_rune_knight",
    "apply_samurai",
]
