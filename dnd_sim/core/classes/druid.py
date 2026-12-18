"""Tablas de nivel, rasgos y habilidades del Druida (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.druid`. ``DRUID_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""

from __future__ import annotations

from ..shared import (
    ASI_LEVELS,
    EPIC_BOON_LEVEL,
    SUBCLASS_FEATURE_LEVELS_DRUID,
    SUBCLASS_LEVEL,
    clamp,
    full_caster_cantrips_known,
    full_caster_prepared_spells,
    spell_attack_bonus,
    spell_save_dc,
)

MIN_LEVEL = 1
MAX_LEVEL = 20

#: Niveles con Mejora de Puntuación de Característica (ASI).
DRUID_ASI_LEVELS: tuple[int, ...] = ASI_LEVELS
#: Nivel del don épico.
DRUID_EPIC_BOON_LEVEL = EPIC_BOON_LEVEL
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
DRUID_SUBCLASS_LEVEL = SUBCLASS_LEVEL
DRUID_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = SUBCLASS_FEATURE_LEVELS_DRUID

#: Salvaciones competentes de la clase (Inteligencia y Sabiduría).
DRUID_SAVES: tuple[str, ...] = ("int", "wis")
#: Habilidades elegibles (PHB 2024), normalizadas.
DRUID_SKILLS: tuple[str, ...] = (
    "arcana",
    "animal-handling",
    "insight",
    "medicine",
    "nature",
    "perception",
    "religion",
    "survival",
)


#: Usos de Forma Salvaje por descanso corto (PHB 2024: 2 usos, no escala).
def wild_shape_uses(level: int) -> int:
    """Usos de Forma Salvaje: 2 por descanso corto (nivel 2+)."""
    lvl = clamp(level)
    if lvl < 2:
        return 0
    return 2


#: CR máximo de la forma por nivel (PHB 2024).
#: Nivel 2: 1/4 (sin vuelo/nado) ; 4: 1/2 ; 5: 1 ; 8: 2 ; 11: 3 ; 14: 4 ; 17: 5 ; 20: 6.
def wild_shape_max_cr(level: int) -> float:
    """CR máximo para Forma Salvaje según nivel."""
    lvl = clamp(level)
    if lvl < 2:
        return 0.0
    if lvl <= 3:
        return 0.25
    if lvl <= 4:
        return 0.5
    if lvl <= 7:
        return 1.0
    if lvl <= 10:
        return 2.0
    if lvl <= 13:
        return 3.0
    if lvl <= 16:
        return 4.0
    if lvl <= 19:
        return 5.0
    return 6.0


#: Capacidad de nado y vuelo en Forma Salvaje por nivel.
def wild_shape_swim_fly(level: int) -> tuple[bool, bool]:
    """(puede_nadar, puede_volar) según nivel.
    Nado: nivel 5+ ; Vuelo: nivel 8+.
    """
    lvl = clamp(level)
    return (lvl >= 5, lvl >= 8)


#: Trucos conocidos por nivel (full caster).
def druid_cantrips_known(level: int) -> int:
    """Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)."""
    return full_caster_cantrips_known(level)


#: Hechizos preparados de nivel 1+ por nivel (full caster, igual que Clérigo/Bardo).
def druid_prepared_spells(level: int) -> int:
    """Hechizos preparados según tabla PHB 2024 (full caster)."""
    return full_caster_prepared_spells(level)


#: Nivel en el que el Druida gana cada rasgo (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
DRUID_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Spellcasting", "Druidic", "Druidcraft"),
    2: ("Wild Shape", "Wild Companion"),
    3: ("Druid Subclass",),
    4: ("Ability Score Improvement",),
    5: ("Wild Shape Improvement",),  # CR 1, nado
    6: ("Subclass Feature",),
    7: (),
    8: ("Ability Score Improvement", "Wild Shape Improvement"),  # CR 2, vuelo
    9: (),
    10: ("Subclass Feature",),
    11: (),
    12: ("Ability Score Improvement",),
    13: (),
    14: ("Subclass Feature", "Wild Shape Improvement"),  # CR 3
    15: (),
    16: ("Ability Score Improvement",),
    17: ("Wild Shape Improvement",),  # CR 4
    18: ("Timeless Body", "Beast Spells"),
    19: ("Epic Boon",),
    20: ("Archdruid", "Wild Shape Improvement"),  # CR 5/6
}


# =============================================================================
# CIRCLE OF THE LAND — Circle Spells (siempre preparados, no cuentan contra límite)
# Cada nivel corresponde al nivel de Druida en que se ganan (3, 5, 7, 9).
# Índices de la API SRD 2024 (lista "druid") - SOLO hechizos que existen en la lista.
# =============================================================================

#: Arid Land (Tierra Árida)
# Nivel 3: sleet-storm, wind-wall, protection-from-energy, speak-with-plants
# Nivel 5: blight, locate-creature
# Nivel 7: insect-plague, wall-of-stone
# Nivel 9: transport-via-plants, wall-of-thorns
ARID_LAND_SPELLS: dict[int, list[str]] = {
    3: ["sleet-storm", "wind-wall", "protection-from-energy", "speak-with-plants"],
    5: ["blight", "locate-creature"],
    7: ["insect-plague", "wall-of-stone"],
    9: ["transport-via-plants", "wall-of-thorns"],
}

#: Polar Land (Tierra Polar)
# Nivel 3: hold-person, spike-growth, sleet-storm, water-walk
# Nivel 5: ice-storm, stoneskin
# Nivel 7: cone-of-cold, conjure-elemental
# Nivel 9: cone-of-cold, wall-of-thorns
POLAR_LAND_SPELLS: dict[int, list[str]] = {
    3: ["hold-person", "spike-growth", "sleet-storm", "water-walk"],
    5: ["ice-storm", "stoneskin"],
    7: ["cone-of-cold", "conjure-elemental"],
    9: ["cone-of-cold", "wall-of-thorns"],
}

#: Temperate Land (Tierra Templada)
# Nivel 3: wind-wall, plant-growth, spike-growth, conjure-animals
# Nivel 5: blight, polymorph
# Nivel 7: insect-plague, tree-stride
# Nivel 9: mass-cure-wounds, wall-of-stone
TEMPERATE_LAND_SPELLS: dict[int, list[str]] = {
    3: ["wind-wall", "plant-growth", "spike-growth", "conjure-animals"],
    5: ["blight", "polymorph"],
    7: ["insect-plague", "tree-stride"],
    9: ["mass-cure-wounds", "wall-of-stone"],
}

#: Tropical Land (Tierra Tropical)
# Nivel 3: water-breathing, protection-from-poison, sleet-storm, speak-with-animals
# Nivel 5: blight, polymorph
# Nivel 7: insect-plague, scrying
# Nivel 9: mass-cure-wounds, reincarnate
TROPICAL_LAND_SPELLS: dict[int, list[str]] = {
    3: ["water-breathing", "protection-from-poison", "sleet-storm", "speak-with-animals"],
    5: ["blight", "polymorph"],
    7: ["insect-plague", "scrying"],
    9: ["mass-cure-wounds", "reincarnate"],
}


# =============================================================================
# CIRCLE OF THE MOON — Circle Forms CR por nivel
# Nivel 3: CR 1 ; 6: CR 2 ; 9: CR 3 ; 12: CR 4 ; 15: CR 5 ; 18: CR 6
# =============================================================================

MOON_CIRCLE_FORMS_CR: dict[int, float] = {
    3: 1.0,
    6: 2.0,
    9: 3.0,
    12: 4.0,
    15: 5.0,
    18: 6.0,
}


# =============================================================================
# CIRCLE OF THE SEA — Wrath of the Sea damage por nivel
# Nivel 3: 1d6 ; 6: 2d6 ; 10: 3d6 ; 14: 4d6
# =============================================================================

SEA_WRATH_DAMAGE: dict[int, str] = {
    3: "1d6",
    6: "2d6",
    10: "3d6",
    14: "4d6",
}

#: Sea's Gift / Oceanic Gift / Gift of the Sea — velocidades y resistencias
SEA_SWIM_SPEED = 40
SEA_FLY_SPEED = 40  # nivel 10+
SEA_WATER_BREATHING = True

SEA_RESISTANCES: tuple[str, ...] = ("cold", "lightning", "thunder")


# =============================================================================
# CIRCLE OF THE STARS — Starry Form options
# =============================================================================

STARRY_FORMS: tuple[str, ...] = ("archer", "chalice", "dragon")

#: Cosmic Omen — dado de reacción (d6)
COSMIC_OMEN_DIE: str = "1d6"

#: Twinkling Constellations / Full of Stars — vuelo
STARS_FLY_SPEED = 20


# =============================================================================
# CIRCLE OF SPORES — Halo of Spores / Symbiotic Entity
# =============================================================================

#: Halo of Spores damage por nivel
# Nivel 3: 1d4 ; 6: 1d6 ; 10: 1d8 ; 14: 1d10
SPORES_HALO_DAMAGE: dict[int, str] = {
    3: "1d4",
    6: "1d6",
    10: "1d8",
    14: "1d10",
}

#: Symbiotic Entity — PG temporales por nivel de Druida (1d6 × nivel)
# Se calcula en runtime: roll_dice("1d6") * level

#: Fungal Body — inmunidades y vuelo nivel 14
SPORES_IMMUNITIES: tuple[str, ...] = ("poison", "critical")
SPORES_FLY_SPEED = 10


# =============================================================================
# BESTIAS PARA WILD SHAPE — mapeo CR → lista de índices API (bestias PHB 2024)
# =============================================================================

WILD_SHAPE_FORMS_BY_CR: dict[float, list[str]] = {
    0.25: [
        "cat",
        "deer",
        "frog",
        "hawk",
        "lizard",
        "owl",
        "rat",
        "raven",
        "spider",
        "weasel",
    ],
    0.5: [
        "ape",
        "black-bear",
        "boar",
        "constrictor-snake",
        "crocodile",
        "dire-wolf",
        "elk",
        "giant-goat",
        "giant-sea-horse",
        "giant-wasp",
        "hyena",
        "jackal",
        "leopard",
        "octopus",
        "panther",
        "pteranodon",
        "quipper",
        "reef-shark",
        "giant-spider",
        "vulture",
        "warhorse",
        "wolf",
    ],
    1.0: [
        "brown-bear",
        "dire-wolf",
        "giant-eagle",
        "giant-hyena",
        "giant-octopus",
        "giant-spider",
        "giant-toad",
        "giant-vulture",
        "lion",
        "tiger",
    ],
    2.0: [
        "giant-constrictor-snake",
        "giant-elk",
        "plesiosaurus",
        "polar-bear",
        "rhinoceros",
        "saber-toothed-tiger",
    ],
    3.0: [
        "giant-scorpion",
        "killer-whale",
    ],
    4.0: [
        "elephant",
        "stegosaurus",
    ],
    5.0: [
        "brontosaurus",
        "giant-crocodile",
        "triceratops",
    ],
    6.0: [
        "mammoth",
    ],
}


#: Bestias con nado (CR ≤ 1 para nivel 5+, CR ≤ 2 para nivel 8+)
WILD_SHAPE_SWIM_FORMS: set[str] = {
    "crocodile",
    "giant-sea-horse",
    "octopus",
    "quipper",
    "reef-shark",
    "giant-octopus",
    "giant-toad",
    "plesiosaurus",
    "polar-bear",
    "killer-whale",
    "giant-crocodile",
}

#: Bestias con vuelo (CR ≤ 1 para nivel 8+)
WILD_SHAPE_FLY_FORMS: set[str] = {
    "hawk",
    "pteranodon",
    "giant-eagle",
    "giant-vulture",
    "vulture",
}


# =============================================================================
# CIRCLE OF THE DREAMS (XGE) — Balm of the Summer Court / Hidden Paths
# PHB 2024 levels: 3, 6, 10, 14
# =============================================================================


#: Balm of the Summer Court — pool de dados = nivel de druida (d6 cada uno).
#: Gasto máximo por uso = level // 2 (redondeo abajo, mínimo 1).
#: Curación = suma de dados + 1 PG temporal por dado gastado.
def balm_max_dice_spent(level: int) -> int:
    """Máximo de dados que se pueden gastar en un uso de Balm: level // 2 (mín 1)."""
    lvl = clamp(level)
    return max(1, lvl // 2)


def balm_dice_pool(level: int) -> int:
    """Pool total de dados d6 disponibles (igual al nivel de druida)."""
    return clamp(level)


#: Hidden Paths — usos = max(1, mod SAB), recarga long rest.
def hidden_paths_uses(wis_mod: int) -> int:
    """Usos de Hidden Paths: max(1, mod SAB)."""
    return max(1, wis_mod)


# =============================================================================
# CIRCLE OF THE SHEPHERD (XGE) — Spirit Totem / Mighty Summoner / Guardian Spirit / Faithful Summons
# PHB 2024 levels adaptados: 3, 6, 10, 14
# =============================================================================

#: Spirit Totem — tipos de espíritu disponibles.
SHEPHERD_SPIRIT_TYPES: tuple[str, ...] = ("bear", "hawk", "unicorn")

#: Spirit Totem — radio del aura en pies.
SHEPHERD_TOTEM_RADIUS = 30

#: Spirit Totem — duración en rondas (1 minuto = 10 rondas).
SHEPHERD_TOTEM_DURATION_ROUNDS = 10

#: Spirit Totem — rango de invocación en pies.
SHEPHERD_TOTEM_RANGE = 60

#: Bear Spirit — PG temporales base (XGE: 5 + nivel de druida).
SHEPHERD_TOTEM_BEAR_TEMP_HP_BASE = 5

#: Mighty Summoner — PG extra por Hit Die de la criatura invocada.
SHEPHERD_MIGHTY_SUMMONER_HP_PER_HD = 2


#: Guardian Spirit — curación al final del turno (half druid level).
def guardian_spirit_heal(level: int) -> int:
    """PG que recupera beast/fey en aura al final del turno: level // 2."""
    return max(1, clamp(level) // 2)


#: Faithful Summons — nivel del slot para conjure animals.
SHEPHERD_FAITHFUL_SUMMONS_SLOT_LEVEL = 9

#: Faithful Summons — CR máximo de bestias invocadas.
SHEPHERD_FAITHFUL_SUMMONS_MAX_CR = 2

#: Faithful Summons — número de bestias invocadas.
SHEPHERD_FAITHFUL_SUMMONS_COUNT = 4

#: Faithful Summons — duración en rondas (1 hora = 600 rondas).
SHEPHERD_FAITHFUL_SUMMONS_DURATION_ROUNDS = 600

#: Faithful Summons — rango de aparición en pies.
SHEPHERD_FAITHFUL_SUMMONS_RANGE = 20


# =============================================================================
# CIRCLE OF THE WILDFIRE (TCE) — Circle Spells / Wildfire Spirit / Enhanced Bond
# / Cauterizing Flames / Blazing Revival
# PHB 2024 levels adaptados: 3, 6, 10, 14
# =============================================================================

#: Circle of Wildfire Spells — nivel de druida -> índices (TCE p39).
#: burning-hands/scorching-ray/aura-of-life/fire-shield/flame-strike no
#: están en la lista de druida: wildfire.py busca también en wizard,
#: sorcerer y cleric (patrón light.py).
WILDFIRE_CIRCLE_SPELLS: dict[int, list[str]] = {
    2: ["burning-hands", "cure-wounds"],
    3: ["flaming-sphere", "scorching-ray"],
    5: ["plant-growth", "revivify"],
    7: ["aura-of-life", "fire-shield"],
    9: ["flame-strike", "mass-cure-wounds"],
}

#: Wildfire Spirit — PG base (TCE: 5 + 5 × nivel de druida).
WILDFIRE_SPIRIT_HP_BASE = 5
WILDFIRE_SPIRIT_HP_PER_LEVEL = 5

#: Wildfire Spirit — CA natural (TCE p40).
WILDFIRE_SPIRIT_AC = 13

#: Wildfire Spirit — duración en rondas (1 hora = 600 rondas).
WILDFIRE_SPIRIT_DURATION_ROUNDS = 600

#: Summon Wildfire Spirit — rango de aparición y estallido al aparecer.
WILDFIRE_SPIRIT_SUMMON_RANGE = 30
WILDFIRE_SPIRIT_BLAST_RADIUS = 10
WILDFIRE_SPIRIT_BLAST_DAMAGE = "2d6"

#: Enhanced Bond — dado de bonificación a daño de fuego / curación.
ENHANCED_BOND_DIE = "1d8"

#: Cauterizing Flames — daño/curación base (2d10 + mod SAB), usos = PB.
CAUTERIZING_FLAME_DAMAGE = "2d10"
CAUTERIZING_FLAME_RANGE = 30

#: Blazing Revival — rango del espíritu invocado.
BLAZING_REVIVAL_RANGE = 120


def wildfire_spirit_max_hp(level: int) -> int:
    """PG máximos del Wildfire Spirit: 5 + 5 × nivel de druida."""
    return WILDFIRE_SPIRIT_HP_BASE + WILDFIRE_SPIRIT_HP_PER_LEVEL * clamp(level)


def wildfire_spirit_attack_bonus(level: int, wis_mod: int) -> int:
    """Flame Seed: tirada de ataque de conjuro del druida (PB + mod SAB)."""
    return spell_attack_bonus(level, wis_mod)


__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "DRUID_ASI_LEVELS",
    "DRUID_EPIC_BOON_LEVEL",
    "DRUID_SUBCLASS_LEVEL",
    "DRUID_SUBCLASS_FEATURE_LEVELS",
    "DRUID_SAVES",
    "DRUID_SKILLS",
    "DRUID_FEATURES",
    # Funciones de progresión
    "wild_shape_uses",
    "wild_shape_max_cr",
    "wild_shape_swim_fly",
    "druid_cantrips_known",
    "druid_prepared_spells",
    "spell_save_dc",
    "spell_attack_bonus",
    # Circle of the Land
    "ARID_LAND_SPELLS",
    "POLAR_LAND_SPELLS",
    "TEMPERATE_LAND_SPELLS",
    "TROPICAL_LAND_SPELLS",
    # Circle of the Moon
    "MOON_CIRCLE_FORMS_CR",
    # Circle of the Sea
    "SEA_WRATH_DAMAGE",
    "SEA_SWIM_SPEED",
    "SEA_FLY_SPEED",
    "SEA_WATER_BREATHING",
    "SEA_RESISTANCES",
    # Circle of the Stars
    "STARRY_FORMS",
    "COSMIC_OMEN_DIE",
    "STARS_FLY_SPEED",
    # Circle of Spores
    "SPORES_HALO_DAMAGE",
    "SPORES_IMMUNITIES",
    "SPORES_FLY_SPEED",
    # Circle of the Dreams (XGE)
    "balm_max_dice_spent",
    "balm_dice_pool",
    "hidden_paths_uses",
    # Circle of the Shepherd (XGE)
    "SHEPHERD_SPIRIT_TYPES",
    "SHEPHERD_TOTEM_RADIUS",
    "SHEPHERD_TOTEM_DURATION_ROUNDS",
    "SHEPHERD_TOTEM_RANGE",
    "SHEPHERD_TOTEM_BEAR_TEMP_HP_BASE",
    "SHEPHERD_MIGHTY_SUMMONER_HP_PER_HD",
    "guardian_spirit_heal",
    "SHEPHERD_FAITHFUL_SUMMONS_SLOT_LEVEL",
    "SHEPHERD_FAITHFUL_SUMMONS_MAX_CR",
    "SHEPHERD_FAITHFUL_SUMMONS_COUNT",
    "SHEPHERD_FAITHFUL_SUMMONS_DURATION_ROUNDS",
    "SHEPHERD_FAITHFUL_SUMMONS_RANGE",
    # Circle of the Wildfire (TCE)
    "WILDFIRE_CIRCLE_SPELLS",
    "WILDFIRE_SPIRIT_HP_BASE",
    "WILDFIRE_SPIRIT_HP_PER_LEVEL",
    "WILDFIRE_SPIRIT_AC",
    "WILDFIRE_SPIRIT_DURATION_ROUNDS",
    "WILDFIRE_SPIRIT_SUMMON_RANGE",
    "WILDFIRE_SPIRIT_BLAST_RADIUS",
    "WILDFIRE_SPIRIT_BLAST_DAMAGE",
    "ENHANCED_BOND_DIE",
    "CAUTERIZING_FLAME_DAMAGE",
    "CAUTERIZING_FLAME_RANGE",
    "BLAZING_REVIVAL_RANGE",
    "wildfire_spirit_max_hp",
    "wildfire_spirit_attack_bonus",
    # Wild Shape forms
    "WILD_SHAPE_FORMS_BY_CR",
    "WILD_SHAPE_SWIM_FORMS",
    "WILD_SHAPE_FLY_FORMS",
]
