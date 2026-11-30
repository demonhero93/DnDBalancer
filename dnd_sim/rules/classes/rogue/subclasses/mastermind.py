"""Subclase Mastermind (XGE) del Pícaro sobre las reglas 2024.

Rasgos por nivel de Pícaro (3 / 9 / 13 / 17):

- **Master of Intrigue** (3): dato sin efecto salvo las competencias de
  herramienta (disguise kit y forgery kit); los idiomas, el juego y la
  imitación del habla no se modelan.
- **Master of Tactics** (3): acción adicional de Help; concede Ventaja
  al siguiente ataque de un aliado contra un enemigo elegido.
- **Insightful Manipulator** (9): dato sin efecto; no hay observación
  fuera de combate ni comparación de características.
- **Misdirection** (13): reacción para redirigir un ataque a la criatura
  que da cobertura. (Todavía sin efecto en este paso.)
- **Soul of Deceit** (17): dato sin efecto; no hay lectura de mentes ni
  magia de verdad forzada.

Crear el rasgo no consume RNG.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.backgrounds import normalize_tool
from .....core.classes.rogue import (
    MAX_LEVEL,
    MIN_LEVEL,
    ROGUE_SUBCLASS_LEVEL,
)
from ...common import _de
from ..features import RogueFeatures
from ....traits.base import Trait

#: Nivel de Master of Tactics (3).
MASTER_OF_TACTICS_LEVEL = 3

#: Nivel de Insightful Manipulator (9).
INSIGHTFUL_MANIPULATOR_LEVEL = 9

#: Nivel de Misdirection (13).
MISDIRECTION_LEVEL = 13

#: Nivel de Soul of Deceit (17).
SOUL_OF_DECEIT_LEVEL = 17

#: Herramientas que concede Master of Intrigue (3).
MASTERMIND_TOOLS: tuple[str, ...] = ("Disguise Kit", "Forgery Kit")


@dataclass
class MastermindFeatures(Trait):
    """Rasgos de la subclase Mastermind.

    ``level`` es el nivel de Pícaro. Los rasgos con efecto consultan el
    nivel y el dueño; los datos sin efecto solo se exponen para la ficha.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def master_of_intrigue(self) -> bool:
        """Master of Intrigue (3): dato sin efecto (idiomas, juego)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def master_of_tactics(self) -> bool:
        """Master of Tactics (3): acción adicional de Help."""
        return self.level >= MASTER_OF_TACTICS_LEVEL

    @property
    def insightful_manipulator(self) -> bool:
        """Insightful Manipulator (9): dato sin efecto."""
        return self.level >= INSIGHTFUL_MANIPULATOR_LEVEL

    @property
    def misdirection(self) -> bool:
        """Misdirection (13): reacción para redirigir un ataque."""
        return self.level >= MISDIRECTION_LEVEL

    @property
    def soul_of_deceit(self) -> bool:
        """Soul of Deceit (17): dato sin efecto."""
        return self.level >= SOUL_OF_DECEIT_LEVEL


def apply_mastermind(pj: Any, level: int | None = None,
                     rng: random.Random | None = None) -> MastermindFeatures:
    """Aplica la subclase Mastermind a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. Añade Disguise Kit y Forgery Kit
    a las competencias de herramienta. No impone competencias de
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
            f"Mastermind requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    pj.tool_proficiencies = (
        set(getattr(pj, "tool_proficiencies", None) or set())
        | {normalize_tool(nombre) for nombre in MASTERMIND_TOOLS}
    )
    trait = MastermindFeatures(name="Mastermind", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = [
    "INSIGHTFUL_MANIPULATOR_LEVEL",
    "MASTERMIND_TOOLS",
    "MASTER_OF_TACTICS_LEVEL",
    "MISDIRECTION_LEVEL",
    "MastermindFeatures",
    "SOUL_OF_DECEIT_LEVEL",
    "apply_mastermind",
]
