"""Subclase Enchantment School (Escuela de Encantamiento) - PHB 2024.

Rasgos por nivel:
- **Hypnotic Gaze** (2): Acción, criatura a 5 ft → Sab save CD hechizo o
  encantada (incapaz, velocidad 0) hasta fin de siguiente turno. 1/turno.
- **Instinctive Charm** (6): Reacción al ser atacado → atacante Sab save
  o debe atacar a otro (aleatorio). 1/descanso largo.
- **Split Enchantment** (10): Al lanzar encantamiento nivel 1+ objetivo
  único, puede afectar a 2º criatura a 30 ft.
- **Alter Memories** (14): Al lanzar encantamiento, objetivo falla Sab save
  → puede modificar 10 min de memoria. 1/descanso largo.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.classes import ENCHANTMENT_SCHOOL_SPELLS
from ....spells import hechizo_soportado
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class EnchantmentFeatures(Trait):
    """Rasgos de la Escuela de Encantamiento."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Hypnotic Gaze (nivel 2): usado este turno
    hypnotic_gaze_used_this_turn: bool = False

    # Instinctive Charm (nivel 6): 1/descanso largo
    instinctive_charm_used: bool = False

    # Alter Memories (nivel 14): 1/descanso largo
    alter_memories_used: bool = False

    def reset(self) -> None:
        """Nuevo combate: recarga Instinctive Charm y Alter Memories (descanso largo)."""
        self.hypnotic_gaze_used_this_turn = False
        self.instinctive_charm_used = False
        self.alter_memories_used = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        if actor is self.owner:
            self.hypnotic_gaze_used_this_turn = False

    def can_hypnotic_gaze(self, attacker: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede usar Hypnotic Gaze."""
        if self.level < 2:
            return False
        if self.hypnotic_gaze_used_this_turn:
            return False
        if attacker is not self.owner:
            return False
        if rng is None:
            return False
        return True

    def apply_hypnotic_gaze(self, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica Hypnotic Gaze: objetivo hace Sab save o encantado."""
        if not self.can_hypnotic_gaze(self.owner, ctx, rng):
            return False

        from ....core.checks import saving_throw
        from ....core.enums import DamageType

        dc = self.owner.spell_save_dc if hasattr(self.owner, "spell_save_dc") else 15
        result = saving_throw(target, "wis", dc, source=self.owner, ctx=ctx, rng=rng)

        if not result.success:
            from ....core.conditions import Condition, apply_condition
            cond = Condition(
                type="charmed",
                duration_rounds=1,  # hasta fin de siguiente turno
                source=self.owner,
            )
            apply_condition(target, cond, ctx=ctx, rng=rng)
            self.hypnotic_gaze_used_this_turn = True
            _log_line(ctx, f"{target.name} falla Sab save vs Hypnotic Gaze: encantado 1 ronda")
            return True
        return False

    def can_instinctive_charm(self, attacker: Any, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Instinctive Charm (nivel 6): reacción al ser atacado."""
        if self.level < 6:
            return False
        if self.instinctive_charm_used:
            return False
        if target is not self.owner:
            return False
        if attacker is self.owner:
            return False
        if rng is None:
            return False
        return True

    def apply_instinctive_charm(self, attacker: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica Instinctive Charm: atacante debe atacar a otro."""
        if not self.can_instinctive_charm(attacker, self.owner, ctx, rng):
            return False

        from ....core.checks import saving_throw
        dc = self.owner.spell_save_dc if hasattr(self.owner, "spell_save_dc") else 15
        result = saving_throw(attacker, "wis", dc, source=self.owner, ctx=ctx, rng=rng)

        if not result.success:
            self.instinctive_charm_used = True
            _log_line(ctx, f"{attacker.name} falla Sab save vs Instinctive Charm: debe atacar a otro")
            # El motor debe redirigir el ataque a otro objetivo válido
            return True
        return False

    def can_split_enchantment(self, spell: Any) -> bool:
        """Split Enchantment (nivel 10): encanto nivel 1+ objetivo único."""
        if self.level < 10:
            return False
        spell_level = getattr(spell, "level", 0) or 0
        if spell_level < 1:
            return False
        school = getattr(spell, "school", None)
        if school and getattr(school, "index", "").lower() != "enchantment":
            return False
        # Verificar objetivo único (heurística: no es área)
        return True

    def can_alter_memories(self, spell: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Alter Memories (nivel 14): 1/descanso largo tras encantar."""
        if self.level < 14:
            return False
        if self.alter_memories_used:
            return False
        school = getattr(spell, "school", None)
        if school and getattr(school, "index", "").lower() != "enchantment":
            return False
        if rng is None:
            return False
        return True


def apply_enchantment(pj, level=None, lista=None) -> EnchantmentFeatures:
    """Aplica la subclase Escuela de Encantamiento al PJ."""
    from . import EnchantmentFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    if lvl < 2:
        return None

    base_trait = None
    for trait in getattr(pj, "traits", None) or []:
        if isinstance(trait, WizardFeatures):
            base_trait = trait
            break

    if base_trait is None:
        raise ValueError("apply_enchantment requiere WizardFeatures base")

    domain = EnchantmentFeatures(name="Escuela de Encantamiento", level=lvl)
    domain.owner = pj

    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "enchantment")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["EnchantmentFeatures", "apply_enchantment"]