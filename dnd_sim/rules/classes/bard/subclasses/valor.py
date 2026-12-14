"""College of Valor (Colegio del Valor) - PHB 2024.

Rasgos:
- Nivel 3: Bonus Proficiencies (armadura media, escudos, armas marciales),
  Combat Inspiration (inspiración se puede usar para añadir a daño o restar
  a CA tras ser atacado)
- Nivel 6: Extra Attack
- Nivel 14: Battle Magic (tras lanzar hechizo acción bonus, puede hacer
  un ataque con arma como parte de la misma acción bonus)
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....traits.base import Trait
from ....conditions import Condition
from ...common import _de
from .....core.enums import AttackRange
from ....damage import apply_damage_modifiers, inflict_damage
from ..utils import get_bardic_inspiration_die, chain_hook, chain_hook_void
from ..features import BardFeatures


@dataclass
class ValorFeatures(Trait):
    """Rasgos del College of Valor."""

    level: int = 3
    # Combat Inspiration (nivel 3): inspiración para daño o CA
    combat_inspiration: bool = False
    # Extra Attack (nivel 6)
    extra_attack: bool = False
    # Battle Magic (nivel 14): ataque tras hechizo bonus
    battle_magic: bool = False

    # Estado para Battle Magic
    _spell_cast_this_bonus: bool = field(default=False, repr=False, compare=False)

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self._spell_cast_this_bonus = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Battle Magic: reset flag al inicio del turno."""
        if actor is self.owner:
            self._spell_cast_this_bonus = False

    # --- Combat Inspiration (nivel 3) ---
    def combat_inspiration_damage(self, attacker: Any, target: Any, rng: Any,
                                   ctx: Any) -> int:
        """Añade dado de inspiración al daño del ataque.

        Returns:
            Daño extra aplicado (0 si no se usa).
        """
        rasgo = _de(self.owner, BardFeatures)
        if not self.combat_inspiration or rasgo is None:
            return 0
        if rasgo.bardic_inspiration_current <= 0 or rng is None:
            return 0
        # 50% decide usarlo para daño
        if pick(rng, ("no", "si")) == "no":
            return 0

        die = get_bardic_inspiration_die(rasgo)
        from .....core.dice import roll_dice
        extra = roll_dice(die, rng)
        rasgo.bardic_inspiration_current -= 1
        _log_line(ctx, f"{self.owner.name} usa Combat Inspiration (daño): +{extra} "
                       f"(usos restantes: {rasgo.bardic_inspiration_current})")
        return extra

    def combat_inspiration_ac(self, attacker: Any, target: Any, rng: Any,
                               ctx: Any) -> bool:
        """Usa inspiración para restar a CA tras ser atacado (reacción implícita).

        Returns:
            True si se usó (el motor debe aplicar la penalidad al ataque).
        """
        rasgo = _de(self.owner, BardFeatures)
        if not self.combat_inspiration or rasgo is None:
            return False
        if rasgo.bardic_inspiration_current <= 0 or rng is None:
            return False
        if attacker is self.owner:
            return False
        # 50% decide usarlo para CA
        if pick(rng, ("no", "si")) == "no":
            return False

        die = get_bardic_inspiration_die(rasgo)
        from .....core.dice import roll_dice
        reduccion = roll_dice(die, rng)
        rasgo.bardic_inspiration_current -= 1
        _log_line(ctx, f"{self.owner.name} usa Combat Inspiration (CA): -{reduccion} "
                       f"al ataque de {attacker.name} (usos restantes: {rasgo.bardic_inspiration_current})")
        # El motor debe leer ctx.combat_inspiration_ac_reduction
        ctx.combat_inspiration_ac_reduction = reduccion
        return True

    # --- Extra Attack (nivel 6) ---
    # Se maneja en el motor de combate via extra_attacks_for

    # --- Battle Magic (nivel 14) ---
    def battle_magic_extra_attack(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Si lanzó hechizo con acción bonus, permite un ataque con arma.

        Returns:
            True si se puede hacer el ataque extra.
        """
        if not self.battle_magic:
            return False
        if not self._spell_cast_this_bonus:
            return False
        if rng is None:
            return False
        # 50% decide hacerlo
        if pick(rng, ("no", "si")) == "no":
            return False
        self._spell_cast_this_bonus = False
        _log_line(ctx, f"{self.owner.name} usa Battle Magic: ataque con arma extra")
        return True

    def on_spell_cast_bonus(self, actor: Any, ctx: Any) -> None:
        """Marca que se lanzó un hechizo con acción bonus este turno."""
        if actor is self.owner and self.battle_magic:
            self._spell_cast_this_bonus = True


def _rasgo(actor: Any) -> ValorFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, ValorFeatures):
            return trait
    return None


def apply_valor(pj, level=None, rng=None) -> ValorFeatures:
    """Aplica College of Valor al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, BardFeatures)
    if rasgo_base is None:
        raise ValueError("College of Valor requiere BardFeatures base.")

    # Proficiencias: armadura media, escudos, armas marciales (dato sin efecto)
    # El modelo no guarda competencias de armadura/arma

    trait = ValorFeatures(name="Colegio del Valor", level=lvl)
    trait.owner = pj
    trait.combat_inspiration = lvl >= 3
    trait.extra_attack = lvl >= 6
    trait.battle_magic = lvl >= 14

    # Extra Attack se refleja en BardFeatures base para el motor
    if lvl >= 6:
        rasgo_base.extra_attack = True

    # Encadenar hooks en BardFeatures base
    chain_hook(rasgo_base, "combat_inspiration_damage", trait.combat_inspiration_damage)
    chain_hook(rasgo_base, "combat_inspiration_ac", trait.combat_inspiration_ac)
    chain_hook(rasgo_base, "battle_magic_extra_attack", trait.battle_magic_extra_attack)
    chain_hook_void(rasgo_base, "on_spell_cast_bonus", trait.on_spell_cast_bonus)
    chain_hook_void(rasgo_base, "on_turn_start", trait.on_turn_start)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["ValorFeatures", "apply_valor"]