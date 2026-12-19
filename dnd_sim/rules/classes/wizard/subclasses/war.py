"""Subclase War Magic (Magia de Guerra) - XGE p59.

Rasgos por nivel (XGE):
- **Arcane Deflection** (2): Reaccion, +2 AC vs ataque O +4 a save.
  Penalty: no spells (solo cantrips) hasta fin next turn (Condition 1 ronda).
- **Tactical Wit** (2): Bonus a initiative = INT mod.
- **Power Surge** (6): Pool = INT mod (min 1), reset 1 en LR.
  Gana 1: counterspell/dispel exitoso. Gana 1: short rest con 0.
  Gasto: 1/turno al danar con spell wizard -> +force damage = half wizard level.
- **Durable Magic** (10): Concentrando -> +2 AC y +2 a todos los saves.
- **Deflecting Shroud** (14): Al usar Arcane Deflection, hasta 3 criaturas 60 ft ->
  force damage = half wizard level.

Version XGE (PHB 2024 no tiene War Magic).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Set

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.classes import ABJURATION_SCHOOL_SPELLS  # reuso tabla generica
from ....spells import hechizo_soportado
from ....spells.caster import SpellSlots
from ....traits.base import Trait
from ....conditions import Condition, ConditionInstance, ConditionTracker, apply_condition
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


# --- Condition para penalty de Arcane Deflection ---

class ArcaneDeflectionPenaltyCondition(ConditionInstance):
    """Penalty: no puede castear spells (solo cantrips) hasta fin de next turn."""

    def __init__(self, source: Any):
        super().__init__(
            condition="arcane_deflection_penalty",
            source=source,
            remaining_rounds=1,  # 1 ronda = hasta fin de next turn
            magical=True,
        )


@dataclass
class WarMagicFeatures(Trait):
    """Rasgos de la subclase War Magic (XGE)."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Arcane Deflection (nivel 2)
    arcane_deflection_used_this_turn: bool = False

    # Tactical Wit (nivel 2): bonus a initiative = INT mod
    tactical_wit_bonus: int = 0

    # Power Surge (nivel 6)
    power_surges_max: int = 0
    power_surges_current: int = 0
    power_surge_used_this_turn: bool = False

    # Durable Magic (nivel 10): buff condicional (trackeado via hooks)

    # Deflecting Shroud (nivel 14): se activa al usar Arcane Deflection

    def reset(self) -> None:
        """Nuevo combate: limpia flags por turno."""
        self.arcane_deflection_used_this_turn = False
        self.power_surge_used_this_turn = False

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Long rest: reset power surges to 1."""
        if actor is not self.owner:
            return
        self.power_surges_current = 1
        _log_line(ctx, f"{actor.name} Power Surge: reset a 1 (long rest)")

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Short rest: si 0 surges, gana 1."""
        if actor is not self.owner:
            return
        if self.power_surges_current == 0:
            self.power_surges_current = 1
            _log_line(ctx, f"{actor.name} Power Surge: gana 1 (short rest con 0)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        if actor is self.owner:
            self.arcane_deflection_used_this_turn = False
            self.power_surge_used_this_turn = False

    def get_initiative_bonus(self) -> int:
        """Tactical Wit: bonus a initiative = INT mod."""
        return self.tactical_wit_bonus

    # --- Arcane Deflection (nivel 2) ---

    def can_arcane_deflection(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede usar Arcane Deflection (reaction)."""
        if self.level < 2:
            return False
        if self.arcane_deflection_used_this_turn:
            return False
        if actor is not self.owner:
            return False
        # rng es opcional para validación básica
        return True

    def use_arcane_deflection(self, actor: Any, deflection_type: str, ctx: Any = None, rng: Any = None) -> bool:
        """
        Usa Arcane Deflection.
        deflection_type: "ac" (+2 AC vs ataque) o "save" (+4 a save).
        Aplica penalty: no spells (solo cantrips) hasta fin next turn.
        """
        if not self.can_arcane_deflection(actor, ctx, rng):
            return False

        self.arcane_deflection_used_this_turn = True

        # Aplicar penalty condition (1 ronda = hasta fin next turn)
        penalty = ArcaneDeflectionPenaltyCondition(source=actor)
        actor.conditions.add(penalty)

        _log_line(ctx, f"{actor.name} Arcane Deflection: +{'2 AC' if deflection_type == 'ac' else '4 save'}, "
                       f"penalty: solo cantrips hasta fin next turn")

        # Deflecting Shroud (nivel 14): damage a hasta 3 criaturas 60 ft
        if self.level >= 14:
            self.apply_deflecting_shroud(actor, ctx, rng)

        return True

    def apply_deflecting_shroud(self, actor: Any, ctx: Any = None, rng: Any = None) -> None:
        """Deflecting Shroud: hasta 3 criaturas 60 ft -> force damage = half wizard level."""
        if self.level < 14:
            return

        damage = max(1, self.level // 2)
        _log_line(ctx, f"{actor.name} Deflecting Shroud: {damage} force damage a hasta 3 criaturas 60 ft")
        # Sin posiciones -> asumir 3 enemigos validos
        if hasattr(ctx, "deflecting_shroud_targets"):
            ctx.deflecting_shroud_targets = min(3, len(ctx.deflecting_shroud_targets or []))
            ctx.deflecting_shroud_damage = damage
            ctx.deflecting_shroud_damage_type = "force"

    def is_arcane_deflection_penalty_active(self, actor: Any) -> bool:
        """Verifica si penalty esta activa (para bloquear spells > cantrip)."""
        return ConditionTracker.has_condition(actor, "arcane_deflection_penalty")

    # --- Power Surge (nivel 6) ---

    def gain_power_surge(self, actor: Any, ctx: Any = None, reason: str = "") -> None:
        """Gana 1 power surge (hasta max)."""
        if self.power_surges_current < self.power_surges_max:
            self.power_surges_current += 1
            _log_line(ctx, f"{actor.name} Power Surge: +1 ({reason}) "
                           f"({self.power_surges_current}/{self.power_surges_max})")

    def can_spend_power_surge(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede gastar power surge (1/turno, al danar con spell wizard)."""
        if self.level < 6:
            return False
        if self.power_surge_used_this_turn:
            return False
        if self.power_surges_current <= 0:
            return False
        if actor is not self.owner:
            return False
        # rng es opcional para validación básica
        return True

    def spend_power_surge(self, actor: Any, ctx: Any = None, rng: Any = None) -> int:
        """Gasta 1 power surge -> retorna extra force damage = half wizard level."""
        if not self.can_spend_power_surge(actor, ctx, rng):
            return 0

        self.power_surges_current -= 1
        self.power_surge_used_this_turn = True
        extra_damage = max(1, self.level // 2)
        _log_line(ctx, f"{actor.name} Power Surge: gasta 1, +{extra_damage} force damage "
                       f"({self.power_surges_current}/{self.power_surges_max} restantes)")
        return extra_damage

    def on_counterspell_success(self, actor: Any, ctx: Any = None) -> None:
        """Hook: counterspell/dispel exitoso -> gana 1 power surge."""
        if self.level >= 6 and actor is self.owner:
            self.gain_power_surge(actor, ctx, "counterspell/dispel exitoso")

    def on_dispel_success(self, actor: Any, ctx: Any = None) -> None:
        """Hook: dispel magic exitoso -> gana 1 power surge."""
        self.on_counterspell_success(actor, ctx)

    # --- Durable Magic (nivel 10) ---

    def _is_concentrating(self) -> bool:
        """Verifica si el owner está concentrando en un hechizo."""
        if self.level < 10:
            return False
        return self.owner.conditions.has(Condition.CONCENTRATION)

    def get_durable_magic_ac_bonus(self) -> int:
        """Durable Magic: +2 AC mientras concentra."""
        return 2 if self._is_concentrating() else 0

    def get_durable_magic_save_bonus(self) -> int:
        """Durable Magic: +2 a todos los saves mientras concentra."""
        return 2 if self._is_concentrating() else 0

    def grant_ac_modifiers(self, mods: Any, target: Any, ctx: Any = None) -> None:
        """Hook: Durable Magic +2 AC, Arcane Deflection penalty no afecta AC."""
        if target is not self.owner:
            return

        # Durable Magic
        bonus = self.get_durable_magic_ac_bonus()
        if bonus > 0:
            mods.ac_bonus = getattr(mods, "ac_bonus", 0) + bonus

    def grant_save_advantage(self, target: Any, save_type: str, ctx: Any = None) -> bool:
        """Hook: Durable Magic no da advantage, da bonus numerico (ver grant_save_bonus)."""
        return False

    def grant_save_bonus(self, target: Any, save_type: str, ctx: Any = None) -> int:
        """Hook: Durable Magic +2 a todos los saves mientras concentra."""
        if target is not self.owner:
            return 0
        return 2 if self._is_concentrating() else 0

    # --- Hook para bloquear spells durante penalty ---

    def can_cast_spell(self, actor: Any, spell: Any, ctx: Any = None) -> bool:
        """Hook: bloquea spells (no cantrips) si penalty Arcane Deflection activo."""
        if self.is_arcane_deflection_penalty_active(actor):
            spell_level = getattr(spell, "level", 0)
            if spell_level > 0:
                return False
        return True

    # --- Tactical Wit (nivel 2) ---

    def get_tactical_wit_bonus(self) -> int:
        """Retorna bonus a initiative = INT mod."""
        return self.tactical_wit_bonus


def apply_war(pj, level=None, lista=None) -> WarMagicFeatures:
    """Aplica la subclase War Magic al PJ."""
    from ....spells import aplicar_lanzamiento
    from . import WarMagicFeatures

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
        raise ValueError("apply_war requiere WizardFeatures base")

    domain = WarMagicFeatures(name="War Magic", level=lvl)
    domain.owner = pj

    # Tactical Wit (nivel 2): bonus initiative = INT mod
    int_mod = pj.abilities.mod("int") if hasattr(pj, "abilities") else 0
    domain.tactical_wit_bonus = int_mod
    _log_line(None, f"{pj.name} Tactical Wit: +{int_mod} a initiative")

    # Arcane Deflection (nivel 2): reaction, se maneja via hooks

    # Power Surge (nivel 6)
    if lvl >= 6:
        domain.power_surges_max = max(1, int_mod)
        domain.power_surges_current = 1  # Long rest reset to 1
        _log_line(None, f"{pj.name} Power Surge: max {domain.power_surges_max}, current 1")

    # Durable Magic (nivel 10): se maneja via hooks

    # Deflecting Shroud (nivel 14): se maneja en Arcane Deflection

    # Encadenar hooks
    _encadenar_hook(base_trait, domain, "grant_ac_modifiers")
    _encadenar_hook(base_trait, domain, "grant_save_bonus")
    _encadenar_hook(base_trait, domain, "grant_save_advantage")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["WarMagicFeatures", "apply_war", "ArcaneDeflectionPenaltyCondition"]