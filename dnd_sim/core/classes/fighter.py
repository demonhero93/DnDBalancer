"""Tablas de nivel, rasgos y habilidades del guerrero y sus subclases."""

from __future__ import annotations

MIN_LEVEL = 1
MAX_LEVEL = 20


def _clamp(level: int) -> int:
    try:
        value = int(level)
    except (TypeError, ValueError):
        value = MIN_LEVEL
    return max(MIN_LEVEL, min(MAX_LEVEL, value))

def action_surge_uses(level: int) -> int:
    """Usos de Oleada de Acción (Action Surge) por descanso según el nivel."""
    return 2 if _clamp(level) >= 17 else 1


def second_wind_uses(level: int) -> int:
    """Usos de Tomar Aliento (Second Wind) por descanso según el nivel."""
    lvl = _clamp(level)
    if lvl <= 3:
        return 2
    if lvl <= 9:
        return 3
    return 4


def indomitable_uses(level: int) -> int:
    """Usos de Indomitable por descanso (0 por debajo del nivel 9)."""
    lvl = _clamp(level)
    if lvl < 9:
        return 0
    if lvl <= 12:
        return 1
    if lvl <= 16:
        return 2
    return 3


def weapon_mastery_count(level: int) -> int:
    """Armas con Maestría elegibles (3/4/5/6 en los niveles 1/4/10/16)."""
    lvl = _clamp(level)
    if lvl >= 16:
        return 6
    if lvl >= 10:
        return 5
    if lvl >= 4:
        return 4
    return 3


def arcane_shot_options_known(level: int) -> int:
    """Opciones de Arcane Shot conocidas (0/2/3/4/5/6 en <3/3/7/10/15/18)."""
    lvl = _clamp(level)
    if lvl >= 18:
        return 6
    if lvl >= 15:
        return 5
    if lvl >= 10:
        return 4
    if lvl >= 7:
        return 3
    if lvl >= 3:
        return 2
    return 0


def arcane_shot_uses(level: int) -> int:
    """Usos de Arcane Shot por descanso (0 <3, 2 en 3-14, 3 en 15+)."""
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    return 3 if lvl >= 15 else 2


def superiority_dice_count(level: int) -> int:
    """Dados de superioridad de Combat Superiority (0/4/5/6 en <3/3-6/7-14/15+)."""
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    if lvl < 7:
        return 4
    if lvl < 15:
        return 5
    return 6


def superiority_die_sides(level: int) -> int:
    """Caras del dado de superioridad (d8/d10/d12 en <10/10-17/18+)."""
    lvl = _clamp(level)
    if lvl >= 18:
        return 12
    if lvl >= 10:
        return 10
    return 8


def maneuvers_known_count(level: int) -> int:
    """Maniobras conocidas (0/3/5/7/9 en <3/3-6/7-9/10-14/15+)."""
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    if lvl < 7:
        return 3
    if lvl < 10:
        return 5
    if lvl < 15:
        return 7
    return 9


def cavalier_mark_uses(str_mod: int) -> int:
    """Usos de Unwavering Mark por descanso (mínimo 1, mod FUE)."""
    return max(1, str_mod)


def warding_maneuver_uses(con_mod: int) -> int:
    """Usos de Warding Maneuver por descanso (mínimo 1, mod CON)."""
    return max(1, con_mod)


def cavalier_mark_extra_damage(level: int) -> int:
    """Daño extra del ataque especial de Unwavering Mark (nivel // 2)."""
    return _clamp(level) // 2


def fighter_extra_attacks_for(level: int) -> int:
    """Golpes de la acción Atacar del Fighter (1/2/3/4 en 1/5/11/20).

    Aparte de :func:`extra_attacks_for` (bárbaro): el bárbaro no pasa
    nunca de 2 y esa tabla no debe cambiar.
    """
    lvl = _clamp(level)
    if lvl >= 20:
        return 4
    if lvl >= 11:
        return 3
    if lvl >= 5:
        return 2
    return 1


def champion_crit_threshold(level: int) -> int:
    """Rango crítico de Champion según el nivel (20 / 19 / 18).

    Improved Critical (3) amplía el Impacto Crítico al 19 y Superior
    Critical (15) al 18; por debajo del nivel 3 el rango sigue siendo
    el 20 natural. Un 1 natural sigue fallando siempre y los ataques
    de hechizo no consultan esta tabla.
    """
    lvl = _clamp(level)
    if lvl >= 15:
        return 18
    if lvl >= 3:
        return 19
    return 20


