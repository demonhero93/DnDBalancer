"""Subclase Soulknife (Pícaro, PHB 2024).

Estado y rasgos de la subclase. Los dados de energía psiónica reutilizan
la tabla pura del Psi Warrior (``core.classes.fighter``): número y tamaño
dependen solo del nivel. Psychic Whispers y la mano libre son datos sin
efecto en el simulador; el resto de mecánicas se añade en pasos
posteriores.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.fighter import psionic_dice_count, psionic_die_sides
from .....core.classes.rogue import MAX_LEVEL, MIN_LEVEL, ROGUE_SUBCLASS_LEVEL
from ...common import _de
from ..features import RogueFeatures
from ....traits.base import Trait

#: Niveles de activación de los rasgos.
PSIONIC_POWER_LEVEL = 3
PSYCHIC_BLADES_LEVEL = 3
PSI_BOLSTERED_KNACK_LEVEL = 3
PSYCHIC_WHISPERS_LEVEL = 3
SOUL_BLADES_LEVEL = 9
PSYCHIC_VEIL_LEVEL = 13
REND_MIND_LEVEL = 17


@dataclass
class SoulknifeFeatures(Trait):
    """Rasgos del Soulknife y reserva de dados psiónicos por combate."""

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    dados_restantes: int = 0
    dados_lados: int = 6

    def __post_init__(self) -> None:
        self.dados_lados = psionic_die_sides(self.level)
        if self.dados_restantes == 0:
            self.dados_restantes = psionic_dice_count(self.level)

    @property
    def psionic_power(self) -> bool:
        return self.level >= PSIONIC_POWER_LEVEL

    @property
    def psychic_blades(self) -> bool:
        return self.level >= PSYCHIC_BLADES_LEVEL

    @property
    def psi_bolstered_knack(self) -> bool:
        return self.level >= PSI_BOLSTERED_KNACK_LEVEL

    @property
    def psychic_whispers(self) -> bool:
        return self.level >= PSYCHIC_WHISPERS_LEVEL

    @property
    def soul_blades(self) -> bool:
        return self.level >= SOUL_BLADES_LEVEL

    @property
    def psychic_veil(self) -> bool:
        return self.level >= PSYCHIC_VEIL_LEVEL

    @property
    def rend_mind(self) -> bool:
        return self.level >= REND_MIND_LEVEL

    def reset(self) -> None:
        """Un combate nuevo: dados psiónicos llenos."""
        self.dados_lados = psionic_die_sides(self.level)
        self.dados_restantes = psionic_dice_count(self.level)


def apply_soulknife(pj: Any, level: int | None = None,
                    rng: random.Random | None = None) -> SoulknifeFeatures:
    """Aplica Soulknife a un Pícaro de nivel >= 3."""
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError("Primero aplica la clase pícaro con apply_rogue(pj).")
    lvl = rogue.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Soulknife requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: llegó {lvl}."
        )
    rasgo = SoulknifeFeatures(name="Soulknife", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    return rasgo


__all__ = [
    "PSIONIC_POWER_LEVEL",
    "PSYCHIC_BLADES_LEVEL",
    "PSI_BOLSTERED_KNACK_LEVEL",
    "PSYCHIC_WHISPERS_LEVEL",
    "SOUL_BLADES_LEVEL",
    "PSYCHIC_VEIL_LEVEL",
    "REND_MIND_LEVEL",
    "SoulknifeFeatures",
    "apply_soulknife",
]
