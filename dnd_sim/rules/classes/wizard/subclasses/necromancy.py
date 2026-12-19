"""Subclase Necromancy School (Escuela de Nigromancia) - PHB 2024.

Rasgos por nivel:
- **Grim Harvest** (2): Al matar con hechizo, recupera PG = 2×nivel slot (3× si nigromancia).
  1/turno, no funciona en no-muertos/constructos.
- **Undead Thralls** (6): Animate Dead crea 1 esqueleto/zombie extra, +PG/daño.
- **Inured to Undeath** (10): Resistencia a necrótico, PG máx no reducido.
- **Command Undead** (14): Acción, no-muerto 60 ft Sab save o controlado 24h.
  No-muertos creados por mago fallan automáticamente.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.classes import NECROMANCY_SCHOOL_SPELLS
from ....spells import hechizo_soportado
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class NecromancyFeatures(Trait):
    """Rasgos de la Escuela de Nigromancia."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Grim Harvest (nivel 2): usado este turno
    grim_harvest_used_this_turn: bool = False

    # Command Undead (nivel 14): controlado
    commanded_undead: list[Any] = field(default_factory=list)

    def reset(self) -> None:
        """Nuevo combate: reinicia flags por turno."""
        self.grim_harvest_used_this_turn = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        if actor is self.owner:
            self.grim_harvest_used_this_turn = False

    def on_creature_died(self, dead: Any, killer: Any, spell: Any, ctx: Any = None, rng: Any = None) -> None:
        """Grim Harvest (nivel 2): al matar con hechizo, recuperar PG."""
        if self.level < 2:
            return
        if killer is not self.owner:
            return
        if self.grim_harvest_used_this_turn:
            return
        if spell is None:
            return

        # No funciona en no-muertos/constructos
        creature_type = getattr(dead, "creature_type", "").lower()
        if creature_type in ("undead", "construct"):
            return

        spell_level = getattr(spell, "level", 0) or 0
        if spell_level == 0:
            return  # Trucos no cuentan

        school = getattr(spell, "school", None)
        is_necromancy = school and getattr(school, "index", "").lower() == "necromancy"

        heal = (3 if is_necromancy else 2) * spell_level
        actual_heal = min(heal, self.owner.max_hp - self.owner.hp) if hasattr(self.owner, "max_hp") else heal
        if actual_heal > 0:
            self.owner.hp += actual_heal
            self.grim_harvest_used_this_turn = True
            _log_line(ctx, f"{self.owner.name} Grim Harvest: recupera {actual_heal} PG "
                           f"({3 if is_necromancy else 2}×{spell_level})")

    def undead_thralls_bonus(self, undead: Any) -> dict:
        """Undead Thralls (nivel 6): +PG y +daño a no-muertos creados."""
        if self.level < 6:
            return {}
        return {
            "hp_bonus": self.owner.level if hasattr(self.owner, "level") else 0,
            "damage_bonus": self.owner.abilities.mod("int") if hasattr(self.owner, "abilities") else 0,
        }

    def inured_to_undeath(self) -> bool:
        """Inured to Undeath (nivel 10): resistencia a necrótico."""
        return self.level >= 10

    def can_command_undead(self, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Command Undead (nivel 14): controlar no-muerto."""
        if self.level < 14:
            return False
        if rng is None:
            return False
        creature_type = getattr(target, "creature_type", "").lower()
        if creature_type != "undead":
            return False
        return True

    def apply_command_undead(self, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica Command Undead: no-muerto controlado 24h (1440 rondas)."""
        if not self.can_command_undead(target, ctx, rng):
            return False

        from ....core.checks import saving_throw
        dc = self.owner.spell_save_dc if hasattr(self.owner, "spell_save_dc") else 15

        # No-muertos creados por el mago fallan automáticamente
        created_by_owner = getattr(target, "created_by", None) == self.owner
        if created_by_owner:
            success = False
        else:
            result = saving_throw(target, "wis", dc, source=self.owner, ctx=ctx, rng=rng)
            success = result.success

        if not success:
            # Controlar por 24h = 1440 rondas
            from ....core.conditions import Condition, apply_condition
            cond = Condition(
                type="charmed",  # Usamos charmed como proxy para "controlado"
                duration_rounds=1440,
                source=self.owner,
            )
            apply_condition(target, cond, ctx=ctx, rng=rng)
            self.commanded_undead.append(target)
            _log_line(ctx, f"{target.name} falla Sab save vs Command Undead: controlado 24h")
            return True
        return False


def apply_necromancy(pj, level=None, lista=None) -> NecromancyFeatures:
    """Aplica la subclase Escuela de Nigromancia al PJ."""
    from . import NecromancyFeatures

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
        raise ValueError("apply_necromancy requiere WizardFeatures base")

    domain = NecromancyFeatures(name="Escuela de Nigromancia", level=lvl)
    domain.owner = pj

    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "necromancy")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["NecromancyFeatures", "apply_necromancy"]