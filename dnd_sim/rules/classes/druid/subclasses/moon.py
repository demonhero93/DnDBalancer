"""Circle of the Moon (Circulo de la Luna) - PHB 2024.

Features por nivel:
- 3: Combat Wild Shape (Wild Shape como Bonus Action), Circle Forms (CR 1)
- 6: Primal Strike (ataques en Wild Shape son mágicos)
- 10: Elemental Wild Shape (gasta 2 usos -> elemental CR 5)
- 14: Thousand Forms (alter self a voluntad)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from dnd_sim.core.classes import MOON_CIRCLE_FORMS_CR
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction
from dnd_sim.rules.classes.common import _encadenar_hook
from ..features import DruidFeatures as _DruidFeatures


@dataclass
class MoonFeatures(_DruidFeatures):
    """Rasgos del Circle of the Moon."""

    # Circle Forms CR por nivel (sobrescribe wild_shape_max_cr base)
    circle_forms_cr: dict[int, float] = field(default_factory=lambda: MOON_CIRCLE_FORMS_CR)

    # Primal Strike (nivel 6): ataques en Wild Shape son mágicos
    primal_strike: bool = False

    # Elemental Wild Shape (nivel 10): gasta 2 usos para elemental
    elemental_wild_shape: bool = False

    # Thousand Forms (nivel 14): alter self a voluntad
    thousand_forms: bool = False


def apply_moon(pj, level: int | None = None, rng=None) -> MoonFeatures:
    """Aplica Circle of the Moon al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "moon")

    trait.circle = "moon"
    domain = MoonFeatures(name="Circle of the Moon", level=trait.level)
    domain.owner = pj

    # Combat Wild Shape (nivel 3): Wild Shape ya es Bonus Action base
    # Circle Forms (nivel 3+): CR superior según tabla Moon
    if trait.level >= 3:
        domain.circle_forms_cr = MOON_CIRCLE_FORMS_CR

    # Primal Strike (nivel 6): ataques en Wild Shape son mágicos
    if trait.level >= 6:
        domain.primal_strike = True

        def modify_attack_magical(attacker: Any, atk: Any, ctx: Any = None) -> None:
            if attacker is not domain.owner:
                return
            if domain.owner.wild_shape_active:
                atk.magical = True

        _encadenar_hook(trait, domain, "modify_attack")

    # Elemental Wild Shape (nivel 10): gasta 2 usos -> elemental CR 5
    if trait.level >= 10:
        domain.elemental_wild_shape = True
        # Elementales disponibles: air, earth, fire, water elemental (CR 5)
        # Se implementa en assume_wild_shape del trait base (verificar 2 usos)

    # Thousand Forms (nivel 14): alter self a voluntad
    if trait.level >= 14:
        domain.thousand_forms = True
        # Dato sin efecto en combate (alter self: apariencia, tamaño, voz)

    # Encadenar hooks
    _encadenar_hook(trait, domain, "on_short_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["MoonFeatures", "apply_moon"]