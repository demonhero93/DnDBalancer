"""Subclase Genie (Gino) - TCE p73.

Pacto con un genio noble (Dao, Djinni, Efreeti, Marid).
Rasgos por nivel:
- Nivel 1: Expanded Spell List, Genie's Vessel (Bottled Respite, Genie's Wrath)
- Nivel 6: Elemental Gift (resistencia + vuelo)
- Nivel 10: Sanctuary Vessel
- Nivel 14: Limited Wish
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from ....traits.base import Trait
from ....conditions import Condition, apply_condition
from ...common import _de, _es_aliado_vivo
from ..features import WarlockFeatures, _rasgo, _añadir_hechizos_origen

#: Niveles de activación de los rasgos.
GENIE_VESSEL_LEVEL = 1
ELEMENTAL_GIFT_LEVEL = 6
SANCTUARY_VESSEL_LEVEL = 10
LIMITED_WISH_LEVEL = 14

#: Tipos de genio y sus propiedades.
GENIE_KINDS: dict[str, dict] = {
    "dao":    {"element": "earth", "damage": "bludgeoning", "resistance": "bludgeoning"},
    "djinni": {"element": "air",   "damage": "thunder",    "resistance": "thunder"},
    "efreeti": {"element": "fire",  "damage": "fire",      "resistance": "fire"},
    "marid":  {"element": "water", "damage": "cold",       "resistance": "cold"},
}

#: Hechizos base del genio (siempre preparados).
GENIE_BASE_SPELLS: dict[int, list[str]] = {
    1: ["detect-evil-and-good", "sanctuary"],
    2: ["phantasmal-force", "gust-of-wind"],
    3: ["create-food-and-water", "wind-wall"],
    4: ["phantasmal-killer", "greater-invisibility"],
    5: ["creation", "cone-of-cold"],
    9: ["wish"],
}

#: Hechizos específicos por tipo de genio.
GENIE_KIND_SPELLS: dict[str, dict[int, list[str]]] = {
    "dao": {
        1: ["sanctuary"],
        2: ["spike-growth"],
        3: ["meld-into-stone"],
        4: ["stone-shape"],
        5: ["wall-of-stone"],
    },
    "djinni": {
        1: ["thunderwave"],
        2: ["gust-of-wind"],
        3: ["wind-wall"],
        4: ["greater-invisibility"],
        5: ["seeming"],
    },
    "efreeti": {
        1: ["burning-hands"],
        2: ["scorching-ray"],
        3: ["fireball"],
        4: ["fire-shield"],
        5: ["flame-strike"],
    },
    "marid": {
        1: ["fog-cloud"],
        2: ["blur"],
        3: ["sleet-storm"],
        4: ["control-water"],
        5: ["cone-of-cold"],
    },
}


@dataclass
class GenieFeatures(Trait):
    """Rasgos del Pacto con el Genio (Gino)."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Genie's Vessel
    genie_kind: str = "efreeti"  # dao, djinni, efreeti, marid
    vessel_type: str = "ornate_lantern"  # vessel descriptor
    vessel_ac: int = 0
    vessel_hp: int = 0
    vessel_destroyed: bool = False

    # Genie's Wrath: extra damage on hit (handled via hook)
    genie_wrath_active: bool = False

    # Elemental Gift (nivel 6)
    elemental_gift_active: bool = False
    elemental_gift_uses_max: int = 0
    elemental_gift_uses_current: int = 0
    elemental_gift_ends_round: int = 0

    # Sanctuary Vessel (nivel 10)
    sanctuary_vessel_allies: set = field(default_factory=set)

    # Limited Wish (nivel 14)
    limited_wish_available: bool = True
    limited_wish_recharge_roll: int = 0

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.genie_wrath_active = False
        self.elemental_gift_active = False
        self.elemental_gift_uses_current = self.elemental_gift_uses_max
        self.elemental_gift_ends_round = 0
        # Limited Wish se recarga en descanso largo (con 1d4)
        # Sanctuary Vessel aliados se limpian

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga recursos en descanso largo."""
        if actor is not self.owner:
            return
        # Recargar Elemental Gift uses
        from ....core.shared import proficiency_bonus
        self.elemental_gift_uses_max = proficiency_bonus(self.level)
        self.elemental_gift_uses_current = self.elemental_gift_uses_max
        # Limited Wish: 1d4 long rests para recargar
        if not self.limited_wish_available:
            self.limited_wish_recharge_roll -= 1
            if self.limited_wish_recharge_roll <= 0:
                self.limited_wish_available = True
                _log_line(ctx, f"{self.owner.name} recupera Limited Wish (descanso largo)")
        # Limpiar aliados del Sanctuary Vessel
        self.sanctuary_vessel_allies.clear()
        _log_line(ctx, f"{self.owner.name} recupera recursos de Genie (descanso largo)")

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Descanso corto: Sanctuary Vessel otorga beneficio."""
        if actor is not self.owner:
            return
        # Sanctuary Vessel: aliados en el vessel ganan beneficio de descanso corto en 10 min
        # (en simulación: otorgar PG temporales = nivel + PB a los aliados del vessel)
        if self.level >= SANCTUARY_VESSEL_LEVEL and self.sanctuary_vessel_allies:
            from ....core.shared import proficiency_bonus
            temp_hp = self.level + proficiency_bonus(self.level)
            for ally in self.sanctuary_vessel_allies:
                if getattr(ally, "alive", True):
                    ally.temp_hp = max(getattr(ally, "temp_hp", 0), temp_hp)
                    _log_line(ctx, f"Sanctuary Vessel: {ally.name} gana {temp_hp} PG temporales (descanso corto en vessel)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno."""
        if actor is not self.owner:
            return
        # Expirar vuelo de Elemental Gift
        if self.elemental_gift_active:
            round_num = getattr(ctx, "round", 0)
            if round_num >= self.elemental_gift_ends_round:
                self.elemental_gift_active = False
                _log_line(ctx, f"{self.owner.name} aterriza (Elemental Gift termina)")

    # --- Genie's Wrath (nivel 1) ---
    def genie_wrath_damage_type(self) -> str:
        """Tipo de daño extra según tipo de genio."""
        return GENIE_KINDS.get(self.genie_kind, {}).get("damage", "fire")

    def genie_wrath_damage_bonus(self) -> int:
        """Daño extra = bonus de competencia."""
        from ....core.shared import proficiency_bonus
        return proficiency_bonus(self.level)

    # --- Elemental Gift (nivel 6) ---
    def elemental_gift_available(self) -> bool:
        """True si Elemental Gift disponible (usos restantes)."""
        return self.level >= ELEMENTAL_GIFT_LEVEL and self.elemental_gift_uses_current > 0

    def activate_elemental_gift(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Activa Elemental Gift: vuelo 30 ft + resistencia (10 min, bonus action)."""
        if not self.elemental_gift_available():
            return False
        self.elemental_gift_uses_current -= 1
        self.elemental_gift_active = True
        round_num = getattr(ctx, "round", 0)
        self.elemental_gift_ends_round = round_num + 10  # 10 minutos = 10 rondas
        _log_line(ctx, f"{actor.name} activa Elemental Gift: vuelo 30 ft + resistencia por 10 min (usos restantes: {self.elemental_gift_uses_current})")
        return True

    # --- Sanctuary Vessel (nivel 10) ---
    def sanctuary_vessel_add_allies(self, actor: Any, targets: list, ctx: Any) -> int:
        """Añade aliados al vessel (hasta 5, a 30 ft)."""
        if self.level < SANCTUARY_VESSEL_LEVEL:
            return 0
        # En simulación sin posiciones: asumir que objetivos son válidos
        added = 0
        for t in targets:
            if added >= 5:
                break
            if t is actor or getattr(t, "alive", False):
                self.sanctuary_vessel_allies.add(t)
                added += 1
        if added:
            _log_line(ctx, f"{actor.name} Sanctuary Vessel: {added} aliados entran al vessel")
        return added

    def sanctuary_vessel_remove_allies(self, actor: Any) -> int:
        """Expulsa aliados del vessel."""
        if self.level < SANCTUARY_VESSEL_LEVEL:
            return 0
        removed = len(self.sanctuary_vessel_allies)
        self.sanctuary_vessel_allies.clear()
        if removed:
            _log_line(None, f"{actor.name} Sanctuary Vessel: {removed} aliados expulsados")
        return removed

    # --- Limited Wish (nivel 14) ---
    def limited_wish_available_check(self) -> bool:
        """True si Limited Wish disponible."""
        return self.level >= LIMITED_WISH_LEVEL and self.limited_wish_available

    def set_limited_wish_cooldown(self, rng: Any) -> None:
        """Establece cooldown de 1d4 largos descansos."""
        self.limited_wish_available = False
        self.limited_wish_recharge_roll = roll_dice("1d4", rng).value if hasattr(roll_dice("1d4", rng), "value") else 1


def _get_genie_trait(actor: Any) -> GenieFeatures | None:
    """GenieFeatures del actor (o None)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, GenieFeatures):
            return trait
    return None


def _build_genie_expanded_spells(genie_kind: str, level: int) -> list[str]:
    """Construye lista completa de hechizos expandidos para el tipo de genio y nivel."""
    spells = []
    # Hechizos base del genio
    for spell_lvl, spells in GENIE_BASE_SPELLS.items():
        if spell_lvl <= level:
            spells.extend(spells)
    # Hechizos específicos del tipo
    kind_spells = GENIE_KIND_SPELLS.get(genie_kind, {})
    for spell_lvl, spells in kind_spells.items():
        if spell_lvl <= level:
            spells.extend(spells)
    return list(set(spells))  # únicos


def apply_genie(pj, level=None, rng=None, genie_kind="efreeti") -> GenieFeatures:
    """Aplica Genie al PJ (requiere nivel >= 1)."""
    from ..features import WarlockFeatures, _añadir_hechizos_origen

    # Validar genie_kind
    if genie_kind not in GENIE_KINDS:
        raise ValueError(f"Tipo de genio inválido: {genie_kind}. Válidos: {sorted(GENIE_KINDS.keys())}")

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Genie requiere WarlockFeatures base.")

    trait = GenieFeatures(name="Genio Noble", level=lvl)
    trait.owner = pj
    trait.genie_kind = genie_kind

    # Genie's Vessel (nivel 1): datos del vessel
    from .....core.shared import proficiency_bonus
    trait.vessel_ac = rasgo_base.spell_save_dc
    trait.vessel_hp = lvl + proficiency_bonus(lvl)
    trait.genie_wrath_active = True

    # Elemental Gift (nivel 6): inicializar uses
    if lvl >= ELEMENTAL_GIFT_LEVEL:
        trait.elemental_gift_uses_max = proficiency_bonus(lvl)
        trait.elemental_gift_uses_current = trait.elemental_gift_uses_max

    # Limited Wish (nivel 14)
    trait.limited_wish_available = lvl >= LIMITED_WISH_LEVEL

    # Hechizos expandidos siempre preparados
    expanded_spells = _build_genie_expanded_spells(genie_kind, lvl)
    trait.bonus_spells = expanded_spells

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("warlock")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, expanded_spells)

    # Resistencia elemental (Elemental Gift, nivel 6)
    if lvl >= ELEMENTAL_GIFT_LEVEL:
        from .....core.enums import DamageType
        resistance = GENIE_KINDS.get(genie_kind, {}).get("resistance", "fire")
        pj.resistances.add(DamageType[resistance.upper()])
        _log_line(None, f"{pj.name} gana Elemental Gift: resistencia a {resistance}")

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["GenieFeatures", "apply_genie", "GENIE_KINDS", "GENIE_BASE_SPELLS", "GENIE_KIND_SPELLS"]
