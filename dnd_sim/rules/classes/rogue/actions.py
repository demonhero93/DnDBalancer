"""Acciones bonus del Pícaro: Cunning Action (Hide) y Steady Aim.

Separadas de :mod:`features` para no engordar el módulo de la clase.
La elegibilidad no consume RNG salvo el ``pick`` «no»/«sí» de uso
opcional (patrón Feinting Attack); sin datos, sin consulta ni azar.
"""
from __future__ import annotations

from typing import Any

from ....core.log import log_line as _log_line
from ....core.randomness import pick
from ....model.actions import ActionType, CombatAction
from ...checks import skill_check
from ...conditions import Condition, apply_condition
from ..common import _contexto
from .features import _rasgo


class CunningHideAction(CombatAction):
    """Cunning Action: Hide (2): prueba de Sigilo CD 15 para esconderse.

    Solo se ofrece si el pícaro no está ya Invisible; el estado que se
    aplica es el mismo Invisible de Superior Invisibility
    (``break_on_attack=False``) y se ignora la cobertura por no haber
    posiciones. Dash y Disengage son dato sin efecto con el modelo
    actual (sin movimiento) y no se ofrecen.
    """

    def __init__(self) -> None:
        self.name = "Acción Astuta: Esconderse"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None  # el límite es la acción bonus del turno

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        trait = _rasgo(actor)
        if trait is None or trait.level < 2:
            return False
        try:
            if actor.conditions.has(Condition.INVISIBLE):
                return False
        except Exception:
            pass
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _rasgo(actor)
        rng = getattr(context, "rng", None)
        if trait is None or trait.level < 2 or rng is None:
            return
        resultado = skill_check(actor, "stealth", 15, rng, ctx=context)
        if not resultado.success:
            _log_line(context, f"{actor.name} falla Esconderse "
                               f"({resultado.total} vs CD 15)")
            return
        instancia = apply_condition(
            actor, Condition.INVISIBLE, context, source=actor,
            duration_rounds=None, break_on_attack=False)
        # Marca de origen: Supreme Sneak (Thief) distingue este Invisible
        # del de otros efectos (Psychic Veil, hechizos).
        if instancia is not None:
            instancia.origen = "hide"
        _log_line(context, f"{actor.name} se esconde "
                           f"({resultado.total} vs CD 15)")


class SteadyAimAction(CombatAction):
    """Steady Aim (3): acción bonus para Ventaja en el siguiente ataque.

    Reutiliza el mecanismo de marcas de Feinting Attack
    (``ventaja_pendiente``): la ventaja la concede
    ``modify_attack_modifiers`` y caduca al empezar el turno propio. No
    haberse movido siempre se cumple (sin movimiento en el modelo) y
    Velocidad 0 es dato sin efecto.
    """

    def __init__(self) -> None:
        self.name = "Puntería Firme"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        trait = _rasgo(actor)
        if trait is None or trait.level < 3 or trait.ventaja_pendiente:
            return False
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _rasgo(actor)
        if trait is None or trait.level < 3 or trait.ventaja_pendiente:
            return
        trait.ventaja_pendiente = True
        _log_line(context, f"{actor.name} usa Puntería Firme")


__all__ = ["CunningHideAction", "SteadyAimAction"]
