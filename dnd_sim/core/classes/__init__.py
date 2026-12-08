"""Fachada pública de las tablas de clases, separadas por clase."""

from __future__ import annotations

from importlib import import_module as _import_module

__all__ = [
    "BARBARIAN_FEATURES",
    "BARBARIAN_PRIMAL_SKILLS",
    "BARBARIAN_SKILLS",
    "BATTLE_MASTER_MANEUVERS",
    "CAVALIER_BONUS_SKILLS",
    "CHARGE_MOVE_PROBABILITY",
    "CLERIC_ASI_LEVELS",
    "CLERIC_EPIC_BOON_LEVEL",
    "CLERIC_FEATURES",
    "CLERIC_SAVES",
    "CLERIC_SKILLS",
    "CLERIC_SUBCLASS_FEATURE_LEVELS",
    "CLERIC_SUBCLASS_LEVEL",
    "FIGHTER_FEATURES",
    "FIGHTER_SKILLS",
    "FIGHTER_STYLES",
    "LIFE_DOMAIN_SPELLS",
    "LIGHT_DOMAIN_SPELLS",
    "ARCANA_DOMAIN_SPELLS",
    "FORGE_DOMAIN_SPELLS",
    "GRAVE_DOMAIN_SPELLS",
    "ARCANA_BANISHMENT_CR_THRESHOLD",
    "ARCANA_ABJURATION_TYPES",
    "MAX_LEVEL",
    "MIN_LEVEL",
    "MONK_ASI_LEVELS",
    "MONK_EPIC_BOON_LEVEL",
    "MONK_FEATURES",
    "MONK_SAVES",
    "MONK_SKILLS",
    "MONK_SUBCLASS_FEATURE_LEVELS",
    "MONK_SUBCLASS_LEVEL",
    "ROGUE_ASI_LEVELS",
    "ROGUE_CUNNING_ACTIONS",
    "ROGUE_CUNNING_STRIKES",
    "ROGUE_EPIC_BOON_LEVEL",
    "ROGUE_FEATURES",
    "ROGUE_SAVES",
    "ROGUE_SKILLS",
    "ROGUE_SUBCLASS_FEATURE_LEVELS",
    "ROGUE_SUBCLASS_LEVEL",
    "SAMURAI_BONUS_SKILLS",
    "action_surge_uses",
    "arcane_shot_options_known",
    "arcane_trickster_cantrips",
    "arcane_trickster_prepared",
    "arcane_shot_uses",
    "assassinate_extra_damage",
    "bulwark_targets",
    "cavalier_mark_extra_damage",
    "cavalier_mark_uses",
    "channel_divinity_uses",
    "champion_crit_threshold",
    "cleric_cantrips_known",
    "cleric_prepared_spells",
    "cunning_strike_max_effects",
    "deflect_redirect_damage",
    "deflect_reduce_damage",
    "divine_spark_dice",
    "divine_strike_dice",
    "expertise_count",
    "extra_attacks_for",
    "eldritch_knight_cantrips",
    "eldritch_knight_prepared",
    "eye_for_weakness_dice",
    "fighter_extra_attacks_for",
    "fighting_spirit_temp_hp",
    "fighting_spirit_uses",
    "focus_points",
    "giants_might_die_sides",
    "giants_might_uses",
    "heroic_rally_amount",
    "indomitable_uses",
    "maneuvers_known_count",
    "martial_arts_die",
    "monk_save_dc",
    "preserve_life_split",
    "psionic_dice_count",
    "psionic_die_sides",
    "rage_damage",
    "rage_uses",
    "rogue_weapon_mastery_count",
    "rune_uses",
    "runes_known_count",
    "runic_shield_uses",
    "second_wind_uses",
    "sneak_attack_dice",
    "spell_attack_bonus",
    "spell_save_dc",
    "stunning_strike_dc",
    "stroke_of_luck_uses",
    "superiority_die_sides",
    "superiority_dice_count",
    "unarmored_movement_bonus",
    "unerring_eye_uses",
    "warding_maneuver_uses",
    "weapon_mastery_count",
    "RUNES",
    # Third caster helper (EK, AT)
    "THIRD_CASTER_CANTRIPS",
    "THIRD_CASTER_PREPARED",
    "third_caster_cantrips",
    "third_caster_prepared",
    "make_third_caster_def",
    "_cr_to_float",
    "arcana_banishment_cr_threshold",
]

_BARBARIAN_EXPORTS = frozenset({
    "BARBARIAN_FEATURES",
    "BARBARIAN_PRIMAL_SKILLS",
    "BARBARIAN_SKILLS",
    "extra_attacks_for",
    "rage_damage",
    "rage_uses",
})


