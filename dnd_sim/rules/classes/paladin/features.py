"""Rasgos base del Paladín (PHB 2024)."""

from __future__ import annotations

from typing import Any

from ....core.classes.third_caster import (
    ThirdCasterFeatures,
    ConcentrationTrait,
    make_partial_caster_def,
)
from ....core.classes.paladin import (
    PALADIN_SAVES,
    PALADIN_SKILLS,
    PALADIN_STYLES,
    PALADIN_FEATURES,
    channel_divinity_uses,
    paladin_prepared_spells,
    paladin_extra_attacks_for,
)
from dnd_sim.rules.spells import ClassSpellList
from dnd_sim.rules.spells.caster import aplicar_lanzamiento
from ....core.randomness import pick
from ...traits.base import Trait
from ...conditions import Condition


class PaladinFeatures(Trait, ThirdCasterFeatures, ConcentrationTrait):
    """Rasgos base del Paladín (nivel 1+)."""

    # Paladín es half caster, nivel 2+
    caster_class: str = "paladin"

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
        self.divine_sense_used = 0
        self.lay_on_hands_pool = 5 * self.level
        self.channel_divinity_used = 0
        self.cleansing_touch_used = 0
        self.divine_sense_active = False

    # --- Divine Sense (1) ---
    def can_divine_sense(self) -> bool:
        return self.level >= 1 and self.divine_sense_used < 2

    def use_divine_sense(self, ctx: Any) -> bool:
        if not self.can_divine_sense():
            return False
        self.divine_sense_used += 1
        self.divine_sense_active = True
        return True

    # --- Lay on Hands (1) ---
    def can_lay_on_hands(self, amount: int) -> bool:
        return self.level >= 1 and self.lay_on_hands_pool >= amount

    def use_lay_on_hands(self, amount: int) -> bool:
        if not self.can_lay_on_hands(amount):
            return False
        self.lay_on_hands_pool -= amount
        return True

    # --- Channel Divinity (3) ---
    def can_channel_divinity(self) -> bool:
        max_uses = channel_divinity_uses(self.level)
        return self.level >= 3 and self.channel_divinity_used < max_uses

    def use_channel_divinity(self) -> bool:
        if not self.can_channel_divinity():
            return False
        self.channel_divinity_used += 1
        return True

    # --- Aura of Protection (6) ---
    def aura_of_protection_bonus(self) -> int:
        if self.level < 6:
            return 0
        owner = self.owner
        if owner is None:
            return 0
        cha_mod = getattr(owner.abilities, "mod", lambda x: 0)("cha")
        return max(1, cha_mod)

    # --- Aura of Courage (10) ---
    def aura_of_courage_radius(self) -> int:
        return 10 if self.level >= 10 else 0

    # --- Cleansing Touch (14) ---
    def can_cleansing_touch(self) -> bool:
        return self.level >= 14 and self.cleansing_touch_used < self.aura_of_protection_bonus()

    def use_cleansing_touch(self) -> bool:
        if not self.can_cleansing_touch():
            return False
        self.cleansing_touch_used += 1
        return True


def apply_paladin(
    pj: Any,
    level: int | None = None,
    *,
    style: str = "Defense",
    subclass: str | None = None,
    **kwargs,
) -> Any:
    """Aplica la clase Paladín a un PJ nivel 1-20.

    Args:
        pj: PlayerCharacter a modificar.
        level: Nivel del PJ (1-20). Si None, usa pj.level.
        style: Estilo de combate (Blessed Warrior, Defense, Dueling, etc.).
        subclass: Subclase a aplicar (opcional).
    """
    from ....core.classes.paladin import PALADIN_SAVES, PALADIN_SKILLS

    lvl = level or getattr(pj, "level", 1)
    pj.level = lvl

    # Salvaciones
    pj.saves = list(PALADIN_SAVES)

    # Habilidades: elegir 2
    pj.skill_proficiencies = list(PALADIN_SKILLS)[:2]

    # Estilo de combate
    pj.fighting_style = style

    # Rasgo base
    trait = PaladinFeatures(level=lvl, owner=pj)
    pj.traits.append(trait)

    # Spellcasting (nivel 2+)
    if lvl >= 2:
        from ....spells import ClassSpellList
        lista = ClassSpellList.from_index("paladin")
        from ....core.randomness import Random
        rng = Random(0)
        caster = trait.prepare_spells(pj, lista, rng)
        pj.spellcasting_pc = caster

    # Subclase
    if subclass:
        from .subclasses import get_paladin_subclass
        sub_cls = get_paladin_subclass(subclass)
        if sub_cls:
            sub_cls(pj, lvl)

    return pj