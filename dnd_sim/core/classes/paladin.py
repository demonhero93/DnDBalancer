"""Tablas de nivel, rasgos y habilidades del Paladín (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.paladin`. ``PALADIN_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""
from __future__ import annotations

from .third_caster import (
    PALADIN_HALF_CASTER_CANTRIPS,
    PALADIN_HALF_CASTER_PREPARED,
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
PALADIN_ASI_LEVELS: tuple[int, ...] = (4, 8, 12, 16)
#: Nivel del don épico.
PALADIN_EPIC_BOON_LEVEL = 19
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
PALADIN_SUBCLASS_LEVEL = 3
PALADIN_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (3, 6, 10, 14)

#: Salvaciones competentes de la clase (Fuerza y Carisma).
PALADIN_SAVES: tuple[str, ...] = ("str", "cha")
#: Habilidades elegibles (PHB 2024), normalizadas.
PALADIN_SKILLS: tuple[str, ...] = (
    "athletics",
    "insight",
    "intimidation",
    "medicine",
    "persuasion",
    "religion",
)

#: Usos de Canalizar Divinidad por nivel.
def channel_divinity_uses(level: int) -> int:
    """Usos de Canalizar Divinidad: 2 (2-5), 3 (6-17), 4 (18-20)."""
    lvl = _clamp(level)
    if lvl < 2:
        return 0
    if lvl <= 5:
        return 2
    if lvl <= 17:
        return 3
    return 4


#: Hechizos preparados de nivel 1+ por nivel (half caster, nivel 2+).
def paladin_prepared_spells(level: int) -> int:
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
PALADIN_SPELL_SLOTS: dict[int, tuple[int, ...]] = {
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

#: Golpes de la acción Atacar del Paladín (1/2/3 en 1/5/11/20).
def paladin_extra_attacks_for(level: int) -> int:
    """Golpes extra: 1/2/3/4 en 1/5/11/20."""
    lvl = _clamp(level)
    if lvl >= 20:
        return 4
    if lvl >= 11:
        return 3
    if lvl >= 5:
        return 2
    return 1


#: Nivel en el que el Paladín gana cada feature (PHB 2024).
PALADIN_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Divine Sense", "Lay on Hands", "Fighting Style"),
    2: ("Spellcasting", "Divine Smite", "Paladin Subclass"),
    3: ("Divine Health", "Channel Divinity"),
    4: ("Ability Score Improvement",),
    5: ("Extra Attack", "Tactical Mind"),
    6: ("Aura of Protection",),
    7: ("Paladin Subclass",),
    8: ("Ability Score Improvement",),
    9: ("Tactical Master",),
    10: ("Aura of Courage", "Paladin Subclass"),
    11: ("Improved Divine Smite",),
    12: ("Ability Score Improvement",),
    13: ("Paladin Subclass",),
    14: ("Cleansing Touch",),
    15: ("Paladin Subclass",),
    16: ("Ability Score Improvement",),
    17: ("Paladin Subclass",),
    18: ("Aura Improvements",),
    19: ("Epic Boon",),
    20: ("Paladin Subclass",),
}

#: Estilos de combate del Paladín con efecto en la simulación (PHB 2024).
PALADIN_STYLES: tuple[str, ...] = (
    "Blessed Warrior",
    "Defense",
    "Dueling",
    "Great Weapon Fighting",
    "Interception",
    "Protection",
    "Two-Weapon Fighting",
)

#: Factory para SpellcastingDef del Paladín (half caster, CHA, lista paladin).
def make_paladin_spellcasting_def(
    preparados_table: dict[int, int] | None = None,
    cantrips_table: dict[int, int] | None = None,
) -> Any:
    """Factory para SpellcastingDef del Paladín.

    Progresión "half", característica CHA, lista paladin.
    """
    return make_partial_caster_def(
        caster_class="paladin",
        preparados_table=preparados_table,
        cantrips_table=cantrips_table,
    )


__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "PALADIN_ASI_LEVELS",
    "PALADIN_EPIC_BOON_LEVEL",
    "PALADIN_SUBCLASS_LEVEL",
    "PALADIN_SUBCLASS_FEATURE_LEVELS",
    "PALADIN_SAVES",
    "PALADIN_SKILLS",
    "PALADIN_STYLES",
    "PALADIN_FEATURES",
    "PALADIN_SPELL_SLOTS",
    # Funciones
    "_clamp",
    "channel_divinity_uses",
    "paladin_prepared_spells",
    "paladin_extra_attacks_for",
    "make_paladin_spellcasting_def",
    # Re-export de third_caster
    "PALADIN_HALF_CASTER_CANTRIPS",
    "PALADIN_HALF_CASTER_PREPARED",
]