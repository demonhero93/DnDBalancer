"""Subclase Celestial (Celestial) - PHB 2024.

Rasgos por nivel:
- Nivel 3: Celestial Spells. Hechizos siempre preparados (no cuentan contra límite).
- Nivel 3: Healing Light. Pool de d6s (1 + nivel), acción bonus, hasta mod CHA dados.
- Nivel 6: Radiant Soul. Resistencia a Radiante, +mod CHA a daño Radiante/Fuego 1/turno.
- Nivel 10: Celestial Resilience. PG temporales al usar Magical Cunning o descanso.  # noqa: E501
- Nivel 14: Searing Vengeance. Al morir aliado a 60 ft, cura a medio PG, 2d8+CHA radiante 30
ft + ceguera 1/descanso largo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....conditions import apply_condition
from ....traits.base import Trait
from ...common import _de, _es_aliado_vivo
from ..features import WarlockFeatures, _rasgo

#: Niveles de activación de los rasgos.
CELESTIAL_SPELLS_LEVEL = 3
HEALING_LIGHT_LEVEL = 3
RADIANT_SOUL_LEVEL = 6
CELESTIAL_RESILIENCE_LEVEL = 10
SEARING_VENGEANCE_LEVEL = 14

#: Hechizos Celestiales siempre preparados (PHB 2024).
CELESTIAL_SPELLS: dict[int, list[str]] = {
    3: ["aid", "cure-wounds", "guiding-bolt", "lesser-restoration", "light", "sacred-flame"],
    5: ["daylight", "revivify"],
    7: ["guardian-of-faith", "wall-of-fire"],
    9: ["greater-restoration", "summon-celestial"],
}


@dataclass
class CelestialFeatures(Trait):
    """Rasgos del Pacto Celestial."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Healing Light (nivel 3)
    healing_light_pool: int = 0
    healing_light_used: int = 0

    # Radiant Soul (nivel 6)
    radiant_soul_damage_used: bool = False

    # Celestial Resilience (nivel 10)
    # PG temporales se otorgan al usar Magical Cunning o en descansos

    # Searing Vengeance (nivel 14): 1/descanso largo
    searing_vengeance_used: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.healing_light_used = 0
        self.radiant_soul_damage_used = False
        self.searing_vengeance_used = False

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Healing Light en descanso corto? No, Healing Light es descanso largo.
        Celestial Resilience da PG temporales en descanso corto/largo."""
        if actor is not self.owner:
            return
        # Healing Light NO se recarga en descanso corto (es descanso largo)
        # Celestial Resilience: PG temporales al terminar descanso corto
        self._grant_celestial_resilience_temp_hp(ctx)

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga todo en descanso largo."""
        if actor is not self.owner:
            return
        self.healing_light_used = 0
        self.searing_vengeance_used = False
        # Celestial Resilience: PG temporales al terminar descanso largo
        self._grant_celestial_resilience_temp_hp(ctx)

    def _grant_celestial_resilience_temp_hp(self, ctx: Any) -> None:
        """Otorga PG temporales por Celestial Resilience (nivel 10)."""
        if self.level < CELESTIAL_RESILIENCE_LEVEL:
            return
        rasgo = _rasgo(self.owner)
        if not rasgo:
            return
        # PG temporales para el brujo: nivel + mod CHA
        temp_self = self.level + rasgo.cha_mod
        self.owner.temp_hp = max(self.owner.temp_hp, temp_self)
        _log_line(ctx, f"{self.owner.name} gana {temp_self} PG temporales (Celestial Resilience)")

        # PG temporales para hasta 5 aliados: nivel/2 + mod CHA
        temp_allies = self.level // 2 + rasgo.cha_mod
        allies = [
            c
            for c in getattr(ctx, "combatants", [])
            if _es_aliado_vivo(self.owner, c) and c is not self.owner
        ]
        # Limitar a 5 aliados
        for ally in allies[:5]:
            ally.temp_hp = max(ally.temp_hp, temp_allies)
        if allies:
            _log_line(
                ctx,
                f"Celestial Resilience: {len(allies[:5])} aliados ganan {temp_allies} PG temporales",  # noqa: E501
            )

    def healing_light_available(self) -> bool:
        """True si hay dados disponibles en el pool."""
        return self.healing_light_used < self.healing_light_pool

    def healing_light_pool_size(self) -> int:
        """Tamaño del pool: 1 + nivel de brujo."""
        return 1 + self.level

    def max_healing_dice_per_use(self) -> int:
        """Máximo dados por uso: mod CHA (mín 1)."""
        rasgo = _rasgo(self.owner)
        if rasgo:
            return max(1, rasgo.cha_mod)
        return 1

    def use_healing_light(self, actor: Any, ctx: Any, rng: Any, dice: int, target: Any) -> bool:
        """Usa Healing Light: gasta dados, cura al objetivo."""
        if not self.healing_light_available():
            return False
        max_dice = self.max_healing_dice_per_use()
        if dice > max_dice:
            dice = max_dice
        if dice <= 0:
            return False

        available = self.healing_light_pool - self.healing_light_used
        if dice > available:
            dice = available
        if dice <= 0:
            return False

        self.healing_light_used += dice
        # Tirar dados d6
        heal = roll_dice(f"{dice}d6", rng)
        target.hp = min(target.max_hp, target.hp + heal)
        _log_line(ctx, f"{actor.name} usa Healing Light ({dice}d6): cura {heal} PG a {target.name}")
        return True

    # --- Radiant Soul (nivel 6) ---
    def radiant_soul_resistance(self) -> bool:
        """Resistencia a daño Radiante."""
        return self.level >= RADIANT_SOUL_LEVEL

    def radiant_soul_damage_bonus(self, damage_type: str) -> int:
        """+mod CHA a daño Radiante o Fuego (1/turno)."""
        if self.level < RADIANT_SOUL_LEVEL:
            return 0
        if damage_type not in ("radiant", "fire"):
            return 0
        if self.radiant_soul_damage_used:
            return 0
        rasgo = _rasgo(self.owner)
        if rasgo:
            self.radiant_soul_damage_used = True
            return rasgo.cha_mod
        return 0

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reset flag de Radiant Soul por turno."""
        if actor is not self.owner:
            return
        self.radiant_soul_damage_used = False

    # --- Searing Vengeance (nivel 14) ---
    def searing_vengeance_available(self) -> bool:
        return self.level >= SEARING_VENGEANCE_LEVEL and not self.searing_vengeance_used

    def activate_searing_vengeance(self, actor: Any, ctx: Any, rng: Any, target: Any) -> bool:
        """Activa Searing Vengeance: cura al objetivo a medio PG, daño radiante 30ft + ceguera."""
        if not self.searing_vengeance_available():
            return False
        if target is None or not getattr(target, "alive", False):
            return False

        self.searing_vengeance_used = True

        # Curar al objetivo a medio PG máximo
        half_max = target.max_hp // 2
        target.hp = max(target.hp, half_max)
        # Quitar condición Prone
        from ....conditions import Condition, remove_condition

        remove_condition(target, Condition.PRONE, ctx)
        _log_line(ctx, f"Searing Vengeance: {target.name} recupera {half_max} PG (medio máximo)")

        # Daño radiante 2d8 + mod CHA a criaturas a 30 ft
        rasgo = _rasgo(self.owner)
        cha_mod = rasgo.cha_mod if rasgo else 0
        from dnd_sim.core.dice import roll_dice

        dmg = roll_dice("2d8", rng) + cha_mod

        allies_and_enemies = [
            c
            for c in getattr(ctx, "combatants", [])
            if c is not target and getattr(c, "alive", False)
        ]
        # Simplificación: todos en combate a 30ft (sin posiciones)
        for c in allies_and_enemies:
            # Daño radiante
            from dnd_sim.core.enums import DamageType
            from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage

            dt = DamageType.RADIANT
            final_dmg = apply_damage_modifiers(dmg, dt, c, magical=True)
            inflict_damage(c, final_dmg, dt, source=actor, ctx=ctx, rng=rng, magical=True)
            # Ceguera
            from ....conditions import Condition

            apply_condition(c, Condition.BLINDED, ctx, source=actor, duration_rounds=1)

        _log_line(
            ctx,
            f"Searing Vengeance: {dmg} daño radiante + ceguera a {len(allies_and_enemies)} criaturas a 30 ft",  # noqa: E501
        )
        return True


def apply_celestial(pj, level=None, rng=None) -> CelestialFeatures:
    """Aplica Celestial al PJ (requiere nivel >= 3)."""
    from ..features import _añadir_hechizos_origen

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, WarlockFeatures)
    if rasgo_base is None:
        raise ValueError("Celestial requiere WarlockFeatures base.")

    trait = CelestialFeatures(name="Celestial", level=lvl)
    trait.owner = pj

    # Inicializar pool de Healing Light
    trait.healing_light_pool = 1 + lvl

    # Hechizos Celestiales siempre preparados
    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list

        spell_list = load_class_spell_list("warlock")
        origin_spells = []
        for spell_level, spells in CELESTIAL_SPELLS.items():
            if spell_level <= lvl:
                origin_spells.extend(spells)
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, origin_spells)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["CelestialFeatures", "apply_celestial"]
