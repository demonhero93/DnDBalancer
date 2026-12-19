"""Subclase Undying (Inmortal) - SCAG p139.

Pacto con una entidad inmortal: liche, vampiro u otra entidad que desafía la muerte.
Rasgos por nivel:
- Nivel 1: Expanded Spell List, Among the Dead (spare the dying, ventaja vs enfermedad, undead targeting)
- Nivel 6: Defy Death
- Nivel 10: Undying Nature
- Nivel 14: Indestructible Life
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from ....traits.base import Trait
from ....conditions import Condition, apply_condition, remove_condition
from ...common import _de, _es_aliado_vivo
from ..features import WarlockFeatures, _rasgo, _añadir_hechizos_origen

#: Niveles de activación de los rasgos.
AMONG_THE_DEAD_LEVEL = 1
DEFY_DEATH_LEVEL = 6
UNDYING_NATURE_LEVEL = 10
INDESTRUCTIBLE_LIFE_LEVEL = 14

#: Hechizos expandidos del Undying (siempre preparados).
UNDYING_EXPANDED_SPELLS: dict[int, list[str]] = {
    1: ["false-life", "ray-of-sickness"],
    2: ["blindness-deafness", "silence"],
    3: ["feign-death", "speak-with-dead"],
    4: ["aura-of-life", "death-ward"],
    5: ["contagion", "legend-lore"],
}


@dataclass
class UndyingFeatures(Trait):
    """Rasgos del Pacto con los Inmortales (Undying)."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Among the Dead (nivel 1)
    among_the_dead_spare_the_dying: bool = True  # truco siempre conocido

    # Defy Death (nivel 6)
    defy_death_used: bool = False

    # Indestructible Life (nivel 14)
    indestructible_life_used: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga recursos en descanso largo."""
        if actor is not self.owner:
            return
        self.defy_death_used = False
        self.indestructible_life_used = False
        _log_line(ctx, f"{self.owner.name} recupera Defy Death e Indestructible Life (descanso largo)")

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Indestructible Life en descanso corto."""
        if actor is not self.owner:
            return
        if self.indestructible_life_used:
            self.indestructible_life_used = False
            _log_line(ctx, f"{self.owner.name} recupera Indestructible Life (descanso corto)")

    # --- Among the Dead (nivel 1) ---
    def among_the_dead_undead_save_dc(self) -> int:
        """CD para la salvación de los no-muertos que atacan al warlock."""
        rasgo = _rasgo(self.owner)
        if rasgo:
            return rasgo.spell_save_dc
        return 0

    # --- Defy Death (nivel 6) ---
    def defy_death_available(self) -> bool:
        """True si Defy Death disponible (no usado en este descanso largo)."""
        return self.level >= DEFY_DEATH_LEVEL and not self.defy_death_used

    def activate_defy_death(self, actor: Any, ctx: Any, rng: Any) -> int:
        """Cura 1d8 + mod CON (mín 1) al tener éxito en salvación de muerte o estabilizar con spare the dying."""
        if not self.defy_death_available():
            return 0

        self.defy_death_used = True
        rasgo = _rasgo(actor)
        con_mod = rasgo.cha_mod if rasgo else 0  # CHA mod para warlock, pero espec dice CON
        # CORRECCIÓN: La feature dice Constitution modifier
        con_mod = actor.abilities.mod("con") if actor else 0
        heal = max(1, roll_dice("1d8", rng).value + con_mod)
        actor.hp = min(actor.max_hp, actor.hp + heal)
        _log_line(ctx, f"{actor.name} usa Defy Death: cura {heal} PG (1d8 + {con_mod} CON)")
        return heal

    # --- Undying Nature (nivel 10) - Solo datos/flags ---
    # hold_breath_indefinitely: True
    # no_food_water_sleep: True
    # immune_to_magical_aging: True
    # slower_aging: True (1 año por 10)

    # --- Indestructible Life (nivel 14) ---
    def indestructible_life_available(self) -> bool:
        """True si Indestructible Life disponible."""
        return self.level >= INDESTRUCTIBLE_LIFE_LEVEL and not self.indestructible_life_used

    def activate_indestructible_life(self, actor: Any, ctx: Any, rng: Any) -> int:
        """Acción bonus: cura 1d8 + nivel de warlock. Reatacha miembro cercenado (sabor)."""
        if not self.indestructible_life_available():
            return 0

        self.indestructible_life_used = True
        heal = roll_dice("1d8", rng).value + self.level
        actor.hp = min(actor.max_hp, actor.hp + heal)
        _log_line(ctx, f"{actor.name} usa Indestructible Life: cura {heal} PG (1d8 + {self.level} nivel)")
        # Reatachar miembro cercenado: solo sabor en simulación
        return heal


def _get_undying_trait(actor: Any) -> UndyingFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, UndyingFeatures):
            return trait
    return None


def _build_undying_expanded_spells(level: int) -> list[str]:
    spells = []
    for spell_lvl, spells in UNDYING_EXPANDED_SPELLS.items():
        if spell_lvl <= level:
            spells.extend(spells)
    return spells


def apply_undying(pj, level=None, rng=None) -> UndyingFeatures:
    """Aplica Undying al PJ (requiere nivel >= 1)."""
    from ..features import WarlockFeatures, _añadir_hechizos_origen

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Undying requiere WarlockFeatures base.")

    trait = UndyingFeatures(name="Inmortal", level=lvl)
    trait.owner = pj

    # Hechizos expandidos siempre preparados
    expanded_spells = _build_undying_expanded_spells(lvl)
    trait.bonus_spells = expanded_spells

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("warlock")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, expanded_spells)

    # Among the Dead (nivel 1): spare the dying siempre conocido
    # spare the dying se añade como truco conocido via _añadir_hechizos_origen
    # (el helper ya maneja truco cantrip)

    # Among the Dead: ventaja en salvaciones vs enfermedad (dato)
    pj.advantage_vs_disease = True

    # Undying Nature (nivel 10): flags de sabor/dato
    if lvl >= 10:
        pj.hold_breath_indefinitely = True
        pj.no_food_water_sleep = True
        pj.immune_to_magical_aging = True
        pj.slower_aging = True
        _log_line(None, f"{pj.name} gana Undying Nature: aguanta respiración indefinidamente, no necesita comida/agua/sueño, inmune a envejecimiento mágico, envejece 1 año por 10")

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["UndyingFeatures", "apply_undying", "UNDYING_EXPANDED_SPELLS"]