"""Subclase Scout (XGE) del Pícaro.

Rasgos por nivel (Rogue 3 / 9 / 13 / 17):

- **Skirmisher** (3): reacción para moverse al terminar un enemigo su
  turno a 5 pies. Dato sin efecto: el simulador no tiene movimiento ni
  posiciones.
- **Survivalist** (3): competencia y Expertise en Naturaleza y
  Supervivencia. Se concede sin gastar los cupos de Expertise del
  Pícaro.
- **Superior Mobility** (9): +10 pies de Velocidad caminando (y de
  trepar/nadar). Dato sin efecto; la función pura
  :func:`superior_mobility_bonus` conserva la tabla.
- **Ambush Master** (13): ventaja en Iniciativa y marca al primer
  objetivo impactado en la ronda 1.
- **Sudden Strike** (17): ataque adicional como acción adicional con un
  segundo Sneak Attack contra otro objetivo.

Ningún rasgo de esta subclase consume RNG al crearse.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import (
    MAX_LEVEL,
    MIN_LEVEL,
    ROGUE_SUBCLASS_LEVEL,
)
from .....core.log import log_line as _log_line
from .....model.actions import (ActionType, CombatAction, WeaponAttackAction,
                                _living_enemies)
from .....core.skills import normalize_skill
from ...common import _contexto, _de
from ..features import RogueFeatures
from ....traits.base import Trait

#: Nivel de Skirmisher y Survivalist (3).
SKIRMISHER_LEVEL = 3
SURVIVALIST_LEVEL = 3

#: Nivel de Superior Mobility (9).
SUPERIOR_MOBILITY_LEVEL = 9

#: Nivel de Ambush Master (13).
AMBUSH_MASTER_LEVEL = 13

#: Nivel de Sudden Strike (17).
SUDDEN_STRIKE_LEVEL = 17


@dataclass
class ScoutFeatures(Trait):
    """Rasgos de la subclase Scout.

    ``level`` es el nivel de Pícaro; los hooks comprueban que el actor
    es ``owner`` y el nivel mínimo de cada rasgo.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    _ambush_objetivo: Any = field(default=None, repr=False, compare=False)
    _ambush_usado: bool = field(default=False, repr=False, compare=False)

    @property
    def skirmisher(self) -> bool:
        """Skirmisher (3): dato sin efecto (sin movimiento ni posiciones)."""
        return self.level >= SKIRMISHER_LEVEL

    @property
    def survivalist(self) -> bool:
        """Survivalist (3): competencia y Expertise en Naturaleza/Supervivencia."""
        return self.level >= SURVIVALIST_LEVEL

    @property
    def superior_mobility(self) -> bool:
        """Superior Mobility (9): dato sin efecto (Velocidad no modelada)."""
        return self.level >= SUPERIOR_MOBILITY_LEVEL

    @property
    def ambush_master(self) -> bool:
        """Ambush Master (13): iniciativa y marca de la primera ronda."""
        return self.level >= AMBUSH_MASTER_LEVEL

    @property
    def sudden_strike(self) -> bool:
        """Sudden Strike (17): ataque adicional de acción adicional."""
        return self.level >= SUDDEN_STRIKE_LEVEL


    def reset(self) -> None:
        """Un combate nuevo: sin marca de Ambush Master."""
        if self._ambush_objetivo is not None:
            estado = getattr(self._ambush_objetivo, "state", None)
            if getattr(estado, "ambush_master", None) is self.owner:
                estado.ambush_master = None
        self._ambush_objetivo = None
        self._ambush_usado = False

    def ventaja_iniciativa(self) -> bool:
        """Ambush Master (13): Ventaja en iniciativa."""
        return self.level >= AMBUSH_MASTER_LEVEL

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Ambush Master (13): marca al primer objetivo impactado.

        Solo en la ronda 1, con cualquier ataque del Scout, y una sola vez
        por combate. La marca vive en el objetivo y da Ventaja a todos los
        ataques contra él hasta el inicio del siguiente turno del Scout.
        """
        if (attacker is not self.owner
                or self.level < AMBUSH_MASTER_LEVEL
                or self._ambush_usado
                or ctx is None
                or int(getattr(ctx, "round", 0) or 0) != 1):
            return
        self._ambush_usado = True
        self._ambush_objetivo = target
        estado = getattr(target, "state", None)
        if estado is not None:
            estado.ambush_master = self.owner
        _log_line(ctx, f"{getattr(self.owner, 'name', 'Pícaro')} marca a "
                       f"{getattr(target, 'name', target)} (Ambush Master)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Ambush Master (13): la marca caduca al iniciar el turno del Scout."""
        if actor is not self.owner or self._ambush_objetivo is None:
            return
        estado = getattr(self._ambush_objetivo, "state", None)
        if getattr(estado, "ambush_master", None) is self.owner:
            estado.ambush_master = None
        self._ambush_objetivo = None


    def permite_sneak_extra(self, target: Any, ctx: Any = None) -> bool:
        """Sudden Strike (17): permite un segundo Sneak Attack en el turno.

        Solo durante el ataque adicional de la acción y contra un objetivo
        distinto de los ya golpeados con Sneak Attack este turno. Las
        condiciones normales de Sneak Attack se siguen exigiendo en
        ``RogueFeatures.extra_attack_damage``.
        """
        return (self.level >= SUDDEN_STRIKE_LEVEL
                and getattr(self.owner, "alive", True)
                and getattr(ctx, "sudden_strike_attack", False)
                and target is not None
                and target is not self.owner
                and getattr(target, "alive", True))


