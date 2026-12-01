"""Subclase Phantom (TCE) del Pícaro sobre las reglas 2024.

Rasgos por nivel de Pícaro (3 / 9 / 13 / 17):

- **Whispers of the Dead** (3): dato sin efecto; no hay descansos ni
  competencias temporales que modelar.
- **Wails from the Grave** (3): daño necrótico a un segundo objetivo
  tras aplicar Sneak Attack.
- **Tokens of the Departed** (9): trinkets de criaturas muertas,
  ventaja en salvaciones de Constitución y Wails gratuitos.
- **Ghost Walk** (13): forma espectral con desventaja a los ataques
  contra el Pícaro.
- **Death's Friend** (17): Wails daña también al primer objetivo y
  empieza el combate con un trinket.

Crear el rasgo no consume RNG.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import (
    MAX_LEVEL,
    MIN_LEVEL,
    ROGUE_SUBCLASS_LEVEL,
)
from ...common import _de
from ....traits.base import Trait
from ..features import RogueFeatures

#: Nivel de Whispers of the Dead y Wails from the Grave (3).
WHISPERS_OF_THE_DEAD_LEVEL = 3
WAILS_FROM_THE_GRAVE_LEVEL = 3

#: Nivel de Tokens of the Departed (9).
TOKENS_OF_THE_DEPARTED_LEVEL = 9

#: Nivel de Ghost Walk (13).
GHOST_WALK_LEVEL = 13

#: Nivel de Death's Friend (17).
DEATHS_FRIEND_LEVEL = 17


@dataclass
class PhantomFeatures(Trait):
    """Rasgos de la subclase Phantom.

    ``level`` es el nivel de Pícaro. Los rasgos con efecto consultan el
    nivel y el dueño; los datos sin efecto solo se exponen para la ficha.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def whispers_of_the_dead(self) -> bool:
        """Whispers of the Dead (3): dato sin efecto."""
        return self.level >= WHISPERS_OF_THE_DEAD_LEVEL

    @property
    def wails_from_the_grave(self) -> bool:
        """Wails from the Grave (3): daño necrótico al segundo objetivo."""
        return self.level >= WAILS_FROM_THE_GRAVE_LEVEL

    @property
    def tokens_of_the_departed(self) -> bool:
        """Tokens of the Departed (9): trinkets de criaturas muertas."""
        return self.level >= TOKENS_OF_THE_DEPARTED_LEVEL

    @property
    def ghost_walk(self) -> bool:
        """Ghost Walk (13): forma espectral."""
        return self.level >= GHOST_WALK_LEVEL

    @property
    def deaths_friend(self) -> bool:
        """Death's Friend (17): Wails al primer objetivo y trinket inicial."""
        return self.level >= DEATHS_FRIEND_LEVEL


def apply_phantom(pj: Any, level: int | None = None,
                  rng: random.Random | None = None) -> PhantomFeatures:
    """Aplica la subclase Phantom a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. No impone competencias de
    habilidad. ``rng`` se acepta por el patrón de las demás subclases y
    no se usa: la subclase no elige nada al crearse.
    """
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError(
            "Primero aplica la clase pícaro con apply_rogue(pj)."
        )
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = MIN_LEVEL if lvl is None else max(MIN_LEVEL, min(MAX_LEVEL, int(lvl)))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Phantom requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    trait = PhantomFeatures(name="Phantom", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = [
    "DEATHS_FRIEND_LEVEL",
    "GHOST_WALK_LEVEL",
    "PhantomFeatures",
    "TOKENS_OF_THE_DEPARTED_LEVEL",
    "WAILS_FROM_THE_GRAVE_LEVEL",
    "WHISPERS_OF_THE_DEAD_LEVEL",
    "apply_phantom",
]