def heroic_rally_amount(con_mod: int) -> int:
    """PG que recupera Heroic Rally (Champion 18): 5 + mod CON (mín. 0)."""
    return max(0, 5 + int(con_mod))


def psionic_dice_count(level: int) -> int:
    """Dados de Energía Psiónica de Psi Warrior: 2 × bonificador de competencia.

    0 por debajo del nivel 3; 4 / 6 / 8 / 10 / 12 en los rangos 3-4 /
    5-8 / 9-12 / 13-16 / 17+. Un combate = día descansado: el rasgo los
    gasta y ``reset`` los rellena todos (patrón dados de superioridad).
    """
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    pb = 2 + (lvl - 1) // 4  # bonificador de competencia (tabla PHB)
    return 2 * pb


def psionic_die_sides(level: int) -> int:
    """Tamaño del Dado de Energía Psiónica según el nivel: d6 / d8 / d10 / d12.

    d6 en niveles < 5, d8 en 5-10, d10 en 11-16 y d12 en 17+.
    """
    lvl = _clamp(level)
    if lvl >= 17:
        return 12
    if lvl >= 11:
        return 10
    if lvl >= 5:
        return 8
    return 6


def bulwark_targets(int_mod: int) -> int:
    """Máximo de criaturas que protege Bulwark of Force (mínimo 1)."""
    return max(1, int(int_mod))


def runes_known_count(level: int) -> int:
    """Runas conocidas de Rune Knight: 2 / 3 / 4 / 5 por rango.

    0 por debajo del nivel 3; 2 en 3-6, 3 en 7-9 (Runic Shield), 4 en
    10-14 (Great Stature) y 5 en 15+ (Master of Runes).
    """
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    if lvl >= 15:
        return 5
    if lvl >= 10:
        return 4
    if lvl >= 7:
        return 3
    return 2


def giants_might_die_sides(level: int) -> int:
    """Dado de daño extra de Giant's Might: d6 / d8 / d10.

    d6 por debajo del nivel 10, d8 en 10-17 (Great Stature) y d10 en
    18+ (Runic Juggernaut).
    """
    lvl = _clamp(level)
    if lvl >= 18:
        return 10
    if lvl >= 10:
        return 8
    return 6


def rune_uses(level: int) -> int:
    """Usos por runa conocida: 1 por combate; 2 desde el nivel 15."""
    lvl = _clamp(level)
    return 2 if lvl >= 15 else 1


def runic_shield_uses(level: int) -> int:
    """Usos de Runic Shield: bonificador de competencia."""
    lvl = _clamp(level)
    return 2 + (lvl - 1) // 4  # bonificador de competencia (tabla PHB)


def giants_might_uses(level: int) -> int:
    """Usos de Giant's Might: bonificador de competencia."""
    lvl = _clamp(level)
    return 2 + (lvl - 1) // 4  # bonificador de competencia (tabla PHB)


def fighting_spirit_uses(level: int) -> int:
    """Usos de Fighting Spirit (Samurai, XGE): 3 desde el nivel 3.

    En el simulador cada combate empieza con los usos completos (mismo
    criterio que Action Surge: sin descansos dentro del combate).
    """
    lvl = _clamp(level)
    return 3 if lvl >= 3 else 0


def fighting_spirit_temp_hp(level: int) -> int:
    """PV temporales de Fighting Spirit (Samurai, XGE) según nivel.

    0 por debajo del nivel 3; 5 en 3-9, 10 en 10-14 (Tireless Spirit) y
    15 en 15+ (Rapid Strike da más margen de nivel, tabla XGE).
    """
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    if lvl >= 15:
        return 15
    if lvl >= 10:
        return 10
    return 5


def eldritch_knight_prepared(level: int) -> int:
    """Hechizos preparados del Eldritch Knight (PHB 2024).

    0 por debajo del nivel 3; la tabla 3-20 es un dato del maintainer
    (ver enunciado): si se corrige, se corrige aquí.
    """
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    if lvl >= 20:
        return 13
    if lvl >= 19:
        return 12
    if lvl >= 16:
        return 11
    if lvl >= 14:
        return 10
    if lvl >= 13:
        return 9
    if lvl >= 11:
        return 8
    if lvl >= 10:
        return 7
    if lvl >= 8:
        return 6
    if lvl >= 7:
        return 5
    if lvl >= 4:
        return 4
    return 3


def eldritch_knight_cantrips(level: int) -> int:
    """Trucos conocidos del Eldritch Knight (0 / 2 / 3)."""
    lvl = _clamp(level)
    if lvl < 3:
        return 0
    return 3 if lvl >= 10 else 2

