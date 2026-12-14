"""College of Swords (Colegio de las Espadas) - XGE 2017 / TCE 2020.

Rasgos:
- Nivel 3: Bonus Proficiencies (medium armor, scimitars, performance - dato),
           Fighting Style (Dueling / Two-Weapon Fighting),
           Blade Flourish (extiende Bardic Inspiration: defensive/slashing/mobile)
- Nivel 6: Extra Attack (ataca dos veces)
- Nivel 14: Master's Flourish (Blade Flourish con d6 sin gastar inspiración)
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, Optional

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....traits.base import Trait
from ...common import _de
from .....core.classes.bard import (
    BLADE_FLOURISH_OPTIONS,
    FIGHTING_STYLE_OPTIONS,
    MASTERS_FLOURISH_DIE,
    bardic_inspiration_die,
)
from .....core.dice import roll_dice
from ..utils import get_bardic_inspiration_die, chain_hook, chain_hook_void
from ..features import BardFeatures


@dataclass
class SwordsFeatures(Trait):
    """Rasgos del College of Swords."""

    level: int = 3
    # Bonus Proficiencies: medium armor, scimitars, performance (dato)
    bonus_armor_prof: bool = True
    bonus_weapon_prof: bool = True  # scimitars
    bonus_skill_prof: bool = True   # performance
    # Fighting Style (nivel 3): "dueling" o "two_weapon"
    fighting_style: str = "dueling"
    # Blade Flourish (nivel 3): opciones disponibles
    blade_flourish_options: tuple[str, ...] = BLADE_FLOURISH_OPTIONS
    # Extra Attack (nivel 6)
    extra_attack: bool = False
    # Master's Flourish (nivel 14): d6 sin gastar inspiración
    masters_flourish: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass

    # --- Bonus Proficiencies (nivel 3) ---
    # Dato sin efecto de combate adicional

    # --- Fighting Style (nivel 3) ---
    def get_fighting_style_bonus(self, weapon_props: set[str], is_offhand: bool) -> int:
        """Devuelve bonus de daño según Fighting Style.

        Args:
            weapon_props: propiedades del arma (ej: {"versatile", "finesse"})
            is_offhand: True si es ataque con mano secundaria

        Returns:
            Bonus de daño (0, 2, o mod de habilidad para TWF)
        """
        if self.fighting_style == "dueling":
            # Dueling: +2 daño con arma de una mano (no versatile en dos manos)
            # Simplificación: si no es two-handed, +2
            if "two_handed" not in weapon_props and "heavy" not in weapon_props:
                return 2
            return 0
        elif self.fighting_style == "two_weapon":
            # Two-Weapon Fighting: añade mod de habilidad a ataque off-hand
            # Se maneja en el motor de ataque, aquí solo indica que aplica
            return 0  # El motor suma el mod de habilidad
        return 0

    def applies_two_weapon_fighting(self) -> bool:
        """True si Fighting Style es Two-Weapon Fighting."""
        return self.fighting_style == "two_weapon"

    # --- Blade Flourish (nivel 3) ---
    def blade_flourish_attack(self, actor: Any, target: Any, ctx: Any, rng: Any,
                               flourish_type: str, spend_inspiration: bool = True) -> dict:
        """Ejecuta Blade Flourish tras un ataque que impacta.

        Args:
            actor: el bardo
            target: objetivo del ataque
            ctx: contexto
            rng: generador aleatorio
            flourish_type: "defensive" | "slashing" | "mobile"
            spend_inspiration: si True, gasta 1 inspiración (False para Master's Flourish)

        Returns:
            Dict con efectos aplicados.
        """
        from ..features import BardFeatures
        rasgo_base = _de(self.owner, BardFeatures)
        if rasgo_base is None:
            return {"applied": False, "reason": "no BardFeatures"}

        if spend_inspiration and rasgo_base.bardic_inspiration_current <= 0:
            return {"applied": False, "reason": "no inspiration"}

        if self.level < 3:
            return {"applied": False, "reason": "level < 3"}

        if flourish_type not in self.blade_flourish_options:
            return {"applied": False, "reason": f"invalid flourish {flourish_type}"}

        # Determinar dado de inspiración
        if spend_inspiration:
            die = get_bardic_inspiration_die(rasgo_base)
            rasgo_base.bardic_inspiration_current -= 1
        else:
            # Master's Flourish: d6 fijo
            die = MASTERS_FLOURISH_DIE

        flourish_die = roll_dice(die, rng)
        results = {"applied": True, "flourish": flourish_type, "die": flourish_die, "effects": []}

        if flourish_type == "defensive":
            # Defensive Flourish: +dado a AC hasta siguiente turno
            # Dato: se registra en actor para que el motor lo use
            actor.blade_flourish_ac_bonus = getattr(actor, "blade_flourish_ac_bonus", 0) + flourish_die
            results["effects"].append(f"+{flourish_die} AC until next turn")
            _log_line(ctx, f"{actor.name} Blade Flourish (Defensive): +{flourish_die} AC")

        elif flourish_type == "slashing":
            # Slashing Flourish: +dado daño a objetivo + otra criatura 5ft
            # Aplicar daño extra al objetivo principal
            target.hp = max(0, target.hp - flourish_die)
            results["effects"].append(f"+{flourish_die} slashing to primary target")
            _log_line(ctx, f"{actor.name} Blade Flourish (Slashing): +{flourish_die} to {target.name}")

            # Buscar otra criatura a 5ft (simplificación: primer enemigo vivo distinto)
            for combatant in getattr(ctx, "combatants", []):
                if combatant is not target and combatant is not actor:
                    if getattr(combatant, "team", None) != getattr(actor, "team", None):
                        if getattr(combatant, "alive", True):
                            combatant.hp = max(0, combatant.hp - flourish_die)
                            results["effects"].append(f"+{flourish_die} slashing to {combatant.name}")
                            _log_line(ctx, f"  Splash to {combatant.name}: +{flourish_die}")
                            break

        elif flourish_type == "mobile":
            # Mobile Flourish: push 5ft + movimiento gratis sin OA
            # Dato: push y movimiento sin OA
            results["effects"].append(f"push 5ft, free movement no OA")
            _log_line(ctx, f"{actor.name} Blade Flourish (Mobile): push 5ft, free movement no OA")

        return results

    # --- Extra Attack (nivel 6) ---
    # Se resuelve en BardFeatures.extra_attack

    # --- Master's Flourish (nivel 14) ---
    def can_use_masters_flourish(self) -> bool:
        """True si puede usar Master's Flourish (nivel 14+)."""
        return self.level >= 14 and self.masters_flourish


def _rasgo(actor: Any) -> Optional[SwordsFeatures]:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, SwordsFeatures):
            return trait
    return None


