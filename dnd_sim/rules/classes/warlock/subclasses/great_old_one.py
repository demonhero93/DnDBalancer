"""Subclase Great Old One (Antiguo Unico) - PHB 2024.

Rasgos por nivel:
- Nivel 1: Awakened Mind. Comunicación telepática con criaturas a 30 ft
  que entiendan al menos un idioma.
- Nivel 6: Entropic Ward. Desventaja en ataques contra ti; si fallan,
  ventaja en tu próximo ataque contra ese atacante.
- Nivel 10: Thought Shield. Resistencia a daño psíquico; los que te
  leen la mente reciben daño psíquico.
- Nivel 14: Create Thrall. Encantar a una criatura (1 min, sin save).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from ....conditions import Condition, apply_condition
from ....traits.base import Trait
from ..features import _rasgo

#: Niveles de activación de los rasgos.
AWAKENED_MIND_LEVEL = 1
ENTROPIC_WARD_LEVEL = 6
THOUGHT_SHIELD_LEVEL = 10
CREATE_THRALL_LEVEL = 14


@dataclass
class GreatOldOneFeatures(Trait):
    """Rasgos del Pacto con el Antiguo Unico."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Entropic Ward (nivel 6): marca del último atacante que falló
    entropic_ward_target: Any = None
    entropic_ward_advantage: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.entropic_ward_target = None
        self.entropic_ward_advantage = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Entropic Ward al inicio del turno."""
        if actor is not self.owner:
            return
        if self.entropic_ward_advantage:
            self.entropic_ward_advantage = False
            self.entropic_ward_target = None

    # --- Awakened Mind (nivel 1) ---
    # Telepatía 30 ft: dato sin efecto en combate

    # --- Entropic Ward (nivel 6) ---
    def entropic_ward_available(self) -> bool:
        return self.level >= ENTROPIC_WARD_LEVEL

    def after_attack_roll(
        self, attacker: Any, target: Any, atk: Any, hit: bool, ctx: Any = None, rng: Any = None
    ) -> None:
        """Entropic Ward: si fallan ataque contra ti, desventaja + ventaja tu próximo ataque."""
        if self.level < ENTROPIC_WARD_LEVEL:
            return
        if target is not self.owner:
            return
        if hit:
            return
        # Atacante falló
        if rng is None:
            return
        self.entropic_ward_target = attacker
        self.entropic_ward_advantage = True
        _log_line(
            ctx,
            f"Entropic Ward: {attacker.name} falla contra {self.owner.name} -> desventaja en sus ataques, ventaja para {self.owner.name}",  # noqa: E501
        )

    def modify_attack_modifiers(
        self,
        mods: Any,
        attacker: Any,
        target: Any,
        rango: Any,
        ctx: Any = None,
        rng: Any = None,
        atk: Any = None,
    ) -> None:
        """Entropic Ward: desventaja en ataques del objetivo marcado."""
        if attacker is self.entropic_ward_target:
            mods.disadvantage_sources.append("Entropic Ward")

    def grant_attack_modifiers(
        self,
        mods: Any,
        attacker: Any,
        target: Any,
        rango: Any,
        ctx: Any = None,
        rng: Any = None,
        atk: Any = None,
    ) -> None:
        """Entropic Ward: ventaja en tu próximo ataque contra el objetivo."""
        if (
            self.entropic_ward_advantage
            and attacker is self.owner
            and target is self.entropic_ward_target
        ):
            mods.advantage_sources.append("Entropic Ward")
            self.entropic_ward_advantage = False
            self.entropic_ward_target = None

    # --- Thought Shield (nivel 10) ---
    def thought_shield_damage_reduction(self, damage_type: Any) -> int:
        """Resistencia a daño psíquico."""
        if self.level < THOUGHT_SHIELD_LEVEL:
            return 0
        from dnd_sim.core.enums import DamageType

        if damage_type == DamageType.PSYCHIC:
            return 1  # Flag para resistencia (mitad daño)
        return 0

    def modify_incoming_damage(
        self, target: Any, amount: int, damage_type: Any, source: Any, ctx: Any = None
    ) -> int | None:
        """Thought Shield: resistencia a psíquico."""
        if self.level < THOUGHT_SHIELD_LEVEL or target is not self.owner:
            return None
        from dnd_sim.core.enums import DamageType

        if damage_type == DamageType.PSYCHIC:
            _log_line(
                ctx, f"Thought Shield: {target.name} resiste psíquico ({amount} -> {amount // 2})"
            )
            return amount // 2
        return None

    def on_creature_death(
        self, muerto: Any, *, source: Any = None, ctx: Any = None, rng: Any = None
    ) -> None:
        """Thought Shield: si te leen la mente, daño psíquico."""
        # En PHB: "any creature that reads your mind takes 2d10 psychic damage"
        # En simulación: si una criatura usa efecto de lectura mental
        pass

    # --- Create Thrall (nivel 14) ---
    def create_thrall_available(self) -> bool:
        return self.level >= CREATE_THRALL_LEVEL

    def activate_create_thrall(self, actor: Any, ctx: Any, rng: Any, target: Any) -> bool:
        """Create Thrall: Encantar a una criatura (1 min, sin save)."""
        if not self.create_thrall_available():
            return False
        if target is self.owner:
            return False
        apply_condition(target, Condition.CHARMED, ctx, source=actor, duration_rounds=10)
        _log_line(ctx, f"{actor.name} usa Create Thrall: {target.name} encantado (1 min, sin save)")
        return True


def apply_great_old_one(pj, level=None, rng=None) -> GreatOldOneFeatures:
    """Aplica Great Old One al PJ (requiere nivel >= 1)."""

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Great Old One requiere WarlockFeatures base.")

    trait = GreatOldOneFeatures(name="Antiguo Unico", level=lvl)
    trait.owner = pj

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["GreatOldOneFeatures", "apply_great_old_one"]
