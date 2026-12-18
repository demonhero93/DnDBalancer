"""Clockwork Soul (Alma Maquinaria) - TCE / PHB 2024 adaptado.

Rasgos:
- Nivel 1: Restore Balance: Anula advantage/disadvantage (PB uses/long rest)
- Nivel 1: Trance of Order: 1 min, attack/check/save = 10 si ≤10 (1/long rest)
- Nivel 6: Bastion of Law: Crea ward 1d8+level temp HP (PB uses)
- Nivel 14: Clockwork Cavalcade: Espíritus 30ft, cura/fix/end conditions (1/long rest)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes.sorcerer import CLOCKWORK_SOUL_SPELLS
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....traits.base import Trait
from ...common import _de
from ..features import SorcererFeatures, _añadir_hechizos_origen


@dataclass
class ClockworkSoulFeatures(Trait):
    """Rasgos del Clockwork Soul."""

    level: int = 3
    # Restore Balance (nivel 1)
    restore_balance: bool = True
    restore_balance_uses: int = 0
    restore_balance_max: int = 0
    # Trance of Order (nivel 1)
    trance_of_order: bool = True
    trance_of_order_used: bool = False
    trance_of_order_active: bool = False
    trance_of_order_ends: int = 0
    # Bastion of Law (nivel 6)
    bastion_of_law: bool = False
    bastion_of_law_uses: int = 0
    bastion_of_law_max: int = 0
    # Clockwork Cavalcade (nivel 14)
    clockwork_cavalcade: bool = False
    clockwork_cavalcade_used: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: resetea Trance of Order."""
        self.trance_of_order_active = False
        self.trance_of_order_ends = 0

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga usos en descanso largo."""
        if actor is not self.owner:
            return
        from dnd_sim.core.shared import proficiency_bonus

        pb = proficiency_bonus(self.level)
        self.restore_balance_uses = pb
        self.restore_balance_max = pb
        self.bastion_of_law_uses = pb
        self.bastion_of_law_max = pb
        self.trance_of_order_used = False
        self.clockwork_cavalcade_used = False
        _log_line(ctx, f"{self.owner.name} recupera usos Clockwork Soul (descanso largo)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Trance of Order."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.trance_of_order_active and round_num >= self.trance_of_order_ends:
            self.trance_of_order_active = False
            self.trance_of_order_ends = 0
            _log_line(ctx, f"{self.owner.name} termina Trance of Order")

    # --- Restore Balance ---
    def use_restore_balance(self, actor: Any, ctx: Any) -> bool:
        """Anula advantage/disadvantage en 1 tirada (reacción)."""
        if not self.restore_balance or self.restore_balance_uses <= 0:
            return False
        self.restore_balance_uses -= 1
        _log_line(
            ctx,
            f"{actor.name} usa Restore Balance: anula adv/desadv (usos {self.restore_balance_uses}/{self.restore_balance_max})",  # noqa: E501
        )
        return True

    # --- Trance of Order ---
    def activate_trance_of_order(self, actor: Any, ctx: Any) -> bool:
        """1 min: attack/check/save = 10 si ≤10 (1/long rest)."""
        if not self.trance_of_order or self.trance_of_order_used:
            return False
        self.trance_of_order_used = True
        round_num = getattr(ctx, "round", 0)
        self.trance_of_order_active = True
        self.trance_of_order_ends = round_num + 10  # 1 min
        _log_line(ctx, f"{actor.name} activa Trance of Order: tiradas = 10 si ≤10 (1 min)")
        return True

    def trance_of_order_modify_roll(self, roll: int) -> int:
        """Si Trance of Order activo y roll ≤10, se convierte en 10."""
        if self.trance_of_order_active and roll <= 10:
            return 10
        return roll

    # --- Bastion of Law (nivel 6) ---
    def create_bastion_ward(self, actor: Any, target: Any, ctx: Any, rng: Any) -> int:
        """Crea ward: 1d8 + level temp HP (PB uses)."""
        if not self.bastion_of_law or self.bastion_of_law_uses <= 0:
            return 0
        self.bastion_of_law_uses -= 1
        ward = roll_dice("1d8", rng) + self.level
        # Aplicar temp HP al target
        if not hasattr(target, "temp_hp"):
            target.temp_hp = 0
        target.temp_hp = max(getattr(target, "temp_hp", 0), ward)
        _log_line(
            ctx,
            f"{actor.name} crea Bastion of Law en {target.name}: {ward} PG temporales (usos {self.bastion_of_law_uses}/{self.bastion_of_law_max})",  # noqa: E501
        )
        return ward

    # --- Clockwork Cavalcade (nivel 14) ---
    def activate_clockwork_cavalcade(self, actor: Any, ctx: Any, rng: Any) -> dict:
        """Espíritus 30ft: cura 2d8+level, ends conditions, repara objetos (1/long rest)."""
        if not self.clockwork_cavalcade or self.clockwork_cavalcade_used:
            return {"heal": 0, "conditions": [], "repaired": False}
        self.clockwork_cavalcade_used = True
        heal = roll_dice("2d8", rng) + self.level
        _log_line(
            ctx, f"{actor.name} activa Clockwork Cavalcade: cura {heal} 30ft, ends conditions"
        )
        return {"heal": heal, "conditions": ["all"], "repaired": True}


def _rasgo(actor: Any) -> ClockworkSoulFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, ClockworkSoulFeatures):
            return trait
    return None


def apply_clockwork_soul(pj, level=None, rng=None, origin_spells=()) -> ClockworkSoulFeatures:
    """Aplica Clockwork Soul al PJ (requiere nivel >= 3)."""
    from .....core.shared import proficiency_bonus

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Clockwork Soul requiere SorcererFeatures base.")

    trait = ClockworkSoulFeatures(name="Alma Maquinaria", level=lvl)
    trait.owner = pj
    trait.restore_balance = True
    trait.trance_of_order = True
    trait.bastion_of_law = lvl >= 6
    trait.clockwork_cavalcade = lvl >= 14

    # Inicializar usos
    pb = proficiency_bonus(lvl)
    trait.restore_balance_uses = pb
    trait.restore_balance_max = pb
    trait.bastion_of_law_uses = pb
    trait.bastion_of_law_max = pb

    # Hechizos de origen siempre preparados
    clockwork_spells = []
    for spell_level, spells in CLOCKWORK_SOUL_SPELLS.items():
        if spell_level <= lvl:
            clockwork_spells.extend(spells)
    trait.bonus_spells = list(set(clockwork_spells))

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list

        spell_list = load_class_spell_list("sorcerer")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, trait.bonus_spells)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["ClockworkSoulFeatures", "apply_clockwork_soul"]
