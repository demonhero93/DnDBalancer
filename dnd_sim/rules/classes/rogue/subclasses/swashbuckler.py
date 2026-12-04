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

from .....core.classes.rogue import MAX_LEVEL, MIN_LEVEL, ROGUE_SUBCLASS_LEVEL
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
