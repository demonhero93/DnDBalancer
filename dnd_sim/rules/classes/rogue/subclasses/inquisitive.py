"""Subclase Inquisitive (XGE) del Pícaro sobre las reglas 2024.

Rasgos por nivel de Pícaro (3 / 9 / 13 / 17):

- **Ear for Deceit** (3): dato sin efecto. El simulador no tiene
  mentiras que detectar; no se aplica a Insightful Fighting.
- **Eye for Detail** (3): dato sin efecto. No hay criaturas ni objetos
  ocultos que descubrir ni pistas que descifrar.
- **Insightful Fighting** (3): acción adicional para marcar a un
  enemigo tras una prueba enfrentada de Sabiduría (Intuición) contra
  Carisma (Engaño). La marca habilita Sneak Attack sin Ventaja.
- **Steady Eye** (9): Ventaja en Percepción e Investigación.
- **Unerring Eye** (13): dato sin efecto, con usos puros de tabla
  (``max(1, mod SAB)``); no hay ilusiones ni cambiaformas.
- **Eye for Weakness** (17): +3d6 al Sneak Attack contra el objetivo
  marcado, aparte del pool y no sacrificables.

El único RNG propio de la subclase es el ``pick`` de objetivo de
Insightful Fighting y las tiradas de la prueba enfrentada; crear el
rasgo no consume RNG.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import (
    MAX_LEVEL,
    MIN_LEVEL,
    ROGUE_SUBCLASS_LEVEL,
    eye_for_weakness_dice,
    unerring_eye_uses,
)
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....checks import skill_check
from ...common import _contexto, _de
from ....conditions import Condition
from ..features import RogueFeatures
from ....traits.base import Trait

#: Nivel de Steady Eye (9).
STEADY_EYE_LEVEL = 9

#: Nivel de Unerring Eye (13).
UNERRING_EYE_LEVEL = 13

#: Nivel de Eye for Weakness (17).
EYE_FOR_WEAKNESS_LEVEL = 17

#: Duración de la marca de Insightful Fighting: 1 minuto = 10 rondas.
MARK_ROUNDS = 10


@dataclass
class InquisitiveFeatures(Trait):
    """Rasgos de la subclase Inquisitive.

    ``level`` es el nivel de Pícaro. Los rasgos con efecto consultan el
    nivel y el dueño; los datos sin efecto solo se exponen para la ficha.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    # Insightful Fighting (3): objetivo marcado y última ronda en que la
    # marca sigue activa (1 minuto = 10 rondas).
    marca: Any = field(default=None, repr=False, compare=False)
    marca_hasta: int = 0

    def reset(self) -> None:
        """Un combate nuevo empieza sin marca de Insightful Fighting."""
        self.marca = None
        self.marca_hasta = 0

    @property
    def ear_for_deceit(self) -> bool:
        """Ear for Deceit (3): dato sin efecto (no hay mentiras)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def eye_for_detail(self) -> bool:
        """Eye for Detail (3): dato sin efecto (no hay ocultos/pistas)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def steady_eye(self) -> bool:
        """Steady Eye (9): Ventaja en Percepción e Investigación."""
        return self.level >= STEADY_EYE_LEVEL

    @property
    def unerring_eye(self) -> bool:
        """Unerring Eye (13): dato sin efecto; usos en la tabla pura."""
        return self.level >= UNERRING_EYE_LEVEL

    @property
    def eye_for_weakness(self) -> bool:
        """Eye for Weakness (17): +3d6 al Sneak Attack marcado."""
        return self.level >= EYE_FOR_WEAKNESS_LEVEL

    def unerring_eye_uses(self) -> int:
        """Usos de Unerring Eye: ``max(1, mod SAB)`` (tabla pura)."""
        wis = 0
        try:
            wis = int(self.owner.abilities.mod("wis"))
        except Exception:
            pass
        return unerring_eye_uses(wis)

    # --- Insightful Fighting (3) -----------------------------------------

    def marca_activa(self, ctx: Any, target: Any = None) -> bool:
        """¿Sigue viva la marca y corresponde a ``target`` (si se indica)?"""
        if self.marca is None:
            return False
        if not getattr(self.marca, "alive", True):
            self.marca = None
            return False
        if ctx is not None:
            ronda = int(getattr(ctx, "round", 0) or 0)
            if ronda > self.marca_hasta:
                self.marca = None
                return False
        return target is None or target is self.marca

    def marcar(self, target: Any, ctx: Any) -> None:
        """Marca al objetivo durante 10 rondas (sustituye la anterior)."""
        ronda = int(getattr(ctx, "round", 0) or 0) if ctx is not None else 0
        self.marca = target
        self.marca_hasta = ronda + MARK_ROUNDS - 1

    def modify_check_modifiers(self, mods: Any, target: Any, ability: Any,
                               skill: Any = None) -> None:
        """Steady Eye (9): Ventaja en Percepción e Investigación.

        El modelo no tiene movimiento, así que «no moverse más de la
        mitad de la Velocidad» siempre se cumple. Solo estas dos
        habilidades; ataques, salvaciones y demás pruebas no cambian.
        Sin RNG.
        """
        if (target is not self.owner or self.level < STEADY_EYE_LEVEL
                or skill not in ("perception", "investigation")):
            return
        mods.advantage_sources.append("Steady Eye")

    def marca_permite_sneak(self, target: Any, ctx: Any) -> bool:
        """Enganche para el Sneak Attack: la marca sustituye a la Ventaja.

        El ataque ya comprobó arma, Desventaja y el límite de una vez
        por turno; aquí solo se mira que el objetivo sea el marcado y
        que la marca siga vigente. Sin marca ni consulta ni RNG.
        """
        return self.marca_activa(ctx, target)

    def dano_ojo_debilidad(self, target: Any, ctx: Any, rng: Any, *,
                           crit: bool = False) -> int:
        """Eye for Weakness (17): 3d6 aparte contra el objetivo marcado.

        Solo se llama cuando el Sneak Attack de este ataque ya se aplicó;
        los dados son independientes del pool, no pagan Cunning Strike y
        se duplican en crítico como el resto.
        """
        if (self.level < EYE_FOR_WEAKNESS_LEVEL
                or self.owner is None or rng is None):
            return 0
        if not self.marca_activa(ctx, target):
            return 0
        dados = eye_for_weakness_dice(self.level)
        if dados <= 0:
            return 0
        return int(roll_dice(f"{dados}d6", rng, crit=crit))

    def _objetivos_elegibles(self, ctx: Any) -> list:
        """Enemigos visibles, vivos, no Incapacitated y sin marca vigente."""
        actor = self.owner
        if actor is None or ctx is None:
            return []
        try:
            ciego = actor.conditions.has(Condition.BLINDED)
        except Exception:
            ciego = False
        if ciego:
            return []
        validos = []
        for otro in getattr(ctx, "combatants", ()) or ():
            if otro is actor or not getattr(otro, "alive", True):
                continue
            try:
                if not actor.is_hostile_to(otro):
                    continue
                if otro.conditions.has(Condition.INCAPACITATED):
                    continue
                if otro.conditions.has(Condition.INVISIBLE):
                    continue
            except Exception:
                continue
            if self.marca_activa(ctx, otro):
                continue
            validos.append(otro)
        return validos

    def resolver_insightful_fighting(self, target: Any, ctx: Any,
                                     rng: Any) -> bool:
        """Prueba enfrentada Intuición vs Engaño; empate = fallo."""
        engaño = skill_check(target, "deception", 0, rng, ctx=ctx)
        insight = skill_check(self.owner, "insight", engaño.total + 1,
                              rng, ctx=ctx)
        if not insight.success:
            _log_line(ctx, f"{getattr(self.owner, 'name', 'Pícaro')} falla "
                           f"Intuición contra {getattr(target, 'name', target)} "
                           f"({insight.total} vs {engaño.total})")
            return False
        self.marcar(target, ctx)
        _log_line(ctx, f"{getattr(self.owner, 'name', 'Pícaro')} marca a "
                       f"{getattr(target, 'name', target)} con Lucha "
                       f"Perspicaz ({insight.total} vs {engaño.total})")
        return True


