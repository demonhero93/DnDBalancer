"""Clases jugables (PHB 2024): registro genérico + clases con fachada.

Reexporta todo lo de siempre (los imports de fuera no cambian) más el
registro de :mod:`~dnd_sim.rules.classes.base`.
"""
from __future__ import annotations

from .base import (
    CLASSES,
    ClassDef,
    SubclassDef,
    apply_class,
    normalize_class_name,
    register_class,
)
from .barbarian import BarbarianFeatures, ExtendRageAction, RageAction, apply_barbarian
from .barbarian.subclasses import (
    ANCESTRAL_FEATURES,
    BATTLERAGER_FEATURES,
    AncestralGuardianFeatures,
    BattleragerFeatures,
    BeastFeatures,
    FormOfTheBeast,
    NaturalWeapon,
    SpikedArmorAction,
    apply_ancestral_guardian,
    apply_battlerager,
    apply_beast,
)
from .fighter import (
    ActionSurgeAction,
    BattleMasterFeatures,
    CavalierFeatures,
    ChampionFeatures,
    EldritchKnightFeatures,
    FighterFeatures,
    PsiWarriorFeatures,
    RuneKnightFeatures,
    SamuraiFeatures,
    SecondWindAction,
    apply_battle_master,
    apply_cavalier,
    apply_champion,
    apply_eldritch_knight,
    apply_fighter,
    apply_psi_warrior,
    apply_rune_knight,
    apply_samurai,
)
from .rogue import (AssassinFeatures, CunningHideAction,
                    InquisitiveFeatures, InsightfulFightingAction,
                    MastermindFeatures, PhantomFeatures, ROGUE_CLASS,
                    RogueFeatures, ScoutFeatures, SoulknifeFeatures,
                    SteadyAimAction, SwashbucklerFeatures, ThiefFeatures,
                    apply_assassin, apply_inquisitive, apply_mastermind,
                    apply_phantom, apply_rogue, apply_scout,
                    apply_soulknife, apply_swashbuckler, apply_thief)
from .bard import BardicInspirationAction, CountercharmAction, SongOfRestAction
from .bard import LoreFeatures, apply_lore, ValorFeatures, apply_valor
from .bard import CreationFeatures, apply_creation, DanceFeatures, apply_dance, EloquenceFeatures, apply_eloquence
from .bard import GlamourFeatures, apply_glamour, SpiritsFeatures, apply_spirits, SwordsFeatures, apply_swords, WhispersFeatures, apply_whispers
from .cleric import CLERIC_CLASS, ClericFeatures, apply_cleric
from .druid import DRUID_CLASS, DruidFeatures, apply_druid
from .paladin import PALADIN_CLASS, PaladinFeatures, apply_paladin
from .ranger import RANGER_CLASS, RangerFeatures, apply_ranger
from .bard import BARD_CLASS, BardFeatures, apply_bard
from .wizard import WIZARD_CLASS, WizardFeatures, apply_wizard
from .sorcerer import SORCERER_CLASS, SorcererFeatures, apply_sorcerer
from .warlock import WARLOCK_CLASS, WarlockFeatures, apply_warlock

__all__ = ["ANCESTRAL_FEATURES", "AncestralGuardianFeatures",
           "ActionSurgeAction",
           "BARD_CLASS", "BardFeatures", "apply_bard",
           "BATTLERAGER_FEATURES", "CLASSES", "ClassDef",
           "CLERIC_CLASS", "ClericFeatures",
           "DRUID_CLASS", "DruidFeatures", "apply_druid",
           "PALADIN_CLASS", "PaladinFeatures",
           "RANGER_CLASS", "RangerFeatures",
           "WIZARD_CLASS", "WizardFeatures", "apply_wizard",
           "SORCERER_CLASS", "SorcererFeatures", "apply_sorcerer",
           "WARLOCK_CLASS", "WarlockFeatures", "apply_warlock",
           "BarbarianFeatures", "BattleMasterFeatures", "BeastFeatures",
           "BattleragerFeatures", "CavalierFeatures", "ChampionFeatures",
           "EldritchKnightFeatures",
           "FighterFeatures", "PsiWarriorFeatures", "RuneKnightFeatures",
           "SamuraiFeatures",
           "SubclassDef", "ExtendRageAction", "FormOfTheBeast",
           "NaturalWeapon", "RageAction", "SecondWindAction",
           "SpikedArmorAction",
           "apply_ancestral_guardian", "apply_barbarian", "apply_battlerager",
           "apply_battle_master", "apply_cavalier", "apply_champion",
           "apply_beast", "apply_class", "apply_cleric", "apply_druid", "apply_paladin",
           "apply_eldritch_knight", "apply_fighter", "apply_psi_warrior",
           "apply_rune_knight", "apply_samurai",
           "apply_ranger",
           "ROGUE_CLASS", "RogueFeatures", "apply_rogue",
           "AssassinFeatures", "apply_assassin",
           "InquisitiveFeatures", "apply_inquisitive",
           "InsightfulFightingAction",
           "MastermindFeatures", "apply_mastermind",
           "PhantomFeatures", "apply_phantom",
           "ScoutFeatures", "apply_scout",
           "SoulknifeFeatures", "apply_soulknife",
           "SwashbucklerFeatures", "apply_swashbuckler",
           "ThiefFeatures", "apply_thief",
           "CunningHideAction", "SteadyAimAction",
           "BardicInspirationAction", "CountercharmAction", "SongOfRestAction",
           "LoreFeatures", "apply_lore", "ValorFeatures", "apply_valor",
           "CreationFeatures", "apply_creation", "DanceFeatures", "apply_dance", "EloquenceFeatures", "apply_eloquence",
           "GlamourFeatures", "apply_glamour", "SpiritsFeatures", "apply_spirits",
           "SwordsFeatures", "apply_swords", "WhispersFeatures", "apply_whispers",
           "normalize_class_name",
           "register_class"]