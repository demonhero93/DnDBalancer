"""Subclase Assassin (Asesino, PHB 2024) del Pícaro.

Rasgos por nivel (Rogue 3 / 9 / 13 / 17):

- **Assassinate** (3): ventaja en Iniciativa
  (``ventaja_iniciativa()``, mismo enganche que Feral Instinct) y,
  durante la primera ronda, ventaja en los ataques contra criaturas
  que aún no han tenido su turno; si el Sneak Attack impacta en esa
  ronda, daño extra del tipo del arma igual al nivel de Pícaro.
- **Assassin's Tools** (3): Disguise Kit y Poisoner's Kit, con
  competencia. El Poisoner's Kit habilita la opción Poison de Cunning
  Strike (mismo flag ``RogueFeatures.poisoner_kit``).
- **Infiltration Expertise** (9): Masterful Mimicry y Roving Aim son
  dato sin efecto (sin exploración ni movimiento en el simulador).
- **Envenom Weapons** (13): la opción Poison de Cunning Strike añade
  2d6 de veneno en la salvación inicial fallida y en cada repetición
  fallida; ignora la resistencia al veneno, no la inmunidad.
- **Death Strike** (17): si el Sneak Attack impacta en la primera
  ronda, salvación de Constitución (CD de Cunning Strike); al fallar
  se duplica todo el daño del ataque antes de resistencias.

Ningún rasgo introduce decisiones nuevas: todo es automático y sin
``pick``. El único RNG extra es la ventaja de Iniciativa del Assassin.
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
    assassinate_extra_damage,
)
from .....core.log import log_line as _log_line
from ...common import _de
from ....saves import registrar_resistencia, saving_throw
from ..features import RogueFeatures
from ....traits.base import Trait

_RNG_CREACION = random.Random(0)

#: Herramientas que concede Assassin's Tools (3).
ASSASSIN_TOOLS: tuple[str, ...] = ("Disguise Kit", "Poisoner's Kit")

#: Nivel de Death Strike (17).
DEATH_STRIKE_LEVEL = 17

#: Nivel de Infiltration Expertise (9).
INFILTRATION_LEVEL = 9

#: Nivel de Envenom Weapons (13).
ENVENOM_LEVEL = 13


@dataclass
class AssassinFeatures(Trait):
    """Rasgos de la subclase Assassin.

    ``level`` es el nivel de Pícaro; los hooks comprueban que el actor
    es ``owner`` y el nivel mínimo de cada rasgo.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    @property
    def masterful_mimicry(self) -> bool:
        """Infiltration Expertise (9): dato sin efecto.

        El simulador no modela disfraces ni exploración; se conserva el
        dato para la ficha y los tests, sin hook ni RNG.
        """
        return self.level >= INFILTRATION_LEVEL

    @property
    def roving_aim(self) -> bool:
        """Infiltration Expertise (9): dato sin efecto.

        El simulador no tiene movimiento ni distancias; se conserva el
        dato sin hook ni RNG.
        """
        return self.level >= INFILTRATION_LEVEL

    def ventaja_iniciativa(self) -> bool:
        """Assassinate (3): Iniciativa con ventaja.

        Enganche duck-typing de ``roll_initiative`` (el mismo que Feral
        Instinct y Remarkable Athlete). Sin decisión ni RNG propio: la
        ventaja solo cambia cómo se tira el d20 del Assassin.
        """
        return self.level >= ROGUE_SUBCLASS_LEVEL

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Assassinate (3): ventaja en ronda 1 contra quien no ha actuado.

        La criatura «aún no ha tenido su turno» si no está en
        ``ctx.turn_taken`` (el motor la marca al empezar su turno
        normal). Sin contexto o fuera de la ronda 1 no se añade nada y
        no se consume RNG.
        """
        if attacker is not self.owner or self.level < ROGUE_SUBCLASS_LEVEL:
            return
        if ctx is None or int(getattr(ctx, "round", 0) or 0) != 1:
            return
        if any(c is target for c in getattr(ctx, "turn_taken", ()) or ()):
            return
        mods.advantage_sources.append("Assassinate")

    def dano_de_asesino(self, target: Any, atk: Any, rango: Any, dmg: int, *,
                        crit: bool = False, ctx: Any = None,
                        rng: Any = None, log: Any = None):
        """Assassinate (3) y Death Strike (17) tras el daño base.

        Se consulta tras el daño base del arma (que ya incluye los dados
        de Sneak Attack) y antes de resistencias. Devuelve
        ``(extra, duplicar)`` o ``None``. El extra es una cifra, no
        dados: el crítico no lo duplica. Death Strike exige nivel 17,
        ronda 1 y Sneak Attack aplicado; el objetivo hace una salvación
        de CON (CD 8 + DES + competencia) y, si falla, se duplica todo
        el daño del ataque antes de resistencias. El veneno de Envenom
        Weapons se aplica aparte y no se duplica.
        """
        if self.level < ROGUE_SUBCLASS_LEVEL or ctx is None:
            return None
        if int(getattr(ctx, "round", 0) or 0) != 1:
            return None
        rogue = _de(self.owner, RogueFeatures)
        if rogue is None or not rogue.sneak_aplicado:
            return None
        extra = assassinate_extra_damage(self.level)
        duplicar = False
        if self.level >= DEATH_STRIKE_LEVEL and rng is not None:
            owner = self.owner
            dc = (8 + int(owner.abilities.mod("dex"))
                  + int(getattr(owner, "proficiency", 2) or 0))
            sr = saving_throw(target, "con", dc, rng, ctx=ctx)
            sr = registrar_resistencia(ctx, target, sr)
            if not sr.success:
                duplicar = True
                _log_line(ctx, f"{getattr(target, 'name', target)} falla la "
                               f"salvación de CON de Death Strike (CD {dc}): "
                               f"el daño del ataque se duplica")
        return (extra, duplicar)


def apply_assassin(pj: Any, level: int | None = None,
                   rng: random.Random | None = None) -> AssassinFeatures:
    """Aplica la subclase Assassin a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. Activa el Poisoner's Kit en el
    rasgo base (habilita Poison de Cunning Strike) y añade Disguise Kit
    y Poisoner's Kit a las competencias de herramienta. ``rng`` se
    acepta por el patrón de las demás subclases y no se usa: la
    subclase no elige nada al crearse.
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
            f"Assassin requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: llegó {lvl}."
        )
    rogue.poisoner_kit = True
    rogue.envenom_weapons = lvl >= ENVENOM_LEVEL
    pj.tool_proficiencies = (
        set(getattr(pj, "tool_proficiencies", None) or set())
        | {normalize_tool(nombre) for nombre in ASSASSIN_TOOLS}
    )
    trait = AssassinFeatures(name="Assassin", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["ASSASSIN_TOOLS", "AssassinFeatures", "apply_assassin"]
