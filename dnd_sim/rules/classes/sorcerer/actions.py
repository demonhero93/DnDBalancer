"""Acciones del Hechicero (PHB 2024): Font of Magic, Metamagic."""

from __future__ import annotations

from typing import Any

from ....core.log import log_line as _log_line
from ....model.actions import ActionType, CombatAction
from ...spells.caster import SpellSlots
from ..common import _de
from .features import SorcererFeatures


class FontOfMagicAction(CombatAction):
    """Font of Magic (nivel 2): crear slot (Action) / convertir slot en puntos (Bonus Action)."""

    name = "Font of Magic"
    action_type = ActionType.ACTION  # Para crear slot; convertir es bonus action

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, SorcererFeatures)
        return rasgo is not None and rasgo.level >= 2

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None:
            return []

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return []

        slots: SpellSlots = caster.slots
        candidates = []

        # Opción 1: Crear slot (Action) - niveles 1 a max_creatable
        from ....core.classes.sorcerer import SPELL_SLOT_COST, max_creatable_slot_level

        max_slot = max_creatable_slot_level(rasgo.level)
        for slot_level in range(1, max_slot + 1):
            cost = SPELL_SLOT_COST.get(slot_level, 99)
            if rasgo.sorcery_points_current >= cost:
                # Verificar que no está en el máximo de slots para ese nivel
                max_slots = (
                    slots.maximos[slot_level - 1] if slot_level - 1 < len(slots.maximos) else 0
                )
                current = (
                    slots.actuales[slot_level - 1] if slot_level - 1 < len(slots.actuales) else 0
                )
                if current < max_slots:
                    candidates.append(
                        {
                            "type": "create_slot",
                            "slot_level": slot_level,
                            "cost": cost,
                            "action_type": ActionType.ACTION,
                        }
                    )

        # Opción 2: Convertir slot gastado en puntos (Bonus Action)
        # Solo si hay slots gastados de nivel 1+
        for i, current in enumerate(slots.actuales):
            slot_level = i + 1
            max_slots = slots.maximos[i] if i < len(slots.maximos) else 0
            if current < max_slots:
                gained = slot_level  # 1 punto por nivel
                candidates.append(
                    {
                        "type": "convert_slot",
                        "slot_level": slot_level,
                        "slot_index": i,
                        "gained": gained,
                        "action_type": ActionType.BONUS_ACTION,
                    }
                )

        return candidates

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        if candidate is None:
            return False
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None:
            return False

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return False

        slots: SpellSlots = caster.slots

        if candidate["type"] == "create_slot":
            slot_level = candidate["slot_level"]
            cost = candidate["cost"]
            if not rasgo.spend_sorcery_points(cost):
                return False
            idx = slot_level - 1
            if idx < len(slots.actuales):
                max_slots = slots.maximos[idx] if idx < len(slots.maximos) else 0
                if slots.actuales[idx] < max_slots:
                    slots.actuales[idx] += 1
                    _log_line(
                        ctx,
                        f"{actor.name} usa Font of Magic: crea slot nivel {slot_level} "
                        f"({cost} pts, restantes {rasgo.sorcery_points_current})",
                    )
                    return True

        elif candidate["type"] == "convert_slot":
            slot_level = candidate["slot_level"]
            idx = candidate["slot_index"]
            if idx < len(slots.actuales):
                max_slots = slots.maximos[idx] if idx < len(slots.maximos) else 0
                if slots.actuales[idx] < max_slots:
                    slots.actuales[idx] += 1  # Marcar como "gastado" para la conversión
                    gained = rasgo.convert_slot_to_points(slot_level)
                    # Revertir el slot (se gastó para convertir)
                    slots.actuales[idx] -= 1
                    _log_line(
                        ctx,
                        f"{actor.name} usa Font of Magic: convierte slot nivel {slot_level} "
                        f"en {gained} pts (total {rasgo.sorcery_points_current})",
                    )
                    return True

        return False


class MetamagicAction(CombatAction):
    """Metamagic (nivel 2): aplica opción de metamagia al lanzar hechizo.

    Se usa como modificador durante el lanzamiento, no como acción separada.
    Esta clase sirve para tracking y validación.
    """

    name = "Metamagic"
    action_type = ActionType.ACTION  # No se usa como acción de combate real

    def is_available(self, actor: Any, ctx: Any = None) -> bool:
        rasgo = _de(actor, SorcererFeatures)
        return rasgo is not None and rasgo.level >= 2 and len(rasgo.metamagic_known) > 0

    def generate_candidates(self, actor: Any, ctx: Any = None) -> list[dict]:
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None:
            return []

        candidates = []
        for metamagic in rasgo.metamagic_known:
            cost = METAMAGIC_COSTS.get(metamagic, 99)
            if rasgo.sorcery_points_current >= cost:
                candidates.append(
                    {
                        "metamagic": metamagic,
                        "cost": cost,
                    }
                )
        return candidates

    def execute(self, actor: Any, candidate: dict = None, ctx: Any = None, rng: Any = None) -> bool:
        """Ejecuta la metamagia (gasta puntos, retorna True si éxito).

        La lógica real de cada metamagia se aplica en el spellcasting system
        (modificando el hechizo al lanzarse). Aquí solo gastamos los puntos.
        """
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None:
            return False

        metamagic = candidate["metamagic"]
        cost = candidate["cost"]

        if not rasgo.spend_sorcery_points(cost):
            return False

        _log_line(
            ctx,
            f"{actor.name} usa Metamagic: {metamagic} ({cost} pts, "
            f"restantes {rasgo.sorcery_points_current})",
        )
        return True


# Import forward references
from ....core.classes.sorcerer import METAMAGIC_COSTS  # noqa: E402

__all__ = ["FontOfMagicAction", "MetamagicAction"]
