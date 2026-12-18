"""Acciones del Brujo (PHB 2024): Pact Magic, Eldritch Master, etc."""

from __future__ import annotations

from typing import Any

from ....core.log import log_line as _log_line
from ....model.actions import ActionType, CombatAction
from ...spells.caster import SpellSlots
from .features import WarlockFeatures, _rasgo


class PactMagicAction(CombatAction):
    """Pact Magic: gestionar espacios de Pact Magic (no acción de combate real).

    En PHB 2024, los espacios de Pact Magic se recuperan en descanso corto.
    Esta acción existe para consistencia con otras clases y logging.
    """

    name = "Pact Magic"
    action_type = ActionType.ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _rasgo(actor)
        return rasgo is not None and rasgo.level >= 1

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        rasgo = _rasgo(actor)
        if rasgo is None:
            return []

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return []

        slots: SpellSlots = caster.slots
        # Verificar si hay espacios gastados
        for _i, (current, max_slots) in enumerate(zip(slots.actuales, slots.maximos, strict=False)):
            if current < max_slots:
                return [
                    {
                        "name": "Pact Magic Recovery",
                        "description": "Espacios recuperados en descanso corto (automático)",
                    }
                ]
        return []

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        # La recuperación es automática en on_short_rest
        return True


class EldritchMasterAction(CombatAction):
    """Eldritch Master (nivel 18): recuperar todos los espacios de Pact Magic 1/descanso largo."""

    name = "Eldritch Master"
    action_type = ActionType.ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _rasgo(actor)
        if rasgo is None:
            return False
        return rasgo.can_use_eldritch_master()

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        rasgo = _rasgo(actor)
        if rasgo is None or not rasgo.can_use_eldritch_master():
            return []

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return []

        slots: SpellSlots = caster.slots
        # Verificar si hay espacios gastados
        for _i, (current, max_slots) in enumerate(zip(slots.actuales, slots.maximos, strict=False)):
            if current < max_slots:
                return [
                    {
                        "name": "Eldritch Master",
                        "description": "Recupera todos los espacios de Pact Magic",
                    }
                ]
        return []

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        rasgo = _rasgo(actor)
        if rasgo is None or not rasgo.use_eldritch_master():
            return False

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return False

        slots: SpellSlots = caster.slots
        slots.actuales = list(slots.maximos)

        _log_line(
            ctx, f"{actor.name} usa Eldritch Master: recupera todos los espacios de Pact Magic"
        )
        return True


class MysticArcanumAction(CombatAction):
    """Mystic Arcanum: lanzar un hechizo de arcanum 1/descanso largo sin gastar slot."""

    name = "Mystic Arcanum"
    action_type = ActionType.ACTION
    usage = None
    es_accion_magia = True

    def __init__(self, spell_index: str, spell_name: str):
        self.spell_index = spell_index
        self.name = f"Mystic Arcanum: {spell_name}"
        self.spell_name = spell_name

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _rasgo(actor)
        if rasgo is None:
            return False
        return rasgo.can_use_mystic_arcanum(self.spell_index)

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        rasgo = _rasgo(actor)
        if rasgo is None or not rasgo.can_use_mystic_arcanum(self.spell_index):
            return []

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return []

        spell = None
        for s in caster.preparados:
            if getattr(s, "index", "") == self.spell_index:
                spell = s
                break

        if spell is None:
            return []

        return [
            {
                "name": f"Mystic Arcanum: {self.spell_name}",
                "spell_index": self.spell_index,
                "spell": spell,
            }
        ]

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        rasgo = _rasgo(actor)
        if rasgo is None or not rasgo.use_mystic_arcanum(self.spell_index):
            return False

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return False

        spell = candidate.get("spell") if candidate else None
        if spell is None:
            return False

        # Lanzar sin gastar espacio
        from ...spells.caster import spell_action

        interno = spell_action(spell, caster.sc, slot_level=spell.level)
        if interno is None:
            return False

        # Marcar como acción de magia para regla R5
        interno.action_type = ActionType.ACTION
        interno.es_accion_magia = True
        interno.execute(ctx)
        _log_line(ctx, f"{actor.name} usa Mystic Arcanum: {self.spell_name} (sin gastar slot)")
        return True


def build_pact_magic_actions(rasgo: WarlockFeatures, caster: Any) -> list[Any]:
    """Construye las acciones de Mystic Arcanum para el PJ."""
    acciones = []
    for idx in rasgo.arcanum_spell_indices:
        # Buscar el hechizo
        spell = None
        for s in caster.preparados:
            if getattr(s, "index", "") == idx:
                spell = s
                break
        if spell:
            acciones.append(MysticArcanumAction(idx, spell.name))
    # Eldritch Master
    if rasgo.level >= 18:
        acciones.append(EldritchMasterAction())
    return acciones


class PactBoonAction(CombatAction):
    """Pact Boon actions: Chain familiar, Blade weapon, Tome rituals."""

    name = "Pact Boon"
    action_type = ActionType.ACTION

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _rasgo(actor)
        return rasgo is not None and rasgo.level >= 3 and bool(rasgo.pact_boon)

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        rasgo = _rasgo(actor)
        if rasgo is None or not rasgo.pact_boon:
            return []

        candidates = []
        if rasgo.pact_boon == "chain" and rasgo.familiar:
            candidates.append(
                {
                    "name": "Pact of the Chain: Familiar",
                    "type": "familiar",
                }
            )
        elif rasgo.pact_boon == "blade":
            candidates.append(
                {
                    "name": "Pact of the Blade: Manifest Weapon",
                    "type": "weapon",
                }
            )
        elif rasgo.pact_boon == "tome":
            candidates.append(
                {
                    "name": "Pact of the Tome: Rituals",
                    "type": "ritual",
                }
            )
        return candidates

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        # En PHB, estos son efectos pasivos o se usan fuera de combate
        # En simulación, se modelan como datos en el rasgo
        return True


__all__ = [
    "PactMagicAction",
    "EldritchMasterAction",
    "MysticArcanumAction",
    "build_pact_magic_actions",
    "PactBoonAction",
]
