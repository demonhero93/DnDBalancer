"""Tablas de nivel, rasgos y habilidades del Ranger (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.ranger`. ``RANGER_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""
from __future__ import annotations

from .third_caster import (
    RANGER_HALF_CASTER_CANTRIPS,
    RANGER_HALF_CASTER_PREPARED,
    make_partial_caster_def,
)

MIN_LEVEL = 1
MAX_LEVEL = 20


def _clamp(level: int) -> int:
    try:
        value = int(level)
    except (TypeError, ValueError):
        value = MIN_LEVEL
    return max(MIN_LEVEL, min(MAX_LEVEL, value))


#: Niveles con Mejora de Puntuación de Característica (ASI).
RANGER_ASI_LEVELS: tuple[int, ...] = (4, 8, 12, 16)
#: Nivel del don épico.
RANGER_EPIC_BOON_LEVEL = 19
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
RANGER_SUBCLASS_LEVEL = 3
RANGER_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (3, 6, 10, 14)

#: Salvaciones competentes de la clase (Fuerza y Destreza).
RANGER_SAVES: tuple[str, ...] = ("str", "dex")
#: Habilidades elegibles (PHB 2024), normalizadas.
RANGER_SKILLS: tuple[str, ...] = (
    "animal-handling",
    "athletics",
    "insight",
    "investigation",
    "nature",
    "perception",
    "stealth",
    "survival",
)

#: Usos de Canalizar Naturaleza (Channel Nature) por nivel.
def channel_nature_uses(level: int) -> int:
    """Usos de Canalizar Naturaleza: 2 (2-5), 3 (6-17), 4 (18-20)."""
    lvl = _clamp(level)
    if lvl < 2:
        return 0
    if lvl <= 5:
        return 2
    if lvl <= 17:
        return 3
    return 4


#: Hechizos preparados de nivel 1+ por nivel (half caster, nivel 2+).
def ranger_prepared_spells(level: int) -> int:
    """Hechizos preparados según tabla PHB 2024 (half caster)."""
    lvl = _clamp(level)
    if lvl < 2:
        return 0
    tabla = {
        2: 2, 3: 3, 4: 3, 5: 4, 6: 4,
        7: 5, 8: 5, 9: 6, 10: 6,
        11: 7, 12: 7, 13: 8, 14: 8,
        15: 9, 16: 9, 17: 10, 18: 10,
        19: 11, 20: 11,
    }
    return tabla[lvl]


#: Slots de hechizo por nivel (PHB 2024 half caster).
RANGER_SPELL_SLOTS: dict[int, tuple[int, ...]] = {
    1: (0, 0, 0, 0, 0),
    2: (2, 0, 0, 0, 0),
    3: (3, 0, 0, 0, 0),
    4: (3, 0, 0, 0, 0),
    5: (4, 2, 0, 0, 0),
    6: (4, 2, 0, 0, 0),
    7: (4, 3, 0, 0, 0),
    8: (4, 3, 0, 0, 0),
    9: (4, 3, 2, 0, 0),
    10: (4, 3, 2, 0, 0),
    11: (4, 3, 3, 0, 0),
    12: (4, 3, 3, 0, 0),
    13: (4, 3, 3, 1, 0),
    14: (4, 3, 3, 1, 0),
    15: (4, 3, 3, 2, 0),
    16: (4, 3, 3, 2, 0),
    17: (4, 3, 3, 3, 1),
    18: (4, 3, 3, 3, 1),
    19: (4, 3, 3, 3, 2),
    20: (4, 3, 3, 3, 2),
}

#: Golpes de la acción Atacar del Ranger (1/2/3 en 1/5/11/20).
def ranger_extra_attacks_for(level: int) -> int:
    """Golpes extra: 1/2/3/4 en 1/5/11/20."""
    lvl = _clamp(level)
    if lvl >= 20:
        return 4
    if lvl >= 11:
        return 3
    if lvl >= 5:
        return 2
    return 1


#: Nivel en el que el Ranger gana cada feature (PHB 2024).
RANGER_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Favored Enemy", "Natural Explorer"),
    2: ("Fighting Style", "Spellcasting", "Ranger Subclass"),
    3: ("Primeval Awareness", "Channel Nature"),
    4: ("Ability Score Improvement",),
    5: ("Extra Attack", "Tactical Mind"),
    6: ("Favored Foe",),
    7: ("Ranger Subclass",),
    8: ("Ability Score Improvement",),
    9: ("Tactical Master",),
    10: ("Hide in Plain Sight", "Ranger Subclass"),
    11: ("Tireless",),
    12: ("Ability Score Improvement",),
    13: ("Ranger Subclass",),
    14: ("Nature's Veil",),
    15: ("Ranger Subclass",),
    16: ("Ability Score Improvement",),
    17: ("Ranger Subclass",),
    18: ("Feral Senses",),
    19: ("Epic Boon",),
    20: ("Ranger Subclass",),
}

#: Estilos de combate del Ranger con efecto en la simulación (PHB 2024).
RANGER_STYLES: tuple[str, ...] = (
    "Archery",
    "Defense",
    "Druidic Warrior",
    "Dueling",
    "Two-Weapon Fighting",
)

#: Factory para SpellcastingDef del Ranger (half caster, WIS, lista ranger).
def make_ranger_spellcasting_def(
    preparados_table: dict[int, int] | None = None,
    cantrips_table: dict[int, int] | None = None,
) -> Any:
    """Factory para SpellcastingDef del Ranger.

    Progresión "half", característica WIS, lista ranger.
    """
    return make_partial_caster_def(
        caster_class="ranger",
        preparados_table=preparados_table,
        cantrips_table=cantrips_table,
    )


# =============================================================================
# PRIMAL COMPANION (PHB 2024) — datos y funciones puras
# =============================================================================

#: Tipos de bestia disponibles
PRIMAL_COMPANION_KINDS: tuple[str, ...] = ("land", "sea", "sky")

#: Tipos de daño elegibles por bestia al invocar
PRIMAL_COMPANION_DAMAGE_TYPES: dict[str, tuple[str, ...]] = {
    "land": ("bludgeoning", "piercing", "slashing"),
    "sea": ("bludgeoning", "piercing"),
    "sky": ("slashing",),
}

#: Tamaño por bestia
PRIMAL_COMPANION_SIZE: dict[str, str] = {
    "land": "medium",
    "sea": "medium",
    "sky": "small",
}

#: Velocidades por bestia (ft)
PRIMAL_COMPANION_SPEEDS: dict[str, dict[str, int]] = {
    "land": {"walk": 40, "climb": 40},
    "sea": {"walk": 5, "swim": 60},
    "sky": {"walk": 10, "fly": 60},
}

#: Habilidades base por bestia (antes de Primal Bond: solo mods, sin PB)
PRIMAL_COMPANION_ABILITIES: dict[str, tuple[int, int, int, int, int, int]] = {
    # STR, DEX, CON, INT, WIS, CHA
    "land": (14, 14, 15, 8, 14, 11),
    "sea": (14, 14, 15, 8, 14, 11),  # DES 14 (libro/DDB discrepan; usar 14)
    "sky": (6, 16, 13, 8, 14, 11),
}

#: Sentidos por bestia
PRIMAL_COMPANION_SENSES: dict[str, tuple[str, int]] = {
    "land": ("darkvision", 60),
    "sea": ("darkvision", 90),
    "sky": ("darkvision", 60),
}


def _clamp(level: int) -> int:
    """Clamp level to 1-20."""
    try:
        value = int(level)
    except (TypeError, ValueError):
        value = MIN_LEVEL
    return max(MIN_LEVEL, min(MAX_LEVEL, value))


def proficiency_bonus(level: int) -> int:
    """PB por nivel: 1-4:+2, 5-8:+3, 9-12:+4, 13-16:+5, 17-20:+6."""
    lvl = _clamp(level)
    return 2 + (lvl - 1) // 4


def primal_companion_max_hp(kind: str, ranger_level: int) -> int:
    """PG máximos del Primal Companion.

    Land/Sea: 5 + 5 × nivel Ranger
    Sky: 4 + 4 × nivel Ranger
    """
    lvl = _clamp(ranger_level)
    if kind == "sky":
        return 4 + 4 * lvl
    return 5 + 5 * lvl


def primal_companion_ac(ranger_wis_mod: int) -> int:
    """CA = 13 + mod SAB del Ranger (igual para las tres)."""
    return 13 + ranger_wis_mod


def primal_companion_attack_bonus(ranger_pb: int, ranger_wis_mod: int) -> int:
    """Bono de ataque = PB + mod SAB del Ranger (es ataque con hechizo)."""
    return ranger_pb + ranger_wis_mod


def primal_companion_spell_save_dc(ranger_pb: int, ranger_wis_mod: int) -> int:
    """CD de conjuros = 8 + PB + mod SAB del Ranger."""
    return 8 + ranger_pb + ranger_wis_mod


def primal_companion_beasts_strike_damage(
    kind: str, ranger_wis_mod: int, damage_type: str
) -> str:
    """Cadena de daño para Beast's Strike.

    Land: 1d8 + 2 + mod SAB (tipo elegido: bludgeoning/piercing/slashing)
    Sea:  1d6 + 2 + mod SAB (tipo elegido: bludgeoning/piercing)
    Sky:  1d4 + 3 + mod SAB (solo slashing)
    """
    if kind == "sky":
        return f"1d4 + {3 + ranger_wis_mod}"
    if kind == "sea":
        return f"1d6 + {2 + ranger_wis_mod}"
    return f"1d8 + {2 + ranger_wis_mod}"


def primal_companion_abilities(kind: str) -> tuple[int, int, int, int, int, int]:
    """Tupla (STR, DEX, CON, INT, WIS, CHA) para la bestia."""
    return PRIMAL_COMPANION_ABILITIES[kind]


def primal_companion_speed(kind: str, mode: str = "walk") -> int:
    """Velocidad de la bestia en el modo indicado (walk/climb/swim/fly)."""
    return PRIMAL_COMPANION_SPEEDS[kind].get(mode, 0)


def primal_companion_size(kind: str) -> str:
    """Tamaño de la bestia."""
    return PRIMAL_COMPANION_SIZE[kind]


def primal_companion_senses(kind: str) -> tuple[str, int]:
    """Sentidos: (tipo, distancia)."""
    return PRIMAL_COMPANION_SENSES[kind]


def primal_companion_charge_extra_damage() -> str:
    """Daño extra de Charge (Land): 1d6 del mismo tipo."""
    return "1d6"


# =============================================================================
# DRAKE COMPANION (Fizban's Treasury of Dragons) — datos y funciones puras
# =============================================================================

#: Tipos de esencia dracónica disponibles
DRAKE_ESSENCE_TYPES: tuple[str, ...] = ("acid", "cold", "fire", "lightning", "poison")


def drake_companion_max_hp(ranger_level: int) -> int:
    """PG máximos del Drake Companion: 5 + 5 × nivel Ranger (igual para todos)."""
    lvl = _clamp(ranger_level)
    return 5 + 5 * lvl


def drake_companion_ac(ranger_pb: int) -> int:
    """CA del Drake: 14 + PB del Ranger."""
    return 14 + ranger_pb


def drake_companion_bite_bonus(ranger_pb: int) -> int:
    """Bono de ataque del Bite: +3 + PB del Ranger (NO usa ataque con hechizo)."""
    return 3 + ranger_pb


def drake_companion_bite_base_damage(ranger_pb: int) -> str:
    """Daño base del Bite: 1d6 + PB."""
    return f"1d6 + {ranger_pb}"


def drake_companion_essence_dice(ranger_level: int) -> str:
    """Dados extra de daño de esencia del Bite por nivel.
    
    Nivel 3-6: 0
    Nivel 7-14: 1d6
    Nivel 15+: 2d6
    """
    lvl = _clamp(ranger_level)
    if lvl >= 15:
        return "2d6"
    if lvl >= 7:
        return "1d6"
    return "0"


def drake_companion_size(ranger_level: int) -> str:
    """Tamaño del Drake por nivel.
    
    Nivel 3-6: Small
    Nivel 7-14: Medium
    Nivel 15+: Large
    """
    lvl = _clamp(ranger_level)
    if lvl >= 15:
        return "large"
    if lvl >= 7:
        return "medium"
    return "small"


def drake_companion_breath_dice(ranger_level: int) -> str:
    """Dados del aliento del Drake (Drake's Breath, nivel 11+).
    
    Nivel 11-14: 8d6
    Nivel 15+: 10d6
    """
    lvl = _clamp(ranger_level)
    if lvl >= 15:
        return "10d6"
    if lvl >= 11:
        return "8d6"
    return "0"


def drake_companion_breath_dc(ranger_pb: int, ranger_wis_mod: int) -> int:
    """CD del aliento: 8 + PB + mod SAB del Ranger."""
    return 8 + ranger_pb + ranger_wis_mod


__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "RANGER_ASI_LEVELS",
    "RANGER_EPIC_BOON_LEVEL",
    "RANGER_SUBCLASS_LEVEL",
    "RANGER_SUBCLASS_FEATURE_LEVELS",
    "RANGER_SAVES",
    "RANGER_SKILLS",
    "RANGER_STYLES",
    "RANGER_FEATURES",
    "RANGER_SPELL_SLOTS",
    # Primal Companion
    "PRIMAL_COMPANION_KINDS",
    "PRIMAL_COMPANION_DAMAGE_TYPES",
    "PRIMAL_COMPANION_SIZE",
    "PRIMAL_COMPANION_SPEEDS",
    "PRIMAL_COMPANION_ABILITIES",
    "PRIMAL_COMPANION_SENSES",
    # Drake Companion
    "DRAKE_ESSENCE_TYPES",
    # Funciones
    "_clamp",
    "channel_nature_uses",
    "ranger_prepared_spells",
    "ranger_extra_attacks_for",
    "make_ranger_spellcasting_def",
    "proficiency_bonus",
    "primal_companion_max_hp",
    "primal_companion_ac",
    "primal_companion_attack_bonus",
    "primal_companion_spell_save_dc",
    "primal_companion_beasts_strike_damage",
    "primal_companion_abilities",
    "primal_companion_speed",
    "primal_companion_size",
    "primal_companion_senses",
    "primal_companion_charge_extra_damage",
    # Drake Companion
    "drake_companion_max_hp",
    "drake_companion_ac",
    "drake_companion_bite_bonus",
    "drake_companion_bite_base_damage",
    "drake_companion_essence_dice",
    "drake_companion_size",
    "drake_companion_breath_dice",
    "drake_companion_breath_dc",
    # Re-export de third_caster
    "RANGER_HALF_CASTER_CANTRIPS",
    "RANGER_HALF_CASTER_PREPARED",
]