"""Draconic Bloodline (Linaje Draconiano) - PHB 2024.

Rasgos:
- Nivel 1: Dragon Ancestor (elige tipo dragón → tipo daño, idioma)
- Nivel 1: Draconic Resilience: HP max +1/nivel, CA = 13 + DEX (sin armadura)
- Nivel 6: Elemental Affinity: +mod CHA a daño del tipo dragón, gasta 1 pt → resistencia 1h
- Nivel 14: Dragon Wings: Vuelo 30ft (no armadura media/pesada), gasta 1 pt
- Nivel 18: Draconic Presence: Aura 60ft, frightened/charmed, gasta 5 pts
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes.sorcerer import DRACONIC_FIRE_SPELLS
from .....core.log import log_line as _log_line
from .....core.shared import _proficiency_bonus
from ....traits.base import Trait
from ...common import _de
from ..features import SorcererFeatures, _añadir_hechizos_origen

# Tipos de dragón y sus daños/idiomas (PHB 2024)
DRAGON_ANCESTORS: dict[str, dict] = {
    "black": {"damage": "acid", "language": "draconic", "breath": "line 5ft x 30ft"},
    "blue": {"damage": "lightning", "language": "draconic", "breath": "line 5ft x 30ft"},
    "brass": {"damage": "fire", "language": "draconic", "breath": "line 5ft x 30ft"},
    "bronze": {"damage": "lightning", "language": "draconic", "breath": "line 5ft x 30ft"},
    "copper": {"damage": "acid", "language": "draconic", "breath": "line 5ft x 30ft"},
    "gold": {"damage": "fire", "language": "draconic", "breath": "cone 15ft"},
    "green": {"damage": "poison", "language": "draconic", "breath": "cone 15ft"},
    "red": {"damage": "fire", "language": "draconic", "breath": "cone 15ft"},
    "silver": {"damage": "cold", "language": "draconic", "breath": "cone 15ft"},
    "white": {"damage": "cold", "language": "draconic", "breath": "cone 15ft"},
}

# Hechizos de origen por tipo de daño (usando DRACONIC_FIRE_SPELLS como base para fire)
# Para otros tipos, se mapean hechizos equivalentes
DRACONIC_SPELLS_BY_DAMAGE: dict[str, dict[int, list[str]]] = {
    "fire": DRACONIC_FIRE_SPELLS,
    "acid": {
        1: ["chromatic-orb"],
        3: ["melfs-acid-arrow"],
        5: ["acid-arrow"],  # o spell equivalente
        7: ["vitriolic-sphere"],
        9: ["cloudkill"],
    },
    "cold": {
        1: ["chromatic-orb"],
        3: ["ice-knife"],
        5: ["ice-storm"],
        7: ["cone-of-cold"],
        9: ["cone-of-cold"],  # o freezing sphere
    },
    "lightning": {
        1: ["chromatic-orb"],
        3: ["witch-bolt"],
        5: ["lightning-bolt"],
        7: ["lightning-bolt"],  # o spell equivalente
        9: ["chain-lightning"],
    },
    "poison": {
        1: ["ray-of-sickness"],
        3: ["stinking-cloud"],
        5: ["cloudkill"],
        7: ["contagion"],
        9: ["cloudkill"],  # o insect plague
    },
}


@dataclass
class DraconicFeatures(Trait):
    """Rasgos del Draconic Bloodline."""

    level: int = 3
    # Dragon Ancestor
    dragon_type: str = "red"  # black, blue, brass, bronze, copper, gold, green, red, silver, white
    # Draconic Resilience
    draconic_resilience: bool = True
    # Elemental Affinity (nivel 6)
    elemental_affinity: bool = False
    elemental_affinity_active: bool = False  # resistencia 1h tras gastar 1 pt
    # Dragon Wings (nivel 14)
    dragon_wings: bool = False
    dragon_wings_active: bool = False
    # Draconic Presence (nivel 18)
    draconic_presence: bool = False
    draconic_presence_active: bool = False
    draconic_presence_ends: int = 0

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.elemental_affinity_active = False
        self.dragon_wings_active = False
        self.draconic_presence_active = False
        self.draconic_presence_ends = 0

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Expira Dragon Wings y Draconic Presence."""
        if actor is not self.owner:
            return
        round_num = getattr(ctx, "round", 0)
        if self.dragon_wings_active and round_num >= self.dragon_wings_active:
            self.dragon_wings_active = False
            _log_line(ctx, f"{self.owner.name} aterriza (Dragon Wings termina)")
        if self.draconic_presence_active and round_num >= self.draconic_presence_ends:
            self.draconic_presence_active = False
            _log_line(ctx, f"{self.owner.name} termina Draconic Presence")

    def get_damage_type(self) -> str:
        """Tipo de daño del ancestro draconiano."""
        return DRAGON_ANCESTORS.get(self.dragon_type, {}).get("damage", "fire")

    def get_language(self) -> str:
        """Idioma del ancestro draconiano."""
        return DRAGON_ANCESTORS.get(self.dragon_type, {}).get("language", "draconic")

    # --- Draconic Resilience ---
    # HP max +1/nivel se aplica en apply_draconic
    # CA = 13 + DEX (sin armadura) se aplica en apply_draconic

    # --- Elemental Affinity (nivel 6) ---
    def activate_elemental_affinity(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Gasta 1 pt hechicería → resistencia al tipo de daño 1 hora."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 1:
            return False
        if not self.elemental_affinity:
            return False
        if rasgo.spend_sorcery_points(1):
            self.elemental_affinity_active = True
            _log_line(
                ctx,
                f"{actor.name} activa Elemental Affinity: resistencia a {self.get_damage_type()} 1h",  # noqa: E501
            )
            return True
        return False

    def elemental_affinity_damage_bonus(self, damage_type: str) -> int:
        """+mod CHA a daño del tipo de dragón."""
        if not self.elemental_affinity:
            return 0
        if damage_type == self.get_damage_type():
            rasgo = _de(self.owner, SorcererFeatures)
            if rasgo:
                return rasgo.casting_mod
        return 0

    # --- Dragon Wings (nivel 14) ---
    def activate_dragon_wings(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Gasta 1 pt hechicería → vuelo 30ft 1 ronda (sin armadura media/pesada)."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 1:
            return False
        if not self.dragon_wings:
            return False
        # Verificar armadura (simplificado: asumimos que no lleva media/pesada)
        if rasgo.spend_sorcery_points(1):
            round_num = getattr(ctx, "round", 0)
            self.dragon_wings_active = round_num + 1  # dura 1 ronda
            _log_line(ctx, f"{actor.name} activa Dragon Wings: vuelo 30ft 1 ronda")
            return True
        return False

    # --- Draconic Presence (nivel 18) ---
    def activate_draconic_presence(
        self, actor: Any, ctx: Any, rng: Any, effect: str = "frightened"
    ) -> bool:
        """Gasta 5 pts hechicería → aura 60ft, frightened/charmed 1 min."""
        rasgo = _de(actor, SorcererFeatures)
        if rasgo is None or rasgo.sorcery_points_current < 5:
            return False
        if not self.draconic_presence:
            return False
        if rasgo.spend_sorcery_points(5):
            round_num = getattr(ctx, "round", 0)
            self.draconic_presence_active = True
            self.draconic_presence_ends = round_num + 10  # 1 min = 10 rondas
            _log_line(ctx, f"{actor.name} activa Draconic Presence: aura 60ft {effect} 1 min")
            return True
        return False

    def draconic_presence_save_dc(self) -> int:
        """CD para la salvación de Draconic Presence."""
        rasgo = _de(self.owner, SorcererFeatures)
        if rasgo:
            return 8 + rasgo.casting_mod + _proficiency_bonus(rasgo.level)
        return 0


def _rasgo(actor: Any) -> DraconicFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, DraconicFeatures):
            return trait
    return None


def apply_draconic(
    pj, level=None, rng=None, dragon_type="red", origin_spells=()
) -> DraconicFeatures:
    """Aplica Draconic Bloodline al PJ (requiere nivel >= 3)."""
    from ..features import SorcererFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, SorcererFeatures)
    if rasgo_base is None:
        raise ValueError("Draconic Bloodline requiere SorcererFeatures base.")

    # Validar dragon_type
    if dragon_type not in DRAGON_ANCESTORS:
        raise ValueError(
            f"Tipo de dragón inválido: {dragon_type}. Válidos: {sorted(DRAGON_ANCESTORS)}"
        )

    trait = DraconicFeatures(name="Linaje Draconiano", level=lvl)
    trait.owner = pj
    trait.dragon_type = dragon_type
    trait.draconic_resilience = True
    trait.elemental_affinity = lvl >= 6
    trait.dragon_wings = lvl >= 14
    trait.draconic_presence = lvl >= 18

    # Draconic Resilience: HP max +1/nivel
    pj.max_hp += lvl
    pj.hp += lvl

    # Draconic Resilience: CA = 13 + DEX (sin armadura)
    # Se implementa como feature que el motor consulta
    pj.draconic_ac = True

    # Hechizos de origen siempre preparados
    damage_type = DRAGON_ANCESTORS[dragon_type]["damage"]
    spells_dict = DRACONIC_SPELLS_BY_DAMAGE.get(damage_type, DRACONIC_FIRE_SPELLS)
    origin_spell_list = []
    for spell_level, spells in spells_dict.items():
        if spell_level <= lvl:
            origin_spell_list.extend(spells)
    trait.bonus_spells = list(set(origin_spell_list))  # únicos

    # Añadir al caster como siempre preparados (helper)
    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list

        spell_list = load_class_spell_list("sorcerer")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, trait.bonus_spells)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["DraconicFeatures", "apply_draconic", "DRAGON_ANCESTORS", "DRACONIC_SPELLS_BY_DAMAGE"]
