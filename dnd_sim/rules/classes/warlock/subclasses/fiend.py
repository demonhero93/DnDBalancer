"""Subclase Fiend (Endemoniado) - PHB 2024.

Rasgos por nivel:
- Nivel 1: Dark One's Blessing. Al reducir a 0 una criatura hostil,
  ganas PG temporales = mod CHA + nivel de brujo.
- Nivel 6: Dark One's Own Luck. Añadir 1d10 a una prueba de característica
  o salvación (1/descanso corto).
- Nivel 10: Fiendish Resilience. Resistencia a un tipo de daño (1 min).
- Nivel 14: Hurl Through Hell. Daño extra 10d10 psíquico y destino
  intermedio (1/turno).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.dice import roll_dice
from .....core.classes import warlock_slot_level
from ....traits.base import Trait
from .....core.enums import DamageType, parse_damage_type
from ...common import _de
from ..features import WarlockFeatures, _rasgo, ELDRITCH_INVOCATIONS

#: Niveles de activación de los rasgos.
DARK_ONES_BLESSING_LEVEL = 1
DARK_ONES_OWN_LUCK_LEVEL = 6
FIENDISH_RESILIENCE_LEVEL = 10
HURL_THROUGH_HELL_LEVEL = 14


@dataclass
class FiendFeatures(Trait):
    """Rasgos del Pacto con el Endemoniado."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Dark One's Own Luck (nivel 6): 1/descanso corto
    dark_ones_own_luck_used: bool = False

    # Fiendish Resilience (nivel 10): 1/descanso corto
    fiendish_resilience_used: bool = False
    fiendish_resilience_active: bool = False
    fiendish_resilience_type: DamageType | None = None
    fiendish_resilience_end_round: int = 0

    # Hurl Through Hell (nivel 14): 1/turno
    hurl_through_hell_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.dark_ones_own_luck_used = False
        self.fiendish_resilience_used = False
        self.fiendish_resilience_active = False
        self.fiendish_resilience_type = None
        self.fiendish_resilience_end_round = 0
        self.hurl_through_hell_used_this_turn = False

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Dark One's Own Luck y Fiendish Resilience."""
        if actor is not self.owner:
            return
        self.dark_ones_own_luck_used = False
        self.fiendish_resilience_used = False
        self.fiendish_resilience_active = False
        self.fiendish_resilience_type = None
        _log_line(ctx, f"{self.owner.name} recupera Dark One's Own Luck y Fiendish Resilience (descanso corto)")

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Limpia estados persistentes."""
        if actor is not self.owner:
            return
        self.fiendish_resilience_active = False
        self.fiendish_resilience_type = None

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Fiendish Resilience y resetea Hurl Through Hell."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.fiendish_resilience_active and round_num >= self.fiendish_resilience_end_round:
            self.fiendish_resilience_active = False
            self.fiendish_resilience_type = None
            _log_line(ctx, f"{self.owner.name} termina Fiendish Resilience")

        self.hurl_through_hell_used_this_turn = False

    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Resetea Hurl Through Hell al fin del turno."""
        if actor is not self.owner:
            return
        self.hurl_through_hell_used_this_turn = False

    # --- Dark One's Blessing (nivel 1) ---
    def dark_ones_blessing_temp_hp(self) -> int:
        """PG temporales al reducir a 0 una hostil: mod CHA + nivel."""
        rasgo = _rasgo(self.owner)
        if rasgo:
            return rasgo.cha_mod + rasgo.level
        return 0

    def on_reduced_to_zero_hp(self, owner: Any, amount: int, damage_type: Any, source: Any, crit: bool, ctx: Any, rng: Any) -> int | None:
        """Hook: Dark One's Blessing - PG temporales al matar."""
        if self.level < DARK_ONES_BLESSING_LEVEL:
            return None
        # Verificar que la fuente del daño fue el brujo
        if source is not self.owner:
            return None
        temp_hp = self.dark_ones_blessing_temp_hp()
        if temp_hp > 0:
            from .....conditions import apply_condition, Condition
            owner.temp_hp = max(getattr(owner, "temp_hp", 0), temp_hp)
            _log_line(ctx, f"Dark One's Blessing: {owner.name} gana {temp_hp} PG temporales")
        return None

    # --- Dark One's Own Luck (nivel 6) ---
    def dark_ones_own_luck_available(self) -> bool:
        return self.level >= DARK_ONES_OWN_LUCK_LEVEL and not self.dark_ones_own_luck_used

    def activate_dark_ones_own_luck(self, actor: Any, ctx: Any, rng: Any) -> int:
        """Añade 1d10 a una prueba de característica o salvación."""
        if not self.dark_ones_own_luck_available():
            return 0
        self.dark_ones_own_luck_used = True
        dado = roll_dice("1d10", rng)
        _log_line(ctx, f"{actor.name} usa Dark One's Own Luck: +{dado.value}")
        return dado.value

    def modify_check_modifiers(self, mods: Any, target: Any, ability: str, skill: str | None = None) -> None:
        """Dark One's Own Luck: añade 1d10 si se activó."""
        if self.dark_ones_own_luck_used:
            # El dado ya se tiró en activate_dark_ones_own_luck
            # Aquí solo añadimos el bono si el rasgo lo marcó
            pass
        # En PHB: se decide usar la habilidad ANTES de tirar
        # En simulación: el jugador elige cuándo usarla

    def modify_save_modifiers(self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None) -> None:
        """Dark One's Own Luck: añade 1d10 a salvación si se activó."""
        pass  # Se maneja con uso explícito

    # --- Fiendish Resilience (nivel 10) ---
    def fiendish_resilience_available(self) -> bool:
        return self.level >= FIENDISH_RESILIENCE_LEVEL and not self.fiendish_resilience_used

    def activate_fiendish_resilience(self, actor: Any, ctx: Any, rng: Any, damage_type: DamageType) -> bool:
        """Activa Fiendish Resilience: resistencia a un tipo de daño 1 min."""
        if not self.fiendish_resilience_available():
            return False
        if damage_type == DamageType.FORCE:  # No puede ser fuerza
            _log_line(ctx, f"{actor.name} no puede elegir Fuerza para Fiendish Resilience")
            return False
        self.fiendish_resilience_used = True
        self.fiendish_resilience_active = True
        self.fiendish_resilience_type = damage_type
        round_num = getattr(ctx, "round", 0)
        self.fiendish_resilience_end_round = round_num + 10  # 1 min = 10 rondas
        _log_line(ctx, f"{actor.name} activa Fiendish Resilience: resistencia a {damage_type.value} (10 rondas)")
        return True

    def grant_damage_resistance(self, target: Any, damage_type: Any, source: Any, ctx: Any = None) -> None:
        """Fiendish Resilience: resistencia al tipo elegido."""
        if not self.fiendish_resilience_active:
            return
        if target is not self.owner:
            return
        if damage_type == self.fiendish_resilience_type:
            # Aplicar resistencia (mitad daño)
            from .....core.damage import apply_damage_modifiers
            # El hook modify_incoming_damage maneja esto
            pass

    def modify_incoming_damage(self, target: Any, amount: int, damage_type: Any, source: Any, ctx: Any = None) -> int | None:
        """Fiendish Resilience: mitad de daño del tipo elegido."""
        if self.fiendish_resilience_active and target is self.owner:
            if damage_type == self.fiendish_resilience_type:
                _log_line(ctx, f"Fiendish Resilience: {target.name} resiste {damage_type.value} ({amount} -> {amount // 2})")
                return amount // 2
        return None

    # --- Hurl Through Hell (nivel 14) ---
    def hurl_through_hell_available(self) -> bool:
        return self.level >= HURL_THROUGH_HELL_LEVEL and not self.hurl_through_hell_used_this_turn

    def activate_hurl_through_hell(self, actor: Any, ctx: Any, rng: Any, target: Any) -> bool:
        """Hurl Through Hell: daño extra 10d10 psíquico + destino intermedio."""
        if not self.hurl_through_hell_available():
            return False
        self.hurl_through_hell_used_this_turn = True
        _log_line(ctx, f"{actor.name} usa Hurl Through Hell sobre {target.name}")
        return True

    def apply_hurl_through_hell(self, target: Any, ctx: Any, rng: Any) -> int:
        """Aplica daño psíquico 10d10 + banishment temporal."""
        from .....conditions import apply_condition, Condition
        from .....core.enums import DamageType
        daño = roll_dice("10d10", rng)
        dt = parse_damage_type("psychic")
        from .....core.damage import apply_damage_modifiers, inflict_damage
        daño_final = apply_damage_modifiers(daño, dt, target, magical=True)
        inflict_damage(target, daño_final, dt, source=self.owner, ctx=ctx, rng=rng, magical=True)
        # Destino intermedio: Incapacitado 1 ronda
        apply_condition(target, Condition.INCAPACITATED, ctx, source=self.owner, duration_rounds=1)
        _log_line(ctx, f"Hurl Through Hell: {target.name} recibe {daño_final} psíquico + Incapacitado 1 ronda")
        return daño_final


def apply_fiend(pj, level=None, rng=None) -> FiendFeatures:
    """Aplica Fiend al PJ (requiere nivel >= 1)."""
    from ..features import WarlockFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Fiend requiere WarlockFeatures base.")

    trait = FiendFeatures(name="Endemoniado", level=lvl)
    trait.owner = pj

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["FiendFeatures", "apply_fiend"]