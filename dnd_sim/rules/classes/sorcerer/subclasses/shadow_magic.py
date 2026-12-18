"""Shadow Magic (Magia de las Sombras) - XGE / PHB 2024 adaptado.

Rasgos:
- Nivel 1: Eyes of the Dark: Darkvision 120ft, gasta 2 pts → darkness (ve a través)
- Nivel 1: Strength of the Grave: Save vs death (1/long rest)
- Nivel 6: Hound of Ill Omen: Bonus action, hound ataca (sorcerer pt cost)
- Nivel 14: Shadow Walk: Bonus action, teleport 120ft en dim light/darkness
- Nivel 18: Umbral Form: Resistencia daño, move through creatures, gasta 6 pts/turno
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes.sorcerer import SHADOW_MAGIC_SPELLS
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....traits.base import Trait
from ...common import _de
from ..features import SorcererFeatures, _añadir_hechizos_origen


@dataclass
class ShadowMagicFeatures(Trait):
    """Rasgos del Shadow Magic."""

    level: int = 3
    # Eyes of the Dark (nivel 1)
    eyes_of_the_dark: bool = True
    darkness_active: bool = False
    darkness_ends: int = 0
    # Strength of the Grave (nivel 1)
    strength_of_the_grave: bool = True
    strength_of_the_grave_used: bool = False
    # Hound of Ill Omen (nivel 6)
    hound_of_ill_omen: bool = False
    hound_active: bool = False
    hound_target: Any = None
    hound_ends: int = 0
    # Shadow Walk (nivel 14)
    shadow_walk: bool = False
    # Umbral Form (nivel 18)
    umbral_form: bool = False
    umbral_form_active: bool = False
    umbral_form_ends: int = 0

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: resetea Strength of the Grave."""
        self.strength_of_the_grave_used = False
        self.darkness_active = False
        self.hound_active = False
        self.hound_target = None
        self.umbral_form_active = False

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Strength of the Grave en descanso largo."""
        if actor is not self.owner:
            return
        self.strength_of_the_grave_used = False
        _log_line(ctx, f"{self.owner.name} recupera Strength of the Grave (descanso largo)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira darkness, hound, umbral form."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.darkness_active and round_num >= self.darkness_ends:
            self.darkness_active = False
            _log_line(ctx, f"{self.owner.name} Darkness termina")
        if self.hound_active and round_num >= self.hound_ends:
            self.hound_active = False
            self.hound_target = None
            _log_line(ctx, f"{self.owner.name} Hound of Ill Omen desaparece")
        if self.umbral_form_active and round_num >= self.umbral_form_ends:
            self.umbral_form_active = False
            _log_line(ctx, f"{self.owner.name} Umbral Form termina")

    # --- Eyes of the Dark ---
    def activate_darkness(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Gasta 2 pts → darkness 10 min (ve a través)."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 2:
            return False
        if not self.eyes_of_the_dark:
            return False
        if rasgo.spend_sorcery_points(2):
            round_num = getattr(ctx, "round", 0)
            self.darkness_active = True
            self.darkness_ends = round_num + 100  # 10 min
            _log_line(ctx, f"{actor.name} activa Eyes of the Dark: darkness 10 min (ve a través)")
            return True
        return False

    def can_see_in_darkness(self) -> bool:
        """Ve a través de darkness mágica."""
        return self.darkness_active

    # --- Strength of the Grave ---
    def use_strength_of_the_grave(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Save vs death: Con save DC 5+damage taken, success = 1 HP (1/long rest)."""
        if not self.strength_of_the_grave or self.strength_of_the_grave_used:
            return False
        self.strength_of_the_grave_used = True
        _log_line(ctx, f"{actor.name} usa Strength of the Grave: save vs death")
        return True

    def strength_of_the_grave_save_dc(self, damage_taken: int) -> int:
        return 5 + damage_taken

    # --- Hound of Ill Omen (nivel 6) ---
    def summon_hound(self, actor: Any, target: Any, ctx: Any, rng: Any) -> bool:
        """Bonus action, hound ataca target (costa 1 pt hechicería/turno)."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 1:
            return False
        if not self.hound_of_ill_omen:
            return False
        if rasgo.spend_sorcery_points(1):
            round_num = getattr(ctx, "round", 0)
            self.hound_active = True
            self.hound_target = target
            self.hound_ends = round_num + 1  # 1 ronda por defecto
            _log_line(ctx, f"{actor.name} invoca Hound of Ill Omen contra {target.name}")
            return True
        return False

    def hound_attack(self, actor: Any, ctx: Any, rng: Any) -> dict:
        """Hound ataca: attack bonus = PB + CHA, damage = 1d6 + CHA psychic."""
        rasgo = _de(actor, SorcererFeatures)
        if not rasgo or not self.hound_active or not self.hound_target:
            return {}
        from dnd_sim.core.shared import proficiency_bonus

        attack_bonus = proficiency_bonus(rasgo.level) + rasgo.casting_mod
        damage = roll_dice("1d6", rng) + rasgo.casting_mod
        return {"attack_bonus": attack_bonus, "damage": damage, "damage_type": "psychic"}

    # --- Shadow Walk (nivel 14) ---
    def use_shadow_walk(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Bonus action, teleport 120ft en dim light/darkness."""
        if not self.shadow_walk:
            return False
        # Simplificado: siempre permitido (sin posiciones)
        _log_line(ctx, f"{actor.name} usa Shadow Walk: teleport 120ft")
        return True

    # --- Umbral Form (nivel 18) ---
    def activate_umbral_form(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Resistencia daño, move through creatures, gasta 6 pts/turno."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 6:
            return False
        if not self.umbral_form:
            return False
        if rasgo.spend_sorcery_points(6):
            round_num = getattr(ctx, "round", 0)
            self.umbral_form_active = True
            self.umbral_form_ends = round_num + 1
            _log_line(
                ctx,
                f"{actor.name} activa Umbral Form: resistencias, move through creatures (1 ronda)",
            )
            return True
        return False

    def umbral_form_resistances(self) -> list[str]:
        """Resistencias en Umbral Form."""
        if self.umbral_form_active:
            return [
                "acid",
                "cold",
                "fire",
                "lightning",
                "thunder",
                "force",
                "necrotic",
                "poison",
                "psychic",
                "radiant",
            ]
        return []

    def umbral_form_move_through(self) -> bool:
        return self.umbral_form_active


def _rasgo(actor: Any) -> ShadowMagicFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, ShadowMagicFeatures):
            return trait
    return None


def apply_shadow_magic(pj, level=None, rng=None, origin_spells=()) -> ShadowMagicFeatures:
    """Aplica Shadow Magic al PJ (requiere nivel >= 3)."""
    from ..features import SorcererFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Shadow Magic requiere SorcererFeatures base.")

    trait = ShadowMagicFeatures(name="Magia de las Sombras", level=lvl)
    trait.owner = pj
    trait.eyes_of_the_dark = True
    trait.strength_of_the_grave = True
    trait.hound_of_ill_omen = lvl >= 6
    trait.shadow_walk = lvl >= 14
    trait.umbral_form = lvl >= 18

    # Hechizos de origen siempre preparados
    shadow_spells = []
    for spell_level, spells in SHADOW_MAGIC_SPELLS.items():
        if spell_level <= lvl:
            shadow_spells.extend(spells)
    trait.bonus_spells = list(set(shadow_spells))

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list

        spell_list = load_class_spell_list("sorcerer")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, trait.bonus_spells)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["ShadowMagicFeatures", "apply_shadow_magic"]
