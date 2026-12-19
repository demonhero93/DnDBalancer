"""College of Whispers (Colegio de los Susurros) - XGE 2017.

Rasgos:
- Nivel 3: Psychic Blades (bonus action tras impacto, gasta inspiración,
           +dado psychic damage), Words of Terror (dato sin efecto)
- Nivel 6: Mantle of Whispers (reacción al morir humanoide -> apariencia,
           1 hora - dato sin efecto)
- Nivel 14: Shadow Lore (acción, gasta inspiración, 1 criatura 30ft
           Wis save -> charmed 8h, obedece órdenes no suicidas)
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, Optional

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....traits.base import Trait
from ....conditions import Condition, apply_condition
from ...common import _de
from .....core.dice import roll_dice
from ....saves import saving_throw
from .....core.classes.bard import (
    psychic_blades_die,
    shadow_lore_save_dc,
    SHADOW_LORE_DURATION_ROUNDS,
    bardic_inspiration_die,
)
from ..utils import get_bardic_inspiration_die, chain_hook, chain_hook_void
from ..features import BardFeatures


@dataclass
class WhispersFeatures(Trait):
    """Rasgos del College of Whispers."""

    level: int = 3
    # Psychic Blades (nivel 3): daño psíquico extra
    psychic_blades: bool = False
    # Words of Terror (nivel 3): dato sin efecto en combate
    words_of_terror: bool = False
    # Mantle of Whispers (nivel 6): dato sin efecto
    mantle_of_whispers: bool = False
    # Shadow Lore (nivel 14): charmed 8h
    shadow_lore: bool = False
    # Contador de usos de Shadow Lore (1/long rest)
    shadow_lore_used: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass

    def reset_long_rest(self) -> None:
        """Resetea contadores de descanso largo."""
        self.shadow_lore_used = False

    # --- Psychic Blades (nivel 3) ---
    def psychic_blades_damage(self, attacker: Any, target: Any, rng: Any,
                               ctx: Any) -> int:
        """Añade daño psíquico tras impactar (bonus action implícita).

        Returns:
            Daño psíquico extra aplicado (0 si no se usa).
        """
        from ..features import BardFeatures
        rasgo = _de(self.owner, BardFeatures)
        if not self.psychic_blades or rasgo is None:
            return 0
        if rasgo.bardic_inspiration_current <= 0 or rng is None:
            return 0
        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return 0

        die = psychic_blades_die(rasgo.level) if hasattr(rasgo, 'level') else "1d6"
        extra = roll_dice(die, rng)
        rasgo.bardic_inspiration_current -= 1
        _log_line(ctx, f"{self.owner.name} usa Psychic Blades: +{extra} psychic "
                       f"(usos restantes: {rasgo.bardic_inspiration_current})")
        return extra

    # --- Words of Terror (nivel 3) ---
    # Dato sin efecto en combate (fuera de combate: 1 min hablar -> Wis save -> frightened 1h)

    # --- Mantle of Whispers (nivel 6) ---
    # Dato sin efecto en combate (reacción al morir humanoide -> apariencia 1h)

    # --- Shadow Lore (nivel 14) ---
    def can_use_shadow_lore(self) -> bool:
        """True si puede usar Shadow Lore (nivel 14, 1/long rest)."""
        return self.level >= 14 and self.shadow_lore and not self.shadow_lore_used

    def shadow_lore_charm(self, actor: Any, target: Any, ctx: Any, rng: Any) -> bool:
        """Intenta encantar a una criatura con Shadow Lore.

        Args:
            actor: el bardo
            target: objetivo (1 criatura 30ft)
            ctx: contexto
            rng: generador aleatorio

        Returns:
            True si el objetivo falla la save y queda charmed.
        """
        from ..features import BardFeatures
        if not self.can_use_shadow_lore():
            return False
        if rng is None:
            return False

        # Gasto de inspiración (requerido por el rasgo)
        rasgo = _de(self.owner, BardFeatures)
        if rasgo is None or rasgo.bardic_inspiration_current <= 0:
            return False

        # Wisdom save
        dc = shadow_lore_save_dc(self.level, actor.abilities.mod("cha") if hasattr(actor, "abilities") else 0)
        save_result = saving_throw(target, "wis", dc, rng)
        if save_result.success:
            _log_line(ctx, f"{self.owner.name} Shadow Lore: {target.name} save éxito (DC {dc})")
            return False

        # Falla -> charmed 8 horas (480 rondas)
        rasgo.bardic_inspiration_current -= 1
        self.shadow_lore_used = True
        apply_condition(target, Condition.CHARMED, SHADOW_LORE_DURATION_ROUNDS, source=actor)
        _log_line(ctx, f"{self.owner.name} Shadow Lore: {target.name} CHARMED 8h "
                       f"(gasta inspiración, usos restantes: {rasgo.bardic_inspiration_current})")
        return True


def _rasgo(actor: Any) -> WhispersFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, WhispersFeatures):
            return trait
    return None


def apply_whispers(pj, level=None, rng=None) -> WhispersFeatures:
    """Aplica College of Whispers al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, BardFeatures)
    if rasgo_base is None:
        raise ValueError("College of Whispers requiere BardFeatures base.")

    trait = WhispersFeatures(name="Colegio de los Susurros", level=lvl)
    trait.owner = pj
    trait.psychic_blades = lvl >= 3
    trait.words_of_terror = lvl >= 3
    trait.mantle_of_whispers = lvl >= 6
    trait.shadow_lore = lvl >= 14

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]

    # Encadenar hooks en BardFeatures base
    chain_hook(rasgo_base, "psychic_blades_damage", trait.psychic_blades_damage)
    chain_hook(rasgo_base, "shadow_lore_charm", trait.shadow_lore_charm)
    chain_hook_void(rasgo_base, "reset_long_rest", trait.reset_long_rest)

    return trait


__all__ = ["WhispersFeatures", "apply_whispers"]