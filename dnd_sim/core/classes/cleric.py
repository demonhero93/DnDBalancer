"""Tablas de nivel, rasgos y habilidades del Clérigo (PHB 2024).

Solo datos y funciones puras: la simulación de los rasgos vive en
:mod:`dnd_sim.rules.classes.cleric`. ``CLERIC_FEATURES`` documenta la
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
CLERIC_ASI_LEVELS: tuple[int, ...] = (4, 8, 12, 16)
#: Nivel del don épico.
CLERIC_EPIC_BOON_LEVEL = 19
#: Nivel mínimo de subclase y niveles con rasgo de subclase.
CLERIC_SUBCLASS_LEVEL = 3
CLERIC_SUBCLASS_FEATURE_LEVELS: tuple[int, ...] = (3, 6, 10, 14)

#: Salvaciones competentes de la clase (Sabiduría y Carisma).
CLERIC_SAVES: tuple[str, ...] = ("wis", "cha")
#: Habilidades elegibles (PHB 2024), normalizadas.
CLERIC_SKILLS: tuple[str, ...] = (
    "history",
    "insight",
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


#: Trucos conocidos por nivel.
def cleric_cantrips_known(level: int) -> int:
    """Trucos conocidos: 3 (1-3), 4 (4-9), 5 (10-20)."""
    lvl = _clamp(level)
    if lvl <= 3:
        return 3
    if lvl <= 9:
        return 4
    return 5


#: Hechizos preparados de nivel 1+ por nivel.
def cleric_prepared_spells(level: int) -> int:
    """Hechizos preparados según tabla PHB 2024."""
    lvl = _clamp(level)
    tabla = {
        1: 4, 2: 5, 3: 6, 4: 7, 5: 9, 6: 10, 7: 11, 8: 12,
        9: 14, 10: 15, 11: 16, 12: 16, 13: 17, 14: 17,
        15: 18, 16: 18, 17: 19, 18: 20, 19: 21, 20: 22,
    }
    return tabla[lvl]


#: Dados de Divine Spark por nivel (1d8, 2d8 a 7, 3d8 a 13, 4d8 a 18).
def divine_spark_dice(level: int) -> str:
    """Dados de Divine Spark: 1d8 (1-6), 2d8 (7-12), 3d8 (13-17), 4d8 (18-20)."""
    lvl = _clamp(level)
    if lvl <= 6:
        return "1d8"
    if lvl <= 12:
        return "2d8"
    if lvl <= 17:
        return "3d8"
    return "4d8"


#: Dados de Divine Strike por nivel (1d8 a 7, 2d8 a 14).
def divine_strike_dice(level: int) -> str:
    """Dados de Divine Strike: 1d8 (7-13), 2d8 (14-20)."""
    lvl = _clamp(level)
    if lvl < 7:
        return "0d8"
    if lvl <= 13:
        return "1d8"
    return "2d8"


#: Nivel en el que el Clérigo gana cada rasgo (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
CLERIC_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Spellcasting", "Divine Order"),
    2: ("Channel Divinity",),
    3: ("Cleric Subclass",),
    4: ("Ability Score Improvement",),
    5: ("Sear Undead",),
    6: ("Subclass Feature",),
    7: ("Blessed Strikes",),
    8: ("Ability Score Improvement",),
    9: (),
    10: ("Divine Intervention",),
    11: (),
    12: ("Ability Score Improvement",),
    13: (),
    14: ("Improved Blessed Strikes", "Subclass Feature"),
    15: (),
    16: ("Ability Score Improvement",),
    17: ("Subclass Feature",),
    18: (),
    19: ("Epic Boon",),
    20: ("Greater Divine Intervention",),
}


def _proficiency_bonus(level: int) -> int:
    """Bono de competencia sin importar otro módulo de ``core``."""
    return 2 + (_clamp(level) - 1) // 4


def spell_save_dc(level: int, wis_mod: int) -> int:
    """CD de conjuros del Clérigo: 8 + mod SAB + competencia."""
    return 8 + wis_mod + _proficiency_bonus(level)


def spell_attack_bonus(level: int, wis_mod: int) -> int:
    """Bonificador de ataque de conjuro del Clérigo: competencia + mod SAB."""
    return _proficiency_bonus(level) + wis_mod


#: Hechizos de dominio Life (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024. Cada nivel corresponde al nivel de Clérigo
#: en que se ganan (PHB 2024: 3, 5, 7, 9).
LIFE_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["aid", "bless", "cure-wounds", "lesser-restoration"],
    5: ["mass-healing-word", "revivify"],
    7: ["aura-of-life", "death-ward"],
    9: ["greater-restoration", "mass-cure-wounds"],
}


#: Hechizos de dominio Light (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024. Cada nivel corresponde al nivel de Clérigo
#: en que se ganan (PHB 2024: 3, 5, 7, 9).
#: See Invisibility, Daylight, Arcane Eye, Scrying: filtrados (sin efecto de combate).
LIGHT_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["burning-hands", "faerie-fire", "scorching-ray", "see-invisibility"],
    5: ["daylight", "fireball"],
    7: ["arcane-eye", "wall-of-fire"],
    9: ["flame-strike", "scrying"],
}


#: Hechizos de dominio Arcana (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024 (SCAG 2014, no hay versión 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9, 17).
#: Detect Magic, Nystul's Magic Aura, Magic Circle, Arcane Eye, Leomund's Secret Chest,
#: Planar Binding, Teleportation Circle: filtrados (sin efecto de combate).
#: Dispel Magic: filtrado si el motor no registra efectos de hechizo con nivel.
ARCANA_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["detect-magic", "magic-missile", "magic-weapon", "nystuls-magic-aura"],
    5: ["dispel-magic", "magic-circle"],
    7: ["arcane-eye", "leomunds-secret-chest"],
    9: ["planar-binding", "teleportation-circle"],
}


#: Hechizos de dominio Forge (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2014 (XGE, no hay versión 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: Identify, Fabricate, Animate Objects, Creation: filtrados (sin efecto de combate).
#: Magic Weapon y Wall of Fire: reutilizados (Arcana y Light).
FORGE_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["identify", "searing-smite", "heat-metal", "magic-weapon"],
    5: ["elemental-weapon", "protection-from-energy"],
    7: ["fabricate", "wall-of-fire"],
    9: ["animate-objects", "creation"],
}


#: Hechizos de dominio Grave (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024 (XGE 2014 / TCE 2021, no hay versión 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: Gentle Repose, Revivify, Raise Dead: filtrados (sin efecto de combate / fuera de alcance).
#: Antilife Shell: filtrado (requiere posiciones).
GRAVE_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["bane", "false-life", "ray-of-enfeeblement"],
    5: ["vampiric-touch"],
    7: ["blight", "death-ward"],
    9: ["antilife-shell"],
}


#: Hechizos de dominio Order (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2014 (TCoE, no hay versión 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: Command, Zone of Truth, Slow, Compulsion, Locate Creature, Commune,
#: Dominate Person: filtrados (sin efecto de combate modelable).
ORDER_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["command", "heroism", "hold-person", "zone-of-truth"],
    5: ["mass-healing-word", "slow"],
    7: ["compulsion", "locate-creature"],
    9: ["commune", "dominate-person"],
}


#: Hechizos de dominio Peace (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024 (TCoE 2021, no hay versión 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: Sending, Otiluke's Resilient Sphere, Rary's Telepathic Bond: filtrados (sin efecto de combate).
#: Heroism (Order), Aid (Life), Greater Restoration (Life): reutilizados, no duplicados.
PEACE_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["heroism", "sanctuary", "aid", "warding-bond"],
    5: ["beacon-of-hope", "warding-bond"],  # Warding Bond se gana a nivel 5
    7: ["aura-of-purity", "greater-restoration"],
    9: ["greater-restoration"],  # Sending, Otiluke's Resilient Sphere, Rary's Telepathic Bond filtrados
}


#: Hechizos de dominio Trickery (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024 (PHB 2024 / TCoE 2021).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: charm person, disguise self, pass without trace, dispel magic, dimension door,
#: polymorph, dominate person, modify memory: filtrados (utilidad/sin posiciones).
#: mirror image, blink: efecto de combate (ver _parse_trickery_domain_spells).
TRICKERY_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["charm-person", "disguise-self", "mirror-image", "pass-without-trace"],
    5: ["blink", "dispel-magic"],
    7: ["dimension-door", "polymorph"],
    9: ["dominate-person", "modify-memory"],
}


#: Hechizos de dominio Twilight (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024 (TCoE 2021, no hay versión 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: Sleep, Leomund's Tiny Hut, Greater Invisibility: filtrados (utilidad/sin posiciones).
#: Faerie Fire, Moonbeam, See Invisibility, Aura of Vitality, Aura of Life: efecto de combate.
TWILIGHT_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["faerie-fire", "sleep"],
    5: ["moonbeam", "see-invisibility"],
    7: ["aura-of-vitality", "leomunds-tiny-hut"],
    9: ["aura-of-life", "greater-invisibility"],
}


#: Hechizos de dominio War (siempre preparados, no cuentan contra el límite).
#: Índices de la API SRD 2024 (PHB 2024).
#: Cada nivel corresponde al nivel de Clérigo en que se ganan (3, 5, 7, 9).
#: Divine Favor, Shield of Faith, Magic Weapon, Spiritual Weapon, Crusader's Mantle,
#: Spirit Guardians, Freedom of Movement, Stoneskin.
WAR_DOMAIN_SPELLS: dict[int, list[str]] = {
    3: ["divine-favor", "shield-of-faith"],
    5: ["magic-weapon", "spiritual-weapon"],
    7: ["crusaders-mantle", "spirit-guardians"],
    9: ["freedom-of-movement", "stoneskin"],
}


#: Umbral de CR para destierro de Arcane Abjuration por nivel de Clérigo.
#: 5-7: ½ (0.5) ; 8-10: 1 ; 11-13: 2 ; 14-16: 3 ; 17-20: 4.
ARCANA_BANISHMENT_CR_THRESHOLD: dict[int, float] = {
    5: 0.5, 6: 0.5, 7: 0.5,
    8: 1.0, 9: 1.0, 10: 1.0,
    11: 2.0, 12: 2.0, 13: 2.0,
    14: 3.0, 15: 3.0, 16: 3.0,
    17: 4.0, 18: 4.0, 19: 4.0, 20: 4.0,
}


#: Tipos de criatura afectados por Arcane Abjuration.
ARCANA_ABJURATION_TYPES: set[str] = {"celestial", "elemental", "fey", "fiend"}


def _cr_to_float(cr: str) -> float:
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


def arcana_banishment_cr_threshold(level: int) -> float:
    """Umbral de CR para destierro según nivel de Clérigo (0 si < 5)."""
    lvl = _clamp(level)
    if lvl < 5:
        return 0.0
    return ARCANA_BANISHMENT_CR_THRESHOLD.get(lvl, 4.0)


def preserve_life_split(pool: int, topes: list[int]) -> list[int]:
    """Reparte un pool de PG entre objetivos con topes individuales.

    Algoritmo exacto (6.2 del prompt):
    1. restante = pool; dado = [0]*n; abiertos = índices con tope > 0.
    2. Mientras restante > 0 y haya abiertos:
       cuota = restante // len(abiertos); si cuota == 0, salir.
       A cada abierto: t = min(cuota, tope_restante_i);
       sumar a dado[i], restar de tope y de restante. Recalcular abiertos.
    3. Si queda restante > 0 y hay abiertos (restante < len(abiertos)):
       dar 1 PG a cada abierto EN ORDEN DE LISTA hasta agotar restante.
    4. Lo que sobre (todos topados) se pierde.

    Vectores de prueba (deben salir exactos):
    - pool 30, topes [10,10,10] → [10,10,10]
    - pool 20, topes [30,30] → [10,10]
    - pool 25, topes [5,30] → [5,20]
    - pool 7, topes [10,10,10] → [3,2,2]
    - pool 100, topes [4,4] → [4,4]
    - pool 50, topes [] → []
    - pool 10, topes [0,0] → [0,0]
    """
    if pool <= 0 or not topes:
        return [0] * len(topes)

    n = len(topes)
    dado = [0] * n
    tope_restante = list(topes)
    restante = pool

    # Índices con tope > 0
    abiertos = [i for i, t in enumerate(tope_restante) if t > 0]

    # Fase 1: reparto por cuotas iguales
    while restante > 0 and abiertos:
        cuota = restante // len(abiertos)
        if cuota == 0:
            break
        nuevos_abiertos = []
        for i in abiertos:
            t = min(cuota, tope_restante[i])
            if t > 0:
                dado[i] += t
                tope_restante[i] -= t
                restante -= t
            if tope_restante[i] > 0:
                nuevos_abiertos.append(i)
        abiertos = nuevos_abiertos

    # Fase 2: reparto del resto (1 a cada abierto en orden)
    if restante > 0 and abiertos:
        for i in abiertos:
            if restante <= 0:
                break
            if tope_restante[i] > 0:
                dado[i] += 1
                tope_restante[i] -= 1
                restante -= 1

    return dado


__all__ = [
    "MIN_LEVEL",
    "MAX_LEVEL",
    "CLERIC_ASI_LEVELS",
    "CLERIC_EPIC_BOON_LEVEL",
    "CLERIC_SUBCLASS_LEVEL",
    "CLERIC_SUBCLASS_FEATURE_LEVELS",
    "CLERIC_SAVES",
    "CLERIC_SKILLS",
    "CLERIC_FEATURES",
    "LIFE_DOMAIN_SPELLS",
    "LIGHT_DOMAIN_SPELLS",
    "ARCANA_DOMAIN_SPELLS",
    "FORGE_DOMAIN_SPELLS",
    "GRAVE_DOMAIN_SPELLS",
    "ORDER_DOMAIN_SPELLS",
    "PEACE_DOMAIN_SPELLS",
    "TRICKERY_DOMAIN_SPELLS",
    "TWILIGHT_DOMAIN_SPELLS",
    "WAR_DOMAIN_SPELLS",
    "ARCANA_BANISHMENT_CR_THRESHOLD",
    "ARCANA_ABJURATION_TYPES",
    "preserve_life_split",
    "channel_divinity_uses",
    "cleric_cantrips_known",
    "cleric_prepared_spells",
    "divine_spark_dice",
    "divine_strike_dice",
    "_proficiency_bonus",
    "spell_save_dc",
    "spell_attack_bonus",
    "_cr_to_float",
    "arcana_banishment_cr_threshold",
]