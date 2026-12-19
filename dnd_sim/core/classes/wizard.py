"""Tablas de nivel, rasgos y habilidades del Mago (Wizard, PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.wizard`. ``WIZARD_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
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
WIZARD_ASI_LEVELS: tuple[int, ...] = ASI_LEVELS
#: Nivel del don épico.
WIZARD_EPIC_BOON_LEVEL = EPIC_BOON_LEVEL
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
WIZARD_SUBCLASS_LEVEL = SUBCLASS_LEVEL
WIZARD_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = SUBCLASS_FEATURE_LEVELS_COMMON

#: Salvaciones competentes de la clase (Inteligencia y Sabiduría).
WIZARD_SAVES: tuple[str, ...] = ("int", "wis")
#: Habilidades elegibles (PHB 2024), normalizadas.
WIZARD_SKILLS: tuple[str, ...] = (
    "arcana",
    "history",
    "insight",
    "investigation",
    "medicine",
    "religion",
)

#: Trucos conocidos por nivel (full caster: 2/3/4).
def wizard_cantrips_known(level: int) -> int:
    """Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)."""
    from ..shared import full_caster_cantrips_known
    return full_caster_cantrips_known(level)


#: Hechizos preparados de nivel 1+ por nivel (full caster).
def wizard_prepared_spells(level: int) -> int:
    """Hechizos preparados según tabla PHB 2024 (full caster)."""
    from ..shared import full_caster_prepared_spells
    return full_caster_prepared_spells(level)


#: Arcane Recovery (nivel 1): slots máximos recuperables en descanso corto.
#: PHB 2024: "recover expended spell slots... combined level equal to half
#: your wizard level rounded up, none higher than 6th level"
def arcane_recovery_slots_max(level: int) -> int:
    """Nivel combinado máximo de slots que se recuperan (mitad nivel redondeado arriba)."""
    lvl = clamp(level)
    return (lvl + 1) // 2


def arcane_recovery_max_slot_level(level: int) -> int:
    """Nivel máximo de slot recuperable (máx 6)."""
    return min(6, (clamp(level) + 1) // 2)


#: Spell Mastery (nivel 18): 2 trucos + 1 hechizo nivel 1/2 siempre preparados.
SPELL_MASTERY_CANTRIPS_COUNT = 2
SPELL_MASTERY_SPELLS_COUNT = 1  # nivel 1 o 2
SPELL_MASTERY_MAX_SPELL_LEVEL = 2


#: Signature Spells (nivel 20): 2 hechizos nivel 3 siempre preparados.
SIGNATURE_SPELLS_COUNT = 2
SIGNATURE_SPELLS_LEVEL = 3


#: Nivel en el que el Mago gana cada rasgo (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
WIZARD_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Spellcasting", "Arcane Recovery"),
    2: ("Wizard Subclass",),
    3: (),
    4: ("Ability Score Improvement",),
    5: (),
    6: ("Subclass Feature",),
    7: (),
    8: ("Ability Score Improvement",),
    9: (),
    10: ("Subclass Feature",),
    11: (),
    12: ("Ability Score Improvement",),
    13: (),
    14: ("Subclass Feature",),
    15: (),
    16: ("Ability Score Improvement",),
    17: (),
    18: ("Spell Mastery",),
    19: ("Epic Boon",),
    20: ("Signature Spells",),
}


# =============================================================================
# HECHIZOS DE ESCUELA (siempre preparados, no cuentan contra límite)
# Cada escuela tiene hechizos en niveles 2, 6, 10, 14 (PHB 2024).
# Índices de la API SRD 2024 (lista "wizard").
# =============================================================================

#: Abjuration School (Escuela de Abjuración)
ABJURATION_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["mage-armor", "protection-from-evil-and-good", "shield"],
    6: ["arcane-lock", "magic-circle", "counterspell", "dispel-magic"],
    10: ["banishment", "stoneskin", "globe-of-invulnerability"],
    14: ["wall-of-force", "mind-blank", "prismatic-wall"],
}

#: Divination School (Escuela de Adivinación)
DIVINATION_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["detect-magic", "detect-thoughts", "see-invisibility"],
    6: ["clairvoyance", "tongues", "arcane-eye"],
    10: ["divination", "scrying", "legend-lore"],
    14: ["commune", "foresight", "true-seeing"],
}

#: Enchantment School (Escuela de Encantamiento)
ENCHANTMENT_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["charm-person", "command", "dissonant-whispers"],
    6: ["suggestion", "enemies-abound", "hypnotic-pattern"],
    10: ["dominate-person", "modify-memory", "geas"],
    14: ["dominate-monster", "mass-suggestion", "power-word-stun"],
}

#: Evocation School (Escuela de Evocación)
EVOCATION_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["burning-hands", "magic-missile", "thunderwave"],
    6: ["fireball", "lightning-bolt", "cone-of-cold"],
    10: ["wall-of-fire", "cone-of-cold", "chain-lightning"],
    14: ["meteor-swarm", "power-word-kill", "sunburst"],
}

#: Illusion School (Escuela de Ilusión)
ILLUSION_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["minor-illusion", "silent-image", "disguise-self"],
    6: ["major-image", "hypnotic-pattern", "fear"],
    10: ["greater-invisibility", "phantasmal-killer", "hallucinatory-terrain"],
    14: ["mirage-arcane", "simulacrum", "weird"],
}

#: Necromancy School (Escuela de Nigromancia)
NECROMANCY_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["false-life", "ray-of-sickness", "chill-touch"],
    6: ["animate-dead", "vampiric-touch", "speak-with-dead"],
    10: ["blight", "circle-of-death", "create-undead"],
    14: ["finger-of-death", "power-word-kill", "true-resurrection"],
}

#: Transmutation School (Escuela de Transmutación)
TRANSMUTATION_SCHOOL_SPELLS: dict[int, list[str]] = {
    2: ["mage-armor", "enlarge-reduce", "alter-self"],
    6: ["haste", "slow", "fly"],
    10: ["polymorph", "stoneskin", "fabricate"],
    14: ["true-polymorph", "mass-polymorph", "time-stop"],
}


#: Mapa de escuela -> tabla de hechizos para acceso genérico
SCHOOL_SPELLS_MAP: dict[str, dict[int, list[str]]] = {
    "abjuration": ABJURATION_SCHOOL_SPELLS,
    "divination": DIVINATION_SCHOOL_SPELLS,
    "enchantment": ENCHANTMENT_SCHOOL_SPELLS,
    "evocation": EVOCATION_SCHOOL_SPELLS,
    "illusion": ILLUSION_SCHOOL_SPELLS,
    "necromancy": NECROMANCY_SCHOOL_SPELLS,
    "transmutation": TRANSMUTATION_SCHOOL_SPELLS,
}


#: Definición de lanzamiento del Mago (PHB 2024): completo, INT, lista ``wizard``.
WIZARD_SPELLS = make_full_caster_def(
    characteristic="int",
    spell_list="wizard",
    min_level=1,
)


# Aliases para compatibilidad hacia atrás (funciones compartidas)
_proficiency_bonus = proficiency_bonus


__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "WIZARD_ASI_LEVELS",
    "WIZARD_EPIC_BOON_LEVEL",
    "WIZARD_SUBCLASS_LEVEL",
    "WIZARD_SUBCLASS_FEATURE_LEVELS",
    "WIZARD_SAVES",
    "WIZARD_SKILLS",
    "WIZARD_FEATURES",
    # Funciones de progresión
    "wizard_cantrips_known",
    "wizard_prepared_spells",
    "spell_save_dc",
    "spell_attack_bonus",
    # Arcane Recovery
    "arcane_recovery_slots_max",
    "arcane_recovery_max_slot_level",
    # Spell Mastery / Signature Spells
    "SPELL_MASTERY_CANTRIPS_COUNT",
    "SPELL_MASTERY_SPELLS_COUNT",
    "SPELL_MASTERY_MAX_SPELL_LEVEL",
    "SIGNATURE_SPELLS_COUNT",
    "SIGNATURE_SPELLS_LEVEL",
    # Hechizos de escuela
    "ABJURATION_SCHOOL_SPELLS",
    "DIVINATION_SCHOOL_SPELLS",
    "ENCHANTMENT_SCHOOL_SPELLS",
    "EVOCATION_SCHOOL_SPELLS",
    "ILLUSION_SCHOOL_SPELLS",
    "NECROMANCY_SCHOOL_SPELLS",
    "TRANSMUTATION_SCHOOL_SPELLS",
    "SCHOOL_SPELLS_MAP",
    # SpellcastingDef
    "WIZARD_SPELLS",
    # Compatibilidad
    "_proficiency_bonus",
]