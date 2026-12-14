"""Acciones del Bardo (PHB 2024)."""
from __future__ import annotations

from typing import Any

from ...traits.base import Trait
from ....model.actions import ActionType
from ..common import _de, _contexto, _es_aliado_vivo


class BardicInspirationAction(Trait):
    """Inspiración Barda (nivel 1): acción bonus, da dado a aliado."""

    name = "Inspiración Barda"
    type = ActionType.BONUS_ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, BardFeatures)
        return (rasgo is not None
                and rasgo.bardic_inspiration_current > 0)

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, BardFeatures)
        if rasgo is None or rasgo.bardic_inspiration_current <= 0:
            return
        if target is None or target is actor:
            return
        if not _es_aliado_vivo(rasgo.owner, target):
            return

        from ....core.randomness import pick
        from ....core.dice import roll_dice
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        rasgo.bardic_inspiration_current -= 1
        die = rasgo.bardic_inspiration_die() if hasattr(rasgo, 'bardic_inspiration_die') else "1d6"
        # El dado se guarda en el objetivo para uso posterior
        if not hasattr(target, "bardic_inspiration_die"):
            target.bardic_inspiration_die = None
        target.bardic_inspiration_die = die
        # Duración: 10 minutos = 10 rondas
        target.bardic_inspiration_expires = getattr(ctx, "round", 0) + 10

        from ....core.log import log_line as _log_line
        _log_line(ctx, f"{actor.name} usa Inspiración Barda en {target.name}: {die} (usos restantes: {rasgo.bardic_inspiration_current})")


class SongOfRestAction(Trait):
    """Canción de Descanso (nivel 2): dato, se resuelve en short rest hook."""

    name = "Canción de Descanso"
    # No es acción de combate, se resuelve en hook on_short_rest

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        return True

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        pass  # Se resuelve en BardFeatures.on_short_rest


class CountercharmAction(Trait):
    """Contracanto (nivel 6): acción bonus, concentra, ventaja vs frightened/charmed."""

    name = "Contracanto"
    type = ActionType.BONUS_ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, BardFeatures)
        return (rasgo is not None
                and rasgo.countercharm_active
                and not rasgo.countercharm_concentration)

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, BardFeatures)
        if rasgo is None or not rasgo.countercharm_active:
            return
        if rasgo.countercharm_concentration:
            return

        rasgo.countercharm_concentration = True
        from ....core.log import log_line as _log_line
        _log_line(ctx, f"{actor.name} inicia Contracanto (concentración)")


# Import forward reference
from .features import BardFeatures