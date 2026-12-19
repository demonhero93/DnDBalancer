"""Acciones del Ranger (PHB 2024)."""

from __future__ import annotations

from typing import Any

from ....core.randomness import pick
from ....model.actions import CombatAction, ActionType, AttackAction
from ....model.combatant import CombatContext


class HuntersMarkAction(CombatAction):
    """Marca del Cazador (nivel 2): acción bonus, 1d6 daño extra al objetivo."""

    name: str = "Hunter's Mark"
    action_type: ActionType = ActionType.BONUS_ACTION


class ChannelNatureAction(CombatAction):
    """Canalizar Naturaleza (nivel 3): acción, usa 1 uso."""

    name: str = "Channel Nature"
    action_type: ActionType = ActionType.ACTION


def _has_ranger(actor: Any) -> bool:
    return any(isinstance(t, RangerFeatures) for t in getattr(actor, "traits", None) or [])


def _ranger_trait(actor: Any) -> Any:
    for t in getattr(actor, "traits", None) or []:
        if isinstance(t, RangerFeatures):
            return t
    return None


# Import tardío para evitar circular
from .features import RangerFeatures