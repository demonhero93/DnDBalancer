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
    tokens_of_the_departed_max,
    wails_from_the_grave_dice,
    wails_from_the_grave_uses,
)
from .....core.dice import roll_dice
from .....core.enums import DamageType
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ...common import _contexto, _de
from ....conditions import Condition
from ....damage import apply_damage_modifiers, inflict_damage
from ....traits.base import Trait
from ..features import RogueFeatures

#: Nivel de Whispers of the Dead y Wails from the Grave (3).
WHISPERS_OF_THE_DEAD_LEVEL = 3
WAILS_FROM_THE_GRAVE_LEVEL = 3

#: Nivel de Tokens of the Departed (9).
TOKENS_OF_THE_DEPARTED_LEVEL = 9

#: Nivel de Ghost Walk (13).
GHOST_WALK_LEVEL = 13

#: Duración de Ghost Walk: 10 minutos = 100 rondas.
GHOST_WALK_ROUNDS = 100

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
    wails_usos: int = 0
    trinkets: int = 0
    ghost_walk_usos: int = 0
    _ghost_walk_activa: bool = field(default=False, repr=False, compare=False)
    ghost_walk_hasta: int = field(default=0, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: usos completos, trinket inicial y sin Ghost Walk."""
        self.wails_usos = wails_from_the_grave_uses(self.level)
        self.trinkets = 1 if self.level >= DEATHS_FRIEND_LEVEL else 0
        self.ghost_walk_usos = (1 if self.level >= GHOST_WALK_LEVEL else 0)
        self._ghost_walk_activa = False
        self.ghost_walk_hasta = 0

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

    def on_creature_death(self, muerto: Any, *, source: Any = None,
                          ctx: Any = None, rng: Any = None) -> None:
        """Tokens of the Departed (9): reacción para crear un trinket.

        Cualquier criatura distinta del Phantom, de cualquier bando, que
        muera a su vista (30 pies y visibilidad siempre ciertos). Solo se
        ofrece si hay reacción libre, el Phantom no está Incapacitated y
        no ha alcanzado el máximo de trinkets. La decisión de usarla es
        un ``pick`` uniforme; con la reacción gastada no se ofrece otra.
        """
        if (rng is None or ctx is None or self.owner is None
                or self.level < TOKENS_OF_THE_DEPARTED_LEVEL
                or muerto is self.owner
                or not getattr(self.owner, "alive", True)):
            return
        if self.trinkets >= tokens_of_the_departed_max(self.level):
            return
        if not getattr(self.owner, "can_react", True):
            return
        estado = getattr(self.owner, "state", None)
        if getattr(estado, "reaction_used", False):
            return
        if pick(rng, ("no", "si")) != "si":
            return
        self.trinkets += 1
        if estado is not None:
            estado.reaction_used = True
        _log_line(ctx, f"{self.owner.name} crea un trinket de "
                       f"{getattr(muerto, 'name', muerto)} "
                       f"(Tokens of the Departed)")

    def modify_save_modifiers(self, mods: Any, target: Any, ability: str,
                              kind: str | None = None) -> None:
        """Tokens of the Departed (9): ventaja en salvaciones de CON.

        Solo mientras el Phantom lleve al menos un trinket. Las
        salvaciones de muerte no existen en el simulador: esa parte del
        rasgo es dato sin efecto.
        """
        if (target is not self.owner or self.level < TOKENS_OF_THE_DEPARTED_LEVEL
                or self.trinkets <= 0):
            return
        if str(ability).strip().lower() in ("con", "constitution"):
            mods.advantage_sources.append("Tokens of the Departed")

    def ghost_walk_en_curso(self, ctx: Any = None) -> bool:
        """Ghost Walk (13): forma espectral activa y dentro de duración.

        Termina al cumplirse las 100 rondas, al quedar el Phantom
        Incapacitated o al morir. No hay forma voluntaria de terminarla.
        """
        if (not self._ghost_walk_activa or self.owner is None
                or self.level < GHOST_WALK_LEVEL):
            return False
        if not getattr(self.owner, "alive", True):
            self._ghost_walk_activa = False
            return False
        try:
            if self.owner.conditions.has(Condition.INCAPACITATED):
                self._ghost_walk_activa = False
                return False
        except Exception:
            pass
        if ctx is not None:
            ronda = int(getattr(ctx, "round", 0) or 0)
            if ronda > self.ghost_walk_hasta:
                self._ghost_walk_activa = False
                return False
        return True

    def puede_activar_ghost_walk(self, ctx: Any = None) -> bool:
        """Ghost Walk se ofrece solo si hay uso libre o un trinket."""
        if (self.level < GHOST_WALK_LEVEL or self.owner is None
                or self.ghost_walk_en_curso(ctx)):
            return False
        if not getattr(self.owner, "alive", True):
            return False
        try:
            if self.owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        return self.ghost_walk_usos > 0 or self.trinkets > 0

    def activar_ghost_walk(self, ctx: Any = None) -> bool:
        """Activa Ghost Walk: primero el uso libre; después, un trinket."""
        if not self.puede_activar_ghost_walk(ctx):
            return False
        if self.ghost_walk_usos > 0:
            self.ghost_walk_usos -= 1
        else:
            self.trinkets -= 1
        ronda = int(getattr(ctx, "round", 1) or 1)
        self._ghost_walk_activa = True
        self.ghost_walk_hasta = ronda + GHOST_WALK_ROUNDS - 1
        return True

    def grant_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                               rango: Any, ctx: Any = None,
                               rng: Any = None, atk: Any = None) -> None:
        """Ghost Walk (13): Desventaja a los ataques contra el Phantom.

        Entra por el mismo cauce que Elusive: Desventaja del defensor que
        se cancela con Ventaja por las reglas normales.
        """
        if target is not self.owner or not self.ghost_walk_en_curso(ctx):
            return
        mods.disadvantage_sources.append("Ghost Walk")

    def _segundos_elegibles(self, primero: Any, ctx: Any) -> list:
        """Enemigos vivos y visibles distintos del primer objetivo."""
        actor = self.owner
        if actor is None or ctx is None:
            return []
        try:
            if actor.conditions.has(Condition.BLINDED):
                return []
        except Exception:
            pass
        validos = []
        for otro in getattr(ctx, "combatants", ()) or ():
            if otro is actor or otro is primero:
                continue
            if not getattr(otro, "alive", True):
                continue
            try:
                if not actor.is_hostile_to(otro):
                    continue
                if otro.conditions.has(Condition.INVISIBLE):
                    continue
            except Exception:
                continue
            validos.append(otro)
        return validos

    def aplicar_wails_from_the_grave(
            self, target: Any, rango: Any, dmg: int, *, atk: Any = None,
            crit: bool = False, ctx: Any = None, rng: Any = None,
            log: Any = None) -> None:
        """Wails from the Grave (3): daño necrótico tras el Sneak Attack.

        Lo llama el motor justo después del daño principal del ataque, solo
        si ese ataque aplicó Sneak Attack (``RogueFeatures.sneak_aplicado``)
        y es el turno del Phantom. Elige entre no usar Wails, gastar un uso
        o, desde nivel 9, destruir un trinket; después elige el segundo
        objetivo con ``pick`` uniforme. Sin segundo objetivo no se ofrece
        ni se consume RNG. El daño no lleva modificadores, no tira ataque
        ni salvación y no se duplica en crítico.
        """
        if (dmg <= 0 or rng is None or ctx is None or self.owner is None
                or self.level < WAILS_FROM_THE_GRAVE_LEVEL):
            return
        if getattr(ctx, "actor", None) is not self.owner:
            return
        if not getattr(self.owner, "alive", True):
            return
        rogue = _de(self.owner, RogueFeatures)
        if rogue is None or not rogue.sneak_aplicado:
            return
        segundos = self._segundos_elegibles(target, ctx)
        if not segundos:
            return
        opciones = ["sin Wails"]
        if self.wails_usos > 0:
            opciones.append("gastar uso")
        if (self.level >= TOKENS_OF_THE_DEPARTED_LEVEL
                and self.trinkets > 0):
            opciones.append("destruir trinket")
        eleccion = pick(rng, opciones)
        if eleccion == "sin Wails":
            return
        elegido = pick(rng, segundos)
        if eleccion == "gastar uso":
            self.wails_usos -= 1
        else:
            self.trinkets -= 1
        dados = wails_from_the_grave_dice(self.level)
        bruto = int(roll_dice(f"{dados}d6", rng))
        final = apply_damage_modifiers(bruto, DamageType.NECROTIC, elegido)
        inflict_damage(elegido, final, DamageType.NECROTIC,
                       source=self.owner, ctx=ctx, rng=rng)
        _log_line(ctx, f"{self.owner.name} usa Wails from the Grave sobre "
                       f"{elegido.name}: {final} daño necrótico "
                       f"({bruto} en los dados)")
        if self.deaths_friend and target is not None and target is not elegido:
            # Death's Friend (17): la misma tirada alcanza también al primer
            # objetivo, con sus propias resistencias y sin repetir el dado.
            final_primero = apply_damage_modifiers(
                bruto, DamageType.NECROTIC, target)
            inflict_damage(target, final_primero, DamageType.NECROTIC,
                           source=self.owner, ctx=ctx, rng=rng)
            _log_line(ctx, f"{self.owner.name} alcanza también a "
                           f"{target.name} con Death's Friend: "
                           f"{final_primero} daño necrótico")


class GhostWalkAction(CombatAction):
    """Ghost Walk (13): acción adicional para entrar en forma espectral.

    Solo se añade al Phantom de nivel >= 13. Se ofrece si no está ya
    activa y queda el uso libre del descanso largo o al menos un trinket;
    el uso libre se gasta primero y no hay ``pick`` para elegir la ruta.
    """

    def __init__(self) -> None:
        self.name = "Caminar Fantasmal"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        trait = _de(actor, PhantomFeatures)
        if trait is None or getattr(ctx, "rng", None) is None:
            return False
        return trait.puede_activar_ghost_walk(ctx)

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        trait = _de(actor, PhantomFeatures)
        if trait is None or not trait.activar_ghost_walk(context):
            return
        _log_line(context, f"{getattr(actor, 'name', 'Pícaro')} activa "
                           f"Ghost Walk (10 minutos)")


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
    trait.wails_usos = wails_from_the_grave_uses(lvl)
    trait.trinkets = 1 if lvl >= DEATHS_FRIEND_LEVEL else 0
    trait.ghost_walk_usos = 1 if lvl >= GHOST_WALK_LEVEL else 0
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    if lvl >= GHOST_WALK_LEVEL:
        pj.actions = list(getattr(pj, "actions", None) or []) + [
            GhostWalkAction()]
    return trait


__all__ = [
    "DEATHS_FRIEND_LEVEL",
    "GHOST_WALK_LEVEL",
    "GHOST_WALK_ROUNDS",
    "GhostWalkAction",
    "PhantomFeatures",
    "TOKENS_OF_THE_DEPARTED_LEVEL",
    "WAILS_FROM_THE_GRAVE_LEVEL",
    "WHISPERS_OF_THE_DEAD_LEVEL",
    "apply_phantom",
]
