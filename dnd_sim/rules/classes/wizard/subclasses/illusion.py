"""Subclase Illusion School (Escuela de Ilusión) - PHB 2024.

Rasgos por nivel:
- **Improved Minor Illusion** (2): Aprende Minor Illusion (si no lo tiene),
  puede crear sonido E imagen simultáneamente.
- **Malleable Illusions** (6): Al mantener ilusión (concentración), acción bonus
  para cambiar su naturaleza (dentro de límites del hechizo).
- **Illusory Self** (10): Reacción al ser atacado → crea duplicado ilusorio,
  ataque falla automáticamente. 1/descanso largo.
- **Illusory Reality** (14): Al lanzar ilusión nivel 1+, hace 1 objeto/criatura
  de la ilusión real (1 min). No puede causar daño directo.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.classes import ILLUSION_SCHOOL_SPELLS
from ....spells import hechizo_soportado
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class IllusionFeatures(Trait):
    """Rasgos de la Escuela de Ilusión."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Illusory Self (nivel 10): 1/descanso largo
    illusory_self_used: bool = False

    # Illusory Reality (nivel 14): objeto/criatura hecha real
    illusory_reality_active: bool = False
    illusory_reality_object: Any = field(default=None, repr=False)

    def reset(self) -> None:
        """Nuevo combate: recarga Illusory Self (descanso largo)."""
        self.illusory_self_used = False
        self.illusory_reality_active = False
        self.illusory_reality_object = None

    def improved_minor_illusion(self) -> bool:
        """Improved Minor Illusion (nivel 2): sonido + imagen simultáneos."""
        return self.level >= 2

    def malleable_illusions(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Malleable Illusions (nivel 6): cambiar ilusión con concentración."""
        if self.level < 6:
            return False
        # En simulación: si el mago tiene concentración en ilusión,
        # puede usar acción bonus para modificarla
        return True

    def can_illusory_self(self, attacker: Any, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Illusory Self (nivel 10): reacción al ser atacado."""
        if self.level < 10:
            return False
        if self.illusory_self_used:
            return False
        if target is not self.owner:
            return False
        if attacker is self.owner:
            return False
        if rng is None:
            return False
        return True

    def apply_illusory_self(self, attacker: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica Illusory Self: ataque falla automáticamente."""
        if not self.can_illusory_self(attacker, self.owner, ctx, rng):
            return False

        self.illusory_self_used = True
        _log_line(ctx, f"{self.owner.name} Illusory Self: ataque de {attacker.name} falla automáticamente")
        return True  # Indica que el ataque falla

    def illusory_reality(self, spell: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Illusory Reality (nivel 14): hace 1 objeto/criatura real por 1 min."""
        if self.level < 14:
            return False
        spell_level = getattr(spell, "level", 0) or 0
        if spell_level < 1:
            return False
        school = getattr(spell, "school", None)
        if school and getattr(school, "index", "").lower() != "illusion":
            return False

        self.illusory_reality_active = True
        # En simulación: marcar que un efecto de la ilusión es real
        # (ej. pared ilusoria bloquea movimiento, criatura ilusoria puede atacar)
        _log_line(ctx, f"{self.owner.name} Illusory Reality: un elemento de la ilusión se vuelve real 1 min")
        return True


def apply_illusion(pj, level=None, lista=None) -> IllusionFeatures:
    """Aplica la subclase Escuela de Ilusión al PJ."""
    from . import IllusionFeatures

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
        raise ValueError("apply_illusion requiere WizardFeatures base")

    domain = IllusionFeatures(name="Escuela de Ilusión", level=lvl)
    domain.owner = pj

    _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "illusion")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["IllusionFeatures", "apply_illusion"]