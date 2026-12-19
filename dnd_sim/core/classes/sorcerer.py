"""Tablas de nivel, rasgos y habilidades del Hechicero (Sorcerer, PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.sorcerer`. ``SORCERER_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""
from __future__ import annotations

from ..shared import (
    clamp,
    proficiency_bonus,
    spell_save_dc,
    spell_attack_bonus,
    full_caster_cantrips_known,
    full_caster_prepared_spells,
    ASI_LEVELS,
    EPIC_BOON_LEVEL,
    SUBCLASS_LEVEL,
    SUBCLASS_FEATURE_LEVELS_COMMON,
)
from .base_caster import FullCaster, make_full_caster_def

MIN_LEVEL = 1
MAX_LEVEL = 20


#: Niveles con Mejora de Puntuación de Característica (ASI).
SORCERER_ASI_LEVELS: tuple[int, ...] = ASI_LEVELS
#: Nivel del don épico.
SORCERER_EPIC_BOON_LEVEL = EPIC_BOON_LEVEL
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
SORCERER_SUBCLASS_LEVEL = SUBCLASS_LEVEL
SORCERER_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = SUBCLASS_FEATURE_LEVELS_COMMON

#: Salvaciones competentes de la clase (Destreza y Carisma).
SORCERER_SAVES: tuple[str, ...] = ("dex", "cha")
#: Habilidades elegibles (PHB 2024), normalizadas. Elige 2.
SORCERER_SKILLS: tuple[str, ...] = (
    "arcana",
    "deception",
    "insight",
    "intimidation",
    "persuasion",
    "religion",
)

#: Trucos conocidos por nivel (full caster: 2/3/4).
def sorcerer_cantrips_known(level: int) -> int:
    """Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)."""
    return full_caster_cantrips_known(level)


#: Hechizos preparados de nivel 1+ por nivel (full caster, igual que Bardo/Clérigo/Mago).
def sorcerer_prepared_spells(level: int) -> int:
    """Hechizos preparados según tabla PHB 2024 (full caster)."""
    return full_caster_prepared_spells(level)


# =============================================================================
# PUNTOS DE HECHICERÍA (Sorcery Points)
# PHB 2024: 2 en nivel 2, escala +1/nivel hasta 20 en nivel 20
# =============================================================================

#: Puntos de Hechicería máximos por nivel de Hechicero.
SORCERY_POINTS_BY_LEVEL: dict[int, int] = {
    1: 0,
    2: 2, 3: 3, 4: 4, 5: 5,
    6: 6, 7: 7, 8: 8, 9: 9, 10: 10,
    11: 11, 12: 12, 13: 13, 14: 14, 15: 15,
    16: 16, 17: 17, 18: 18, 19: 19, 20: 20,
}

def sorcery_points_max(level: int) -> int:
    """Puntos de Hechicería máximos para el nivel dado."""
    return SORCERY_POINTS_BY_LEVEL.get(clamp(level), 0)


# =============================================================================
# METAMAGIA (Metamagic)
# PHB 2024: 10 opciones, coste en puntos de hechicería
# =============================================================================

#: Coste en puntos de hechicería por opción de metamagia.
METAMAGIC_COSTS: dict[str, int] = {
    "careful": 1,       # Careful Spell: aliados auto-salvan en área
    "distant": 1,       # Distant Spell: rango doble (touch→30ft, ranged×2)
    "empowered": 1,     # Empowered Spell: re-roll dmg dice (hasta mod CHA)
    "extended": 1,      # Extended Spell: duración ×2 (máx 24h)
    "heightened": 3,    # Heightened Spell: desventaja en primera salvación
    "quickened": 2,     # Quickened Spell: acción → bonus action (1/turno, no level 1+ antes/después)
    "subtle": 1,        # Subtle Spell: sin componentes V/S
    "transmuted": 1,    # Transmuted Spell: cambia tipo daño (acid/cold/fire/lightning/poison/thunder)
    "seeking": 1,       # Seeking Spell: re-roll attack roll (PHB 2024)
    "twinned": 1,       # Twinned Spell: 2 targets para hechizo single-target (PHB 2024)
}

#: Opciones de metamagia conocidas por nivel.
# PHB 2024: 2 en nivel 2, +1 en 10, +1 en 17 = 4 máx en nivel 20
METAMAGIC_KNOWN: dict[int, int] = {
    1: 0,
    2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 2, 9: 2,
    10: 3, 11: 3, 12: 3, 13: 3, 14: 3, 15: 3, 16: 3,
    17: 4, 18: 4, 19: 4, 20: 4,
}

def metamagic_known_count(level: int) -> int:
    """Número de opciones de metamagia conocidas para el nivel."""
    return METAMAGIC_KNOWN.get(clamp(level), 0)


# =============================================================================
# FONT OF MAGIC — Creación de slots / Conversión a puntos
# =============================================================================

#: Coste en puntos de hechicería para crear un slot de hechizo.
# PHB 2024: 1er=2, 2do=3, 3er=5, 4to=6, 5to=7
# Máx nivel de slot creable = bonus de competencia (redondeo arriba)
SPELL_SLOT_COST: dict[int, int] = {
    1: 2,
    2: 3,
    3: 5,
    4: 6,
    5: 7,
}

#: Máximo nivel de slot que se puede crear (bonus de competencia).
def max_creatable_slot_level(level: int) -> int:
    """Nivel máximo de slot que se puede crear con Font of Magic."""
    return proficiency_bonus(level)


#: Conversión de slot gastado a puntos de hechicería.
# 1 punto por nivel de slot (PHB 2024).
def slot_to_sorcery_points(slot_level: int) -> int:
    """Puntos ganados al convertir un slot de hechizo gastado."""
    return slot_level


# =============================================================================
# SORCEROUS RESTORATION (Nivel 20)
# =============================================================================

#: Puntos recuperados en descanso corto (nivel 20): mitad nivel redondeado abajo.
def sorcerous_restoration_points(level: int) -> int:
    """Puntos de hechicería recuperados al terminar descanso corto (nivel 20)."""
    if level < 20:
        return 0
    return level // 2  # 10 en nivel 20


# =============================================================================
# RASGOS POR NIVEL (Documentación/paridad con API)
# =============================================================================

SORCERER_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Spellcasting",),
    2: ("Font of Magic", "Metamagic"),
    3: ("Sorcerous Origin",),
    4: ("Ability Score Improvement",),
    5: (),
    6: ("Sorcerous Origin Feature",),
    7: (),
    8: ("Ability Score Improvement",),
    9: (),
    10: ("Metamagic", "Sorcerous Origin Feature"),
    11: (),
    12: ("Ability Score Improvement",),
    13: (),
    14: ("Sorcerous Origin Feature",),
    15: (),
    16: ("Ability Score Improvement",),
    17: ("Metamagic",),
    18: (),
    19: ("Epic Boon",),
    20: ("Sorcerous Restoration",),
}


# =============================================================================
# HECHIZOS DE ORIGEN HECHICERO (Sorcerous Origin Spells)
# Siempre preparados, no cuentan contra límite de preparados.
# Cada subclase define su tabla ORIGIN_SPELLS en su archivo.
# =============================================================================

# Draconic Bloodline — por tipo de dragón (ejemplo Red/Gold/Brass: fire)
DRACONIC_FIRE_SPELLS: dict[int, list[str]] = {
    1: ["burning-hands"],
    3: ["dragon's-breath"],
    5: ["fireball"],
    7: ["wall-of-fire"],
    9: ["dominate-person"],  # PHB 2024 usa dominate-person para fire? verificar
}

# Wild Magic — no tiene hechizos de origen fijos (surge table aparte)

# Aberrant Mind — Psionic Spells (PHB 2024 p145)
ABERRANT_MIND_PSIONIC_SPELLS: dict[int, list[str]] = {
    3: ["arms-of-hadar", "calm-emotions", "detect-thoughts", "dissonant-whispers", "mind-sliver"],
    5: ["hunger-of-hadar", "sending"],
    7: ["evard's-black-tentacles", "summon-aberration"],
    9: ["rary's-telepathic-bond", "telekinesis"],
}

# Clockwork Soul — Clockwork Spells (TCE, adaptado PHB 2024 levels 1,3,5,7,9)
CLOCKWORK_SOUL_SPELLS: dict[int, list[str]] = {
    1: ["alarm", "protection-from-evil-and-good"],
    3: ["aid", "calm-emotions"],
    5: ["dispel-magic", "summon-construct"],  # TCE: protection from energy / summon construct
    7: ["freedom-of-movement", "summon-construct"],  # TCE: freedom of movement / wall of force
    9: ["greater-restoration", "wall-of-force"],  # TCE: greater restoration / wall of force
}

# Divine Soul — Divine Magic (XGE p50): acceso a lista cleric + affinity spell
# El hechizo de afinidad no cuenta contra hechizos conocidos
DIVINE_SOUL_AFFINITY_SPELLS: dict[str, str] = {
    "good": "cure-wounds",
    "evil": "inflict-wounds",
    "law": "bless",
    "chaos": "bane",
    "neutrality": "protection-from-evil-and-good",
}

# Shadow Magic — Shadow Spells (XGE, adaptado levels 1,3,5,7,9)
SHADOW_MAGIC_SPELLS: dict[int, list[str]] = {
    1: ["darkness", "detect-evil-and-good"],
    3: ["darkness", "invisibility"],
    5: ["fear", "summon-shadow"],  # XGE: hunger of hadar / summon shadow
    7: ["greater-invisibility", "shadow-of-moil"],
    9: ["mislead", "passwall"],
}

# Storm Sorcery — Storm Spells (XGE/SCAG, adaptado levels 1,3,5,7,9)
STORM_SORCERY_SPELLS: dict[int, list[str]] = {
    1: ["thunderwave", "fog-cloud"],
    3: ["gust-of-wind", "shatter"],
    5: ["call-lightning", "wind-wall"],
    7: ["control-water", "ice-storm"],
    9: ["cone-of-cold", "hold-monster"],
}


# =============================================================================
# WILD MAGIC SURGE TABLE (PHB 2024) — 50 entradas
# Se lanza 1d20 al lanzar hechizo nivel 1+; en 1 → roll d100 en esta tabla
# =============================================================================

WILD_MAGIC_SURGE_TABLE: tuple[tuple[int, int, str], ...] = (
    # (min, max, descripción)
    (1, 1, "Fireball centered on self (3rd level)"),
    (2, 2, "Confusion on self (1 min, no save)"),
    (3, 3, "Center self: all creatures 30ft frightened 1 round (Wis save)"),
    (4, 4, "Fly 60ft for 1 min"),
    (5, 5, "Levitate on self (1 min, no concentration)"),
    (6, 6, "Polymorph self into sheep (1 min)"),
    (7, 7, "Invisibility on self (1 min)"),
    (8, 8, "Mirror Image on self (1 min)"),
    (9, 9, "Shield on self (1 min)"),
    (10, 10, "Magic Missile (5th level) at random target 120ft"),
    (11, 11, "Regain 2d10 HP"),
    (12, 12, "Regain 1d4 sorcery points"),
    (13, 13, "Next spell cast within 1 min no slot cost"),
    (14, 14, "Turn into potted plant (1 round, incapacitated)"),
    (15, 15, "Teleport 60ft to unoccupied space"),
    (16, 16, "All creatures 30ft: 1d10 thunder, push 10ft (Con save)"),
    (17, 17, "Gain resistance to all damage 1 round"),
    (18, 18, "Creatures 30ft: 1d6 psychic, frightened 1 round (Wis save)"),
    (19, 19, "Regain 1 expended spell slot (max 3rd level)"),
    (20, 20, "Cast Grease centered on self"),
    (21, 21, "Cast Fog Cloud centered on self"),
    (22, 22, "Cast Stinking Cloud centered on self"),
    (23, 23, "Cast Confusion centered on self"),
    (24, 24, "Cast Hallucinatory Terrain centered on self"),
    (25, 25, "Cast Polymorph on random creature 60ft"),
    (26, 26, "Cast Banishment on random creature 60ft"),
    (27, 27, "Cast Plane Shift on self (random plane)"),
    (28, 28, "Cast Wish (random effect, DM discretion)"),
    (29, 29, "Maximize next damage roll within 1 min"),
    (30, 30, "Minimize next damage roll within 1 min"),
    (31, 31, "All allies 60ft: +2 AC 1 round"),
    (32, 32, "All enemies 60ft: -2 AC 1 round"),
    (33, 33, "Swap HP with random creature 60ft"),
    (34, 34, "Age 1d10 years (permanent)"),
    (35, 35, "Young 1d10 years (permanent)"),
    (36, 36, "Change appearance (permanent, re-roll on next surge)"),
    (37, 37, "Grow feathers/hair (cosmetic, 1 hour)"),
    (38, 38, "Skin changes color (cosmetic, 1 hour)"),
    (39, 39, "Eyes glow (cosmetic, 1 hour)"),
    (40, 40, "Voice echoes (cosmetic, 1 hour)"),
    (41, 41, "Float 6 inches off ground (1 hour)"),
    (42, 42, "Shadow acts independently (1 hour)"),
    (43, 43, "Speak in tongues (1 hour)"),
    (44, 44, "Understand all languages (1 hour)"),
    (45, 45, "Telepathy 30ft (1 hour)"),
    (46, 46, "See invisible 60ft (1 hour)"),
    (47, 47, "Darkvision 60ft (1 hour)"),
    (48, 48, "Advantage on all saves (1 hour)"),
    (49, 49, "Disadvantage on all saves (1 hour)"),
    (50, 50, "Roll twice on this table, both effects occur (ignore 50 on re-roll)"),
)

# Para acceso rápido: d100 -> descripción
WILD_MAGIC_SURGE_D100: dict[int, str] = {}
for min_v, max_v, desc in WILD_MAGIC_SURGE_TABLE:
    for i in range(min_v, max_v + 1):
        WILD_MAGIC_SURGE_D100[i] = desc


# =============================================================================
# DEFINICIÓN DE LANZAMIENTO (SpellcastingDef) — Factory unificada
# =============================================================================

#: Definición de lanzamiento del Hechicero (PHB 2024): completo, CHA, lista ``sorcerer``.
SORCERER_SPELLS = make_full_caster_def(
    characteristic="cha",
    spell_list="sorcerer",
    min_level=1,
)


# Aliases para compatibilidad hacia atrás
_proficiency_bonus = proficiency_bonus


__all__ = [
    # Constantes
    "MIN_LEVEL",
    "MAX_LEVEL",
    "SORCERER_ASI_LEVELS",
    "SORCERER_EPIC_BOON_LEVEL",
    "SORCERER_SUBCLASS_LEVEL",
    "SORCERER_SUBCLASS_FEATURE_LEVELS",
    "SORCERER_SAVES",
    "SORCERER_SKILLS",
    "SORCERER_FEATURES",
    # Funciones de progresión
    "sorcerer_cantrips_known",
    "sorcerer_prepared_spells",
    "spell_save_dc",
    "spell_attack_bonus",
    # Sorcery Points
    "SORCERY_POINTS_BY_LEVEL",
    "sorcery_points_max",
    # Metamagic
    "METAMAGIC_COSTS",
    "METAMAGIC_KNOWN",
    "metamagic_known_count",
    # Font of Magic
    "SPELL_SLOT_COST",
    "max_creatable_slot_level",
    "slot_to_sorcery_points",
    # Sorcerous Restoration
    "sorcerous_restoration_points",
    # Origin Spells
    "DRACONIC_FIRE_SPELLS",
    "ABERRANT_MIND_PSIONIC_SPELLS",
    "CLOCKWORK_SOUL_SPELLS",
    "DIVINE_SOUL_AFFINITY_SPELLS",
    "SHADOW_MAGIC_SPELLS",
    "STORM_SORCERY_SPELLS",
    # Wild Magic Surge
    "WILD_MAGIC_SURGE_TABLE",
    "WILD_MAGIC_SURGE_D100",
    # SpellcastingDef
    "SORCERER_SPELLS",
    # Compatibilidad
    "_proficiency_bonus",
]