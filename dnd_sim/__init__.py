"""Simulador de combate D&D 5e.

Fachada pública: reexporta todo lo que un usuario necesita, ordenado por
capa (``core`` -> ``model`` -> ``rules`` -> ``engine``/``data``). Dentro
del paquete cada módulo solo importa de su capa o de una inferior; las
reglas completas están en ``ARCHITECTURE.md``.
"""

# core: dados, habilidades, estado de combate y apuntado
from .core.abilities import Abilities, ability_mod
from .core.classes import rage_damage, rage_uses
from .core.proficiency import proficiency_bonus
from .core.backgrounds import Background
from .core.races import Race
from .core.skills import normalize_skill, skill_ability
from .core.combat_state import CombatState
from .core.dice import D20Result, RollMode, d20, roll_d20, roll_dice
from .core.randomness import pick, sample
from .core.targeting import valid_targets

# model: combatientes, ataques y acciones
from .model.actions import (
    ActionType, AttackAction, AttackEntry, CombatAction, CombatContext,
    MultiattackAction, SaveAction, TurnResources, WeaponAttackAction,
)
from .model.attack import Attack
from .model.combatant import (
    Combatant, CombatantType, Monster, PlayerCharacter,
)

# rules: reglas 5e (condiciones, daño, salvaciones, hechizos, rasgos)
from .rules.area import AreaSaveAction, AreaTargeting, select_area_targets
from .rules.attach import (
    Attach, AttachOnHitEffect, desenganchar, intentar_desenganche,
)
from .rules.classes.barbarian.subclasses.ancestral_guardian import (
    AncestralGuardianFeatures, apply_ancestral_guardian,
)
from .rules.classes.barbarian import (
    BarbarianFeatures, ExtendRageAction, RageAction, apply_barbarian,
)
from .rules.classes.monk import (
    MonkFeatures, MartialArtsBonusAction, apply_monk,
    AscendantDragonFeatures, apply_ascendant_dragon,
    AstralSelfFeatures, apply_astral_self,
    DrunkenMasterFeatures, apply_drunken_master,
    ElementsFeatures, apply_elements,
    KenseiFeatures, apply_kensei,
    LongDeathFeatures, apply_long_death,
    MercyFeatures, apply_mercy,
    OpenHandFeatures, apply_open_hand,
    ShadowFeatures, apply_shadow,
    SunSoulFeatures, apply_sun_soul,
)
from .rules.classes.barbarian.subclasses.battlerager import (
    BattleragerFeatures, SpikedArmorAction, apply_battlerager,
)
from .rules.classes.barbarian.subclasses.beast import (
    BeastFeatures, FormOfTheBeast, NaturalWeapon, apply_beast,
)
from .rules.classes.barbarian.subclasses.berserker import (
    BerserkerFeatures, IntimidatingPresenceAction, apply_berserker,
)
from .rules.classes.barbarian.subclasses.giant import (
    GiantFeatures, MightyImpelAction, apply_giant,
)
from .rules.classes.barbarian.subclasses.storm_herald import (
    StormAuraAction, StormHeraldFeatures, apply_storm_herald,
)
from .rules.classes.barbarian.subclasses.wild_heart import (
    WildHeartFeatures, apply_wild_heart,
)
from .rules.classes.barbarian.subclasses.wild_magic import (
    WildMagicFeatures, WildSurgeAction, apply_wild_magic,
)
from .rules.classes.barbarian.subclasses.world_tree import (
    WorldTreeFeatures, apply_world_tree,
)
from .rules.classes.barbarian.subclasses.zealot import (
    WarriorHealAction, ZealotFeatures, ZealousPresenceAction, apply_zealot,
)
from .rules.classes.fighter import (
    ActionSurgeAction, ArcaneArcherFeatures, BattleMasterFeatures,
    CavalierFeatures, ChampionFeatures, EldritchKnightFeatures,
    FighterFeatures,
    PsiWarriorFeatures, RuneKnightFeatures, SamuraiFeatures,
    SecondWindAction,
    apply_arcane_archer, apply_battle_master, apply_cavalier,
    apply_champion, apply_eldritch_knight, apply_fighter,
    apply_psi_warrior, apply_rune_knight,
    apply_samurai,
)
from .rules.classes.base import apply_class
from .rules.classes.cleric import (
    ClericFeatures, apply_cleric, CLERIC_CLASS,
)
from .rules.classes.cleric.subclasses.arcana import (
    ArcanaFeatures, apply_arcana,
)
from .rules.classes.cleric.subclasses.grave import (
    GraveFeatures, apply_grave,
)
from .rules.classes.cleric.subclasses.order import (
    OrderFeatures, apply_order,
)
from .rules.classes.cleric.subclasses.peace import (
    PeaceFeatures, apply_peace,
)
from .rules.classes.cleric.subclasses.trickery import (
    TrickeryFeatures, apply_trickery,
)
from .rules.classes.cleric.subclasses.war import (
    WarFeatures, apply_war,
)
from .rules.classes.paladin import (
    PaladinFeatures, apply_paladin, PALADIN_CLASS,
    AncientsFeatures, apply_ancients,
    CrownFeatures, apply_crown,
    DevotionFeatures, apply_devotion,
    GloryFeatures, apply_glory,
    VengeanceFeatures, apply_vengeance,
    WatchersFeatures, apply_watchers,
    ConquestFeatures, apply_conquest,
    RedemptionFeatures, apply_redemption,
)
from .rules.classes.ranger import (
    RangerFeatures, apply_ranger, RANGER_CLASS,
)
from .rules.classes.bard import (
    BardFeatures, apply_bard, BARD_CLASS,
    LoreFeatures, apply_lore, ValorFeatures, apply_valor,
    CreationFeatures, apply_creation, DanceFeatures, apply_dance,
    EloquenceFeatures, apply_eloquence,
    GlamourFeatures, apply_glamour,
    SpiritsFeatures, apply_spirits,
    SwordsFeatures, apply_swords,
    WhispersFeatures, apply_whispers,
)
from .rules.classes.paladin.actions import (
    ChannelDivinityAction, DivineSmiteAction, LayOnHandsAction,
)
from .rules.classes.rogue import (ArcaneTricksterFeatures,
                                  AssassinFeatures, CunningHideAction,
                                  InquisitiveFeatures,
                                  InsightfulFightingAction,
                                  MastermindFeatures, PhantomFeatures,
                                  RogueFeatures, ScoutFeatures,
                                  SoulknifeFeatures, SteadyAimAction,
                                  SwashbucklerFeatures, ThiefFeatures,
                                  apply_arcane_trickster, apply_assassin,
                                  apply_inquisitive, apply_mastermind,
                                  apply_phantom, apply_rogue, apply_scout,
                                  apply_soulknife, apply_swashbuckler,
                                  apply_thief)
