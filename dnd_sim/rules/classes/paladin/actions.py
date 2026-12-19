"""Acciones del Paladín (PHB 2024)."""

from __future__ import annotations

from typing import Any

from ....core.randomness import pick
from ....model.actions import CombatAction, ActionType, AttackAction
from ....model.actions import CombatContext


class DivineSmiteAction(CombatAction):
    """Divine Smite (nivel 2): gasta 1 slot para añadir 2d8 radiante (3d8 a no-muertos/fiends)."""

    name: str = "Divine Smite"
    action_type: ActionType = ActionType.REACTION  # Se declara tras impactar

    def __init__(self, smite_dice: str = "2d8", **kwargs):
        super().__init__(**kwargs)
        self.smite_dice = smite_dice

    def can_use(self, ctx: CombatContext) -> bool:
        return ctx.actor is not None and getattr(ctx.actor, "spell_slots", None) is not None

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        if not actor or not hasattr(actor, "spell_slots"):
            return
        # Buscar slot más bajo disponible (empezando por 1)
        for i in range(len(actor.spell_slots.actuales)):
            if actor.spell_slots.actuales[i] > 0:
                actor.spell_slots.actuales[i] -= 1
                # El daño se aplica en attack_effects via after_dealing_hit
                break


class ChannelDivinityAction(CombatAction):
    """Canalizar Divinidad (nivel 3): acción, usa 1 uso."""

    name: str = "Channel Divinity"
    action_type: ActionType = ActionType.ACTION
    usage: Any = None

    def __init__(self, option: str = "sacred_weapon", **kwargs):
        super().__init__(**kwargs)
        self.option = option  # "sacred_weapon" | "turn_undead" | subclass option

    def execute(self, ctx: CombatContext) -> None:
        # El uso de Canalizar Divinidad se gestiona en el rasgo PaladinFeatures
        # Aquí solo marcamos que se usó la acción
        pass


class LayOnHandsAction(CombatAction):
    """Imposición de Manos (nivel 1): acción, cura PG del pool."""

    name: str = "Lay on Hands"
    action_type: ActionType = ActionType.ACTION

    def __init__(self, heal_amount: int = 5, **kwargs):
        super().__init__(**kwargs)
        self.heal_amount = heal_amount

    def execute(self, ctx: CombatContext) -> None:
        # La curación real se gestiona en el rasgo PaladinFeatures
        pass


def _has_paladin(actor: Any) -> bool:
    return any(isinstance(t, PaladinFeatures) for t in getattr(actor, "traits", None) or [])


def _paladin_trait(actor: Any) -> Any:
    for t in getattr(actor, "traits", None) or []:
        if isinstance(t, PaladinFeatures):
            return t
    return None


# Import tardío para evitar circular
from .features import PaladinFeatures