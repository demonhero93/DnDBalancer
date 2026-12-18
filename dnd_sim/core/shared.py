"""Utilidades compartidas entre todas las clases (deduplicación de código).

Centraliza funciones y tablas que se repetían en 10+ archivos de clase.
"""

from __future__ import annotations

from typing import Literal

# =============================================================================
# Constantes globales de nivel
# =============================================================================

MIN_LEVEL = 1
MAX_LEVEL = 20

# Niveles de ASI (Ability Score Improvement) - estándar para la mayoría de clases
ASI_LEVELS: tuple[int, ...] = (4, 8, 12, 16)
# Nivel de don épico - estándar
EPIC_BOON_LEVEL = 19

# Niveles de subclase estándar
SUBCLASS_LEVEL = 3
# Niveles de features de subclase (varía por clase, valores comunes)
SUBCLASS_FEATURE_LEVELS_COMMON: tuple[int, ...] = (3, 6, 10, 14)
SUBCLASS_FEATURE_LEVELS_FIGHTER: tuple[int, ...] = (3, 6, 7, 10, 14, 15, 18)
SUBCLASS_FEATURE_LEVELS_MONK: tuple[int, ...] = (3, 6, 11, 17)
SUBCLASS_FEATURE_LEVELS_ROGUE: tuple[int, ...] = (3, 9, 13, 17)
SUBCLASS_FEATURE_LEVELS_BARD: tuple[int, ...] = (3, 6, 14)

# Aliases para compatibilidad (nombres legacy de clases individuales)
SUBCLASS_FEATURE_LEVELS_DRUID = SUBCLASS_FEATURE_LEVELS_COMMON
SUBCLASS_FEATURE_LEVELS_CLERIC = SUBCLASS_FEATURE_LEVELS_COMMON
SUBCLASS_FEATURE_LEVELS_PALADIN = SUBCLASS_FEATURE_LEVELS_COMMON
SUBCLASS_FEATURE_LEVELS_RANGER = SUBCLASS_FEATURE_LEVELS_COMMON

# =============================================================================
# Funciones base de validación y progresión
# =============================================================================


def clamp(value: int, min_val: int = MIN_LEVEL, max_val: int = MAX_LEVEL) -> int:
    """Clampa un valor entre min_val y max_val (inclusive).

    Maneja entradas no enteras convirtiéndolas a min_val.
    """
    try:
        iv = int(value)
    except (TypeError, ValueError):
        iv = min_val
    return max(min_val, min(max_val, iv))


def proficiency_bonus(level: int) -> int:
    """Bono de competencia según nivel (tabla PHB).

    Niveles 1-4: +2, 5-8: +3, 9-12: +4, 13-16: +5, 17-20: +6
    """
    lvl = clamp(level)
    return 2 + (lvl - 1) // 4


# =============================================================================
# Utilidades de lanzamiento de conjuros (comunes a full/half/third casters)
# =============================================================================


def spell_save_dc(level: int, casting_mod: int) -> int:
    """CD de conjuros: 8 + mod característica + competencia."""
    return 8 + casting_mod + proficiency_bonus(level)


def spell_attack_bonus(level: int, casting_mod: int) -> int:
    """Bonificador de ataque de conjuro: competencia + mod característica."""
    return proficiency_bonus(level) + casting_mod


# =============================================================================
# Tablas de progresión de conjuros (Full Caster - Bard, Cleric, Druid, Sorcerer, Wizard)
# =============================================================================

# Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)
FULL_CASTER_CANTRIPS_KNOWN: dict[int, int] = {
    1: 2,
    2: 2,
    3: 2,
    4: 3,
    5: 3,
    6: 3,
    7: 3,
    8: 3,
    9: 3,
    10: 4,
    11: 4,
    12: 4,
    13: 4,
    14: 4,
    15: 4,
    16: 4,
    17: 4,
    18: 4,
    19: 4,
    20: 4,
}

# Hechizos preparados por nivel (PHB 2024 full caster)
FULL_CASTER_PREPARED_SPELLS: dict[int, int] = {
    1: 4,
    2: 5,
    3: 6,
    4: 7,
    5: 9,
    6: 10,
    7: 11,
    8: 12,
    9: 14,
    10: 15,
    11: 16,
    12: 16,
    13: 17,
    14: 17,
    15: 18,
    16: 18,
    17: 19,
    18: 20,
    19: 21,
    20: 22,
}

