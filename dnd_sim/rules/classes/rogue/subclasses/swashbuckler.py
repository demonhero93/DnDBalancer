"""Subclase Swashbuckler (Pícaro, XGE 2014).

Estado y rasgos de la subclase. Fancy Footwork y Elegant Maneuver son
datos sin efecto en el simulador (no hay movimiento ni pruebas de
Acrobatics/Athletics encadenadas a una acción adicional). Panache y
Master Duelist se añaden en pasos posteriores.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.rogue import (MAX_LEVEL, MIN_LEVEL,
                                    ROGUE_SUBCLASS_LEVEL,
                                    swashbuckler_initiative_bonus)
from .....core.enums import AttackRange
from .....core.dice import roll_d20
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction, _living_enemies
from ...common import _contexto, _de
from ..features import RogueFeatures
from ....checks import skill_check
from ....conditions import Condition
from ....roll_modifiers import evaluar_d20, fusionar_modo
from ....traits.base import Trait

#: Niveles de activación de los rasgos.
FANCY_FOOTWORK_LEVEL = 3
RAKISH_AUDACITY_LEVEL = 3
PANACHE_LEVEL = 9
ELEGANT_MANEUVER_LEVEL = 13
MASTER_DUELIST_LEVEL = 17


@dataclass
class SwashbucklerFeatures(Trait):
    """Rasgos del Swashbuckler y estado por combate."""

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    _panache_objetivos: list = field(default_factory=list, repr=False,
                                     compare=False)
    master_duelist_usos: int = 0

    def __post_init__(self) -> None:
        self.master_duelist_usos = (
            1 if self.level >= MASTER_DUELIST_LEVEL else 0)

    @property
    def fancy_footwork(self) -> bool:
        return self.level >= FANCY_FOOTWORK_LEVEL

    @property
    def rakish_audacity(self) -> bool:
        return self.level >= RAKISH_AUDACITY_LEVEL

    @property
    def panache(self) -> bool:
        return self.level >= PANACHE_LEVEL

    @property
    def elegant_maneuver(self) -> bool:
        return self.level >= ELEGANT_MANEUVER_LEVEL

    @property
    def master_duelist(self) -> bool:
        return self.level >= MASTER_DUELIST_LEVEL

    def reset(self) -> None:
        """Un combate nuevo: retira todas las marcas de Panache propias."""
        if self.owner is None:
            self._panache_objetivos = []
            return
        for objetivo in self._panache_objetivos:
            marcas = getattr(getattr(objetivo, "state", None), "panache", None)
            if isinstance(marcas, dict):
                marcas.pop(self.owner.name, None)
        self._panache_objetivos = []
        self.master_duelist_usos = (
            1 if self.level >= MASTER_DUELIST_LEVEL else 0)

    def bonus_iniciativa(self, *, rng: Any = None) -> int:
        """Rakish Audacity: Carisma a la iniciativa, nunca negativo."""
        if not self.rakish_audacity or self.owner is None:
            return 0
        return swashbuckler_initiative_bonus(
            self.level, self.owner.abilities.mod("cha"))

    def marca_permite_sneak(self, target: Any, ctx: Any) -> bool:
        """Rakish Audacity: Sneak Attack a solas, sin Ventaja.

        El motor ya comprobó arma, Desventaja y el límite de una vez por
        turno; aquí solo se exige cuerpo a cuerpo con Finesse y la
        convención «a solas» (un ``pick`` solo si hay otras criaturas).
        """
        if not self.rakish_audacity or self.owner is None or ctx is None:
            return False
        atk = getattr(ctx, "sneak_atk", None)
        rango = getattr(ctx, "sneak_rango", None)
        if atk is None or rango is not AttackRange.MELEE:
            return False
        if "finesse" not in (getattr(atk, "properties", None) or set()):
            return False
        if getattr(ctx, "ataque_con_desventaja", False):
            return False
        rogue = _de(self.owner, RogueFeatures)
        if rogue is not None and rogue.sneak_used_this_turn:
            return False
        otras = [c for c in (getattr(ctx, "combatants", None) or ())
                 if c is not self.owner and c is not target
                 and getattr(c, "alive", True)]
        if not otras:
            return True
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ["a solas", *otras]) == "a solas"

    def panache_activo(self, target: Any, ctx: Any) -> bool:
        """¿Sigue este Swashbuckler marcando a ``target`` con Panache?"""
        if self.owner is None or ctx is None:
            return False
        marcas = getattr(getattr(target, "state", None), "panache", None)
        if not marcas:
            return False
        valor = marcas.get(self.owner.name)
        if valor is None:
            return False
        caduca, ref = valor if isinstance(valor, tuple) else (valor, self.owner)
        return (ref is self.owner and getattr(ref, "alive", True)
                and int(getattr(ctx, "round", 0) or 0) < int(caduca))

    def marcar_panache(self, target: Any, ctx: Any) -> None:
        """Marca al objetivo durante 10 rondas (1 minuto)."""
        estado = getattr(target, "state", None)
        if estado is None:
            return
        if getattr(estado, "panache", None) is None:
            estado.panache = {}
        estado.panache[self.owner.name] = (
            int(getattr(ctx, "round", 1) or 1) + 10, self.owner)
        if target not in self._panache_objetivos:
            self._panache_objetivos.append(target)

    def _objetivos_elegibles(self, ctx: Any) -> list:
        """Enemigos vivos, hostiles y aún sin Panache de este Swashbuckler."""
        if self.owner is None:
            return []
        elegibles = []
        for criatura in _living_enemies(ctx):
            if criatura is self.owner or not getattr(criatura, "alive", True):
                continue
            try:
                if criatura.conditions.has(Condition.INCAPACITATED):
                    continue
            except Exception:
                pass
            if self.panache_activo(criatura, ctx):
                continue
            elegibles.append(criatura)
        return elegibles

    def resolver_panache(self, target: Any, ctx: Any, rng: Any) -> bool:
        """Panache: Persuasión enfrentada a Intuición; empate = fallo."""
        insight = skill_check(target, "insight", 0, rng, ctx=ctx)
        persuasion = skill_check(self.owner, "persuasion",
                                 insight.total + 1, rng, ctx=ctx)
        if not persuasion.success:
            _log_line(ctx, f"{self.owner.name} falla Panache contra "
                           f"{target.name} ({persuasion.total} vs "
                           f"{insight.total})")
            return False
        self.marcar_panache(target, ctx)
        _log_line(ctx, f"{target.name} queda bajo Panache de "
                       f"{self.owner.name} ({persuasion.total} vs "
                       f"{insight.total})")
        return True


    def decidir_master_duelist(self, attacker: Any, target: Any, atk: Any,
                               rango: Any, *, roll: int, total: int, ca: int,
                               hit: bool, mode: Any, ctx: Any = None,
                               rng: Any = None, log: Any = None):
        """Master Duelist (17): repite un fallo con Ventaja, un uso.

        Devuelve ``(hit, total, roll, crit, fallo_natural)`` o ``None``.
        El uso se gasta aunque la repetición vuelva a fallar. La Ventaja
        se combina con el modo original (se cancela con Desventaja).
        """
        if (attacker is not self.owner or not self.master_duelist
                or hit or rng is None or self.master_duelist_usos <= 0):
            return None
        if pick(rng, ("no", "si")) == "no":
            return None
        self.master_duelist_usos -= 1
        nuevo_modo = fusionar_modo(mode, True, False)
        dado = roll_d20(rng, nuevo_modo)
        nuevo_roll = int(getattr(dado, "value", dado))
        nuevo_total = nuevo_roll + (int(total) - int(roll))
        crit, fallo = evaluar_d20(nuevo_roll, attacker, atk)
        nuevo_hit = bool(crit or (not fallo and nuevo_total >= ca))
        _log_line(ctx, f"{self.owner.name} repite el ataque con "
                       f"Master Duelist ({nuevo_total} vs CA {ca})")
        return nuevo_hit, nuevo_total, nuevo_roll, crit, fallo


class PanacheAction(CombatAction):
    """Panache (9): acción principal para marcar a un enemigo."""

    def __init__(self) -> None:
        self.name = "Panache"
        self.action_type = ActionType.ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        trait = _de(actor, SwashbucklerFeatures)
        rng = getattr(ctx, "rng", None)
        return bool(trait is not None and trait.panache and rng is not None
                    and trait._objetivos_elegibles(ctx))

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _de(actor, SwashbucklerFeatures)
        rng = getattr(context, "rng", None)
        elegibles = trait._objetivos_elegibles(context)
        if not elegibles or rng is None:
            return
        objetivo = pick(rng, elegibles)
        trait.resolver_panache(objetivo, context, rng)


def apply_swashbuckler(pj: Any, level: int | None = None,
                       rng: random.Random | None = None
                       ) -> SwashbucklerFeatures:
    """Aplica Swashbuckler a un Pícaro de nivel >= 3."""
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError("Primero aplica la clase pícaro con apply_rogue(pj).")
    lvl = rogue.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Swashbuckler requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = SwashbucklerFeatures(name="Swashbuckler", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    if lvl >= PANACHE_LEVEL:
        pj.actions = list(getattr(pj, "actions", None) or [])
        pj.actions.append(PanacheAction())
    return rasgo


__all__ = [
    "FANCY_FOOTWORK_LEVEL",
    "RAKISH_AUDACITY_LEVEL",
    "PANACHE_LEVEL",
    "ELEGANT_MANEUVER_LEVEL",
    "MASTER_DUELIST_LEVEL",
    "PanacheAction",
    "SwashbucklerFeatures",
    "apply_swashbuckler",
]
