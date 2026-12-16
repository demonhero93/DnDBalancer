"""Divine Soul (Alma Divina) - XGE / PHB 2024 adaptado.

Rasgos:
- Nivel 1: Favored by the Gods: +2d4 a save/attack fallido (1/short rest)
- Nivel 1: Divine Magic: Acceso a lista cleric + 1 hechizo dominio elegido
- Nivel 6: Empowered Healing: Re-roll healing dice (1 sorcery pt)
- Nivel 14: Otherworldly Wings: Vuelo 30ft (bonus action), gasta 1 pt
- Nivel 18: Unearthly Recovery: Curación 1d8+level al terminar turno (si < half HP)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from ....traits.base import Trait
from ...common import _de
from ..features import SorcererFeatures, _añadir_hechizos_origen
from .....core.classes.sorcerer import DIVINE_SOUL_AFFINITY_SPELLS


@dataclass
class DivineSoulFeatures(Trait):
    """Rasgos del Divine Soul."""

    level: int = 3
    # Favored by the Gods (nivel 1)
    favored_by_the_gods: bool = True
    favored_by_the_gods_used: bool = False
    # Divine Magic (nivel 1)
    divine_magic: bool = True
    divine_affinity: str = "good"  # good, evil, law, chaos, neutrality
    # Empowered Healing (nivel 6)
    empowered_healing: bool = False
    # Otherworldly Wings (nivel 14)
    otherworldly_wings: bool = False
    otherworldly_wings_active: bool = False
    otherworldly_wings_ends: int = 0
    # Unearthly Recovery (nivel 18)
    unearthly_recovery: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: resetea Favored by the Gods."""
        self.favored_by_the_gods_used = False
        self.otherworldly_wings_active = False
        self.otherworldly_wings_ends = 0

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Favored by the Gods en descanso corto."""
        if actor is not self.owner:
            return
        self.favored_by_the_gods_used = False
        _log_line(ctx, f"{self.owner.name} recupera Favored by the Gods (descanso corto)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Otherworldly Wings y Unearthly Recovery."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.otherworldly_wings_active and round_num >= self.otherworldly_wings_ends:
            self.otherworldly_wings_active = False
            _log_line(ctx, f"{self.owner.name} aterriza (Otherworldly Wings termina)")

    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Unearthly Recovery: cura al final del turno si < half HP."""
        if actor is not self.owner:
            return
        if not self.unearthly_recovery:
            return
        if actor.hp > 0 and actor.hp < actor.max_hp // 2:
            heal = roll_dice("1d8", getattr(ctx, "rng", None)) + self.level
            actor.hp = min(actor.max_hp, actor.hp + heal)
            _log_line(ctx, f"{actor.name} Unearthly Recovery: cura {heal} PG")

    # --- Favored by the Gods ---
    def use_favored_by_the_gods(self, actor: Any, ctx: Any, rng: Any) -> int:
        """+2d4 a save/attack fallido (1/short rest)."""
        if not self.favored_by_the_gods or self.favored_by_the_gods_used:
            return 0
        self.favored_by_the_gods_used = True
        bonus = roll_dice("2d4", rng)
        _log_line(ctx, f"{actor.name} usa Favored by the Gods: +{bonus} a tirada fallida")
        return bonus

    # --- Divine Magic ---
    def get_affinity_spell(self) -> str:
        """Hechizo de afinidad divino (no cuenta contra conocidos)."""
        return DIVINE_SOUL_AFFINITY_SPELLS.get(self.divine_affinity, "cure-wounds")

    # --- Empowered Healing (nivel 6) ---
    def use_empowered_healing(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Re-roll healing dice (1 sorcery pt)."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 1:
            return False
        if not self.empowered_healing:
            return False
        if rasgo.spend_sorcery_points(1):
            _log_line(ctx, f"{actor.name} usa Empowered Healing: re-roll dados de curación")
            return True
        return False

    # --- Otherworldly Wings (nivel 14) ---
    def activate_otherworldly_wings(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Vuelo 30ft (bonus action), gasta 1 pt, 1 min."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 1:
            return False
        if not self.otherworldly_wings:
            return False
        if rasgo.spend_sorcery_points(1):
            round_num = getattr(ctx, "round", 0)
            self.otherworldly_wings_active = True
            self.otherworldly_wings_ends = round_num + 10  # 1 min
            _log_line(ctx, f"{actor.name} activa Otherworldly Wings: vuelo 30ft 1 min")
            return True
        return False


def _rasgo(actor: Any) -> DivineSoulFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, DivineSoulFeatures):
            return trait
    return None


def apply_divine_soul(pj, level=None, rng=None, divine_affinity="good",
                      origin_spells=()) -> DivineSoulFeatures:
    """Aplica Divine Soul al PJ (requiere nivel >= 3)."""
    from ..features import SorcererFeatures, _añadir_hechizos_origen

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Divine Soul requiere SorcererFeatures base.")

    if divine_affinity not in DIVINE_SOUL_AFFINITY_SPELLS:
        raise ValueError(f"Afinidad divina inválida: {divine_affinity}. Válidas: {sorted(DIVINE_SOUL_AFFINITY_SPELLS)}")

    trait = DivineSoulFeatures(name="Alma Divina", level=lvl)
    trait.owner = pj
    trait.favored_by_the_gods = True
    trait.divine_magic = True
    trait.divine_affinity = divine_affinity
    trait.empowered_healing = lvl >= 6
    trait.otherworldly_wings = lvl >= 14
    trait.unearthly_recovery = lvl >= 18

    # Hechizo de afinidad (siempre preparado, no cuenta contra límite)
    affinity_spell = trait.get_affinity_spell()
    trait.affinity_spell = affinity_spell

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("sorcerer")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, [affinity_spell])
        # Divine Magic: acceso a lista cleric (se maneja en spell selection)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["DivineSoulFeatures", "apply_divine_soul"]