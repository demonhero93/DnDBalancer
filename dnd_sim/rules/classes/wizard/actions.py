"""Acciones del Mago (PHB 2024): Arcane Recovery."""

from __future__ import annotations

from typing import Any

from ....core.log import log_line as _log_line
from ....model.actions import ActionType, CombatAction
from ...spells.caster import SpellSlots


class ArcaneRecoveryAction(CombatAction):
    """Arcane Recovery (nivel 1): 1/descanso corto, recupera slots gastados.

    PHB 2024: "Once per day when you finish a Short Rest, you can choose
    expended spell slots to recover. The spell slots can have a combined
    level equal to half your wizard level rounded up, and none of the slots
    can be 6th level or higher."
    """

    name = "Arcane Recovery"
    action_type = ActionType.ACTION
    # No gasta acción, se usa en descanso corto (fuera de combate en la sim)
    # Pero la mantenemos como acción para consistencia y logging.

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        """Disponible si no se ha usado y hay slots gastados recuperables."""
        from ..wizard.features import _rasgo

        trait = _rasgo(actor)
        if trait is None:
            return False
        if trait.arcane_recovery_used:
            return False
        # Verificar que hay slots gastados de nivel ≤ 6
        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return False
        slots: SpellSlots = caster.slots
        max_slot_level = min(6, (trait.level + 1) // 2)  # arcane_recovery_max_slot_level
        for i, current in enumerate(slots.actuales):
            slot_level = i + 1
            if slot_level > max_slot_level:
                break
            max_slots = slots.maximos[i] if i < len(slots.maximos) else 0
            if current < max_slots:
                return True
        return False

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        """Genera candidatos de qué slots recuperar (greedy: nivel más alto primero)."""
        from ..wizard.features import _rasgo

        trait = _rasgo(actor)
        if trait is None or trait.arcane_recovery_used:
            return []

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return []

        slots: SpellSlots = caster.slots
        max_slot_level = min(6, (trait.level + 1) // 2)
        max_total_level = (trait.level + 1) // 2  # arcane_recovery_slots_max

        candidates = []
        # Recopilar slots gastados elegibles (nivel más alto primero)
        for i in range(len(slots.actuales) - 1, -1, -1):
            slot_level = i + 1
            if slot_level > max_slot_level:
                continue
            max_slots = slots.maximos[i] if i < len(slots.maximos) else 0
            current = slots.actuales[i]
            if current < max_slots:
                candidates.append(
                    {
                        "slot_level": slot_level,
                        "slot_index": i,
                        "missing": max_slots - current,
                    }
                )

        if not candidates:
            return []

        # Estrategia greedy: recuperar slots de mayor nivel primero hasta llenar max_total_level
        selected = []
        total_level = 0
        for cand in candidates:
            lvl = cand["slot_level"]
            can_take = min(cand["missing"], (max_total_level - total_level) // lvl)
            if can_take > 0:
                selected.append(
                    {"slot_level": lvl, "slot_index": cand["slot_index"], "count": can_take}
                )
                total_level += lvl * can_take
            if total_level >= max_total_level:
                break

        if not selected:
            return []

        return [
            {
                "name": "Arcane Recovery",
                "slots_to_recover": selected,
                "total_level": total_level,
            }
        ]

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        """Ejecuta la recuperación de slots."""
        if candidate is None:
            return False
        from ..wizard.features import _rasgo

        trait = _rasgo(actor)
        if trait is None:
            return False

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return False

        slots: SpellSlots = caster.slots
        selected = candidate.get("slots_to_recover", [])
        total_recovered = 0

        for sel in selected:
            idx = sel["slot_index"]
            count = sel["count"]
            sel["slot_level"]
            max_slots = slots.maximos[idx] if idx < len(slots.maximos) else 0
            actual_recover = min(count, max_slots - slots.actuales[idx])
            if actual_recover > 0:
                slots.actuales[idx] += actual_recover
                total_recovered += actual_recover

        if total_recovered > 0:
            trait.arcane_recovery_used = True
            _log_line(
                ctx,
                f"{actor.name} usa Arcane Recovery: recupera {total_recovered} slots "
                f"(nivel total {candidate.get('total_level', 0)})",
            )
            return True
        return False


__all__ = ["ArcaneRecoveryAction"]
