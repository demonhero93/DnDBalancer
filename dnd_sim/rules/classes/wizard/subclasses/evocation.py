"""Subclase Evocation School (Escuela de Evocación) - PHB 2024.

Rasgos por nivel:
- **Sculpt Spells** (2): Al lanzar evocación de área, elige criaturas (1 + nivel
  del slot) que auto-salvan y no reciben daño (o mitad si save falla).
- **Potent Cantrip** (6): Trucos de evocación que requieren save hacen daño
  mínimo (mitad) incluso en save exitoso.
- **Empowered Evocation** (10): +mod INT a daño de un hechizo de evocación
  (una vez por hechizo, un daño por hechizo).
- **Overchannel** (14): Maximizar daño de evocación nivel 1-5 (1/descanso largo).
  Nivel 2+: 2d12 daño necrótico al mago (ignora resistencia). Nivel 3+: 4d12.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.classes import EVOCATION_SCHOOL_SPELLS
from ....spells import hechizo_soportado
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class EvocationFeatures(Trait):
    """Rasgos de la Escuela de Evocación."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Overchannel (nivel 14): 1/descanso largo
    overchannel_used: bool = False

    def reset(self) -> None:
        """Nuevo combate: recarga Overchannel (descanso largo)."""
        self.overchannel_used = False

    def sculpt_spells_count(self, slot_level: int) -> int:
        """Sculpt Spells (nivel 2): 1 + nivel del slot criaturas protegidas."""
        if self.level < 2:
            return 0
        return 1 + slot_level

    def potent_cantrip_damage(self, base_damage: int, save_success: bool) -> int:
        """Potent Cantrip (nivel 6): daño mínimo en save exitoso."""
        if self.level < 6:
            return base_damage if not save_success else 0
        if save_success:
            # Mitad redondeado ARRIBA (PHB: "half the cantrip's damage, rounded up")
            return max(1, (base_damage + 1) // 2)
        return base_damage

    def empowered_evocation_bonus(self) -> int:
        """Empowered Evocation (nivel 10): +mod INT a daño."""
        if self.level < 10:
            return 0
        int_mod = self.owner.abilities.mod("int") if self.owner and hasattr(self.owner, "abilities") else 0
        return max(0, int_mod)

    def can_overchannel(self, spell_level: int, ctx: Any = None, rng: Any = None) -> bool:
        """Overchannel (nivel 14): maximizar daño evocación nivel 1-5."""
        if self.level < 14:
            return False
        if self.overchannel_used:
            return False
        if not (1 <= spell_level <= 5):
            return False
        return True  # rng se valida en apply_overchannel

    def apply_overchannel(self, spell_level: int, ctx: Any = None, rng: Any = None) -> int:
        """Aplica Overchannel: daño necrótico al mago, retorna daño maximizado."""
        if not self.can_overchannel(spell_level, ctx, rng):
            return 0

        self.overchannel_used = True

        # Daño necrótico al mago
        if spell_level <= 2:
            necrotic = roll_dice("2d12", rng)
        else:
            necrotic = roll_dice("4d12", rng)

        from ....core.damage import inflict_damage
        from ....core.enums import DamageType, parse_damage_type
        dt = parse_damage_type("necrotic")
        # Ignora resistencia/inmunidad
        inflict_damage(self.owner, necrotic, dt, source=self.owner, ctx=ctx, rng=rng, magical=True)
        _log_line(ctx, f"{self.owner.name} Overchannel: maximiza daño, sufre {necrotic} necrótico")

        return 1  # Flag para maximizar (el motor debe interpretar esto)


def apply_evocation(pj, level=None, lista=None) -> EvocationFeatures:
    """Aplica la subclase Escuela de Evocación al PJ."""
    from . import EvocationFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    if lvl < 2:
        return None

    base_trait = None
    for trait in getattr(pj, "traits", None) or []:
        if isinstance(trait, WizardFeatures):
            base_trait = trait
            break

    if base_trait is None:
        raise ValueError("apply_evocation requiere WizardFeatures base")

    domain = EvocationFeatures(name="Escuela de Evocación", level=lvl)
    domain.owner = pj

    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "evocation")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["EvocationFeatures", "apply_evocation"]