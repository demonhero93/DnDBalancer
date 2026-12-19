"""Acciones de subclases de Bardo: Creation (TCE 2021), Glamour (PHB 2024)."""
from __future__ import annotations

from typing import Any

from ....traits.base import Trait
from .....model.actions import ActionType
from ...common import _de, _es_aliado_vivo
from .....core.randomness import pick
from .....core.log import log_line as _log_line


# --- College of Creation ---

class PerformanceOfCreationAction(Trait):
    """Performance of Creation (nivel 3): acción, crea objeto no mágico.

    Dato sin efecto (sin inventario/posiciones). 1/descanso largo.
    """

    name = "Actuación de la Creación"
    type = ActionType.ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, CreationFeatures)
        return (rasgo is not None
                and rasgo.can_performance_of_creation())

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, CreationFeatures)
        if rasgo is None or not rasgo.can_performance_of_creation():
            return

        gp_value = rasgo.owner.level * 20
        rasgo.use_performance_of_creation()
        from ....core.log import log_line as _log_line
        _log_line(ctx, f"{actor.name} usa Performance of Creation: "
                       f"crea objeto no mágico (valor máx. {gp_value} gp) "
                       f"[dato sin efecto]")


class AnimateObjectAction(Trait):
    """Animating Performance (nivel 6): acción bonus, gasta 1 inspiración,
    anima objeto Tiny como criatura (patrón Drakewarden).
    """

    name = "Animar Objeto"
    type = ActionType.BONUS_ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, CreationFeatures)
        rasgo_bard = _de(actor, BardFeatures)
        return (rasgo is not None
                and rasgo.can_animating_performance(rasgo_bard))

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, CreationFeatures)
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo is None or rasgo_bard is None:
            return
        if not rasgo.can_animating_performance(rasgo_bard):
            return

        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        # Gastar 1 inspiración
        rasgo_bard.bardic_inspiration_current -= 1

        # Spawn objeto animado
        obj = rasgo.spawn_animated_object(rasgo_bard, ctx, rng)

        # Añadir a combatientes si hay lista en ctx
        combatants = getattr(ctx, "combatants", None)
        if combatants is not None:
            combatants.append(obj)
            _log_line(ctx, f"  Objeto animado añadido al combate")


# Import forward reference
from .creation import CreationFeatures
from ..features import BardFeatures


# --- College of Glamour (PHB 2024) ---

class MantleOfInspirationAction(Trait):
    """Mantle of Inspiration (nivel 3): Bonus Action, gasta 1 inspiración.

    Tira dado de inspiración → hasta CHA mod aliados 60ft:
    2×dado PG temporales + Reaction move sin OA.
    """

    name = "Manto de Inspiración"
    type = ActionType.BONUS_ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, GlamourFeatures)
        rasgo_bard = _de(actor, BardFeatures)
        return (rasgo is not None
                and rasgo_bard is not None
                and rasgo.can_mantle_of_inspiration(rasgo_bard))

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, GlamourFeatures)
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo is None or rasgo_bard is None:
            return
        if not rasgo.can_mantle_of_inspiration(rasgo_bard):
            return

        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        rasgo.execute_mantle_of_inspiration(actor, ctx, rng)


class MantleOfMajestyAction(Trait):
    """Mantle of Majesty (nivel 6): Bonus Action, 1/LR (o gasta slot 3+).

    Concentration 1min. Command como BA sin slot.
    Criaturas encantadas por ti → auto-fail save vs Command.
    """

    name = "Manto de Majestad"
    type = ActionType.BONUS_ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, GlamourFeatures)
        rasgo_bard = _de(actor, BardFeatures)
        return (rasgo is not None
                and rasgo_bard is not None
                and rasgo.can_mantle_of_majesty(rasgo_bard))

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, GlamourFeatures)
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo is None or rasgo_bard is None:
            return
        if not rasgo.can_mantle_of_majesty(rasgo_bard):
            return

        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        # Decidir si gasta slot (si ya usó el uso 1/LR)
        spend_slot = rasgo.mantle_of_majesty_used
        rasgo.execute_mantle_of_majesty(actor, ctx, rng, spend_slot=spend_slot)


class UnbreakableMajestyAction(Trait):
    """Unbreakable Majesty (nivel 14): Bonus Action, 1/SR/LR.

    Presencia majestuosa 1min. Primer golpe/atacante/turno → save CHA vs CD conjuro o falla.
    """

    name = "Majestad Inquebrantable"
    type = ActionType.BONUS_ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, GlamourFeatures)
        return (rasgo is not None
                and rasgo.can_unbreakable_majesty())

    def execute(self, actor: Any, target: Any, ctx: Any = None) -> None:
        rasgo = _de(actor, GlamourFeatures)
        if rasgo is None:
            return
        if not rasgo.can_unbreakable_majesty():
            return

        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        rasgo.execute_unbreakable_majesty(actor, ctx, rng)


# Import forward reference
from .glamour import GlamourFeatures
from ..features import BardFeatures