class SuddenStrikeAction(CombatAction):
    """Sudden Strike (17): ataque con arma adicional como acción adicional.

    Solo se añade al Scout de nivel >= 17. Se ofrece si ya realizó la
    acción de Atacar en este turno y hay un enemigo válido. Reutiliza
    ``WeaponAttackAction`` con tipo bonus: elige arma y objetivo por las
    mismas funciones y hace exactamente un ataque. Mientras dura, marca
    ``ctx.sudden_strike_attack`` para que el Sneak Attack pueda repetir
    contra otro objetivo.
    """

    def __init__(self) -> None:
        self.name = "Golpe Repentino"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        trait = _de(actor, ScoutFeatures)
        if trait is None or trait.level < SUDDEN_STRIKE_LEVEL:
            return False
        if not getattr(ctx, "attacked_this_turn", False):
            return False
        if getattr(ctx, "rng", None) is None:
            return False
        return bool(_living_enemies(ctx))

    def execute(self, context: Any) -> None:
        previo = getattr(context, "sudden_strike_attack", False)
        context.sudden_strike_attack = True
        try:
            WeaponAttackAction(
                name="Golpe Repentino",
                action_type=ActionType.BONUS_ACTION,
            ).execute(context)
        finally:
            context.sudden_strike_attack = previo


def apply_scout(pj: Any, level: int | None = None,
                rng: random.Random | None = None) -> ScoutFeatures:
    """Aplica la subclase Scout a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. Concede Naturaleza y
    Supervivencia con Expertise sin consumir los cupos de Expertise del
    Pícaro. ``rng`` se acepta por el patrón de las demás subclases y no
    se usa: la subclase no elige nada al crearse.
    """
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError(
            "Primero aplica la clase pícaro con apply_rogue(pj)."
        )
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = MIN_LEVEL if lvl is None else max(MIN_LEVEL, min(MAX_LEVEL, int(lvl)))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Scout requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: llegó {lvl}."
        )
    habilidades = {normalize_skill("nature"), normalize_skill("survival")}
    pj.skill_proficiencies = (
        set(getattr(pj, "skill_proficiencies", None) or set()) | habilidades
    )
    pj.skill_expertise = (
        set(getattr(pj, "skill_expertise", None) or set()) | habilidades
    )
    trait = ScoutFeatures(name="Scout", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    if lvl >= SUDDEN_STRIKE_LEVEL:
        pj.actions = list(getattr(pj, "actions", None) or []) + [
            SuddenStrikeAction()]
    return trait


__all__ = [
    "AMBUSH_MASTER_LEVEL",
    "SKIRMISHER_LEVEL",
    "SUDDEN_STRIKE_LEVEL",
    "SUPERIOR_MOBILITY_LEVEL",
    "SURVIVALIST_LEVEL",
    "ScoutFeatures",
    "SuddenStrikeAction",
    "apply_scout",
]
