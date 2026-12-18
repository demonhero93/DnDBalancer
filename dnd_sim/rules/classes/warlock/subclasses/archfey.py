"""Subclase Archfey (Archifey) - PHB 2024.

Rasgos por nivel:
- Nivel 1: Fey Presence. Acción, criaturas a 10 ft: salvación de Sab,
  falla = Encantado o Asustado 1 min.
- Nivel 6: Misty Escape. Tras recibir daño, Invisible hasta fin de
  próximo turno (1/descanso corto).
- Nivel 10: Beguiling Defenses. Inmunidad a Encantado; si un atacante
  falla contra ti, puede ser Encantado por ti.
- Nivel 14: Dark Delirium. Acción, criaturas a 60 ft: salvación de Sab,
  falla = Encantado/Asustado + alucinaciones 1 min.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....conditions import Condition, apply_condition
from ....traits.base import Trait
from ..features import _rasgo

#: Niveles de activación de los rasgos.
FEY_PRESENCE_LEVEL = 1
MISTY_ESCAPE_LEVEL = 6
BEGUILING_DEFENSES_LEVEL = 10
DARK_DELIRIUM_LEVEL = 14


@dataclass
class ArchfeyFeatures(Trait):
    """Rasgos del Pacto con el Archifey."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Fey Presence (nivel 1): 1/descanso largo
    fey_presence_used: bool = False

    # Misty Escape (nivel 6): 1/descanso corto
    misty_escape_used: bool = False
    misty_escape_active: bool = False
    misty_escape_end_round: int = 0

    # Beguiling Defenses (nivel 10): inmunidad a Encantado + reflejo
    beguiling_defenses_active: bool = False

    # Dark Delirium (nivel 14): 1/descanso largo
    dark_delirium_used: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.fey_presence_used = False
        self.misty_escape_used = False
        self.misty_escape_active = False
        self.misty_escape_end_round = 0
        self.beguiling_defenses_active = False
        self.dark_delirium_used = False

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Misty Escape en descanso corto."""
        if actor is not self.owner:
            return
        self.misty_escape_used = False
        _log_line(ctx, f"{self.owner.name} recupera Misty Escape (descanso corto)")

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Fey Presence y Dark Delirium en descanso largo."""
        if actor is not self.owner:
            return
        self.fey_presence_used = False
        self.dark_delirium_used = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Misty Escape al fin del siguiente turno."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.misty_escape_active and round_num >= self.misty_escape_end_round:
            self.misty_escape_active = False
            self.misty_escape_end_round = 0
            # Quitar invisibilidad
            from ....conditions import Condition, remove_condition

            remove_condition(self.owner, Condition.INVISIBLE, ctx)
            _log_line(ctx, f"{self.owner.name} termina Misty Escape")

    # --- Fey Presence (nivel 1) ---
    def fey_presence_dc(self) -> int:
        """CD para Fey Presence."""
        rasgo = _rasgo(self.owner)
        if rasgo:
            return (
                8
                + rasgo.cha_mod
                + __import__(
                    "dnd_sim.core.shared", fromlist=["proficiency_bonus"]
                ).proficiency_bonus(rasgo.level)
            )
        return 0

    def fey_presence_available(self) -> bool:
        return self.level >= FEY_PRESENCE_LEVEL and not self.fey_presence_used

    def activate_fey_presence(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Activa Fey Presence: criaturas a 10 ft salvación Sab = Encantado/Asustado."""
        if not self.fey_presence_available():
            return False
        self.fey_presence_used = True
        dc = self.fey_presence_dc()
        _log_line(ctx, f"{actor.name} usa Fey Presence (CD {dc})")
        return True

    def apply_fey_presence(self, target: Any, ctx: Any, rng: Any, dc: int) -> None:
        """Aplica el efecto de Fey Presence a un objetivo."""
        from dnd_sim.core.randomness import pick

        if target is self.owner:
            return
        # Salvación de Sabiduría
        from dnd_sim.rules.saves import saving_throw

        sr = saving_throw(target, "wis", dc, rng, ctx=ctx, magical=True)
        if not sr.success:
            # Encantado o Asustado (elegir al azar)
            condition = pick(rng, [Condition.CHARMED, Condition.FRIGHTENED])
            apply_condition(target, condition, ctx, source=self.owner, duration_rounds=10)
            _log_line(ctx, f"{target.name} falla Fey Presence: {condition.value}")

    # --- Misty Escape (nivel 6) ---
    def misty_escape_available(self) -> bool:
        return self.level >= MISTY_ESCAPE_LEVEL and not self.misty_escape_used

    def activate_misty_escape(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Activa Misty Escape: Invisible hasta fin de próximo turno."""
        if not self.misty_escape_available():
            return False
        self.misty_escape_used = True
        self.misty_escape_active = True
        round_num = getattr(ctx, "round", 0)
        self.misty_escape_end_round = round_num + 1
        from ....conditions import Condition, apply_condition

        apply_condition(actor, Condition.INVISIBLE, ctx, source=actor, duration_rounds=1)
        _log_line(ctx, f"{actor.name} activa Misty Escape: Invisible hasta fin de próximo turno")
        return True

    # --- Beguiling Defenses (nivel 10) ---
    def blocks_condition(self, condition: Any, ctx: Any = None) -> bool:
        """Inmunidad a Encantado (Charm)."""
        if self.level >= BEGUILING_DEFENSES_LEVEL:
            from ....conditions import Condition

            if condition is Condition.CHARMED:
                return True
        return False

    def after_being_hit(self, target: Any, attacker: Any, rango: Any, ctx: Any = None) -> None:
        """Beguiling Defenses: si te fallan un ataque, el atacante puede ser Encantado."""
        if self.level < BEGUILING_DEFENSES_LEVEL:
            return
        if target is not self.owner:
            return
        # El atacante falló (se llama tras el hit, pero podemos verificar si el ataque falló)
        # En este hook, el ataque ya impactó. Para reflejo, necesitaríamos after_attack_roll.
        pass

    def after_attack_roll(
        self, attacker: Any, target: Any, atk: Any, hit: bool, ctx: Any = None, rng: Any = None
    ) -> None:
        """Beguiling Defenses: si un ataque contra ti falla, el atacante hace salvación Sab = Encantado."""  # noqa: E501
        if self.level < BEGUILING_DEFENSES_LEVEL:
            return
        if target is not self.owner:
            return
        if hit:
            return
        # Atacante falló
        if rng is None:
            return
        dc = self.fey_presence_dc()  # misma CD
        from dnd_sim.rules.saves import saving_throw

        from ....conditions import Condition, apply_condition

        sr = saving_throw(attacker, "wis", dc, rng, ctx=ctx, magical=True)
        if not sr.success:
            apply_condition(attacker, Condition.CHARMED, ctx, source=self.owner, duration_rounds=10)
            _log_line(
                ctx,
                f"Beguiling Defenses: {attacker.name} encantado tras fallar ataque contra {self.owner.name}",  # noqa: E501
            )

    # --- Dark Delirium (nivel 14) ---
    def dark_delirium_available(self) -> bool:
        return self.level >= DARK_DELIRIUM_LEVEL and not self.dark_delirium_used

    def activate_dark_delirium(self, actor: Any, ctx: Any, rng: Any, target: Any) -> bool:
        """Dark Delirium: criatura a 60 ft salvación Sab = Encantado/Asustado + alucinaciones."""
        if not self.dark_delirium_available():
            return False
        self.dark_delirium_used = True
        dc = self.fey_presence_dc()
        _log_line(ctx, f"{actor.name} usa Dark Delirium sobre {target.name} (CD {dc})")
        return True

    def apply_dark_delirium(self, target: Any, ctx: Any, rng: Any, dc: int) -> None:
        """Aplica el efecto de Dark Delirium."""
        from dnd_sim.rules.saves import saving_throw

        from ....conditions import Condition, apply_condition

        if target is self.owner:
            return
        sr = saving_throw(target, "wis", dc, rng, ctx=ctx, magical=True)
        if not sr.success:
            # Encantado/Asustado + alucinaciones (Incapacitado)
            condition = pick(rng, [Condition.CHARMED, Condition.FRIGHTENED])
            apply_condition(target, condition, ctx, source=self.owner, duration_rounds=10)
            # Alucinaciones: Incapacitado (no puede actuar)
            apply_condition(
                target, Condition.INCAPACITATED, ctx, source=self.owner, duration_rounds=10
            )
            _log_line(ctx, f"{target.name} falla Dark Delirium: {condition.value} + Incapacitado")


def apply_archfey(pj, level=None, rng=None) -> ArchfeyFeatures:
    """Aplica Archfey al PJ (requiere nivel >= 1)."""

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Archfey requiere WarlockFeatures base.")

    trait = ArchfeyFeatures(name="Archfey", level=lvl)
    trait.owner = pj

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["ArchfeyFeatures", "apply_archfey"]
