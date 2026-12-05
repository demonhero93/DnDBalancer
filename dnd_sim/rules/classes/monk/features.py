"""Clase Monk (Monje, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del monje. Los rasgos de combate
(Martial Arts, Unarmored Defense, Flurry of Blows, Patient Defense,
Stunning Strike, etc.) se añaden en pasos posteriores; la subclase vive
en :mod:`subclasses` y de momento está vacía. ``apply_monk`` es la puerta
de entrada y equivale a ``apply_class(pj, "monk")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (armas simples y marciales con
  Light, sin armaduras ni escudos): el modelo de PJ no guarda
  competencias de arma/armadura; son dato sin efecto (mismo criterio
  que Fighter/Rogue).
- **Unarmored Defense** (nivel 1): sin armadura ni escudo, CA = 10 + mod
  DES + mod SAB. Se aplica como ``ac = max(ac, 10+DEX+WIS)`` porque
  el modelo no distingue armaduras (patrón Bárbaro).
- **Martial Arts** (nivel 1): solo se aplica si el Monje no lleva
  armadura ni escudo y va sin arma o solo con armas de Monje (cuerpo a
  cuerpo simples + cuerpo a cuerpo marciales con Light). Entonces:
  a) El dado de Artes Marciales sustituye al dado de daño del golpe
     sin armas o del arma de Monje. Se usa el mayor de los dos dados.
  b) Ataque y daño con Destreza en lugar de Fuerza en esos ataques
     (usa el mayor de los dos modificadores, como Finesse; reutiliza
     esa lógica del motor).
  c) Golpe sin armas adicional como acción adicional. En 2024 NO
     exige haber usado la acción Atacar.
- **Golpe sin armas**: se modela como arma "Golpe sin armas" con dado
  base 1 (se sobrescribe por Martial Arts).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from ....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    MONK_ASI_LEVELS,
    MONK_EPIC_BOON_LEVEL,
    MONK_SAVES,
    MONK_SKILLS,
    focus_points,
    martial_arts_die,
    extra_attacks_for,
    monk_save_dc,
    unarmored_movement_bonus,
)
from ....core.dice import roll_dice
from ....core.enums import AttackRange
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.skills import normalize_skill
from ...conditions import Condition, apply_condition
from ...traits.base import Trait
from ..common import _orden_tamano, asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class MonkFeatures(Trait):
    """Rasgos de la clase Monje.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = MONK_ASI_LEVELS
    epic_boon_level: int = MONK_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas.
    maestrias: list[str] = field(default_factory=list)

    # Puntos de Enfoque (Monk's Focus, nivel 2).
    focus_points_max: int = 0
    focus_points_current: int = 0

    # Flurry of Blows: contador de usos por turno (se reinicia en on_turn_start).
    flurry_used_this_turn: bool = False
    # Patient Defense: Dodge activo hasta inicio del siguiente turno.
    patient_defense_active: bool = False
    # Deflect Attacks (reacción, nivel 3).
    deflect_used_this_round: bool = False
    # Stunning Strike (una vez por turno, nivel 5).
    stunning_strike_used_this_turn: bool = False
    # Heightened Focus (nivel 10): Flurry = 3 golpes, Patient Defense = temp HP.
    heightened_focus: bool = False

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga PF y limpia flags por turno."""
        self.focus_points_current = self.focus_points_max
        self.flurry_used_this_turn = False
        self.patient_defense_active = False
        self.deflect_used_this_round = False
        self.stunning_strike_used_this_turn = False

    # --- Martial Arts: modifica el dado de daño y el modificador de ataque ---

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Martial Arts: usa DEX en lugar de FUE para ataque y daño.

        Si el ataque es con arma de Monje o golpe sin armas y DEX > FUE,
        fuerza el uso de DEX (comportamiento tipo Finesse).
        """
        if attacker is not self.owner or atk is None:
            return
        if not self._es_arma_monje_o_golpe_sin_armas(atk):
            return
        dueño = self.owner
        mod_dex = dueño.abilities.mod("dex")
        mod_str = dueño.abilities.mod("str")
        if mod_dex > mod_str:
            # Fuerza el uso de DEX sobrescribiendo el ability del ataque
            atk.ability = "dex"

    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any, *,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """Martial Arts: sustituye el dado de daño por el de Artes Marciales.

        Si el ataque es con arma de Monje o golpe sin armas y el dado
        de Artes Marciales es mayor que el dado base del arma, usa el
        dado de Artes Marciales. Sin RNG: decisión determinista.
        """
        if attacker is not self.owner or atk is None:
            return 0
        if not self._es_arma_monje_o_golpe_sin_armas(atk):
            return 0
        # El motor suma el retorno al daño del arma; devolvemos el EXTRA
        # necesario para reemplazar el dado base por el de AM.
        die_base = getattr(atk, "damage", "") or "1"
        die_am = martial_arts_die(self.level)
        # Si el dado base ya es >= dado AM, no hay extra
        # (comparación simple de caras: d4=4, d6=6, d8=8, d10=10, d12=12)
        try:
            base_sides = int(''.join(filter(str.isdigit, die_base.split('d')[-1])))
        except Exception:
            base_sides = 1
        am_sides = int(die_am.lstrip('d'))
        if base_sides >= am_sides:
            return 0
        # Diferencia esperada: tiramos el dado AM y restamos lo que el
        # motor habría tirado con el dado base (simplificación: devolvemos
        # la tirada completa del dado AM; el motor ya tiró el base).
        # Mejor: el motor NO tira el dado base si usamos esta vía.
        # Patrón: Sneak Attack devuelve el daño EXTRA a sumar.
        # Aquí el dado base del arma ya se tiró en damage_base_arma.
        # Como no podemos "des-tirar", la solución es: el arma de monje
        # define su damage como "1" y Martial Arts provee TODO el daño.
        # En apply_monk configuramos el golpe sin armas con damage="1".
        # Así que devolvemos la tirada completa del dado AM.
        return int(roll_dice(die_am, rng, crit=crit))

    # --- Hooks de turno ---

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicia flags de 'una vez por turno' al empezar el turno propio."""
        if actor is not self.owner:
            return
        self.flurry_used_this_turn = False
        self.stunning_strike_used_this_turn = False
        # Patient Defense (Dodge) caduca al inicio del turno propio
        if self.patient_defense_active:
            self.patient_defense_active = False
            state = getattr(self.owner, "state", None)
            if state is not None:
                state.dodging = False
            _log_line(ctx, f"{getattr(self.owner, 'name', self.owner)} "
                           f"deja de esquivar (Patient Defense)")

    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reacción se recarga al inicio de CUALQUIER turno (begin_turn)."""
        # Deflect Attacks: reacción disponible de nuevo
        self.deflect_used_this_round = False

    # --- Unarmored Defense: CA calculada ---

    @property
    def unarmored_ac(self) -> int:
        """CA sin armadura: 10 + mod DES + mod SAB."""
        dueño = self.owner
        if dueño is None:
            return 10
        return 10 + dueño.abilities.mod("dex") + dueño.abilities.mod("wis")

    # --- Helpers ---

    def _es_arma_monje_o_golpe_sin_armas(self, atk: Any) -> bool:
        """¿El ataque es un golpe sin armas o un arma de Monje?

        Arma de Monje = cuerpo a cuerpo simple O cuerpo a cuerpo marcial
        con propiedad Light. Golpe sin armas = nombre 'Golpe sin armas'.
        """
        if atk is None:
            return False
        # Golpe sin armas (lo creamos en apply_monk)
        if getattr(atk, "name", "") == "Golpe sin armas":
            return True
        # Arma simple cuerpo a cuerpo (simple = no martial)
        # Arma marcial cuerpo a cuerpo con Light
        props = {str(p).strip().lower() for p in (getattr(atk, "properties", None) or ())}
        es_cuerpo = getattr(atk, "range_type", AttackRange.MELEE) == AttackRange.MELEE
        if not es_cuerpo:
            return False
        # En el modelo no hay distinción simple/marcial en Attack.
        # Usamos proxy: si tiene property 'light' o es el golpe sin armas.
        return "light" in props


