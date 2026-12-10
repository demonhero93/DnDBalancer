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
    # Funciones
    "_clamp",
    "channel_nature_uses",
    "ranger_prepared_spells",
    "ranger_extra_attacks_for",
    "make_ranger_spellcasting_def",
    # Re-export de third_caster
    "RANGER_HALF_CASTER_CANTRIPS",
    "RANGER_HALF_CASTER_PREPARED",
]