from .rules.classes.bard import (
    BardicInspirationAction, CountercharmAction, SongOfRestAction,
)
from .rules.checks import (CheckResult, ability_check, ability_check_bonus,
                           skill_bonus, skill_check)
from .rules.conditions import (
    Condition, ConditionAction, ConditionEffect, ConditionInstance,
    ConditionTracker, EXCLUDED_CONDITIONS, EscapeCheck, RepeatSave,
    apply_condition, attempt_escapes, end_turn,
)
from .rules.damage import (
    DamageType, apply_damage_modifiers, inflict_damage, parse_damage_type,
)
from .rules.legendary import (
    DEFAULT_LEGENDARY_POINTS, LegendaryAction, LegendaryState,
    legendary_phase, legendary_resistance,
)
from .rules.mastery import (
    MAESTRIAS, al_acertar, al_fallar, consumir_marcas, maestria_de,
    resolver_maestria,
)
from .rules.roll_modifiers import (
    AttackModifiers, AttackRange, CheckModifiers, RANGED_COVER_AC_BONUS,
    SaveModifiers, attack_modifiers, check_modifiers, effective_ac,
    resolve_attack_range, save_modifiers,
)
from .rules.saves import (
    SaveDamage, SaveDamageOutcome, SaveResult, apply_save_damage,
    normalize_ability, resolve_save_damage, saving_throw,
)
from .rules.spells import (
    HealAction, HealEffect, Spell, SpellAction, SpellAttackAction,
    SpellFixedDamageAction, SpellStateAction, Spellcasting, StateEffect,
    spell_action,
)
from .rules.traits import (
    BloodFrenzy, DamageTransfer, HeatedBody, MartialAdvantage, PackTactics,
    Parry, Regeneration, Relentless, SuperiorInvisibility, Trait,
    TurnResistance, UndeadFortitude,
)
from .rules.usage import ActionUsage, UsageKind, begin_turn