# Slots de hechizo por nivel (full caster)
FULL_CASTER_SPELL_SLOTS: dict[int, tuple[int, ...]] = {
    1: (2, 0, 0, 0, 0, 0, 0, 0, 0),
    2: (3, 0, 0, 0, 0, 0, 0, 0, 0),
    3: (4, 2, 0, 0, 0, 0, 0, 0, 0),
    4: (4, 3, 0, 0, 0, 0, 0, 0, 0),
    5: (4, 3, 2, 0, 0, 0, 0, 0, 0),
    6: (4, 3, 3, 0, 0, 0, 0, 0, 0),
    7: (4, 3, 3, 1, 0, 0, 0, 0, 0),
    8: (4, 3, 3, 2, 0, 0, 0, 0, 0),
    9: (4, 3, 3, 3, 1, 0, 0, 0, 0),
    10: (4, 3, 3, 3, 2, 0, 0, 0, 0),
    11: (4, 3, 3, 3, 2, 1, 0, 0, 0),
    12: (4, 3, 3, 3, 2, 1, 0, 0, 0),
    13: (4, 3, 3, 3, 2, 1, 1, 0, 0),
    14: (4, 3, 3, 3, 2, 1, 1, 0, 0),
    15: (4, 3, 3, 3, 2, 1, 1, 1, 0),
    16: (4, 3, 3, 3, 2, 1, 1, 1, 0),
    17: (4, 3, 3, 3, 2, 1, 1, 1, 1),
    18: (4, 3, 3, 3, 3, 1, 1, 1, 1),
    19: (4, 3, 3, 3, 3, 2, 1, 1, 1),
    20: (4, 3, 3, 3, 3, 2, 2, 1, 1),
}


def full_caster_cantrips_known(level: int) -> int:
    """Trucos conocidos para full caster."""
    return FULL_CASTER_CANTRIPS_KNOWN.get(clamp(level), 0)


def full_caster_prepared_spells(level: int) -> int:
    """Hechizos preparados para full caster."""
    return FULL_CASTER_PREPARED_SPELLS.get(clamp(level), 0)


# =============================================================================
# Tablas de progresión de conjuros (Half Caster - Paladin, Ranger)
# =============================================================================

# Half casters no tienen trucos en PHB 2024
HALF_CASTER_CANTRIPS: dict[int, int] = dict.fromkeys(range(1, 21), 0)

# Hechizos preparados por nivel (PHB 2024 half caster, nivel 2+)
HALF_CASTER_PREPARED_SPELLS: dict[int, int] = {
    1: 0,
    2: 2,
    3: 3,
    4: 3,
    5: 4,
    6: 4,
    7: 5,
    8: 5,
    9: 6,
    10: 6,
    11: 7,
    12: 7,
    13: 8,
    14: 8,
    15: 9,
    16: 9,
    17: 10,
    18: 10,
    19: 11,
    20: 11,
}

