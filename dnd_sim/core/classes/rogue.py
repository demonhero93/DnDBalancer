"""Tablas de nivel, rasgos y habilidades del pícaro (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.rogue`. ``ROGUE_FEATURES`` documenta la
tabla oficial y sirve de paridad con la API; el motor consulta el
``level`` directo.
"""

from __future__ import annotations

MIN_LEVEL = 1
MAX_LEVEL = 20

#: Niveles con Mejora de Puntuación de Característica (ASI).
ROGUE_ASI_LEVELS: tuple[int, ...] = (4, 8, 10, 12, 16)
#: Nivel del don épico.
ROGUE_EPIC_BOON_LEVEL = 19
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
ROGUE_SUBCLASS_LEVEL = 3
ROGUE_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (3, 9, 13, 17)

#: Salvaciones competentes de la clase (Destreza e Inteligencia).
ROGUE_SAVES: tuple[str, ...] = ("dex", "int")
#: Habilidades elegibles (PHB 2024), normalizadas.
ROGUE_SKILLS: tuple[str, ...] = (
    "acrobatics",
    "athletics",
    "deception",
    "insight",
    "intimidation",
    "investigation",
    "perception",
    "persuasion",
    "sleight-of-hand",
    "stealth",
)

#: Acción adicional de Cunning Action (solo Hide se simula).
ROGUE_CUNNING_ACTIONS: tuple[str, ...] = ("dash", "disengage", "hide")

#: Coste en dados de Sneak Attack de cada efecto de Cunning Strike.
ROGUE_CUNNING_STRIKES: dict[str, int] = {
    "poison": 1,
    "trip": 1,
    "withdraw": 1,
    "stealth": 1,
    "daze": 2,
    "obscure": 3,
    "knock_out": 6,
}


def _clamp(level: int) -> int:
    try:
        value = int(level)
    except (TypeError, ValueError):
        value = MIN_LEVEL
    return max(MIN_LEVEL, min(MAX_LEVEL, value))


def sneak_attack_dice(level: int) -> int:
    """Dados de Sneak Attack: ``ceil(nivel / 2)`` d6 (1 a 10)."""
    lvl = _clamp(level)
    return (lvl + 1) // 2


def expertise_count(level: int) -> int:
    """Habilidades con Expertise: 2 en niveles 1-5, 4 desde el 6."""
    return 4 if _clamp(level) >= 6 else 2


def rogue_weapon_mastery_count(level: int) -> int:
    """Armas con Maestría: siempre 2 (no escala con el nivel)."""
    _clamp(level)
    return 2


def cunning_strike_max_effects(level: int) -> int:
    """Efectos de Cunning Strike por Sneak Attack: 1, o 2 desde el 11."""
    return 2 if _clamp(level) >= 11 else 1


def assassinate_extra_damage(level: int) -> int:
    """Assassinate (3): daño extra en ronda 1 = nivel de Pícaro.

    Es una cifra fija (no dados), así que el crítico no la duplica.
    """
    return _clamp(level)


def stroke_of_luck_uses(level: int) -> int:
    """Usos de Stroke of Luck por combate (1 desde el nivel 20)."""
    return 1 if _clamp(level) >= 20 else 0


def unerring_eye_uses(wis_mod: int) -> int:
    """Unerring Eye (Inquisitive 13): usos = mod de SAB, mínimo 1.

    Función pura de tabla; los usos se recuperan con un descanso largo
    (un combate = un día descansado, así que el rasgo se reinicia con
    ``reset``).
    """
    return max(1, int(wis_mod))


def eye_for_weakness_dice(level: int) -> int:
    """Eye for Weakness (Inquisitive 17): 3d6 aparte del pool de Sneak.

    Devuelve 0 por debajo del nivel 17. Son dados que no se pueden
    sacrificar para pagar Cunning Strike.
    """
    return 3 if _clamp(level) >= 17 else 0


def _proficiency_bonus(level: int) -> int:
    """Bono de competencia sin importar otro módulo de ``core``."""
    return 2 + (_clamp(level) - 1) // 4


def wails_from_the_grave_dice(level: int) -> int:
    """Wails from the Grave (Phantom 3): mitad de los dados de Sneak.

    Se redondea hacia arriba y se calcula sobre la tabla del Pícaro, no
    sobre los dados que Cunning Strike haya podido restar.
    """
    return (sneak_attack_dice(level) + 1) // 2


def wails_from_the_grave_uses(level: int) -> int:
    """Usos de Wails from the Grave por combate: bono de competencia."""
    return _proficiency_bonus(level)


def tokens_of_the_departed_max(level: int) -> int:
    """Trinkets máximos de Tokens of the Departed: bono de competencia."""
    return _proficiency_bonus(level)


def superior_mobility_bonus(level: int) -> int:
    """Superior Mobility (Scout 9): +10 pies de Velocidad desde el nivel 9."""
    return 10 if _clamp(level) >= 9 else 0


def swashbuckler_initiative_bonus(level: int, charisma_modifier: int) -> int:
    """Rakish Audacity (Swashbuckler 3): Carisma a Iniciativa.

    El texto dice «puede sumar»: un Carisma negativo no resta. Sin el
    rasgo (nivel < 3) el bono es 0.
    """
    if _clamp(level) < 3:
        return 0
    return max(0, int(charisma_modifier))


def arcane_trickster_cantrips(level: int) -> int:
    """Trucos conocidos del Arcane Trickster (3 a niveles 3-9, 4 desde 10)."""
    nivel = _clamp(level)
    if nivel < ROGUE_SUBCLASS_LEVEL:
        return 0
    return 4 if nivel >= 10 else 3


def arcane_trickster_prepared(level: int) -> int:
    """Hechizos preparados del Arcane Trickster (PHB 2024)."""
    nivel = _clamp(level)
    if nivel < ROGUE_SUBCLASS_LEVEL:
        return 0
    tabla = {
        3: 3, 4: 4, 5: 4, 6: 4, 7: 5, 8: 6, 9: 6, 10: 7, 11: 8,
        12: 8, 13: 9, 14: 10, 15: 10, 16: 11, 17: 11, 18: 11,
        19: 12, 20: 13,
    }
    return tabla[nivel]


#: Nivel en el que el pícaro gana cada rasgo (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
ROGUE_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Expertise", "Sneak Attack", "Thieves' Cant", "Weapon Mastery"),
    2: ("Cunning Action",),
    3: ("Rogue Subclass", "Steady Aim"),
    4: ("Ability Score Improvement",),
    5: ("Cunning Strike", "Uncanny Dodge"),
    6: ("Expertise",),
    7: ("Evasion", "Reliable Talent"),
    8: ("Ability Score Improvement",),
    9: ("Rogue Subclass",),
    10: ("Ability Score Improvement",),
    11: ("Improved Cunning Strike",),
    12: ("Ability Score Improvement",),
    13: ("Rogue Subclass",),
    14: ("Devious Strikes",),
    15: ("Slippery Mind",),
    16: ("Ability Score Improvement",),
    17: ("Rogue Subclass",),
    18: ("Elusive",),
    19: ("Epic Boon",),
    20: ("Stroke of Luck",),
}
