"""Tablas de nivel, rasgos y habilidades del Bardo (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.bard`. ``BARD_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""
from __future__ import annotations
from typing import Any

MIN_LEVEL = 1
MAX_LEVEL = 20


def _clamp(level: int) -> int:
    try:
        value = int(level)
    except (TypeError, ValueError):
        value = MIN_LEVEL
    return max(MIN_LEVEL, min(MAX_LEVEL, value))


#: Niveles con Mejora de Puntuación de Característica (ASI).
BARD_ASI_LEVELS: tuple[int, ...] = (4, 8, 12, 16)
#: Nivel del don épico.
BARD_EPIC_BOON_LEVEL = 19
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
BARD_SUBCLASS_LEVEL = 3
BARD_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (3, 6, 14)

#: Salvaciones competentes de la clase (Destreza y Carisma).
BARD_SAVES: tuple[str, ...] = ("dex", "cha")
#: Habilidades elegibles (PHB 2024), normalizadas.
BARD_SKILLS: tuple[str, ...] = (
    "acrobatics",
    "athletics",
    "deception",
    "insight",
    "intimidation",
    "perception",
    "performance",
    "persuasion",
    "sleight-of-hand",
    "stealth",
)

#: Niveles que ganan Expertise (2 y 10).
BARD_EXPERTISE_LEVELS: tuple[int, ...] = (2, 10)

#: Niveles de Magical Secrets (10, 14, 18).
BARD_MAGICAL_SECRETS_LEVELS: tuple[int, ...] = (10, 14, 18)

#: Trucos conocidos por nivel.
def bard_cantrips_known(level: int) -> int:
    """Trucos conocidos: 2 (1-3), 3 (4-9), 4 (10+)."""
    lvl = _clamp(level)
    if lvl <= 3:
        return 2
    if lvl <= 9:
        return 3
    return 4


#: Hechizos preparados de nivel 1+ por nivel (full caster).
def bard_prepared_spells(level: int) -> int:
    """Hechizos preparados según tabla PHB 2024 (full caster)."""
    lvl = _clamp(level)
    tabla = {
        1: 4, 2: 5, 3: 6, 4: 7, 5: 9, 6: 10, 7: 11, 8: 12,
        9: 14, 10: 15, 11: 16, 12: 16, 13: 17, 14: 17,
        15: 18, 16: 18, 17: 19, 18: 20, 19: 21, 20: 22,
    }
    return tabla[lvl]


#: Dado de Inspiración Barda por nivel.
def bardic_inspiration_die(level: int) -> str:
    """Dado de inspiración: d6 (1-4), d8 (5-9), d10 (10-14), d12 (15+)."""
    lvl = _clamp(level)
    if lvl <= 4:
        return "1d6"
    if lvl <= 9:
        return "1d8"
    if lvl <= 14:
        return "1d10"
    return "1d12"


#: Font of Inspiration (nivel 5+): recarga en descanso corto.
def font_of_inspiration(level: int) -> bool:
    """True desde nivel 5: recarga usos de inspiración en descanso corto."""
    return _clamp(level) >= 5


#: Song of Rest (nivel 2+): dado extra de curación en descanso corto.
def song_of_rest_die(level: int) -> str:
    """Dado de Song of Rest: d6 (2), d8 (9), d10 (13), d12 (17)."""
    lvl = _clamp(level)
    if lvl < 2:
        return "0d6"
    if lvl <= 8:
        return "1d6"
    if lvl <= 12:
        return "1d8"
    if lvl <= 16:
        return "1d10"
    return "1d12"


#: Jack of All Trades (nivel 2+): mitad PB a skills sin competencia.
def jack_of_all_trades(level: int) -> bool:
    """True desde nivel 2."""
    return _clamp(level) >= 2


#: Countercharm (nivel 6+): acción bonus, ventaja vs frightened/charmed.
def countercharm(level: int) -> bool:
    """True desde nivel 6."""
    return _clamp(level) >= 6


#: Magical Secrets: hechizos extra preparados de cualquier lista.
def magical_secrets_count(level: int) -> int:
    """Hechizos extra de Magical Secrets: 2 (10), 4 (14), 6 (18)."""
    lvl = _clamp(level)
    if lvl < 10:
        return 0
    if lvl < 14:
        return 2
    if lvl < 18:
        return 4
    return 6


#: Superior Inspiration (nivel 20): recupera 1 uso al iniciar combate si 0.
def superior_inspiration(level: int) -> bool:
    """True desde nivel 20."""
    return _clamp(level) >= 20


#: College of Creation — Mote of Potential (nivel 3): efectos por tipo de tirada.
def mote_of_potential_options(level: int) -> dict[str, str]:
    """Opciones de Mote of Potential según tipo de tirada donde se gaste inspiración.

    Devuelve dict con claves: "ability" (prueba de habilidad), "attack" (tirada de ataque),
    "save" (salvación). Valores son descripciones del efecto mecánico.
    """
    lvl = _clamp(level)
    if lvl < 3:
        return {}
    return {
        "ability": "Suma el dado de inspiración al total de la prueba",
        "attack": "Suma el dado de inspiración al daño y empuja 5 ft (sin posiciones: dato)",
        "save": "Suma el dado de inspiración al d20 de la salvación",
    }


#: College of Creation — Performance of Creation (nivel 3): valor máximo en gp.
def performance_of_creation_gp_value(level: int) -> int:
    """Valor máximo del objeto creado: 20 gp × nivel de Bardo."""
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    return 20 * lvl


#: College of Creation — Animating Performance (nivel 6): stats del objeto animado.
def animating_performance_statblock(level: int) -> dict[str, Any]:
    """Stat block del objeto animado (Tiny construct).

    HP = 5 × nivel, AC = 13 + PB, atk = +spell_mod (fuerza), dmg = 1d6 + spell_mod (force).
    """
    lvl = _clamp(level)
    if lvl < 6:
        return {}
    pb = _proficiency_bonus(lvl)
    return {
        "hp": 5 * lvl,
        "ac": 13 + pb,
        "attack_bonus": f"spell_mod",  # se resuelve en apply
        "damage": "1d6+spell_mod",
        "damage_type": "force",
        "size": "tiny",
        "creature_type": "construct",
    }


#: College of Creation — Creative Crescendo (nivel 14): items máximos y valor.
def creative_crescendo_max_items(level: int) -> int:
    """Número de items creados a la vez con Creative Crescendo.

    1 item en nivel 14, escala: 2 (15), 3 (16), 4 (17), 5 (18), 6 (19), 7 (20).
    """
    lvl = _clamp(level)
    if lvl < 14:
        return 0
    if lvl <= 14:
        return 1
    if lvl <= 15:
        return 2
    if lvl <= 16:
        return 3
    if lvl <= 17:
        return 4
    if lvl <= 18:
        return 5
    if lvl <= 19:
        return 6
    return 7


#: College of Glamour — Beguiling Magic (nivel 3): hechizos siempre preparados.
BEGUILING_MAGIC_SPELLS: tuple[str, ...] = ("charm_person", "mirror_image")

#: College of Glamour — Mantle of Inspiration (nivel 3): objetivos máximos = mod CHA (mín 1).
def mantle_of_inspiration_targets(level: int, cha_mod: int) -> int:
    """Número de aliados que pueden recibir Mantle of Inspiration."""
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    return max(1, cha_mod)


#: College of Glamour — Mantle of Inspiration: multiplicador de PG temporales.
MANTLE_OF_INSPIRATION_TEMP_HP_MULTIPLIER: int = 2

#: College of Glamour — Mantle of Inspiration: rango en pies.
MANTLE_OF_INSPIRATION_RANGE: int = 60


#: College of Glamour — Mantle of Majesty (nivel 6): hechizo siempre preparado.
MANTLE_OF_MAJESTY_SPELLS: tuple[str, ...] = ("command",)

#: College of Glamour — Mantle of Majesty: duración en rondas (1 min = 10 rondas).
MANTLE_OF_MAJESTY_DURATION_ROUNDS: int = 10

#: College of Glamour — Mantle of Majesty: nivel mínimo de slot para recargar.
MANTLE_OF_MAJESTY_REPLENISH_SLOT_LEVEL: int = 3


#: College of Glamour — Unbreakable Majesty (nivel 14): duración en rondas.
UNBREAKABLE_MAJESTY_DURATION_ROUNDS: int = 10


#: College of Spirits — Tales from Beyond (nivel 3): tabla de 12 efectos (d6+d6 o d12).
#: Cada entrada: (nombre, tipo, descripción breve, función de resolución opcional).
TALES_FROM_BEYOND_TABLE: tuple[tuple[str, str, str], ...] = (
    # 1: Beast
    ("Tale of the Beast", "damage", "1 criatura 30ft: 1d6 necrotic + push 10ft (Str save negates push)"),
    # 2: Traveler
    ("Tale of the Traveler", "movement", "Aliado 30ft: +10ft speed, no OA 1 ronda"),
    # 3: Beggar
    ("Tale of the Beggar", "heal", "1 criatura 30ft: recoge 1d6 HP, si ya full → gana 1d6 temp HP"),
    # 4: Dragon
    ("Tale of the Dragon", "damage", "Cono 15ft: 1d6 fire, Dex save mitad"),
    # 5: Fiend
    ("Tale of the Fiend", "damage", "1 criatura 30ft: 1d6 fire, siguiente ataque contra ella adv (1 ronda)"),
    # 6: Queen
    ("Tale of the Queen", "buff", "Aliado 30ft: +2 AC 1 ronda"),
    # 7: Ghost
    ("Tale of the Ghost", "debuff", "1 criatura 30ft: 1d6 necrotic, desadv siguiente save (1 ronda)"),
    # 8: Hero
    ("Tale of the Hero", "buff", "Aliado 30ft: adv siguiente attack/ability check (1 ronda)"),
    # 9: Mage
    ("Tale of the Mage", "utility", "Recupera 1 slot nivel ≤ PB/2 redondeado arriba"),
    # 10: Mind
    ("Tale of the Mind", "debuff", "1 criatura 30ft: 1d6 psychic, desadv siguiente attack (1 ronda)"),
    # 11: Monster
    ("Tale of the Monster", "damage", "1 criatura 30ft: 1d6 force, debe Wis save o frightened 1 ronda"),
    # 12: Queen's Favor / Star (varia por edición; usamos Star)
    ("Tale of the Star", "heal", "Hasta 3 criaturas 30ft: 1d6 HP cada una"),
)


#: College of Spirits — Spiritual Focus (nivel 6+): bonus a heal/damage de hechizos de bardo.
def spiritual_focus_bonus_die(level: int) -> str:
    """Dado extra de Spiritual Focus: d6 desde nivel 6, d8 nivel 11, d10 nivel 16.
    Solo aplica a hechizos de la lista de bardo que curan o dañan.
    """
    lvl = _clamp(level)
    if lvl < 6:
        return "0d6"
    if lvl <= 10:
        return "1d6"
    if lvl <= 15:
        return "1d8"
    return "1d10"


#: College of Spirits — Mystical Connection (nivel 14): 1/short rest Tales sin gasto inspiración.
MYSTICAL_CONNECTION_USES_PER_SHORT_REST: int = 1


#: College of Swords — Blade Flourish options (nivel 3).
BLADE_FLOURISH_OPTIONS: tuple[str, ...] = (
    "defensive",   # Defensive Flourish: +dado a AC hasta siguiente turno
    "slashing",    # Slashing Flourish: +dado daño a objetivo + otra criatura 5ft
    "mobile",      # Mobile Flourish: push 5ft + movimiento gratis sin OA
)


#: College of Swords — Fighting Style options (nivel 3).
FIGHTING_STYLE_OPTIONS: tuple[str, ...] = ("dueling", "two_weapon")


#: College of Swords — Master's Flourish (nivel 14): dado fijo d6 sin gastar inspiración.
MASTERS_FLOURISH_DIE: str = "1d6"


#: College of Whispers — Psychic Blades (nivel 3): dado de daño psíquico.
#: Escala con bardic_inspiration_die (d6/d8/d10/d12 según nivel).
def psychic_blades_die(level: int) -> str:
    """Dado de Psychic Blades: igual a bardic_inspiration_die."""
    return bardic_inspiration_die(level)


#: College of Whispers — Shadow Lore (nivel 14): CD para Wisdom save.
def shadow_lore_save_dc(level: int, cha_mod: int) -> int:
    """CD para Shadow Lore: 8 + competencia + mod CHA."""
    return spell_save_dc(level, cha_mod)


#: College of Whispers — Shadow Lore: duración en rondas (8 horas = 480 rondas).
SHADOW_LORE_DURATION_ROUNDS: int = 480


def _proficiency_bonus(level: int) -> int:
    """Bono de competencia sin importar otro módulo de ``core``."""
    return 2 + (_clamp(level) - 1) // 4


def spell_save_dc(level: int, cha_mod: int) -> int:
    """CD de conjuros del Bardo: 8 + mod CHA + competencia."""
    return 8 + cha_mod + _proficiency_bonus(level)


def spell_attack_bonus(level: int, cha_mod: int) -> int:
    """Bonificador de ataque de conjuro del Bardo: competencia + mod CHA."""
    return _proficiency_bonus(level) + cha_mod


#: Nivel en el que el Bardo gana cada rasgo (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
BARD_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Spellcasting", "Bardic Inspiration"),
    2: ("Jack of All Trades", "Song of Rest", "Expertise"),
    3: ("Bard Subclass",),
    4: ("Ability Score Improvement",),
    5: ("Font of Inspiration",),
    6: ("Countercharm", "Bard Subclass"),
    7: (),
    8: ("Ability Score Improvement",),
    9: (),
    10: ("Magical Secrets", "Expertise"),
    11: (),
    12: ("Ability Score Improvement",),
    13: (),
    14: ("Magical Secrets", "Bard Subclass"),
    15: (),
    16: ("Ability Score Improvement",),
    17: (),
    18: ("Magical Secrets",),
    19: ("Epic Boon",),
    20: ("Superior Inspiration",),
}


__all__ = [
    "MIN_LEVEL",
    "MAX_LEVEL",
    "BARD_ASI_LEVELS",
    "BARD_EPIC_BOON_LEVEL",
    "BARD_SUBCLASS_LEVEL",
    "BARD_SUBCLASS_FEATURE_LEVELS",
    "BARD_SAVES",
    "BARD_SKILLS",
    "BARD_EXPERTISE_LEVELS",
    "BARD_MAGICAL_SECRETS_LEVELS",
    "BARD_FEATURES",
    "_clamp",
    "bard_cantrips_known",
    "bard_prepared_spells",
    "bardic_inspiration_die",
    "font_of_inspiration",
    "song_of_rest_die",
    "jack_of_all_trades",
    "countercharm",
    "magical_secrets_count",
    "superior_inspiration",
    "_proficiency_bonus",
    "spell_save_dc",
    "spell_attack_bonus",
    "mote_of_potential_options",
    "performance_of_creation_gp_value",
    "animating_performance_statblock",
    "creative_crescendo_max_items",
    "BEGUILING_MAGIC_SPELLS",
    "mantle_of_inspiration_targets",
    "MANTLE_OF_INSPIRATION_TEMP_HP_MULTIPLIER",
    "MANTLE_OF_INSPIRATION_RANGE",
    "MANTLE_OF_MAJESTY_SPELLS",
    "MANTLE_OF_MAJESTY_DURATION_ROUNDS",
    "MANTLE_OF_MAJESTY_REPLENISH_SLOT_LEVEL",
    "UNBREAKABLE_MAJESTY_DURATION_ROUNDS",
    "TALES_FROM_BEYOND_TABLE",
    "spiritual_focus_bonus_die",
    "MYSTICAL_CONNECTION_USES_PER_SHORT_REST",
    "BLADE_FLOURISH_OPTIONS",
    "FIGHTING_STYLE_OPTIONS",
    "MASTERS_FLOURISH_DIE",
    "psychic_blades_die",
    "shadow_lore_save_dc",
    "SHADOW_LORE_DURATION_ROUNDS",
]