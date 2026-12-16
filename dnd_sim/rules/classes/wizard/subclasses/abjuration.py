"""Subclase Abjuration School (Escuela de Abjuración) - PHB 2024.

Rasgos por nivel:
- **Arcane Ward** (2): PG temporales = 2 × nivel de mago + mod INT. Al lanzar
  abjuración nivel 1+, recarga ward = nivel del slot × 2.
- **Projected Ward** (6): Reacción, aliado a 30 ft recibe daño → ward absorbe
  (si ward > 0). Aliado no gana ward propio.
- **Improved Abjuration** (10): Al lanzar abjuración que requiere tirada de
  característica (Counterspell, Dispel Magic), añade competencia a la tirada.
- **Spell Resistance** (14): Ventaja en salvaciones contra hechizos,
  resistencia a daño de hechizos.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.classes import ABJURATION_SCHOOL_SPELLS
from .....core.shared import proficiency_bonus
from ....spells import hechizo_soportado
from ....spells.caster import SpellSlots
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class AbjurationFeatures(Trait):
    """Rasgos de la Escuela de Abjuración."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Arcane Ward (nivel 2)
    arcane_ward_max: int = 0
    arcane_ward_current: int = 0

    def reset(self) -> None:
        """Nuevo combate: reinicia ward al máximo."""
        # Arcane Ward se recalcula al aplicar la subclase (nivel fijo)
        # En nuevo combate, se reinicia al máximo
        self.arcane_ward_current = self.arcane_ward_max

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        pass

    def can_recharge_ward(self, spell_level: int) -> bool:
        """True si el hechizo es abjuración de nivel 1+."""
        return spell_level >= 1

    def recharge_ward(self, spell_level: int, ctx: Any = None) -> None:
        """Recarga ward al lanzar abjuración: +2 × nivel del slot."""
        if self.can_recharge_ward(spell_level):
            heal = 2 * spell_level
            self.arcane_ward_current = min(self.arcane_ward_max, self.arcane_ward_current + heal)
            _log_line(ctx, f"{self.owner.name} Arcane Ward recarga +{heal} "
                           f"(total {self.arcane_ward_current}/{self.arcane_ward_max})")

    def modify_incoming_damage(self, target: Any, amount: int, damage_type: Any,
                               source: Any, ctx: Any = None) -> int | None:
        """Arcane Ward: absorbe daño del mago (y con Projected Ward, aliados)."""
        # Ward del propio mago
        if target is self.owner and self.arcane_ward_current > 0:
            absorbed = min(amount, self.arcane_ward_current)
            self.arcane_ward_current -= absorbed
            remaining = amount - absorbed
            _log_line(ctx, f"{target.name} Arcane Ward absorbe {absorbed} daño "
                           f"(ward restante {self.arcane_ward_current})")
            if remaining <= 0:
                return 0
            return remaining

        # Projected Ward (nivel 6+): aliado a 30 ft
        if self.level >= 6 and self.arcane_ward_current > 0:
            if _es_aliado_vivo(self.owner, target):
                # Verificar distancia (simplificado: asumir 30 ft si mismo combate)
                # En simulación sin posiciones, aplicamos a cualquier aliado
                absorbed = min(amount, self.arcane_ward_current)
                self.arcane_ward_current -= absorbed
                remaining = amount - absorbed
                _log_line(ctx, f"{target.name} Projected Ward absorbe {absorbed} daño "
                               f"(ward restante {self.arcane_ward_current})")
                if remaining <= 0:
                    return 0
                return remaining

        return None

    def grant_ability_check_bonus(self, actor: Any, ability: str, ctx: Any = None) -> int:
        """Improved Abjuration (nivel 10): +competencia a tiradas de característica
        para abjuraciones (Counterspell, Dispel Magic)."""
        if self.level >= 10:
            # El motor llama a esto para Counterspell/Dispel Magic
            # Detectar si es una abjuración: heurística por nombre de acción
            action_name = getattr(ctx, "action_name", "") if ctx else ""
            if "counterspell" in action_name.lower() or "dispel" in action_name.lower():
                from ..features import _rasgo
                base = _rasgo(actor)
                if base:
                    return proficiency_bonus(base.level)
        return 0

    def grant_save_advantage(self, target: Any, save_type: str, ctx: Any = None) -> bool:
        """Spell Resistance (nivel 14): ventaja en salvaciones contra hechizos."""
        if self.level >= 14 and target is self.owner:
            # Verificar si el efecto es un hechizo
            source = getattr(ctx, "source", None) if ctx else None
            if source and getattr(source, "spellcasting_pc", None):
                return True
        return False

    def grant_damage_resistance(self, target: Any, damage_type: Any, source: Any,
                                ctx: Any = None) -> None:
        """Spell Resistance (nivel 14): resistencia a daño de hechizos."""
        if self.level >= 14 and target is self.owner:
            source_caster = getattr(source, "spellcasting_pc", None) if source else None
            if source_caster:
                from ....core.damage import apply_damage_modifiers
                # Aplicar resistencia (mitad daño)
                from ....core.enums import DamageType
                # El motor llama a esto antes de infligir; devolvemos None pero
                # el hook grant_damage_resistance muta el objeto mods pasado.
                # En esta arquitectura, la resistencia se maneja en apply_damage_modifiers
                # mediante flag. Usamos hook de forma distinta: marcar resistencia.
                pass  # La resistencia real se aplica en damage.py vía flag


def apply_abjuration(pj, level=None, lista=None) -> AbjurationFeatures:
    """Aplica la subclase Escuela de Abjuración al PJ."""
    from ....spells import aplicar_lanzamiento
    from . import AbjurationFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    # Requiere nivel 2+ para la subclase
    if lvl < 2:
        return None

    # Buscar el rasgo base WizardFeatures
    base_trait = None
    for trait in getattr(pj, "traits", None) or []:
        if isinstance(trait, WizardFeatures):
            base_trait = trait
            break

    if base_trait is None:
        raise ValueError("apply_abjuration requiere WizardFeatures base")

    # Crear rasgo de escuela
    domain = AbjurationFeatures(name="Escuela de Abjuración", level=lvl)
    domain.owner = pj

    # Arcane Ward (nivel 2): PG temporales = 2 × nivel + mod INT
    int_mod = pj.abilities.mod("int") if hasattr(pj, "abilities") else 0
    ward_max = 2 * lvl + int_mod
    domain.arcane_ward_max = max(1, ward_max)
    domain.arcane_ward_current = domain.arcane_ward_max
    _log_line(None, f"{pj.name} Arcane Ward: {domain.arcane_ward_max} PG máximos (2×{lvl} + {int_mod} INT)")

    # Añadir hechizos de escuela siempre preparados
    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "abjuration")

    # Encadenar hooks
    _encadenar_hook(base_trait, domain, "modify_incoming_damage")
    _encadenar_hook(base_trait, domain, "grant_ability_check_bonus")
    _encadenar_hook(base_trait, domain, "grant_save_advantage")
    _encadenar_hook(base_trait, domain, "grant_damage_resistance")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["AbjurationFeatures", "apply_abjuration"]