# Slots de hechizo por nivel (half caster)
HALF_CASTER_SPELL_SLOTS: dict[int, tuple[int, ...]] = {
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


def half_caster_prepared_spells(level: int) -> int:
    """Hechizos preparados para half caster (nivel 2+)."""
    lvl = clamp(level)
    if lvl < 2:
        return 0
    return HALF_CASTER_PREPARED_SPELLS.get(lvl, 0)


# =============================================================================
# Tablas de progresión de conjuros (Third Caster - Eldritch Knight, Arcane Trickster)
# =============================================================================

# Eldritch Knight (progresión guerrero)
EK_THIRD_CASTER_CANTRIPS: dict[int, int] = {
    1: 0,
    2: 0,
    3: 2,
    4: 2,
    5: 2,
    6: 2,
    7: 2,
    8: 2,
    9: 2,
    10: 3,
    11: 3,
    12: 3,
    13: 3,
    14: 3,
    15: 3,
    16: 3,
    17: 3,
    18: 3,
    19: 3,
    20: 3,
}

EK_THIRD_CASTER_PREPARED: dict[int, int] = {
    1: 0,
    2: 0,
    3: 3,
    4: 4,
    5: 4,
    6: 4,
    7: 5,
    8: 6,
    9: 6,
    10: 7,
    11: 8,
    12: 8,
    13: 9,
    14: 10,
    15: 10,
    16: 11,
    17: 11,
    18: 11,
    19: 12,
    20: 13,
}

# Arcane Trickster (progresión pícaro)
AT_THIRD_CASTER_CANTRIPS: dict[int, int] = {
    1: 0,
    2: 0,
    3: 3,
    4: 3,
    5: 3,
    6: 3,
    7: 3,
    8: 3,
    9: 3,
    10: 4,
    11: 4,
    12: 4,
    13: 4,
    14: 4,
    15: 4,
    16: 4,
    17: 4,
    18: 4,
    19: 4,
    20: 4,
}

AT_THIRD_CASTER_PREPARED: dict[int, int] = {
    1: 0,
    2: 0,
    3: 3,
    4: 4,
    5: 4,
    6: 4,
    7: 5,
    8: 6,
    9: 6,
    10: 7,
    11: 8,
    12: 8,
    13: 9,
    14: 10,
    15: 10,
    16: 11,
    17: 11,
    18: 11,
    19: 12,
    20: 13,
}


def third_caster_cantrips_by_class(
    caster_class: Literal["eldritch_knight", "arcane_trickster"], level: int
) -> int:
    """Trucos conocidos para third caster por clase."""
    lvl = clamp(level)
    if caster_class == "eldritch_knight":
        return EK_THIRD_CASTER_CANTRIPS.get(lvl, 0)
    return AT_THIRD_CASTER_CANTRIPS.get(lvl, 0)


def third_caster_prepared_by_class(
    caster_class: Literal["eldritch_knight", "arcane_trickster"], level: int
) -> int:
    """Hechizos preparados para third caster por clase."""
    lvl = clamp(level)
    if caster_class == "eldritch_knight":
        return EK_THIRD_CASTER_PREPARED.get(lvl, 0)
    return AT_THIRD_CASTER_PREPARED.get(lvl, 0)


# =============================================================================
# Progresión de Ataques Extra (común a varias clases)
# =============================================================================


def extra_attacks_standard(level: int) -> int:
    """Progresión estándar de Extra Attack (Paladin, Ranger).

    1 ataque (1-4), 2 ataques (5-10), 3 ataques (11-19), 4 ataques (20).
    """
    lvl = clamp(level)
    if lvl >= 20:
        return 4
    if lvl >= 11:
        return 3
    if lvl >= 5:
        return 2
    return 1


def extra_attacks_barbarian_monk(level: int) -> int:
    """Progresión de Extra Attack para Bárbaro y Monje (máximo 2 ataques).

    1 ataque (1-4), 2 ataques (5+).
    """
    return 2 if clamp(level) >= 5 else 1


def fighter_extra_attacks(level: int) -> int:
    """Progresión de Extra Attack específica de Fighter.

    1 (1-4), 2 (5-10), 3 (11-19), 4 (20).
    """
    lvl = clamp(level)
    if lvl >= 20:
        return 4
    if lvl >= 11:
        return 3
    if lvl >= 5:
        return 2
    return 1


# =============================================================================
# Channel Divinity / Channel Nature (Cleric, Paladin, Ranger)
# =============================================================================


def channel_divinity_uses(level: int) -> int:
    """Usos de Canalizar Divinidad (Cleric, Paladin): 2 (2-5), 3 (6-17), 4 (18-20)."""
    lvl = clamp(level)
    if lvl < 2:
        return 0
    if lvl <= 5:
        return 2
    if lvl <= 17:
        return 3
    return 4


def channel_nature_uses(level: int) -> int:
    """Usos de Canalizar Naturaleza (Ranger): idéntico a Channel Divinity."""
    return channel_divinity_uses(level)


# =============================================================================
# Aliases para compatibilidad hacia atrás (nombres legacy de clases individuales)
# =============================================================================

# Extra attacks - Bárbaro/Monje usan progresión propia (máx 2),
# Paladin/Ranger usan estándar, Fighter usa propia
extra_attacks_for = extra_attacks_barbarian_monk
fighter_extra_attacks_for = fighter_extra_attacks
paladin_extra_attacks_for = extra_attacks_standard
ranger_extra_attacks_for = extra_attacks_standard


# =============================================================================
# Helpers de CR (Challenge Rating)
# =============================================================================


def cr_to_float(cr: str) -> float:
    """Convierte un CR string (ej. '1/2', '1/4', '5') a float."""
    if not cr:
        return 0.0
    cr = cr.strip()
    if "/" in cr:
        num, den = cr.split("/")
        try:
            return float(num) / float(den)
        except (ValueError, ZeroDivisionError):
            return 0.0
    try:
        return float(cr)
    except ValueError:
        return 0.0


# =============================================================================
# Reparto de curación (Preserve Life, etc.)
# =============================================================================


def heal_pool_split(pool: int, caps: list[int]) -> list[int]:
    """Reparte un pool de PG entre objetivos con topes individuales.

    Algoritmo exacto:
    1. Reparto por cuotas iguales mientras haya pool y objetivos con tope > 0
    2. Reparto del resto (1 a cada objetivo en orden) hasta agotar
    3. Lo que sobre (todos topados) se pierde
    """
    if pool <= 0 or not caps:
        return [0] * len(caps)

    n = len(caps)
    allocated = [0] * n
    remaining_caps = list(caps)
    remaining = pool

    # Índices con tope > 0
    open_idxs = [i for i, c in enumerate(remaining_caps) if c > 0]

    # Fase 1: reparto por cuotas iguales
    while remaining > 0 and open_idxs:
        quota = remaining // len(open_idxs)
        if quota == 0:
            break
        new_open = []
        for i in open_idxs:
            give = min(quota, remaining_caps[i])
            if give > 0:
                allocated[i] += give
                remaining_caps[i] -= give
                remaining -= give
            if remaining_caps[i] > 0:
                new_open.append(i)
        open_idxs = new_open

    # Fase 2: reparto del resto (1 a cada abierto en orden)
    if remaining > 0 and open_idxs:
        for i in open_idxs:
            if remaining <= 0:
                break
            if remaining_caps[i] > 0:
                allocated[i] += 1
                remaining_caps[i] -= 1
                remaining -= 1

    return allocated


# Alias para compatibilidad (Preserve Life de Clérigo)
preserve_life_split = heal_pool_split

# Alias para compatibilidad (nombre legacy _proficiency_bonus)
_proficiency_bonus = proficiency_bonus


# =============================================================================
# Exportaciones públicas
# =============================================================================

__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "ASI_LEVELS",
    "EPIC_BOON_LEVEL",
    "SUBCLASS_LEVEL",
    "SUBCLASS_FEATURE_LEVELS_COMMON",
    "SUBCLASS_FEATURE_LEVELS_FIGHTER",
    "SUBCLASS_FEATURE_LEVELS_MONK",
    "SUBCLASS_FEATURE_LEVELS_ROGUE",
    "SUBCLASS_FEATURE_LEVELS_BARD",
    "SUBCLASS_FEATURE_LEVELS_DRUID",
    "SUBCLASS_FEATURE_LEVELS_CLERIC",
    "SUBCLASS_FEATURE_LEVELS_PALADIN",
    "SUBCLASS_FEATURE_LEVELS_RANGER",
    # Funciones base
    "clamp",
    "proficiency_bonus",
    # Spellcasting
    "spell_save_dc",
    "spell_attack_bonus",
    # Full caster
    "FULL_CASTER_CANTRIPS_KNOWN",
    "FULL_CASTER_PREPARED_SPELLS",
    "FULL_CASTER_SPELL_SLOTS",
    "full_caster_cantrips_known",
    "full_caster_prepared_spells",
    # Half caster
    "HALF_CASTER_CANTRIPS",
    "HALF_CASTER_PREPARED_SPELLS",
    "HALF_CASTER_SPELL_SLOTS",
    "half_caster_prepared_spells",
    # Third caster
    "EK_THIRD_CASTER_CANTRIPS",
    "AT_THIRD_CASTER_CANTRIPS",
    "EK_THIRD_CASTER_PREPARED",
    "AT_THIRD_CASTER_PREPARED",
    "third_caster_cantrips_by_class",
    "third_caster_prepared_by_class",
    # Extra attacks
    "extra_attacks_standard",
    "extra_attacks_barbarian_monk",
    "fighter_extra_attacks",
    "extra_attacks_for",
    "fighter_extra_attacks_for",
    "paladin_extra_attacks_for",
    "ranger_extra_attacks_for",
    # Channel divinity
    "channel_divinity_uses",
    "channel_nature_uses",
    # CR
    "cr_to_float",
    # Healing
    "heal_pool_split",
    "preserve_life_split",
    "_proficiency_bonus",
]
