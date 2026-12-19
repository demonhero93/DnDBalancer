"""Wild Magic (Magia Salvaje) - PHB 2024.

Rasgos:
- Nivel 1: Wild Magic Surge: d20 al lanzar hechizo nivel 1+, en 1 → roll d100 en tabla surge
- Nivel 1: Tides of Chaos: Ventaja en 1 attack/check/save, recarga long rest (o surge)
- Nivel 6: Bend Luck: Reacción, 1d4 a attack/check/save aliado/enemigo (costa 1 sorcery pt)
- Nivel 14: Controlled Chaos: Roll 2d20 en surge, elige
- Nivel 18: Spell Bombardment: Re-roll max damage die, suma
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
from .....core.classes.sorcerer import WILD_MAGIC_SURGE_D100, WILD_MAGIC_SURGE_TABLE


@dataclass
class WildMagicFeatures(Trait):
    """Rasgos del Wild Magic."""

    level: int = 3
    # Wild Magic Surge (nivel 1)
    wild_magic_surge: bool = True
    # Tides of Chaos (nivel 1)
    tides_of_chaos: bool = True
    tides_of_chaos_available: bool = True
    tides_of_chaos_used: bool = False
    # Bend Luck (nivel 6)
    bend_luck: bool = False
    # Controlled Chaos (nivel 14)
    controlled_chaos: bool = False
    # Spell Bombardment (nivel 18)
    spell_bombardment: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: resetea Tides of Chaos."""
        self.tides_of_chaos_available = True
        self.tides_of_chaos_used = False

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Tides of Chaos en descanso largo."""
        if actor is not self.owner:
            return
        self.tides_of_chaos_available = True
        self.tides_of_chaos_used = False
        _log_line(ctx, f"{self.owner.name} recupera Tides of Chaos (descanso largo)")

    # --- Wild Magic Surge ---
    def check_wild_magic_surge(self, actor: Any, ctx: Any, rng: Any) -> dict | None:
        """Verifica surge al lanzar hechizo nivel 1+. Retorna dict con resultado o None."""
        if not self.wild_magic_surge:
            return None
        # Solo hechizos nivel 1+
        # El motor debe llamar esto antes de resolver el hechizo
        roll = roll_dice("1d20", rng)
        if roll == 1:
            return self.trigger_surge(actor, ctx, rng)
        return None

    def trigger_surge(self, actor: Any, ctx: Any, rng: Any) -> dict:
        """Lanza en la tabla de Wild Magic Surge (d100)."""
        if self.controlled_chaos:
            # Roll 2d100, elige
            roll1 = roll_dice("1d100", rng)
            roll2 = roll_dice("1d100", rng)
            # Elegir el "mejor" (heurística: evitar efectos negativos graves)
            # Para simplicidad, elegimos al azar entre los dos
            surge_roll = pick(rng, (roll1, roll2))
            _log_line(ctx, f"{actor.name} Wild Magic Surge (Controlled Chaos): {roll1}/{roll2} -> elige {surge_roll}")
        else:
            surge_roll = roll_dice("1d100", rng)

        effect = WILD_MAGIC_SURGE_D100.get(surge_roll, "Nada ocurre")
        _log_line(ctx, f"{actor.name} WILD MAGIC SURGE ({surge_roll}): {effect}")

        # Tides of Chaos se recarga tras surge
        if self.tides_of_chaos and self.tides_of_chaos_used:
            self.tides_of_chaos_available = True
            self.tides_of_chaos_used = False
            _log_line(ctx, f"{actor.name} recupera Tides of Chaos (surge)")

        return {"roll": surge_roll, "effect": effect}

    def apply_surge_effect(self, actor: Any, ctx: Any, rng: Any, surge_result: dict) -> None:
        """Aplica el efecto del surge (simplificado: logging + efectos básicos)."""
        effect = surge_result["effect"]
        # Aquí se implementarían los efectos reales
        # Para efectos complejos (fireball, confusion, etc.) se delegaría al spell system
        # Esta versión solo loggea; efectos completos requieren integración con spellcasting
        pass

    # --- Tides of Chaos ---
    def use_tides_of_chaos(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Usa Tides of Chaos: ventaja en 1 attack/check/save."""
        if not self.tides_of_chaos_available:
            return False
        self.tides_of_chaos_available = False
        self.tides_of_chaos_used = True
        _log_line(ctx, f"{actor.name} usa Tides of Chaos: ventaja en próxima tirada")
        return True

    # --- Bend Luck (nivel 6) ---
    def use_bend_luck(self, actor: Any, target: Any, ctx: Any, rng: Any, roll_type: str) -> int | None:
        """Gasta 1 pt hechicería → 1d4 bonus/penalty a attack/check/save."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 1:
            return None
        if not self.bend_luck:
            return None
        if rasgo.spend_sorcery_points(1):
            bonus = roll_dice("1d4", rng)
            # Aplicar como bonus o penalty según target sea aliado/enemigo
            _log_line(ctx, f"{actor.name} usa Bend Luck: {bonus:+d} a {roll_type} de {target.name}")
            return bonus
        return None

    # --- Spell Bombardment (nivel 18) ---
    def spell_bombardment_reroll(self, actor: Any, damage_dice: list[str], ctx: Any, rng: Any) -> list[str]:
        """Re-roll max damage die una vez, suma."""
        if not self.spell_bombardment:
            return damage_dice
        # Encontrar el dado más grande (ej. "1d10" > "1d8")
        # Simplificado: re-roll el primer dado
        if damage_dice:
            new_dice = damage_dice.copy()
            # Re-roll último dado (asumimos que es el más grande)
            last_die = new_dice[-1]
            new_roll = roll_dice(last_die, rng)
            _log_line(ctx, f"{actor.name} Spell Bombardment: re-roll {last_die} -> {new_roll}")
            # En implementación real, se sumaría al daño total
        return damage_dice


def _rasgo(actor: Any) -> WildMagicFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, WildMagicFeatures):
            return trait
    return None


def apply_wild_magic(pj, level=None, rng=None, origin_spells=()) -> WildMagicFeatures:
    """Aplica Wild Magic al PJ (requiere nivel >= 3)."""
    from ..features import SorcererFeatures, _añadir_hechizos_origen

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Wild Magic requiere SorcererFeatures base.")

    trait = WildMagicFeatures(name="Magia Salvaje", level=lvl)
    trait.owner = pj
    trait.wild_magic_surge = True
    trait.tides_of_chaos = True
    trait.tides_of_chaos_available = True
    trait.bend_luck = lvl >= 6
    trait.controlled_chaos = lvl >= 14
    trait.spell_bombardment = lvl >= 18

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["WildMagicFeatures", "apply_wild_magic"]