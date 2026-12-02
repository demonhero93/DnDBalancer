"""Subclase Scout (XGE) del Pícaro.

Rasgos por nivel (Rogue 3 / 9 / 13 / 17):

- **Skirmisher** (3): reacción para moverse al terminar un enemigo su
  turno a 5 pies. Dato sin efecto: el simulador no tiene movimiento ni
  posiciones.
- **Survivalist** (3): competencia y Expertise en Naturaleza y
  Supervivencia. Se concede sin gastar los cupos de Expertise del
  Pícaro.
- **Superior Mobility** (9): +10 pies de Velocidad caminando (y de
  trepar/nadar). Dato sin efecto; la función pura
  :func:`superior_mobility_bonus` conserva la tabla.
- **Ambush Master** (13): ventaja en Iniciativa y marca al primer
  objetivo impactado en la ronda 1.
- **Sudden Strike** (17): ataque adicional como acción adicional con un
  segundo Sneak Attack contra otro objetivo.

Ningún rasgo de esta subclase consume RNG al crearse.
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
from .....core.skills import normalize_skill
from ...common import _de
from ..features import RogueFeatures
from ....traits.base import Trait

#: Nivel de Skirmisher y Survivalist (3).
SKIRMISHER_LEVEL = 3
SURVIVALIST_LEVEL = 3

#: Nivel de Superior Mobility (9).
SUPERIOR_MOBILITY_LEVEL = 9

#: Nivel de Ambush Master (13).
AMBUSH_MASTER_LEVEL = 13

#: Nivel de Sudden Strike (17).
SUDDEN_STRIKE_LEVEL = 17


@dataclass
class ScoutFeatures(Trait):
    """Rasgos de la subclase Scout.

    ``level`` es el nivel de Pícaro; los hooks comprueban que el actor
    es ``owner`` y el nivel mínimo de cada rasgo.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def skirmisher(self) -> bool:
        """Skirmisher (3): dato sin efecto (sin movimiento ni posiciones)."""
        return self.level >= SKIRMISHER_LEVEL

    @property
    def survivalist(self) -> bool:
        """Survivalist (3): competencia y Expertise en Naturaleza/Supervivencia."""
        return self.level >= SURVIVALIST_LEVEL

    @property
    def superior_mobility(self) -> bool:
        """Superior Mobility (9): dato sin efecto (Velocidad no modelada)."""
        return self.level >= SUPERIOR_MOBILITY_LEVEL

    @property
    def ambush_master(self) -> bool:
        """Ambush Master (13): iniciativa y marca de la primera ronda."""
        return self.level >= AMBUSH_MASTER_LEVEL

    @property
    def sudden_strike(self) -> bool:
        """Sudden Strike (17): ataque adicional de acción adicional."""
        return self.level >= SUDDEN_STRIKE_LEVEL


def apply_scout(pj: Any, level: int | None = None,
                rng: random.Random | None = None) -> ScoutFeatures:
    """Aplica la subclase Scout a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. Concede Naturaleza y
    Supervivencia con Expertise sin consumir los cupos de Expertise del
    Pícaro. ``rng`` se acepta por el patrón de las demás subclases y no
    se usa: la subclase no elige nada al crearse.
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
            f"Scout requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: llegó {lvl}."
        )
    habilidades = {normalize_skill("nature"), normalize_skill("survival")}
    pj.skill_proficiencies = (
        set(getattr(pj, "skill_proficiencies", None) or set()) | habilidades
    )
    pj.skill_expertise = (
        set(getattr(pj, "skill_expertise", None) or set()) | habilidades
    )
    trait = ScoutFeatures(name="Scout", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = [
    "AMBUSH_MASTER_LEVEL",
    "SKIRMISHER_LEVEL",
    "SUDDEN_STRIKE_LEVEL",
    "SUPERIOR_MOBILITY_LEVEL",
    "SURVIVALIST_LEVEL",
    "ScoutFeatures",
    "apply_scout",
]
