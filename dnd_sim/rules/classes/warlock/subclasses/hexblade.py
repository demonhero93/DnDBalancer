"""Subclase Hexblade (Hoja Oscura) - PHB 2024.

Rasgos por nivel:
- Nivel 1: Hexblade's Curse. Acción bonus, criatura a 30 ft: maldición
  1 min (crit 19-20, +mod CHA daño, recuperación al matar).
- Nivel 6: Hex Warrior. Competencia con armas marciales, usa CHA para
  ataque/daño de una arma de mano.
- Nivel 10: Accursed Specter. Maldición crea espectro al matar.
- Nivel 14: Armor of Hexes. Fallo automático contra ti con 50%.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.dice import roll_dice
from .....core.randomness import pick
from ....traits.base import Trait
from ....conditions import Condition, apply_condition
from ...common import _de
from ..features import WarlockFeatures, _rasgo, ELDRITCH_INVOCATIONS

#: Niveles de activación de los rasgos.
HEXBLADES_CURSE_LEVEL = 1
HEX_WARRIOR_LEVEL = 6
ACCURSED_SPECTER_LEVEL = 10
ARMOR_OF_HEXES_LEVEL = 14


@dataclass
class HexbladeFeatures(Trait):
    """Rasgos del Pacto de la Hoja Oscura."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Hexblade's Curse: 1/descanso largo
    hexblades_curse_used: bool = False
    hexblades_curse_target: Any = None
    hexblades_curse_active: bool = False
    hexblades_curse_end_round: int = 0

    # Hex Warrior (nivel 6): CHA para ataque/daño, armas marciales
    hex_warrior_weapon: Any = field(default=None, repr=False)

    # Accursed Specter (nivel 10): 1/descanso largo
    accursed_specter_used: bool = False
    accursed_specter_active: bool = False
    accursed_specter_target: Any = None

    # Armor of Hexes (nivel 14)
    armor_of_hexes_active: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.hexblades_curse_used = False
        self.hexblades_curse_target = None
        self.hexblades_curse_active = False
        self.hexblades_curse_end_round = 0
        self.accursed_specter_used = False
        self.accursed_specter_active = False
        self.accursed_specter_target = None

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """No recarga nada en descanso corto (todo es largo)."""
        pass

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Hexblade's Curse y Accursed Specter."""
        if actor is not self.owner:
            return
        self.hexblades_curse_used = False
        self.accursed_specter_used = False
        self.hexblades_curse_active = False
        self.accursed_specter_active = False
        self.accursed_specter_target = None
        _log_line(ctx, f"{self.owner.name} recupera Hexblade's Curse y Accursed Specter (descanso largo)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Hexblade's Curse."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.hexblades_curse_active and round_num >= self.hexblades_curse_end_round:
            self.hexblades_curse_active = False
            self.hexblades_curse_target = None
            _log_line(ctx, f"{self.owner.name} termina Hexblade's Curse")

    # --- Hexblade's Curse (nivel 1) ---
    def hexblades_curse_available(self) -> bool:
        return self.level >= HEXBLADES_CURSE_LEVEL and not self.hexblades_curse_used

    def activate_hexblades_curse(self, actor: Any, ctx: Any, rng: Any, target: Any) -> bool:
        """Hexblade's Curse: acción bonus, maldición 1 min."""
        if not self.hexblades_curse_available():
            return False
        self.hexblades_curse_used = True
        self.hexblades_curse_target = target
        self.hexblades_curse_active = True
        round_num = getattr(ctx, "round", 0)
        self.hexblades_curse_end_round = round_num + 10  # 1 min = 10 rondas
        _log_line(ctx, f"{actor.name} usa Hexblade's Curse sobre {target.name} (1 min)")
        return True

    def hexblades_curse_damage_bonus(self) -> int:
        """Bonificador de daño por maldición: mod CHA."""
        rasgo = _rasgo(self.owner)
        if rasgo:
            return rasgo.cha_mod
        return 0

    def hexblades_curse_crit_range(self) -> int:
        """Crítico en 19-20 contra objetivo maldito."""
        return 19

    def modify_incoming_damage(self, target: Any, amount: int, damage_type: Any, source: Any, ctx: Any = None) -> int | None:
        """Si el maldito muere, el brujo recupera PG."""
        if self.hexblades_curse_active and target is self.hexblades_curse_target:
            # Verificar si el daño mata al objetivo
            if target.hp <= amount:
                rasgo = _rasgo(self.owner)
                if rasgo:
                    heal = rasgo.cha_mod + rasgo.level
                    from ....conditions import apply_condition, Condition
                    self.owner.hp = min(self.owner.max_hp, self.owner.hp + heal)
                    _log_line(ctx, f"Hexblade's Curse: {self.owner.name} recupera {heal} PG al matar a {target.name}")
        return None

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any, ctx: Any = None, atk: Any = None, damage: int | None = None) -> None:
        """Daño extra +CHA contra maldito; crítico 19-20."""
        if not self.hexblades_curse_active or target is not self.hexblades_curse_target:
            return
        # El daño extra se aplica en attack_roll
        pass

    def grant_attack_modifiers(self, mods: Any, attacker: Any, target: Any, rango: Any, ctx: Any = None, rng: Any = None, atk: Any = None) -> None:
        """Hexblade's Curse: crítico 19-20 contra maldito."""
        if self.hexblades_curse_active and target is self.hexblades_curse_target and attacker is self.owner:
            mods.crit_threshold = 19

    # --- Hex Warrior (nivel 6) ---
    def hex_warrior_attack_bonus(self) -> str:
        """Usa CHA para ataque/daño de arma de pacto."""
        return "cha"

    # --- Accursed Specter (nivel 10) ---
    def accursed_specter_available(self) -> bool:
        return self.level >= ACCURSED_SPECTER_LEVEL and not self.accursed_specter_used

    def activate_accursed_specter(self, actor: Any, ctx: Any, rng: Any, target: Any) -> bool:
        """Accursed Specter: al matar humanoide, crear espectro bajo control."""
        if not self.accursed_specter_available():
            return False
        if target is self.owner:
            return False
        if target.hp > 0:
            return False
        # Verificar que era humanoide
        if getattr(target, "creature_type", "").lower() != "humanoid":
            _log_line(ctx, f"Accursed Specter: {target.name} no es humanoide")
            return False
        self.accursed_specter_used = True
        self.accursed_specter_active = True
        self.accursed_specter_target = target
        # En simulación: el espectro se une al combate como aliado
        _log_line(ctx, f"{actor.name} usa Accursed Specter: {target.name} resucita como espectro")
        return True

    # --- Armor of Hexes (nivel 14) ---
    def armor_of_hexes_available(self) -> bool:
        return self.level >= ARMOR_OF_HEXES_LEVEL

    def armor_of_hexes_check(self, attacker: Any, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Armor of Hexes: 50% fallo automático si maldición activa."""
        if not self.armor_of_hexes_available():
            return False
        if not self.hexblades_curse_active:
            return False
        if target is not self.owner:
            return False
        if attacker is not self.hexblades_curse_target:
            return False
        if rng is None:
            return False
        # 50% chance
        return rng.random() < 0.5

    def defensa_ante_ataque(self, target: Any, attacker: Any, rango: Any, total: int | None = None, ca: int | None = None, ctx: Any = None, rng: Any = None) -> Any:
        """Armor of Hexes: 50% fallo automático."""
        if self.armor_of_hexes_check(attacker, target, ctx, rng):
            _log_line(ctx, f"Armor of Hexes: {attacker.name} falla automáticamente contra {target.name}")
            from ...common import _de
            from ...traits.base import Trait
            class _Result:
                ac_extra = 999  # Garantiza fallo
                resistencia = False
            return _Result()
        return None


def apply_hexblade(pj, level=None, rng=None) -> HexbladeFeatures:
    """Aplica Hexblade al PJ (requiere nivel >= 1)."""
    from ..features import WarlockFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Hexblade requiere WarlockFeatures base.")

    trait = HexbladeFeatures(name="Hoja Oscura", level=lvl)
    trait.owner = pj

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["HexbladeFeatures", "apply_hexblade"]