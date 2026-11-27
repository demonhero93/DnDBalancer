"""Clase Rogue (Pícaro, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del pícaro. Los rasgos de combate
(Sneak Attack, Cunning Strike, defensas...) se añaden en pasos
posteriores; la subclase vive en :mod:`subclasses` y de momento está
vacía. ``apply_rogue`` es la puerta de entrada y equivale a
``apply_class(pj, "rogue")``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ....core.backgrounds import normalize_tool
from ....core.classes.rogue import (
    MIN_LEVEL,
    ROGUE_SAVES,
    ROGUE_SKILLS,
)
from ....core.skills import normalize_skill
from ...traits.base import Trait


@dataclass
class RogueFeatures(Trait):
    """Rasgos de la clase Pícaro.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)


def _rasgo(actor: Any) -> RogueFeatures | None:
    """Primer ``RogueFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, RogueFeatures):
            return trait
    return None


def apply_rogue(pj, skills=(), level=None, rng=None) -> RogueFeatures:
    """Aplica la clase Pícaro a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Destreza e Inteligencia, herramientas
    de ladrón y las habilidades indicadas (validadas contra la lista de
    la clase). No toca PG, CA ni ataques: el PJ llega con sus
    características finales.
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(20, int(lvl))) if lvl is not None else MIN_LEVEL
    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(ROGUE_SAVES)
    )
    pj.tool_proficiencies = (
        set(pj.tool_proficiencies or set())
        | {normalize_tool("Thieves' Tools")}
    )
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in ROGUE_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Pícaro: "
                f"opciones {sorted(ROGUE_SKILLS)}."
            )
        nuevas.add(nombre)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | nuevas
    )
    trait = RogueFeatures(name="Pícaro", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["RogueFeatures", "apply_rogue"]
