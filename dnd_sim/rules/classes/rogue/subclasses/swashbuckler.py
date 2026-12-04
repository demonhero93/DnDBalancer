"""Subclase Swashbuckler (Pícaro, XGE 2014).

Estado y rasgos de la subclase. Fancy Footwork y Elegant Maneuver son
datos sin efecto en el simulador (no hay movimiento ni pruebas de
Acrobatics/Athletics encadenadas a una acción adicional). Panache y
Master Duelist se añaden en pasos posteriores.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import (MAX_LEVEL, MIN_LEVEL,
                                    ROGUE_SUBCLASS_LEVEL,
                                    swashbuckler_initiative_bonus)
from .....core.enums import AttackRange
from .....core.randomness import pick
from ...common import _de
from ..features import RogueFeatures
from ....traits.base import Trait

#: Niveles de activación de los rasgos.
FANCY_FOOTWORK_LEVEL = 3
RAKISH_AUDACITY_LEVEL = 3
PANACHE_LEVEL = 9
ELEGANT_MANEUVER_LEVEL = 13
MASTER_DUELIST_LEVEL = 17


@dataclass
class SwashbucklerFeatures(Trait):
    """Rasgos del Swashbuckler y estado por combate."""

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def fancy_footwork(self) -> bool:
        return self.level >= FANCY_FOOTWORK_LEVEL

    @property
    def rakish_audacity(self) -> bool:
        return self.level >= RAKISH_AUDACITY_LEVEL

    @property
    def panache(self) -> bool:
        return self.level >= PANACHE_LEVEL

    @property
    def elegant_maneuver(self) -> bool:
        return self.level >= ELEGANT_MANEUVER_LEVEL

    @property
    def master_duelist(self) -> bool:
        return self.level >= MASTER_DUELIST_LEVEL

    def reset(self) -> None:
        """Un combate nuevo: sin estado propio que limpiar todavía."""

    def bonus_iniciativa(self, *, rng: Any = None) -> int:
        """Rakish Audacity: Carisma a la iniciativa, nunca negativo."""
        if not self.rakish_audacity or self.owner is None:
            return 0
        return swashbuckler_initiative_bonus(
            self.level, self.owner.abilities.mod("cha"))

    def marca_permite_sneak(self, target: Any, ctx: Any) -> bool:
        """Rakish Audacity: Sneak Attack a solas, sin Ventaja.

        El motor ya comprobó arma, Desventaja y el límite de una vez por
        turno; aquí solo se exige cuerpo a cuerpo con Finesse y la
        convención «a solas» (un ``pick`` solo si hay otras criaturas).
        """
        if not self.rakish_audacity or self.owner is None or ctx is None:
            return False
        atk = getattr(ctx, "sneak_atk", None)
        rango = getattr(ctx, "sneak_rango", None)
        if atk is None or rango is not AttackRange.MELEE:
            return False
        if "finesse" not in (getattr(atk, "properties", None) or set()):
            return False
        if getattr(ctx, "ataque_con_desventaja", False):
            return False
        rogue = _de(self.owner, RogueFeatures)
        if rogue is not None and rogue.sneak_used_this_turn:
            return False
        otras = [c for c in (getattr(ctx, "combatants", None) or ())
                 if c is not self.owner and c is not target
                 and getattr(c, "alive", True)]
        if not otras:
            return True
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ["a solas", *otras]) == "a solas"


def apply_swashbuckler(pj: Any, level: int | None = None,
                       rng: random.Random | None = None
                       ) -> SwashbucklerFeatures:
    """Aplica Swashbuckler a un Pícaro de nivel >= 3."""
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError("Primero aplica la clase pícaro con apply_rogue(pj).")
    lvl = rogue.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Swashbuckler requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = SwashbucklerFeatures(name="Swashbuckler", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    return rasgo


__all__ = [
    "FANCY_FOOTWORK_LEVEL",
    "RAKISH_AUDACITY_LEVEL",
    "PANACHE_LEVEL",
    "ELEGANT_MANEUVER_LEVEL",
    "MASTER_DUELIST_LEVEL",
    "SwashbucklerFeatures",
    "apply_swashbuckler",
]