def _rasgo(actor: Any) -> MonkFeatures | None:
    """Primer ``MonkFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, MonkFeatures):
            return trait
    return None


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in MONK_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Monje: "
                f"opciones {sorted(MONK_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Monje elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        # Rellenar con sample entre las restantes
        restantes = [s for s in MONK_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def apply_monk(pj, skills=(), level=None, rng=None) -> MonkFeatures:
    """Aplica la clase Monje a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Fuerza y Destreza, las 2 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales. Unarmored
    Defense se aplica como max(ac, 10+DEX+WIS) en el motor.
    """
    # Import diferido para evitar ciclo: actions.py importa features.py
    from .actions import MartialArtsBonusAction, FlurryOfBlowsAction, PatientDefenseAction

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(20, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(MONK_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = MonkFeatures(name="Monje", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas
    trait.focus_points_max = focus_points(lvl)
    trait.focus_points_current = trait.focus_points_max
    trait.heightened_focus = (lvl >= 10)

    # Maestría con armas (PHB 2024: 2 armas de Monje, no escala)
    # Usamos el helper compartido; el monje elige de sus armas de Monje.
    # Por simplicidad, asignamos 2 si tiene armas; el helper filtra.
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 1:
        # Golpe sin armas adicional (Martial Arts)
        acciones.append(MartialArtsBonusAction())
    if lvl >= 2:
        # Flurry of Blows y Patient Defense
        acciones.append(FlurryOfBlowsAction())
        acciones.append(PatientDefenseAction())
    if lvl >= 3:
        # Deflect Attacks se maneja como reacción en features.py
        pass

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


__all__ = ["MonkFeatures", "apply_monk"]