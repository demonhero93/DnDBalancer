"""Subclase Transmutation School (Escuela de Transmutación) - PHB 2024.

Rasgos por nivel:
- **Minor Alchemy** (2): 10 min, 1 ft³ material → otro (madera, piedra, hierro,
  cobre, plata). 1/descanso largo.
- **Transmuter's Stone** (6): Crea piedra (1 hr) → portador gana: visión en la
  oscuridad 60 ft, +10 ft velocidad, competencia en sab save, o resistencia a
  un tipo de daño (ácido, frío, fuego, rayo, veneno). Cambia en descanso largo.
- **Shapechanger** (10): Polymorph en sí mismo (solo bestia CR ≤ nivel/2, máx 1),
  1/descanso corto. No gasta slot.
- **Master Transmuter** (14): Destruye piedra → efecto mayor: transmutación
  mayor (restaura 2d10×10 PG, cura condiciones, resucita, o invoca objeto).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.classes import TRANSMUTATION_SCHOOL_SPELLS
from ....spells import hechizo_soportado
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class TransmutationFeatures(Trait):
    """Rasgos de la Escuela de Transmutación."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Transmuter's Stone (nivel 6): beneficio activo
    transmuter_stone_active: bool = False
    transmuter_stone_benefit: str = "darkvision"  # darkvision | speed | proficiency | resistance
    transmuter_stone_resistance_type: str = "fire"  # para resistance
    transmuter_stone_carrier: Any = field(default=None, repr=False)

    # Shapechanger (nivel 10): 1/descanso corto
    shapechanger_used: bool = False
    shapechanger_form: Any = field(default=None, repr=False)

    # Master Transmuter (nivel 14): 1/descanso largo
    master_transmuter_used: bool = False

    def reset(self) -> None:
        """Nuevo combate: recarga Shapechanger (descanso corto) y Master Transmuter (descanso largo)."""
        self.shapechanger_used = False
        self.master_transmuter_used = False

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Shapechanger en descanso corto."""
        if actor is self.owner:
            self.shapechanger_used = False

    def minor_alchemy(self) -> bool:
        """Minor Alchemy (nivel 2): 10 min, 1 ft³ material → otro."""
        return self.level >= 2

    def create_transmuter_stone(self, benefit: str = "darkvision", resistance_type: str = "fire") -> None:
        """Transmuter's Stone (nivel 6): crea piedra con beneficio elegido."""
        if self.level < 6:
            return
        self.transmuter_stone_active = True
        self.transmuter_stone_benefit = benefit
        self.transmuter_stone_resistance_type = resistance_type
        self.transmuter_stone_carrier = self.owner
        _log_line(None, f"{self.owner.name} Transmuter's Stone: {benefit} "
                       f"({'resistencia a ' + resistance_type if benefit == 'resistance' else ''})")

    def get_stone_benefits(self, carrier: Any) -> dict:
        """Retorna beneficios de la piedra para el portador."""
        if not self.transmuter_stone_active or carrier is not self.transmuter_stone_carrier:
            return {}

        benefits = {}
        if self.transmuter_stone_benefit == "darkvision":
            benefits["darkvision"] = 60
        elif self.transmuter_stone_benefit == "speed":
            benefits["speed_bonus"] = 10
        elif self.transmuter_stone_benefit == "proficiency":
            benefits["save_proficiency"] = "wis"
        elif self.transmuter_stone_benefit == "resistance":
            benefits["damage_resistance"] = self.transmuter_stone_resistance_type
        return benefits

    def can_shapechanger(self, ctx: Any = None, rng: Any = None) -> bool:
        """Shapechanger (nivel 10): Polymorph en sí mismo (bestia CR ≤ nivel/2)."""
        if self.level < 10:
            return False
        if self.shapechanger_used:
            return False
        if rng is None:
            return False
        return True

    def apply_shapechanger(self, beast_form: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica Shapechanger: transforma al mago en bestia."""
        if not self.can_shapechanger(ctx, rng):
            return False

        self.shapechanger_used = True
        self.shapechanger_form = beast_form
        _log_line(ctx, f"{self.owner.name} Shapechanger: se transforma en {getattr(beast_form, 'name', 'bestia')}")
        # En simulación: aplicar stats de bestia (hp, AC, ataques, etc.)
        return True

    def can_master_transmuter(self, option: str, ctx: Any = None, rng: Any = None) -> bool:
        """Master Transmuter (nivel 14): destruir piedra para efecto mayor."""
        if self.level < 14:
            return False
        if self.master_transmuter_used:
            return False
        if not self.transmuter_stone_active:
            return False
        if rng is None:
            return False
        valid_options = ("heal", "cure", "raise", "create")
        if option not in valid_options:
            return False
        return True

    def apply_master_transmuter(self, option: str, target: Any = None, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica Master Transmuter: destruye piedra para efecto."""
        if not self.can_master_transmuter(option, ctx, rng):
            return False

        self.master_transmuter_used = True
        self.transmuter_stone_active = False

        if option == "heal":
            # Major Transformation: 2d10×10 PG a todas las criaturas en 30 ft
            heal = roll_dice("2d10", rng) * 10
            _log_line(ctx, f"{self.owner.name} Master Transmuter (Heal): {heal} PG a aliados en 30 ft")
        elif option == "cure":
            # Panacea: cura todas las condiciones en una criatura
            _log_line(ctx, f"{self.owner.name} Master Transmuter (Cure): cura todas condiciones en {target.name if target else 'sí mismo'}")
        elif option == "raise":
            # Restore Life: resucita criatura muerta 1 min (no vejez)
            _log_line(ctx, f"{self.owner.name} Master Transmuter (Raise): resucita {target.name if target else 'aliado'}")
        elif option == "create":
            # Create Object: invoca objeto no mágico ≤ 25k gp, 10 ft³
            _log_line(ctx, f"{self.owner.name} Master Transmuter (Create): invoca objeto")

        return True


def apply_transmutation(pj, level=None, lista=None) -> TransmutationFeatures:
    """Aplica la subclase Escuela de Transmutación al PJ."""
    from . import TransmutationFeatures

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
        raise ValueError("apply_transmutation requiere WizardFeatures base")

    domain = TransmutationFeatures(name="Escuela de Transmutación", level=lvl)
    domain.owner = pj

    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "transmutation")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["TransmutationFeatures", "apply_transmutation"]