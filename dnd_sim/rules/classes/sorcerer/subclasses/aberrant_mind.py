"""Aberrant Mind (Mente Aberrante) - PHB 2024 / TCE.

Rasgos:
- Nivel 1: Telepathic Speech: Telepatía 30ft × nivel
- Nivel 1: Psionic Sorcery: Hechizos psiónicos usan sorcery points en vez de slots
- Nivel 6: Psychic Defenses: Resistencia psychic, ventaja vs charmed/frightened
- Nivel 14: Revelation in Flesh: Gasta 1-5 pts → ver invisibles, vuelo, natación, etc
- Nivel 18: Warping Implosion: Teleport 30ft + 3d6 force, gasta 3 pts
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
from .....core.classes.sorcerer import ABERRANT_MIND_PSIONIC_SPELLS


@dataclass
class AberrantMindFeatures(Trait):
    """Rasgos del Aberrant Mind."""

    level: int = 3
    # Telepathic Speech (nivel 1)
    telepathic_speech: bool = True
    telepathy_range: int = 30
    # Psionic Sorcery (nivel 1)
    psionic_sorcery: bool = True
    # Psychic Defenses (nivel 6)
    psychic_defenses: bool = False
    # Revelation in Flesh (nivel 14)
    revelation_in_flesh: bool = False
    revelation_active: dict = field(default_factory=dict)  # effect -> rounds_remaining
    # Warping Implosion (nivel 18)
    warping_implosion: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia Revelation in Flesh."""
        self.revelation_active = {}

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Revelation in Flesh."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        expired = []
        for effect, ends in self.revelation_active.items():
            if round_num >= ends:
                expired.append(effect)
        for effect in expired:
            del self.revelation_active[effect]
            _log_line(ctx, f"{self.owner.name} termina Revelation in Flesh: {effect}")

    # --- Telepathic Speech ---
    def can_communicate_telepathically(self, target: Any) -> bool:
        """True si puede comunicarse telepáticamente con target."""
        if not self.telepathic_speech:
            return False
        # Rango: 30ft × nivel
        return True  # Simplificado: sin posiciones

    # --- Psionic Sorcery ---
    def psionic_spell_cost(self, spell_level: int) -> int:
        """Coste en sorcery points para lanzar hechizo psiónico sin slot.
        
        PHB 2024: 1 pt (1er), 2 pts (2do), 3 pts (3er), 4 pts (4to), 5 pts (5to), etc.
        """
        if not self.psionic_sorcery:
            return 0
        return spell_level  # 1 pt por nivel de hechizo

    def can_cast_psionic_without_slot(self, spell_name: str) -> bool:
        """True si el hechizo está en la lista psiónica."""
        for spells in ABERRANT_MIND_PSIONIC_SPELLS.values():
            if spell_name in spells:
                return True
        return False

    # --- Psychic Defenses (nivel 6) ---
    def has_psychic_resistance(self) -> bool:
        return self.psychic_defenses

    def has_advantage_vs_charm_frighten(self) -> bool:
        return self.psychic_defenses

    # --- Revelation in Flesh (nivel 14) ---
    def activate_revelation(self, actor: Any, ctx: Any, rng: Any, option: str) -> bool:
        """Gasta 1-5 pts → efecto por 10 min (100 rondas).
        
        Opciones: "see_invisible", "fly", "swim", "breath_water", "darkvision"
        Coste: 1 pt por opción (máx 5).
        """
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or not self.revelation_in_flesh:
            return False
        
        options = {
            "see_invisible": 1,
            "fly": 2,
            "swim": 1,
            "breath_water": 1,
            "darkvision": 1,
        }
        cost = options.get(option, 1)
        if rasgo.sorcery_points_current < cost:
            return False
        
        if rasgo.spend_sorcery_points(cost):
            round_num = getattr(ctx, "round", 0)
            self.revelation_active[option] = round_num + 100  # 10 min
            _log_line(ctx, f"{actor.name} activa Revelation in Flesh: {option} ({cost} pts)")
            return True
        return False

    def has_revelation(self, option: str) -> bool:
        return option in self.revelation_active

    # --- Warping Implosion (nivel 18) ---
    def use_warping_implosion(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Teleport 30ft + 3d6 force a criaturas 10ft, gasta 3 pts."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 3:
            return False
        if not self.warping_implosion:
            return False
        if rasgo.spend_sorcery_points(3):
            damage = roll_dice("3d6", rng)
            _log_line(ctx, f"{actor.name} usa Warping Implosion: teleport 30ft + {damage} force 10ft")
            return True
        return False


def _rasgo(actor: Any) -> AberrantMindFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, AberrantMindFeatures):
            return trait
    return None


def apply_aberrant_mind(pj, level=None, rng=None, origin_spells=()) -> AberrantMindFeatures:
    """Aplica Aberrant Mind al PJ (requiere nivel >= 3)."""
    from ..features import SorcererFeatures, _añadir_hechizos_origen

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Aberrant Mind requiere SorcererFeatures base.")

    trait = AberrantMindFeatures(name="Mente Aberrante", level=lvl)
    trait.owner = pj
    trait.telepathic_speech = True
    trait.telepathy_range = 30 * lvl
    trait.psionic_sorcery = True
    trait.psychic_defenses = lvl >= 6
    trait.revelation_in_flesh = lvl >= 14
    trait.warping_implosion = lvl >= 18

    # Hechizos psiónicos siempre preparados
    psionic_spells = []
    for spell_level, spells in ABERRANT_MIND_PSIONIC_SPELLS.items():
        if spell_level <= lvl:
            psionic_spells.extend(spells)
    trait.bonus_spells = list(set(psionic_spells))

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("sorcerer")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, trait.bonus_spells)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["AberrantMindFeatures", "apply_aberrant_mind"]