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
    "FIGHTER_FEATURES",
    "FIGHTER_SKILLS",
    "FIGHTER_STYLES",
    "MAX_LEVEL",
    "MIN_LEVEL",
    "SAMURAI_BONUS_SKILLS",
    "action_surge_uses",
    "arcane_shot_options_known",
    "arcane_shot_uses",
    "bulwark_targets",
    "cavalier_mark_extra_damage",
    "cavalier_mark_uses",
    "champion_crit_threshold",
    "extra_attacks_for",
    "eldritch_knight_cantrips",
    "eldritch_knight_prepared",
    "fighter_extra_attacks_for",
    "fighting_spirit_temp_hp",
    "fighting_spirit_uses",
    "giants_might_die_sides",
    "giants_might_uses",
    "heroic_rally_amount",
    "indomitable_uses",
    "maneuvers_known_count",
    "psionic_dice_count",
    "psionic_die_sides",
    "rage_damage",
    "rage_uses",
    "rune_uses",
    "runes_known_count",
    "runic_shield_uses",
    "second_wind_uses",
    "superiority_die_sides",
    "superiority_dice_count",
    "warding_maneuver_uses",
    "weapon_mastery_count",
    "RUNES",
]

_BARBARIAN_EXPORTS = frozenset({
    "BARBARIAN_FEATURES",
    "BARBARIAN_PRIMAL_SKILLS",
    "BARBARIAN_SKILLS",
    "extra_attacks_for",
    "rage_damage",
    "rage_uses",
})


def __getattr__(name: str):
    """Carga perezosamente el modulo que define cada nombre publico."""
    if name not in __all__ and name != "_clamp":
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    modulo = "barbarian" if name in _BARBARIAN_EXPORTS else "fighter"
    return getattr(_import_module(f".{modulo}", __name__), name)


def __dir__() -> list[str]:
    """Incluye los nombres de la fachada en la introspeccion del modulo."""
    return sorted(set(globals()) | set(__all__) | {"_clamp"})
