"""Tablas de nivel, rasgos y habilidades del monje (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.monk`. ``MONK_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""
from __future__ import annotations

MIN_LEVEL = 1
MAX_LEVEL = 20


def _clamp(level: int) -> int:
    try:
        value = int(level)
    except (TypeError, ValueError):
        value = MIN_LEVEL
    return max(MIN_LEVEL, min(MAX_LEVEL, value))


#: Niveles con Mejora de Puntuación de Característica (ASI).
MONK_ASI_LEVELS: tuple[int, ...] = (4, 8, 12, 16)
#: Nivel del don épico.
MONK_EPIC_BOON_LEVEL = 19
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
MONK_SUBCLASS_LEVEL = 3
MONK_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (3, 6, 11, 17)

#: Salvaciones competentes de la clase (Fuerza y Destreza).
MONK_SAVES: tuple[str, ...] = ("str", "dex")
#: Habilidades elegibles (PHB 2024), normalizadas.
MONK_SKILLS: tuple[str, ...] = (
    "acrobatics",
    "athletics",
    "history",
    "insight",
    "religion",
    "stealth",
)

#: Dado de Artes Marciales por nivel.
def martial_arts_die(level: int) -> str:
    """Dado de Artes Marciales: 1-4 d6, 5-10 d8, 11-16 d10, 17-20 d12."""
    lvl = _clamp(level)
    if lvl <= 4:
        return "1d6"
    if lvl <= 10:
        return "1d8"
    if lvl <= 16:
        return "1d10"
    return "1d12"


#: Puntos de Enfoque (PF) por nivel: 0 en nivel 1, igual al nivel desde 2.
def focus_points(level: int) -> int:
    """Puntos de Enfoque: 0 en nivel 1, igual al nivel de monje desde nivel 2."""
    lvl = _clamp(level)
    return 0 if lvl == 1 else lvl


#: Movimiento sin armadura (bonificador en pies) por nivel.
def unarmored_movement_bonus(level: int) -> int:
    """Bonificador de movimiento sin armadura (pies): 1:0, 2-5:+10, 6-9:+15,
    10-13:+20, 14-17:+25, 18-20:+30. Dato sin efecto (sin movimiento)."""
    lvl = _clamp(level)
    if lvl == 1:
        return 0
    if lvl <= 5:
        return 10
    if lvl <= 9:
        return 15
    if lvl <= 13:
        return 20
    if lvl <= 17:
        return 25
    return 30


#: Ataques por acción Atacar: 1 hasta nivel 4, 2 desde nivel 5.
def extra_attacks_for(level: int) -> int:
    """Golpes de la acción Atacar (1 en niveles 1-4, 2 desde el 5)."""
    return 2 if _clamp(level) >= 5 else 1


#: Nivel en el que el monje gana cada rasgo (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
MONK_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Martial Arts", "Unarmored Defense"),
    2: ("Monk's Focus", "Flurry of Blows", "Patient Defense",
        "Step of the Wind", "Unarmored Movement", "Uncanny Metabolism"),
    3: ("Deflect Attacks", "Monk Subclass"),
    4: ("Ability Score Improvement", "Slow Fall"),
    5: ("Extra Attack", "Stunning Strike"),
    6: ("Empowered Strikes", "Monk Subclass"),
    7: ("Evasion"),
    8: ("Ability Score Improvement"),
    9: ("Acrobatic Movement", "Monk Subclass"),
    10: ("Heightened Focus", "Self-Restoration", "Monk Subclass"),
    11: ("Monk Subclass"),
    12: ("Ability Score Improvement"),
    13: ("Deflect Energy", "Monk Subclass"),
    14: ("Disciplined Survivor"),
    15: ("Perfect Focus"),
    16: ("Ability Score Improvement"),
    17: ("Monk Subclass"),
    18: ("Superior Defense"),
    19: ("Epic Boon"),
    20: ("Body and Mind",),
}


def _proficiency_bonus(level: int) -> int:
    """Bono de competencia sin importar otro módulo de ``core``."""
    return 2 + (_clamp(level) - 1) // 4


def monk_save_dc(level: int, wis_mod: int) -> int:
    """CD de salvaciones de Puntos de Enfoque: 8 + mod SAB + competencia."""
    return 8 + wis_mod + _proficiency_bonus(level)


def stunning_strike_dc(level: int, wis_mod: int) -> int:
    """CD de Stunning Strike (usa la misma fórmula que PF)."""
    return monk_save_dc(level, wis_mod)


def deflect_reduce_damage(level: int, dex_mod: int) -> str:
    """Reducción de Deflect Attacks: 1d10 + mod DES + nivel de Monje.
    Devuelve la notación de dados (p. ej. \"1d10+5\")."""
    lvl = _clamp(level)
    total_mod = dex_mod + lvl
    if total_mod >= 0:
        return f"1d10+{total_mod}"
    return f"1d10{total_mod}"


def deflect_redirect_damage(level: int) -> str:
    """Daño de redirección de Deflect Attacks: 2 tiradas del dado de
    Artes Marciales + mod DES. Devuelve notación de dados base (p. ej.
    \"2d6\"); el mod DES se suma en la aplicación."""
    die = martial_arts_die(level).split('d')[-1]
    return f"2d{die}"


# --- Breath of the Dragon (Ascendant Dragon) ---

def breath_uses_per_combat(level: int) -> int:
    """Usos de Breath of the Dragon por combate: igual al bono de competencia."""
    return _proficiency_bonus(level)


def breath_damage_dice(level: int) -> int:
    """Número de dados de Artes Marciales para el aliento: 2 hasta nivel 10, 3 desde 11."""
    return 3 if _clamp(level) >= 11 else 2


def breath_damage_die(level: int) -> str:
    """Dado de daño del aliento: 2dX o 3dX según nivel (X = dado de AM)."""
    dice_count = breath_damage_dice(level)
    die = martial_arts_die(level).split('d')[-1]
    return f"{dice_count}d{die}"


def breath_cone_size() -> tuple[int, int]:
    """Tamaño del cono del aliento: (radio en pies, ancho en pies) = (20, 5)."""
    return (20, 5)


def breath_line_size() -> tuple[int, int]:
    """Tamaño de la línea del aliento: (largo en pies, ancho en pies) = (30, 5)."""
    return (30, 5)


def breath_augmented_cone_size() -> tuple[int, int]:
    """Cono ampliado (Augment Breath, nivel 17): (60, 5)."""
    return (60, 5)


def breath_augmented_line_size() -> tuple[int, int]:
    """Línea ampliada (Augment Breath, nivel 17): (90, 5)."""
    return (90, 5)


def breath_augmented_damage_die(level: int) -> str:
    """Dado de daño del aliento ampliado (Augment Breath, nivel 17): 4dX."""
    die = martial_arts_die(level).split('d')[-1]
    return f"4d{die}"


__all__ = [
    "MIN_LEVEL",
    "MAX_LEVEL",
    "MONK_ASI_LEVELS",
    "MONK_EPIC_BOON_LEVEL",
    "MONK_SUBCLASS_LEVEL",
    "MONK_SUBCLASS_FEATURE_LEVELS",
    "MONK_SAVES",
    "MONK_SKILLS",
    "MONK_FEATURES",
    "martial_arts_die",
    "focus_points",
    "unarmored_movement_bonus",
    "extra_attacks_for",
    "_proficiency_bonus",
    "monk_save_dc",
    "stunning_strike_dc",
    "deflect_reduce_damage",
    "deflect_redirect_damage",
    "breath_uses_per_combat",
    "breath_damage_dice",
    "breath_damage_die",
    "breath_cone_size",
    "breath_line_size",
    "breath_augmented_cone_size",
    "breath_augmented_line_size",
    "breath_augmented_damage_die",
]