class InsightfulFightingAction(CombatAction):
    """Insightful Fighting (3): acción bonus para marcar a un enemigo.

    Solo se ofrece a Inquisitive de nivel >= 3 con al menos un objetivo
    elegible. La acción bonus se gasta aunque la prueba enfrentada
    falle; el empate cuenta como fallo. La elección de objetivo y el
    «no»/«sí» de uso son ``pick`` uniformes.
    """

    def __init__(self) -> None:
        self.name = "Lucha Perspicaz"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        trait = _de(actor, InquisitiveFeatures)
        rng = getattr(ctx, "rng", None)
        if (trait is None or trait.level < ROGUE_SUBCLASS_LEVEL
                or rng is None or not trait._objetivos_elegibles(ctx)):
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        trait = _de(actor, InquisitiveFeatures)
        rng = getattr(context, "rng", None)
        if trait is None or trait.level < ROGUE_SUBCLASS_LEVEL or rng is None:
            return
        validos = trait._objetivos_elegibles(context)
        if not validos:
            return
        objetivo = pick(rng, validos)
        trait.resolver_insightful_fighting(objetivo, context, rng)


def apply_inquisitive(pj: Any, level: int | None = None,
                      rng: random.Random | None = None
                      ) -> InquisitiveFeatures:
    """Aplica la subclase Inquisitive a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. No impone competencias: Insight,
    Percepción e Investigación siguen viniendo de ``apply_rogue``.
    ``rng`` se acepta por el patrón de las demás subclases y no se usa.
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
            f"Inquisitive requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    trait = InquisitiveFeatures(name="Inquisitive", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(getattr(pj, "actions", None) or [])
    pj.actions.append(InsightfulFightingAction())
    return trait


__all__ = [
    "EYE_FOR_WEAKNESS_LEVEL",
    "InquisitiveFeatures",
    "InsightfulFightingAction",
    "MARK_ROUNDS",
    "STEADY_EYE_LEVEL",
    "UNERRING_EYE_LEVEL",
    "apply_inquisitive",
]