def apply_swords(pj, level=None, rng=None, fighting_style: str = "dueling") -> SwordsFeatures:
    """Aplica College of Swords al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, BardFeatures)
    if rasgo_base is None:
        raise ValueError("College of Swords requiere BardFeatures base.")

    # Validar fighting_style
    if fighting_style not in FIGHTING_STYLE_OPTIONS:
        raise ValueError(f"Fighting Style inválido: {fighting_style}. Opciones: {FIGHTING_STYLE_OPTIONS}")

    trait = SwordsFeatures(name="Colegio de las Espadas", level=lvl)
    trait.owner = pj
    trait.fighting_style = fighting_style
    trait.extra_attack = lvl >= 6
    trait.masters_flourish = lvl >= 14

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]

    # Encadenar Fighting Style bonus en BardFeatures
    chain_hook(rasgo_base, "get_fighting_style_bonus", trait.get_fighting_style_bonus)
    chain_hook(rasgo_base, "applies_two_weapon_fighting", trait.applies_two_weapon_fighting)

    # Encadenar Extra Attack en BardFeatures
    if trait.extra_attack:
        rasgo_base.extra_attack = True

    # Encadenar Blade Flourish en BardicInspirationAction (via BardFeatures)
    chain_hook(rasgo_base, "blade_flourish_attack", trait.blade_flourish_attack)

    # Encadenar Master's Flourish
    chain_hook(rasgo_base, "masters_flourish_attack",
               lambda actor, target, ctx, rng, flourish_type:
               trait.blade_flourish_attack(actor, target, ctx, rng, flourish_type, spend_inspiration=False)
               if trait.can_use_masters_flourish() else {"applied": False, "reason": "not available"})

    return trait


__all__ = ["SwordsFeatures", "apply_swords"]