"""Acciones de la clase Druida (PHB 2024)."""

from __future__ import annotations

from typing import Any

from dnd_sim.core.randomness import pick
from dnd_sim.model.actions import ActionType, CombatAction, CombatContext
from dnd_sim.rules.traits.base import Trait


class WildShapeAction(CombatAction):
    """Wild Shape: acción Bonus para asumir Forma Salvaje."""

    name = "Wild Shape"
    type = ActionType.BONUS_ACTION
    usage = None  # se gestiona manualmente en el trait

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        trait = self._get_trait(actor)
        if trait is None:
            return False
        return trait.can_wild_shape(ctx.rng)

    def _get_trait(self, actor: Any) -> Trait | None:
        for t in getattr(actor, "traits", None) or ():
            if isinstance(
                t,
                __import__(
                    "dnd_sim.rules.classes.druid.features", fromlist=["DruidFeatures"]
                ).DruidFeatures,
            ):
                return t
        return None

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        trait = self._get_trait(actor)
        if trait is None:
            return

        # Elegir forma válida según nivel
        from ....core.classes.druid import (
            WILD_SHAPE_FLY_FORMS,
            WILD_SHAPE_FORMS_BY_CR,
            WILD_SHAPE_SWIM_FORMS,
            wild_shape_max_cr,
            wild_shape_swim_fly,
        )

        max_cr = wild_shape_max_cr(trait.level)
        can_swim, can_fly = wild_shape_swim_fly(trait.level)

        # Construir lista de formas válidas (CR <= max_cr, nado/vuelo permitidos)
        valid_forms = []
        for cr, forms in WILD_SHAPE_FORMS_BY_CR.items():
            if cr <= max_cr:
                for form in forms:
                    if form in WILD_SHAPE_SWIM_FORMS and not can_swim:
                        continue
                    if form in WILD_SHAPE_FLY_FORMS and not can_fly:
                        continue
                    valid_forms.append(form)

        if not valid_forms:
            return

        # Pick aleatorio (en juego real sería elección del jugador)
        form = pick(ctx.rng, valid_forms)
        trait.assume_wild_shape(form, ctx.rng, ctx)


class WildCompanionAction(CombatAction):
    """Wild Companion: acción Mágica para invocar familiar (gasta uso Wild Shape)."""

    name = "Wild Companion"
    type = ActionType.ACTION
    usage = None  # gasta 1 uso de Wild Shape (se gestiona manualmente en el trait)

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        trait = self._get_trait(actor)
        if trait is None:
            return False
        return trait.can_wild_companion(ctx.rng)

    def _get_trait(self, actor: Any) -> Trait | None:
        for t in getattr(actor, "traits", None) or ():
            if isinstance(
                t,
                __import__(
                    "dnd_sim.rules.classes.druid.features", fromlist=["DruidFeatures"]
                ).DruidFeatures,
            ):
                return t
        return None

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        trait = self._get_trait(actor)
        if trait is None:
            return
        trait.summon_wild_companion(ctx.rng)


class RevertWildShapeAction(CombatAction):
    """Revert Wild Shape: acción Bonus para volver a forma normal."""

    name = "Revert Wild Shape"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        trait = self._get_trait(actor)
        if trait is None:
            return False
        return trait.wild_shape_active

    def _get_trait(self, actor: Any) -> Trait | None:
        for t in getattr(actor, "traits", None) or ():
            if isinstance(
                t,
                __import__(
                    "dnd_sim.rules.classes.druid.features", fromlist=["DruidFeatures"]
                ).DruidFeatures,
            ):
                return t
        return None

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        trait = self._get_trait(actor)
        if trait is None:
            return
        trait.revert_wild_shape(ctx)


__all__ = ["WildShapeAction", "WildCompanionAction", "RevertWildShapeAction"]
