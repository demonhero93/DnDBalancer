"""Storm Sorcery (Hechicería de la Tormenta) - XGE/SCAG / PHB 2024 adaptado.

Rasgos:
- Nivel 1: Wind Speaker: Habla primario (auran)
- Nivel 1: Tempestuous Magic: Vuelo 10ft sin OA tras lanzar hechizo nivel 1+
- Nivel 6: Heart of the Storm: Resistencia lightning/thunder, reaction damage
- Nivel 14: Storm Guide: Control weather local, stop rain/wind
- Nivel 18: Storm's Fury: Reaction lightning/thunder damage a atacantes melee
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from ....traits.base import Trait
from ....conditions import Condition, apply_condition
from ...common import _de
from ..features import SorcererFeatures, _añadir_hechizos_origen
from .....core.classes.sorcerer import STORM_SORCERY_SPELLS


@dataclass
class StormSorceryFeatures(Trait):
    """Rasgos del Storm Sorcery."""

    level: int = 3
    # Wind Speaker (nivel 1)
    wind_speaker: bool = True
    # Tempestuous Magic (nivel 1)
    tempestuous_magic: bool = True
    tempestuous_magic_ready: bool = False
    # Heart of the Storm (nivel 6)
    heart_of_the_storm: bool = False
    # Storm Guide (nivel 14)
    storm_guide: bool = False
    # Storm's Fury (nivel 18)
    storms_fury: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia Tempestuous Magic ready."""
        self.tempestuous_magic_ready = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        if actor is not self.owner:
            return
        # Tempestuous Magic se activa tras lanzar hechizo nivel 1+
        pass

    # --- Wind Speaker ---
    def can_speak_auran(self) -> bool:
        return self.wind_speaker

    # --- Tempestuous Magic ---
    def trigger_tempestuous_magic(self, actor: Any, ctx: Any, spell_level: int) -> None:
        """Tras lanzar hechizo nivel 1+: vuelo 10ft sin OA hasta fin de turno."""
        if not self.tempestuous_magic:
            return
        if spell_level >= 1:
            self.tempestuous_magic_ready = True
            _log_line(ctx, f"{actor.name} Tempestuous Magic: vuelo 10ft sin OA este turno")

    def use_tempestuous_magic_movement(self, actor: Any, ctx: Any) -> bool:
        """Usa el vuelo 10ft sin OA."""
        if not self.tempestuous_magic_ready:
            return False
        self.tempestuous_magic_ready = False
        _log_line(ctx, f"{actor.name} usa Tempestuous Magic: vuela 10ft sin OA")
        return True

    # --- Heart of the Storm (nivel 6) ---
    def heart_of_the_storm_resistances(self) -> list[str]:
        if self.heart_of_the_storm:
            return ["lightning", "thunder"]
        return []

    def heart_of_the_storm_reaction(self, actor: Any, attacker: Any, ctx: Any, rng: Any) -> dict:
        """Reaction: 10ft radius, 1d6 lightning/thunder a atacante melee."""
        if not self.heart_of_the_storm:
            return {}
        damage = roll_dice("1d6", rng)
        _log_line(ctx, f"{actor.name} Heart of the Storm: {damage} lightning/thunder a {attacker.name}")
        return {"damage": damage, "damage_type": "lightning"}  # o thunder

    # --- Storm Guide (nivel 14) ---
    def use_storm_guide(self, actor: Any, ctx: Any, rng: Any, effect: str) -> bool:
        """Control weather local: stop rain/wind 1 hora."""
        if not self.storm_guide:
            return False
        _log_line(ctx, f"{actor.name} usa Storm Guide: {effect}")
        return True

    # --- Storm's Fury (nivel 18) ---
    def storms_fury_reaction(self, actor: Any, attacker: Any, ctx: Any, rng: Any) -> dict:
        """Reaction: lightning/thunder damage a atacante melee.
        
        Damage = CHA mod + level (PHB 2024: 2d6 + level? verificar)
        """
        if not self.storms_fury:
            return {}
        rasgo = _de(actor, SorcererFeatures)
        if rasgo:
            damage = rasgo.casting_mod + self.level
            # O 2d6 + level según PHB 2024
            damage = roll_dice("2d6", rng) + self.level
            _log_line(ctx, f"{actor.name} Storm's Fury: {damage} lightning/thunder a {attacker.name} (melee)")
            return {"damage": damage, "damage_type": "lightning"}
        return {}


def _rasgo(actor: Any) -> StormSorceryFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, StormSorceryFeatures):
            return trait
    return None


def apply_storm_sorcery(pj, level=None, rng=None, origin_spells=()) -> StormSorceryFeatures:
    """Aplica Storm Sorcery al PJ (requiere nivel >= 3)."""
    from ..features import SorcererFeatures, _añadir_hechizos_origen

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Storm Sorcery requiere SorcererFeatures base.")

    trait = StormSorceryFeatures(name="Hechicería de la Tormenta", level=lvl)
    trait.owner = pj
    trait.wind_speaker = True
    trait.tempestuous_magic = True
    trait.heart_of_the_storm = lvl >= 6
    trait.storm_guide = lvl >= 14
    trait.storms_fury = lvl >= 18

    # Hechizos de origen siempre preparados
    storm_spells = []
    for spell_level, spells in STORM_SORCERY_SPELLS.items():
        if spell_level <= lvl:
            storm_spells.extend(spells)
    trait.bonus_spells = list(set(storm_spells))

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("sorcerer")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, trait.bonus_spells)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["StormSorceryFeatures", "apply_storm_sorcery"]