# engine: motor de combate (ataques, rondas, informes, políticas)
from .engine.combat import CombatResult, resolve_roll_mode, run_combat
from .engine.stats import print_report, simulate
from .engine.tactics import first_target_policy, random_policy

# data: carga de fichas de la API
from .data.loader import load_monster
from .data.background_parser import load_background, parse_background
from .data.race_parser import load_race, parse_race

__all__ = [
    "Abilities", "ActionSurgeAction", "ActionType", "ActionUsage",
    "ArcaneArcherFeatures",
    "AncestralGuardianFeatures",
    "ArcanaFeatures",
    "AreaSaveAction",
    "AreaTargeting", "Attach", "AttachOnHitEffect", "Attack", "AttackAction",
    "AttackEntry", "AttackModifiers", "AttackRange", "Background",
    "BARD_CLASS", "BardFeatures", "apply_bard",
    "LoreFeatures", "apply_lore", "ValorFeatures", "apply_valor",
    "CreationFeatures", "apply_creation", "DanceFeatures", "apply_dance",
    "EloquenceFeatures", "apply_eloquence",
    "GlamourFeatures", "apply_glamour",
    "SpiritsFeatures", "apply_spirits",
    "SwordsFeatures", "apply_swords",
    "WhispersFeatures", "apply_whispers",
    "BarbarianFeatures", "BattleragerFeatures", "BattleMasterFeatures",
    "BeastFeatures",
    "BerserkerFeatures",
    "BloodFrenzy",
    "CLERIC_CLASS", "ClericFeatures",
    "ConquestFeatures", "apply_conquest",
    "CrownFeatures", "apply_crown",
    "DevotionFeatures", "apply_devotion",
    "GloryFeatures", "apply_glory",
    "GraveFeatures", "apply_grave",
    "OrderFeatures", "apply_order",
    "PaladinFeatures", "apply_paladin", "PALADIN_CLASS",
    "RANGER_CLASS", "RangerFeatures", "apply_ranger",
    "ChannelDivinityAction", "DivineSmiteAction", "LayOnHandsAction",
    "PeaceFeatures", "apply_peace",
    "RedemptionFeatures", "apply_redemption",
    "TrickeryFeatures", "apply_trickery",
    "VengeanceFeatures", "apply_vengeance",
    "WarFeatures", "apply_war",
    "WatchersFeatures", "apply_watchers",
    "CavalierFeatures",
    "ChampionFeatures",
    "CheckModifiers", "CheckResult", "CombatAction", "CombatContext",
    "CombatResult", "CombatState", "Combatant", "CombatantType", "Condition",
    "ConditionAction", "ConditionEffect", "ConditionInstance",
    "ConditionTracker", "CunningHideAction", "CountercharmAction", "D20Result",
    "DEFAULT_LEGENDARY_POINTS",
    "DamageTransfer", "DamageType", "EXCLUDED_CONDITIONS", "EscapeCheck",
    "EldritchKnightFeatures", "ExtendRageAction", "FighterFeatures", "FormOfTheBeast", "GiantFeatures",
    "HealAction",
    "HealEffect",
    "HeatedBody",
    "IntimidatingPresenceAction",
    "LegendaryAction",
    "LegendaryState", "MAESTRIAS", "MartialAdvantage", "MightyImpelAction",
    "MartialArtsBonusAction",
    "MonkFeatures",
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "AstralSelfFeatures",
    "apply_astral_self",
    "DrunkenMasterFeatures",
    "apply_drunken_master",
    "ElementsFeatures",
    "apply_elements",
    "KenseiFeatures",
    "apply_kensei",
    "LongDeathFeatures",
    "apply_long_death",
    "MercyFeatures",
    "apply_mercy",
    "OpenHandFeatures",
    "apply_open_hand",
    "ShadowFeatures",
    "apply_shadow",
    "SunSoulFeatures",
    "apply_sun_soul",
    "Monster",
    "MultiattackAction",
    "NaturalWeapon", "PackTactics", "Parry", "PlayerCharacter",
    "PsiWarriorFeatures",
    "RANGED_COVER_AC_BONUS",
    "Race", "RageAction", "Regeneration", "Relentless", "RepeatSave",
    "RollMode", "RogueFeatures", "RuneKnightFeatures", "SamuraiFeatures",
    "SaveAction",
    "SaveDamage", "SaveDamageOutcome", "SaveModifiers", "SaveResult",
    "SecondWindAction", "Spell",
    "SpellAction", "SpellAttackAction", "SpellFixedDamageAction",
    "SpellStateAction", "Spellcasting", "SpikedArmorAction", "StateEffect",
    "SongOfRestAction", "SteadyAimAction",
    "StormAuraAction", "StormHeraldFeatures",
    "SuperiorInvisibility",
    "Trait", "TurnResistance", "TurnResources", "UndeadFortitude",
    "UsageKind", "WarriorHealAction", "WeaponAttackAction", "WildHeartFeatures",
    "WildMagicFeatures", "WildSurgeAction", "WorldTreeFeatures",
    "ZealotFeatures", "ZealousPresenceAction",
    "ability_check", "ability_check_bonus",
    "ability_mod", "apply_ancestral_guardian", "apply_arcana", "apply_barbarian",
    "apply_battle_master",
    "apply_battlerager", "apply_beast", "apply_berserker", "apply_cavalier",
    "apply_champion",
    "apply_class",
    "apply_cleric",
    "apply_arcane_archer", "apply_condition", "apply_eldritch_knight",
    "apply_fighter", "apply_giant",
    "apply_psi_warrior", "apply_monk",
"apply_rune_knight", "apply_samurai",
    "apply_rogue",
    "apply_arcane_trickster",
    "ArcaneTricksterFeatures",
    "apply_assassin",
    "AssassinFeatures",
    "apply_inquisitive",
    "InquisitiveFeatures",
    "InsightfulFightingAction",
    "apply_mastermind",
    "MastermindFeatures",
    "apply_phantom",
    "PhantomFeatures",
    "apply_scout",
    "ScoutFeatures",
    "apply_soulknife",
    "SoulknifeFeatures",
    "apply_swashbuckler",
    "SwashbucklerFeatures",
    "apply_thief",
    "ThiefFeatures",
    "apply_storm_herald",
    "apply_wild_heart", "apply_wild_magic", "apply_world_tree",
    "apply_zealot",
    "al_acertar", "al_fallar",
    "apply_damage_modifiers", "apply_save_damage", "attack_modifiers",
    "attempt_escapes", "begin_turn",
    "check_modifiers", "consumir_marcas", "d20", "desenganchar",
    "effective_ac", "end_turn",
    "first_target_policy", "inflict_damage", "intentar_desenganche",
    "legendary_phase", "legendary_resistance", "load_background",
    "load_monster", "load_race", "maestria_de",
    "normalize_ability", "normalize_skill", "parse_background",
    "parse_damage_type", "parse_race", "pick",
    "print_report",
    "proficiency_bonus", "rage_damage", "rage_uses", "random_policy",
    "resolve_attack_range", "resolver_maestria", "resolve_roll_mode",
    "resolve_save_damage", "roll_d20", "roll_dice", "run_combat", "sample",
    "save_modifiers", "saving_throw", "select_area_targets", "skill_ability",
    "skill_bonus", "skill_check", "simulate",
    "spell_action", "valid_targets",
]
