"""Subclase Divination School (Escuela de Adivinación) - PHB 2024.

Rasgos por nivel:
- **Portent** (2): Tras descanso largo, tira 2d20. Puede sustituir cualquier
  tirada de ataque, salvación o prueba de característica (suyo o criatura
  visible) por uno de estos d20. Cada dado se usa 1 vez.
- **Expert Divination** (6): Al lanzar adivinación nivel 2+ con slot,
  recupera slot gastado de nivel inferior (máx nivel 5).
- **The Third Eye** (10): Acción bonus, 1/minuto (10 rondas): visión en la
  oscuridad 60 ft, visión etérea 30 ft, ver invisibles 30 ft, o leer idiomas.
- **Greater Portent** (14): Portent ahora da 3d20 en lugar de 2.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_d20
from .....core.classes import DIVINATION_SCHOOL_SPELLS
from ....spells import hechizo_soportado
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class DivinationFeatures(Trait):
    """Rasgos de la Escuela de Adivinación."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Portent (nivel 2): dados d20 pre-tirados
    portent_dice: list[int] = field(default_factory=list)
    portent_max_dice: int = 2  # 2 base, 3 en nivel 14+

    def reset(self) -> None:
        """Nuevo combate: Portent se recarga en descanso largo (fuera de combate).
        En simulación, reset() = nuevo día = nuevos Portent dice."""
        # Usar RNG del owner si disponible, sino crear uno temporal
        rng = getattr(self.owner, "rng", None) or __import__("random").Random()
        self.portent_dice = [roll_d20(rng).value for _ in range(self.portent_max_dice)]
        _log_line(None, f"{self.owner.name} Portent: {self.portent_dice}")

    def use_portent(self, actor: Any, ctx: Any = None, rng: Any = None) -> int | None:
        """Usa un dado de Portent para sustituir una tirada.
        Retorna el valor del dado usado, o None si no hay disponibles.
        """
        if not self.portent_dice:
            return None
        # Estrategia simple: usar el mejor dado disponible
        best_idx = max(range(len(self.portent_dice)), key=lambda i: self.portent_dice[i])
        value = self.portent_dice.pop(best_idx)
        _log_line(ctx, f"{actor.name} usa Portent: sustituye tirada por {value} "
                       f"(quedan {self.portent_dice})")
        return value

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Expert Divination (nivel 6): al lanzar adivinación nivel 2+,
        recupera slot gastado de nivel inferior (máx nivel 5).
        En simulación, se aplica en execute de hechizo adivinación."""
        pass  # Se maneja en hook after_spell_cast

    def after_spell_cast(self, actor: Any, spell: Any, ctx: Any = None, rng: Any = None) -> None:
        """Expert Divination: recuperar slot tras lanzar adivinación nivel 2+."""
        if self.level < 6:
            return
        spell_level = getattr(spell, "level", 0) or 0
        if spell_level < 2:
            return
        school = getattr(spell, "school", None)
        if school and getattr(school, "index", "").lower() != "divination":
            return

        caster = getattr(actor, "spellcasting_pc", None)
        if not caster:
            return

        # Recuperar slot gastado de nivel inferior (máx 5)
        from dnd_sim.core.spellcasting import SpellSlots
        slots: SpellSlots = caster.slots
        for i in range(spell_level - 1, -1, -1):
            slot_level = i + 1
            if slot_level > 5:
                continue
            max_slots = slots.maximos[i] if i < len(slots.maximos) else 0
            if slots.actuales[i] < max_slots:
                slots.actuales[i] += 1
                _log_line(ctx, f"{actor.name} Expert Divination: recupera 1 slot nivel {slot_level}")
                break

    def grant_vision(self, actor: Any, ctx: Any = None) -> dict[str, Any]:
        """The Third Eye (nivel 10): opciones de visión."""
        if self.level < 10:
            return {}
        return {
            "darkvision": {"range": 60, "name": "Visión en la oscuridad"},
            "ethereal": {"range": 30, "name": "Visión etérea"},
            "see_invisible": {"range": 30, "name": "Ver invisibles"},
            "read_languages": {"name": "Leer idiomas"},
        }


def apply_divination(pj, level=None, lista=None) -> DivinationFeatures:
    """Aplica la subclase Escuela de Adivinación al PJ."""
    from . import DivinationFeatures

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
        raise ValueError("apply_divination requiere WizardFeatures base")

    domain = DivinationFeatures(name="Escuela de Adivinación", level=lvl)
    domain.owner = pj
    domain.portent_max_dice = 3 if lvl >= 14 else 2
    domain.portent_dice = []  # Se llenan en reset()

    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "divination")

    _encadenar_hook(base_trait, domain, "after_spell_cast")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["DivinationFeatures", "apply_divination"]