#: Pool de runas de Rune Knight (TCE). El orden fija la muestra.
RUNES: tuple[str, ...] = ("cloud", "fire", "frost", "hill", "stone",
                           "storm")


#: Nivel en el que el Fighter gana cada feature (PHB 2024).
#: Solo documentación/paridad: la simulación consulta el ``level`` directo.
FIGHTER_FEATURES: dict[int, tuple[str, ...]] = {
    1: ("Fighting Style", "Second Wind", "Weapon Mastery"),
    2: ("Action Surge", "Tactical Mind"),
    3: ("Fighter Subclass",),
    4: ("Ability Score Improvement",),
    5: ("Extra Attack", "Tactical Shift"),
    6: ("Fighter Subclass",),
    7: ("Fighter Subclass",),
    8: ("Ability Score Improvement",),
    9: ("Indomitable", "Tactical Master"),
    10: ("Fighter Subclass",),
    11: ("Two Extra Attacks",),
    12: ("Ability Score Improvement",),
    13: ("Studied Attacks", "Indomitable"),
    14: ("Fighter Subclass",),
    15: ("Fighter Subclass",),
    16: ("Ability Score Improvement",),
    17: ("Action Surge", "Indomitable"),
    18: ("Fighter Subclass",),
    19: ("Epic Boon",),
    20: ("Three Extra Attacks",),
}

#: Habilidades de la clase Fighter/Guerrero (PHB 2024): elige 2.
#: Normalizadas con el formato guion (``core.skills``).
FIGHTER_SKILLS: tuple[str, ...] = (
    "acrobatics",
    "animal-handling",
    "athletics",
    "history",
    "insight",
    "intimidation",
    "perception",
    "persuasion",
    "survival",
)

#: Estilos de combate del Fighter con efecto en la simulación (PHB 2024).
#: Protection e Interception usan la reacción del guardián; el resto
#: (Blind Fighting, Unarmed Fighting, Two-Weapon Fighting) queda como
#: dato sin efecto (ver TODO.md).
FIGHTER_STYLES: tuple[str, ...] = (
    "Archery",
    "Defense",
    "Dueling",
    "Great Weapon Fighting",
    "Interception",
    "Protection",
    "Thrown Weapon Fighting",
)

#: Pool de maniobras de Battle Master implementadas (PHB 2024): 16
#: (11 de la sesión 1 + Parry, Riposte y Commander's Strike de la
#: sesión 2 + Rally de B1 + Ambush de B3). Cambiar el pool cambia el
#: ``sample`` de PJ con semilla fija (tests reseedados, ver PASOS).
BATTLE_MASTER_MANEUVERS: tuple[str, ...] = (
    "Ambush",
    "Commander's Strike",
    "Disarming Attack",
    "Distracting Strike",
    "Feinting Attack",
    "Goading Attack",
    "Lunging Attack",
    "Maneuvering Attack",
    "Menacing Attack",
    "Parry",
    "Precision Attack",
    "Pushing Attack",
    "Rally",
    "Riposte",
    "Sweeping Attack",
    "Trip Attack",
)

#: Habilidades candidatas a Bonus Proficiency (Cavalier, XGE): Trato con
#: animales, Historia, Perspicacia, Interpretación y Persuasión. Todas
#: existen en :data:`dnd_sim.core.skills.SKILL_ABILITIES` (claves en
#: inglés); el idioma del rasgo es dato sin efecto (sin modelo).
CAVALIER_BONUS_SKILLS: tuple[str, ...] = (
    "animal-handling",
    "history",
    "insight",
    "performance",
    "persuasion",
)

#: Habilidades candidatas a Bonus Proficiency (Samurai, XGE): Historia,
#: Perspicacia, Interpretación y Persuasión. Todas existen en
#: :data:`dnd_sim.core.skills.SKILL_ABILITIES` (claves en inglés); el
#: idioma alternativo del rasgo es dato sin efecto (sin modelo).
SAMURAI_BONUS_SKILLS: tuple[str, ...] = (
    "history",
    "insight",
    "performance",
    "persuasion",
)

#: Probabilidad de simular un movimiento de carga de al menos 10 pies
#: hacia la criatura en Ferocious Charger (Cavalier). Se evalúa una vez
#: por turno en el primer impacto cuerpo a cuerpo (patrón
#: ``RECKLESS_USE_PROBABILITY``): con 0 la carga nunca ocurre y no se
#: consume RNG. CLI ``--charge-p`` en main.py.
CHARGE_MOVE_PROBABILITY: float = 0.5
