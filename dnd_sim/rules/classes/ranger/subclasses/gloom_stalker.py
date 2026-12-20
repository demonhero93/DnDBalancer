"""Gloom Stalker (Ranger, Xanathar's Guide to Everything / PHB 2024) – Subclase de acecho en la oscuridad.

Nivel 3: Gloom Stalker Magic (conjuros extra siempre preparados)
Nivel 3: Dread Ambusher (bonus iniciativa, ataque extra en primer turno, +PB daño, +10 ft velocidad)
Nivel 3: Umbral Sight (darkvision 60 ft / +30 ft, invisible en oscuridad a criaturas con darkvision)
Nivel 7: Iron Mind (competencia en Sabiduría o ventaja si ya la tiene)
Nivel 11: Stalker's Flurry (una vez por turno, si fallas un ataque, haces otro)
Nivel 15: Shadowy Dodge (reacción: imponer desventaja a ataque contra ti)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.dice import roll_dice
from .....core.randomness import pick
from .....model.combatant import Combatant
from .....model.attack import Attack
from .....core.enums import AttackRange, DamageType
from ....conditions import Condition
from ..features import RangerFeatures
from ....traits.base import Trait
from .....core.classes.ranger import proficiency_bonus
from .....model.actions import CombatAction, ActionType
from .....core.abilities import Abilities


#: Conjuros extra del Gloom Stalker por nivel (siempre preparados, no cuentan contra límite)
GLOOM_STALKER_SPELLS: dict[int, tuple[str, ...]] = {
    3: ("disguise_self", "detect_magic"),
    5: ("rogue", "pass_without_trace"),
    9: ("fear", "hypnotic_pattern"),
    13: ("greater_invisibility", "freedom_of_movement"),
    17: ("mislead", "seeming"),
}


@dataclass
class GloomStalkerFeatures(Trait):
    """Rasgos del Gloom Stalker (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Estado por combate
    _dread_ambusher_used: bool = field(default=False, init=False, repr=False)
    _stalkers_flurry_used: bool = field(default=False, init=False, repr=False)
    _shadowy_dodge_used: bool = field(default=False, init=False, repr=False)
    _first_turn: bool = field(default=True, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._dread_ambusher_used = False
        self._stalkers_flurry_used = False
        self._shadowy_dodge_used = False
        self._first_turn = True

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Al empezar el turno del Ranger, resetear flags de primer turno."""
        self._first_turn = False
        self._dread_ambusher_used = False
        self._stalkers_flurry_used = False
        self._shadowy_dodge_used = False

    # ---------------------------------------------------------------------
    # Nivel 3: Gloom Stalker Magic
    # ---------------------------------------------------------------------
    def get_extra_spells(self) -> tuple[str, ...]:
        """Devuelve los conjuros extra del Gloom Stalker para el nivel actual."""
        spells = []
        for lvl, sp_list in GLOOM_STALKER_SPELLS.items():
            if self.level >= lvl:
                spells.extend(sp_list)
        return tuple(spells)

    # ---------------------------------------------------------------------
    # Nivel 3: Dread Ambusher
    # ---------------------------------------------------------------------
    def dread_ambusher_initiative_bonus(self) -> int:
        """Bonificador a iniciativa: bono de competencia."""
        if self.level < 3:
            return 0
        return proficiency_bonus(self.level)

    def dread_ambusher_speed_bonus(self) -> int:
        """Bonificador a velocidad en el primer turno: +10 ft."""
        if self.level < 3 or not self._first_turn:
            return 0
        return 10

    def can_dread_ambusher_extra_attack(self) -> bool:
        """Verifica si puede hacer el ataque extra de Dread Ambusher (primer turno, 1 vez)."""
        if self.level < 3 or not self._first_turn:
            return False
        if self._dread_ambusher_used:
            return False
        return True

    def dread_ambusher_extra_damage(self) -> int:
        """Daño extra del ataque de Dread Ambusher: bono de competencia."""
        if self.level < 3:
            return 0
        return proficiency_bonus(self.level)

    def mark_dread_ambusher_used(self) -> None:
        """Marca el ataque extra de Dread Ambusher como usado."""
        self._dread_ambusher_used = True

    # ---------------------------------------------------------------------
    # Nivel 3: Umbral Sight
    # ---------------------------------------------------------------------
    def umbral_sight_darkvision(self) -> int:
        """Darkvision del Gloom Stalker: 60 ft (o +30 ft si ya tiene)."""
        if self.level < 3:
            return 0
        base_dv = getattr(self.owner, "darkvision", 0) or 0
        if base_dv > 0:
            return base_dv + 30
        return 60

    def umbral_sight_invisible_in_darkness(self) -> bool:
        """En oscuridad (mágica o no), invisible a criaturas que dependen de darkvision."""
        return self.level >= 3

    # ---------------------------------------------------------------------
    # Nivel 7: Iron Mind
    # ---------------------------------------------------------------------
    def iron_mind_proficiency(self) -> bool:
        """Nivel 7: gana competencia en tiradas de salvación de Sabiduría."""
        return self.level >= 7

    def iron_mind_advantage(self) -> bool:
        """Si ya tenía competencia en Sab, gana ventaja en salvaciones de Sab."""
        if self.level < 7:
            return False
        # PHB 2024: Ranger base tiene salvaciones FUE y DES.
        # Si por feat/raza/clase previa ya tiene competencia en Sabiduría,
        # Iron Mind da ventaja en lugar de competencia.
        owner = self.owner
        if owner and hasattr(owner, "saving_throw_proficiencies"):
            return "wis" in owner.saving_throw_proficiencies
        return False

    # ---------------------------------------------------------------------
    # Nivel 11: Stalker's Flurry
    # ---------------------------------------------------------------------
    def can_stalkers_flurry(self) -> bool:
        """Verifica si Stalker's Flurry puede usarse (una vez por turno, tras fallo)."""
        if self.level < 11:
            return False
        if self._stalkers_flurry_used:
            return False
        return True

    def on_attack_miss(self, ctx: Any = None) -> bool:
        """Hook: se llama cuando el Ranger falla un ataque.
        
        Si Stalker's Flurry está disponible, permite hacer otro ataque.
        Devuelve True si se activó Stalker's Flurry.
        """
        if not self.can_stalkers_flurry():
            return False
        self._stalkers_flurry_used = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Stalker's Flurry (ataque adicional tras fallo)")
        return True

    # ---------------------------------------------------------------------
    # Nivel 15: Shadowy Dodge
    # ---------------------------------------------------------------------
    def can_shadowy_dodge(self) -> bool:
        """Verifica si Shadowy Dodge puede usarse (reacción, 1/turno)."""
        if self.level < 15:
            return False
        if self._shadowy_dodge_used:
            return False
        return True

    def use_shadowy_dodge(self, ctx: Any = None) -> bool:
        """Usa Shadowy Dodge: impone desventaja al ataque contra el Ranger."""
        if not self.can_shadowy_dodge():
            return False
        self._shadowy_dodge_used = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Shadowy Dodge (desventaja al ataque)")
        return True

    def on_attacked(self, attacker: Combatant, ctx: Any = None, rng: Any = None) -> bool:
        """Hook: se llama cuando el Ranger es atacado.
        
        Decide aleatoriamente si usar Shadowy Dodge (pick uniforme).
        Devuelve True si se usó Shadowy Dodge.
        """
        if not self.can_shadowy_dodge():
            return False
        # Decidir con pick uniforme si usar la reacción
        if not pick(rng, [True, False]):
            return False
        return self.use_shadowy_dodge(ctx)


def _get_gloom_stalker_trait(actor: Any) -> GloomStalkerFeatures | None:
    """Obtiene el rasgo GloomStalkerFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, GloomStalkerFeatures):
            return trait
    return None


def apply_gloom_stalker(pj: Any, level: int | None = None) -> GloomStalkerFeatures:
    """Aplica la subclase Gloom Stalker al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = GloomStalkerFeatures(
        name="Gloom Stalker",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("gloom_stalker", apply_gloom_stalker)