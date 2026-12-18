"""Subclase Thief (Pícaro, PHB 2024).

Estado y rasgos de la subclase. Fast Hands, Second-Story Work y Use
Magic Device son datos sin efecto en el simulador (no hay cerraduras,
trampas, movimiento, objetos mágicos ni pergaminos). Supreme Sneak y
Thief's Reflexes se añaden en pasos posteriores.
"""

from __future__ import annotations

import contextlib
import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import MAX_LEVEL, MIN_LEVEL, ROGUE_SUBCLASS_LEVEL
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....conditions import Condition
from ....traits.base import Trait
from ...common import _de
from ..features import RogueFeatures

#: Niveles de activación de los rasgos.
FAST_HANDS_LEVEL = 3
SECOND_STORY_WORK_LEVEL = 3
SUPREME_SNEAK_LEVEL = 9
USE_MAGIC_DEVICE_LEVEL = 13
THIEFS_REFLEXES_LEVEL = 17


@dataclass
class ThiefFeatures(Trait):
    """Rasgos del Thief y estado por combate."""

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def fast_hands(self) -> bool:
        return self.level >= FAST_HANDS_LEVEL

    @property
    def second_story_work(self) -> bool:
        return self.level >= SECOND_STORY_WORK_LEVEL

    @property
    def supreme_sneak(self) -> bool:
        return self.level >= SUPREME_SNEAK_LEVEL

    @property
    def use_magic_device(self) -> bool:
        return self.level >= USE_MAGIC_DEVICE_LEVEL

    @property
    def thiefs_reflexes(self) -> bool:
        return self.level >= THIEFS_REFLEXES_LEVEL

    def reset(self) -> None:
        """Un combate nuevo: sin estado propio que limpiar todavía."""

    def _instancia_escondido(self) -> Any:
        """Instancia de Invisible creada por la acción Esconderse."""
        if self.owner is None:
            return None
        instancias = getattr(getattr(self.owner, "conditions", None), "instances", None) or ()
        for instancia in instancias:
            if (
                getattr(instancia, "condition", None) is Condition.INVISIBLE
                and getattr(instancia, "origen", None) == "hide"
            ):
                return instancia
        return None

    def permite_stealth_attack(self, ctx: Any = None) -> bool:
        """Supreme Sneak: ¿puede elegir el efecto Stealth Attack?"""
        return bool(self.supreme_sneak and self._instancia_escondido() is not None)

    def resolver_stealth_attack(self, ctx: Any, rng: Any) -> bool:
        """Stealth Attack: con cobertura conserva el Invisible de Esconderse.

        Sin cobertura retira esa misma instancia (fin normal al atacar).
        Si no hay instancia de Esconderse no hace nada.
        """
        instancia = self._instancia_escondido()
        if instancia is None or rng is None:
            return False
        cobertura = pick(rng, ["con cobertura", "sin cobertura"])
        if cobertura == "con cobertura":
            _log_line(
                ctx,
                f"{self.owner.name} sigue invisible tras el ataque (Stealth Attack, con cobertura)",
            )
            return True
        with contextlib.suppress(Exception):
            self.owner.conditions.remove_instance(instancia)
        _log_line(
            ctx,
            f"{self.owner.name} deja de estar invisible tras el "
            f"ataque (Stealth Attack, sin cobertura)",
        )
        return True


def apply_thief(
    pj: Any, level: int | None = None, rng: random.Random | None = None
) -> ThiefFeatures:
    """Aplica Thief a un Pícaro de nivel >= 3."""
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError("Primero aplica la clase pícaro con apply_rogue(pj).")
    lvl = rogue.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(f"Thief requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: llegó {lvl}.")
    rasgo = ThiefFeatures(name="Thief", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    return rasgo


__all__ = [
    "FAST_HANDS_LEVEL",
    "SECOND_STORY_WORK_LEVEL",
    "SUPREME_SNEAK_LEVEL",
    "USE_MAGIC_DEVICE_LEVEL",
    "THIEFS_REFLEXES_LEVEL",
    "ThiefFeatures",
    "apply_thief",
]