_ROGUE_EXPORTS = frozenset({
    "ROGUE_ASI_LEVELS",
    "ROGUE_CUNNING_ACTIONS",
    "ROGUE_CUNNING_STRIKES",
    "ROGUE_EPIC_BOON_LEVEL",
    "ROGUE_FEATURES",
    "ROGUE_SAVES",
    "ROGUE_SKILLS",
    "ROGUE_SUBCLASS_FEATURE_LEVELS",
    "ROGUE_SUBCLASS_LEVEL",
    "arcane_trickster_cantrips",
    "arcane_trickster_prepared",
    "assassinate_extra_damage",
    "cunning_strike_max_effects",
    "expertise_count",
    "eye_for_weakness_dice",
    "rogue_weapon_mastery_count",
    "sneak_attack_dice",
    "stroke_of_luck_uses",
    "unerring_eye_uses",
})

_MONK_EXPORTS = frozenset({
    "MONK_ASI_LEVELS",
    "MONK_EPIC_BOON_LEVEL",
    "MONK_FEATURES",
    "MONK_SAVES",
    "MONK_SKILLS",
    "MONK_SUBCLASS_FEATURE_LEVELS",
    "MONK_SUBCLASS_LEVEL",
    "deflect_redirect_damage",
    "deflect_reduce_damage",
    "extra_attacks_for",
    "focus_points",
    "martial_arts_die",
    "monk_save_dc",
    "stunning_strike_dc",
    "unarmored_movement_bonus",
})

_CLERIC_EXPORTS = frozenset({
    "CLERIC_ASI_LEVELS",
    "CLERIC_EPIC_BOON_LEVEL",
    "CLERIC_FEATURES",
    "CLERIC_SAVES",
    "CLERIC_SKILLS",
    "CLERIC_SUBCLASS_FEATURE_LEVELS",
    "CLERIC_SUBCLASS_LEVEL",
    "LIFE_DOMAIN_SPELLS",
    "LIGHT_DOMAIN_SPELLS",
    "ARCANA_DOMAIN_SPELLS",
    "FORGE_DOMAIN_SPELLS",
    "GRAVE_DOMAIN_SPELLS",
    "ARCANA_BANISHMENT_CR_THRESHOLD",
    "ARCANA_ABJURATION_TYPES",
    "preserve_life_split",
    "channel_divinity_uses",
    "cleric_cantrips_known",
    "cleric_prepared_spells",
    "divine_spark_dice",
    "divine_strike_dice",
    "spell_save_dc",
    "spell_attack_bonus",
    "_cr_to_float",
    "arcana_banishment_cr_threshold",
})

_THIRD_CASTER_EXPORTS = frozenset({
    "THIRD_CASTER_CANTRIPS",
    "THIRD_CASTER_PREPARED",
    "EK_THIRD_CASTER_PREPARED",
    "AT_THIRD_CASTER_PREPARED",
    "EK_THIRD_CASTER_CANTRIPS",
    "AT_THIRD_CASTER_CANTRIPS",
    "third_caster_cantrips",
    "third_caster_prepared",
    "ek_third_caster_cantrips",
    "at_third_caster_cantrips",
    "ek_third_caster_prepared",
    "at_third_caster_prepared",
    "make_third_caster_def",
})


def __getattr__(name: str):
    """Carga perezosamente el modulo que define cada nombre publico."""
    if name not in __all__ and name != "_clamp":
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    if name in _ROGUE_EXPORTS:
        modulo = "rogue"
    elif name in _BARBARIAN_EXPORTS:
        modulo = "barbarian"
    elif name in _MONK_EXPORTS:
        modulo = "monk"
    elif name in _CLERIC_EXPORTS:
        modulo = "cleric"
    elif name in _THIRD_CASTER_EXPORTS:
        modulo = "third_caster"
    else:
        modulo = "fighter"
    return getattr(_import_module(f".{modulo}", __name__), name)


# Eagerly load third_caster and expose its names for `from ... import` statements
# (needed by eldritch_knight.py which uses `from ...core.classes import EK_THIRD_CASTER_PREPARED`)
from .third_caster import (
    THIRD_CASTER_CANTRIPS,
    THIRD_CASTER_PREPARED,
    EK_THIRD_CASTER_PREPARED,
    AT_THIRD_CASTER_PREPARED,
    EK_THIRD_CASTER_CANTRIPS,
    AT_THIRD_CASTER_CANTRIPS,
    third_caster_cantrips,
    third_caster_prepared,
    ek_third_caster_cantrips,
    at_third_caster_cantrips,
    ek_third_caster_prepared,
    at_third_caster_prepared,
    make_third_caster_def,
)


def __dir__() -> list[str]:
    """Incluye los nombres de la fachada en la introspeccion del modulo."""
    return sorted(set(globals()) | set(__all__) | {"_clamp"})
