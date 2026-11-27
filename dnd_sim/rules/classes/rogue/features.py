"""Clase Rogue (Pícaro, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del pícaro. Los rasgos de combate
(Sneak Attack, Cunning Strike, defensas...) se añaden en pasos
posteriores; la subclase vive en :mod:`subclasses` y de momento está
vacía. ``apply_rogue`` es la puerta de entrada y equivale a
``apply_class(pj, "rogue")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (sencillas y marciales con
  Finesse, armadura ligera): el modelo de PJ no guarda competencias de
  arma/armadura; son dato sin efecto (mismo criterio que Fighter).
- **Expertise** (1 y 6): doble competencia sobre habilidades YA
  competentes. Sin lista explícita se eligen al azar con ``sample``
  entre las competentes del PJ (2 hasta nivel 5, 4 desde el 6); con
  lista explícita se valida que sean competentes y que no se supere el
  cupo.
- **Weapon Mastery** (1): siempre 2 armas, elegidas del pool con
  :func:`~dnd_sim.rules.classes.common.asignar_maestrias` (mismo helper
  que Fighter).
- **Reliable Talent** (7): en pruebas de habilidad con competencia, un
  d20 de 9 o menos cuenta como 10. Se implementa como suelo del total
  (``CheckModifiers.minimum_total``), equivalente exacto sin consumir
  RNG adicional; nunca en ataques ni salvaciones.
- **Slippery Mind** (15): añade competencia en salvaciones de Sabiduría
  y Carisma al aplicar la clase.
- **Thieves' Cant** y herramientas de ladrón: dato sin efecto salvo la
  competencia en herramientas (el modelo no tiene idiomas).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from ....core.backgrounds import normalize_tool
from ....core.classes.rogue import (
    MIN_LEVEL,
    ROGUE_ASI_LEVELS,
    ROGUE_EPIC_BOON_LEVEL,
    ROGUE_SAVES,
    ROGUE_SKILLS,
    expertise_count,
    rogue_weapon_mastery_count,
)
from ....core.randomness import sample
from ....core.skills import normalize_skill
from ...roll_modifiers import CheckModifiers
from ...traits.base import Trait
from ..common import asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class RogueFeatures(Trait):
    """Rasgos de la clase Pícaro.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = ROGUE_ASI_LEVELS
    epic_boon_level: int = ROGUE_EPIC_BOON_LEVEL
    # Habilidades con Expertise y armas con Maestría elegidas.
    expertise: list[str] = field(default_factory=list)
    maestrias: list[str] = field(default_factory=list)
    # Cunning Strike Poison exige kit de envenenador (parámetro explícito).
    poisoner_kit: bool = False
    owner: Any = field(default=None, repr=False, compare=False)

    def modify_check_modifiers(self, mods: CheckModifiers, target: Any,
                               ability: str, skill: str | None = None,
                               **kwargs: Any) -> None:
        """Reliable Talent (7): d20 mínimo 10 en habilidades competentes.

        Solo pruebas de habilidad (``skill`` no nulo) del propio dueño y
        con competencia o Expertise; se aplica como suelo del total, que
        es matemáticamente ``max(d20, 10) + bono`` sin tocar el RNG.
        """
        if (self.level < 7 or target is not self.owner
                or skill is None):
            return
        nombre = normalize_skill(skill)
        competentes = (set(getattr(target, "skill_proficiencies", None) or ())
                       | set(getattr(target, "skill_expertise", None) or ()))
        if nombre not in competentes:
            return
        suelo = 10 + int(target.skill_bonus(nombre))
        actual = mods.minimum_total
        mods.minimum_total = suelo if actual is None else max(actual, suelo)


def _rasgo(actor: Any) -> RogueFeatures | None:
    """Primer ``RogueFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, RogueFeatures):
            return trait
    return None


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in ROGUE_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Pícaro: "
                f"opciones {sorted(ROGUE_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_expertise(pj, lvl: int, expertise, rng) -> list[str]:
    """Valida o elige al azar las habilidades con Expertise."""
    competentes = set(getattr(pj, "skill_proficiencies", None) or ())
    cupo = expertise_count(lvl)
    if expertise:
        elegidas = []
        for habilidad in expertise:
            nombre = normalize_skill(habilidad)
            if nombre not in competentes:
                raise ValueError(
                    f"Expertise requiere competencia previa en {nombre!r}."
                )
            if nombre not in elegidas:
                elegidas.append(nombre)
        if len(elegidas) > cupo:
            raise ValueError(
                f"Expertise permite {cupo} habilidades en nivel {lvl}: "
                f"{len(elegidas)} indicadas."
            )
        return elegidas
    return [str(x) for x in sample(rng, sorted(competentes), cupo)]


def apply_rogue(pj, skills=(), level=None, rng=None, expertise=(),
                poisoner_kit=False) -> RogueFeatures:
    """Aplica la clase Pícaro a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Destreza e Inteligencia, herramientas
    de ladrón, las habilidades indicadas (validadas contra la lista de
    la clase) y Sabiduría/Carisma desde nivel 15. Añade Expertise y
    Maestría con Armas. No toca PG, CA ni ataques: el PJ llega con sus
    características finales.
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(20, int(lvl))) if lvl is not None else MIN_LEVEL
    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(ROGUE_SAVES)
    )
    if lvl >= 15:  # Slippery Mind.
        pj.save_proficiencies |= {"wis", "cha"}
    pj.tool_proficiencies = (
        set(pj.tool_proficiencies or set())
        | {normalize_tool("Thieves' Tools")}
    )
    nuevas = _validar_habilidades(skills)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | nuevas
    )
    azar = rng if rng is not None else _RNG_CREACION
    trait = RogueFeatures(name="Pícaro", level=lvl,
                          poisoner_kit=bool(poisoner_kit))
    trait.owner = pj
    trait.expertise = _elegir_expertise(pj, lvl, expertise, azar)
    pj.skill_expertise = (
        set(pj.skill_expertise or set()) | set(trait.expertise)
    )
    trait.maestrias = asignar_maestrias(
        pj, azar, rogue_weapon_mastery_count(lvl))
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["RogueFeatures", "apply_rogue"]
