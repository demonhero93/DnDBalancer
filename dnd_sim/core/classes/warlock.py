"""Tablas de nivel, rasgos y habilidades del Brujo (Warlock, PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.warlock`. ``WARLOCK_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.

Decisión de simulación: el Brujo usa Pact Magic, que NO es una de las
progresiones full/half/third de spellcasting.py. Se modela como un
lanzador "full" con tablas propias de trucos/preparados y una tabla de
espacios de Pact Magic (pocos espacios, todos del mismo nivel, se
recuperan en descanso corto).
"""
from __future__ import annotations

from ..shared import (
    clamp,
    proficiency_bonus,
    spell_save_dc,
    spell_attack_bonus,
    ASI_LEVELS,
    EPIC_BOON_LEVEL,
    SUBCLASS_LEVEL,
    SUBCLASS_FEATURE_LEVELS_COMMON,
)
from .base_caster import FullCaster, make_full_caster_def

MIN_LEVEL = 1
MAX_LEVEL = 20


#: Niveles con Mejora de Puntuación de Característica (ASI).
WARLOCK_ASI_LEVELS: tuple[int, ...] = ASI_LEVELS
#: Nivel del don épico.
WARLOCK_EPIC_BOON_LEVEL = EPIC_BOON_LEVEL
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
WARLOCK_SUBCLASS_LEVEL = 1
WARLOCK_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (1, 6, 10, 14)

#: Salvaciones competentes de la clase (Sabiduría y Carisma).
WARLOCK_SAVES: tuple[str, ...] = ("wis", "cha")
#: Habilidades elegibles (PHB 2024), normalizadas. Elige 2.
WARLOCK_SKILLS: tuple[str, ...] = (
    "arcana",
    "deception",
    "history",
    "intimidation",
    "investigation",
    "nature",
    "religion",
)

#: Trucos conocidos por nivel (PHB 2024 Brujo: 2 (1-3), 3 (4-9), 4 (10+)).
def warlock_cantrips_known(level: int) -> int:
    """Trucos conocidos del Brujo según nivel."""
    from ..shared import full_caster_cantrips_known
    return full_caster_cantrips_known(level)


#: Hechizos conocidos (preparados) de nivel 1+ por nivel (PHB 2024 Brujo).
WARLOCK_SPELLS_KNOWN: dict[int, int] = {
    1: 2, 2: 3, 3: 3, 4: 4, 5: 4,
    6: 5, 7: 5, 8: 6, 9: 6,
    10: 7, 11: 7, 12: 7, 13: 7,
    14: 8, 15: 8, 16: 8, 17: 8,
    18: 9, 19: 9, 20: 9,
}

def warlock_prepared_spells(level: int) -> int:
    """Hechizos conocidos (preparados) del Brujo según nivel."""
    return WARLOCK_SPELLS_KNOWN.get(clamp(level), 0)


#: Espacios de Pact Magic del Brujo por nivel (PHB 2024).
#: Pocos espacios, todos del mismo nivel (el nivel del slot sube con el brujo).
#: Índice 0 = nivel 1, índice 4 = nivel 5. Niveles 11-20: todos en nivel 5 (índice 4).
WARLOCK_SPELL_SLOTS: dict[int, tuple[int, ...]] = {
    1: (1, 0, 0, 0, 0, 0, 0, 0, 0),
    2: (2, 0, 0, 0, 0, 0, 0, 0, 0),
    3: (0, 2, 0, 0, 0, 0, 0, 0, 0),
    4: (0, 2, 0, 0, 0, 0, 0, 0, 0),
    5: (0, 0, 2, 0, 0, 0, 0, 0, 0),
    6: (0, 0, 2, 0, 0, 0, 0, 0, 0),
    7: (0, 0, 0, 2, 0, 0, 0, 0, 0),
    8: (0, 0, 0, 2, 0, 0, 0, 0, 0),
    9: (0, 0, 0, 0, 2, 0, 0, 0, 0),
    10: (0, 0, 0, 0, 2, 0, 0, 0, 0),
    11: (0, 0, 0, 0, 3, 0, 0, 0, 0),
    12: (0, 0, 0, 0, 3, 0, 0, 0, 0),
    13: (0, 0, 0, 0, 3, 0, 0, 0, 0),
    14: (0, 0, 0, 0, 3, 0, 0, 0, 0),
    15: (0, 0, 0, 0, 3, 0, 0, 0, 0),
    16: (0, 0, 0, 0, 3, 0, 0, 0, 0),
    17: (0, 0, 0, 0, 4, 0, 0, 0, 0),
    18: (0, 0, 0, 0, 4, 0, 0, 0, 0),
    19: (0, 0, 0, 0, 5, 0, 0, 0, 0),
    20: (0, 0, 0, 0, 5, 0, 0, 0, 0),
}


#: Nivel del slot de Pact Magic (todos los espacios son de este nivel).
def warlock_slot_level(level: int) -> int:
    """Nivel de los espacios de Pact Magic para el nivel de Brujo dado."""
    lvl = clamp(level)
    if lvl <= 4:
        return 1
    if lvl <= 8:
        return 2
    if lvl <= 10:
        return 3
    if lvl <= 14:
        return 4
    return 5


#: Rasgos por nivel del Brujo (PHB 2024).
WARLOCK_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Pact Magic", "Otherworldly Patron"),
    2: ("Eldritch Invocations",),
    3: ("Pact Boon",),
    4: ("Ability Score Improvement",),
    5: (),
    6: ("Otherworldly Patron Feature",),
    7: (),
    8: ("Ability Score Improvement",),
    9: (),
    10: ("Otherworldly Patron Feature",),
    11: ("Mystic Arcanum (6th level)",),
    12: ("Ability Score Improvement",),
    13: ("Mystic Arcanum (7th level)",),
    14: ("Otherworldly Patron Feature",),
    15: ("Mystic Arcanum (8th level)",),
    16: ("Ability Score Improvement",),
    17: ("Mystic Arcanum (9th level)",),
    18: ("Eldritch Master",),
    19: ("Epic Boon",),
    20: (),
}

#: Definición de lanzamiento del Brujo (PHB 2024): completo, CHA, lista ``warlock``.
#: Usa progresión "full" con tablas personalizadas del Brujo.
WARLOCK_SPELLS = make_full_caster_def(
    characteristic="cha",
    spell_list="warlock",
    min_level=1,
    cantrips_table=WARLOCK_SPELLS_KNOWN,
    prepared_table=WARLOCK_SPELLS_KNOWN,
)


# Aliases para compatibilidad hacia atrás
_proficiency_bonus = proficiency_bonus


__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "WARLOCK_ASI_LEVELS",
    "WARLOCK_EPIC_BOON_LEVEL",
    "WARLOCK_SUBCLASS_LEVEL",
    "WARLOCK_SUBCLASS_FEATURE_LEVELS",
    "WARLOCK_SAVES",
    "WARLOCK_SKILLS",
    "WARLOCK_FEATURES",
    # Funciones de progresión
    "warlock_cantrips_known",
    "warlock_prepared_spells",
    "spell_save_dc",
    "spell_attack_bonus",
    # Pact Magic slots
    "WARLOCK_SPELL_SLOTS",
    "warlock_slot_level",
    # Mystic Arcanum / Eldritch Master
    "WARLOCK_SPELLS",
    # Compatibilidad
    "_proficiency_bonus",
]
