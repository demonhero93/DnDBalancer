"""Rasgos base del Ranger (PHB 2024)."""

from __future__ import annotations

from typing import Any

from ....core.classes.third_caster import (
    ThirdCasterFeatures,
    ConcentrationTrait,
    make_partial_caster_def,
)
from ....core.classes.ranger import (
    RANGER_SAVES,
    RANGER_SKILLS,
    RANGER_STYLES,
    RANGER_FEATURES,
    channel_nature_uses,
    ranger_prepared_spells,
    ranger_extra_attacks_for,
)
from dnd_sim.rules.spells import ClassSpellList
from dnd_sim.rules.spells.caster import aplicar_lanzamiento
from ....core.randomness import pick
from ...traits.base import Trait
from ...conditions import Condition


class RangerFeatures(Trait, ThirdCasterFeatures, ConcentrationTrait):
    """Rasgos base del Ranger (nivel 1+)."""

    # Ranger es half caster, nivel 2+
    caster_class: str = "ranger"

    def __init__(self, level: int, owner: Any = None, **kwargs):
        Trait.__init__(self, level=level, owner=owner, **kwargs)
        ThirdCasterFeatures.__init__(self, level=level, owner=owner)
        ConcentrationTrait.__init__(self)
        self.level = level
        self.owner = owner

    @property
    def spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros (nivel 2)."""
        return self.level >= 2

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        super().reset()
        self.channel_nature_used = 0

    # --- Favored Enemy (1) ---
    def favored_enemy_bonus(self) -> int:
        return 2 if self.level >= 1 else 0

    # --- Natural Explorer (1) ---
    def natural_explorer_benefits(self) -> dict[str, Any]:
        return {"difficult_terrain": False, "tracking_advantage": True}

    # --- Channel Nature (3) ---
    def can_channel_nature(self) -> bool:
        max_uses = channel_nature_uses(self.level)
        return self.level >= 3 and self.channel_nature_used < max_uses

    def use_channel_nature(self) -> bool:
        if not self.can_channel_nature():
            return False
        self.channel_nature_used += 1
        return True


def apply_ranger(
    pj: Any,
    level: int | None = None,
    *,
    style: str = "Archery",
    subclass: str | None = None,
    **kwargs,
) -> Any:
    """Aplica la clase Ranger a un PJ nivel 1-20.

    Args:
        pj: PlayerCharacter a modificar.
        level: Nivel del PJ (1-20). Si None, usa pj.level.
        style: Estilo de combate (Archery, Defense, etc.).
        subclass: Subclase a aplicar (opcional).
    """
    from ....core.classes.ranger import RANGER_SAVES, RANGER_SKILLS

    lvl = level or getattr(pj, "level", 1)
    pj.level = lvl

    # Salvaciones
    pj.saves = list(RANGER_SAVES)

    # Habilidades: elegir 3
    pj.skill_proficiencies = list(RANGER_SKILLS)[:3]

    # Estilo de combate
    pj.fighting_style = style

    # Rasgo base
    trait = RangerFeatures(level=lvl, owner=pj)
    pj.traits.append(trait)

    # Spellcasting (nivel 2+)
    if lvl >= 2:
        lista = ClassSpellList.from_index("ranger")
        from ....core.randomness import Random
        rng = Random(0)
        caster = trait.prepare_spells(pj, lista, rng)
        pj.spellcasting_pc = caster

    # Subclase
    if subclass:
        from .subclasses import get_ranger_subclass
        sub_cls = get_ranger_subclass(subclass)
        if sub_cls:
            sub_cls(pj, lvl)

    return pj