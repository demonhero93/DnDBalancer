"""Subclase Inquisitive (XGE) del Pícaro sobre las reglas 2024.

Rasgos por nivel de Pícaro (3 / 9 / 13 / 17):

- **Ear for Deceit** (3): dato sin efecto. El simulador no tiene
  mentiras que detectar; no se aplica a Insightful Fighting.
- **Eye for Detail** (3): dato sin efecto. No hay criaturas ni objetos
  ocultos que descubrir ni pistas que descifrar.
- **Insightful Fighting** (3): acción adicional para marcar a un
  enemigo tras una prueba enfrentada de Sabiduría (Intuición) contra
  Carisma (Engaño). La marca habilita Sneak Attack sin Ventaja.
- **Steady Eye** (9): Ventaja en Percepción e Investigación.
- **Unerring Eye** (13): dato sin efecto, con usos puros de tabla
  (``max(1, mod SAB)``); no hay ilusiones ni cambiaformas.
- **Eye for Weakness** (17): +3d6 al Sneak Attack contra el objetivo
  marcado, aparte del pool y no sacrificables.

El único RNG propio de la subclase es el ``pick`` de objetivo de
Insightful Fighting y las tiradas de la prueba enfrentada; crear el
rasgo no consume RNG.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import (
    MAX_LEVEL,
    MIN_LEVEL,
    ROGUE_SUBCLASS_LEVEL,
    unerring_eye_uses,
)
from ...common import _de
from ..features import RogueFeatures
from ....traits.base import Trait

#: Nivel de Steady Eye (9).
STEADY_EYE_LEVEL = 9

#: Nivel de Unerring Eye (13).
UNERRING_EYE_LEVEL = 13

#: Nivel de Eye for Weakness (17).
EYE_FOR_WEAKNESS_LEVEL = 17

#: Duración de la marca de Insightful Fighting: 1 minuto = 10 rondas.
MARK_ROUNDS = 10


@dataclass
class InquisitiveFeatures(Trait):
    """Rasgos de la subclase Inquisitive.

    ``level`` es el nivel de Pícaro. Los rasgos con efecto consultan el
    nivel y el dueño; los datos sin efecto solo se exponen para la ficha.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def ear_for_deceit(self) -> bool:
        """Ear for Deceit (3): dato sin efecto (no hay mentiras)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def eye_for_detail(self) -> bool:
        """Eye for Detail (3): dato sin efecto (no hay ocultos/pistas)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def steady_eye(self) -> bool:
        """Steady Eye (9): Ventaja en Percepción e Investigación."""
        return self.level >= STEADY_EYE_LEVEL

    @property
    def unerring_eye(self) -> bool:
        """Unerring Eye (13): dato sin efecto; usos en la tabla pura."""
        return self.level >= UNERRING_EYE_LEVEL

    @property
    def eye_for_weakness(self) -> bool:
        """Eye for Weakness (17): +3d6 al Sneak Attack marcado."""
        return self.level >= EYE_FOR_WEAKNESS_LEVEL

    def unerring_eye_uses(self) -> int:
        """Usos de Unerring Eye: ``max(1, mod SAB)`` (tabla pura)."""
        wis = 0
        try:
            wis = int(self.owner.abilities.mod("wis"))
        except Exception:
            pass
        return unerring_eye_uses(wis)


def apply_inquisitive(pj: Any, level: int | None = None,
                      rng: random.Random | None = None
                      ) -> InquisitiveFeatures:
    """Aplica la subclase Inquisitive a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. No impone competencias: Insight,
    Percepción e Investigación siguen viniendo de ``apply_rogue``.
    ``rng`` se acepta por el patrón de las demás subclases y no se usa.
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
            f"Inquisitive requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    trait = InquisitiveFeatures(name="Inquisitive", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = [
    "EYE_FOR_WEAKNESS_LEVEL",
    "InquisitiveFeatures",
    "MARK_ROUNDS",
    "STEADY_EYE_LEVEL",
    "UNERRING_EYE_LEVEL",
    "apply_inquisitive",
]
