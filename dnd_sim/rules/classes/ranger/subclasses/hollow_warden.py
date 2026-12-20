"""Hollow Warden (Ranger, Homebrew – Ravenloft/Horror Theme) – Subclase de guardián del vacío.

Nivel 3: Hollow Magic (conjuros extra siempre preparados)
Nivel 3: Warden's Gaze (ventaja Percepción/Investigación, detecta invisibles/etéreos 30 ft)
Nivel 3: Spectral Armor (CA = 13 + DES, resistencia necrótica, puede gastar slot para resistencia fuerza)
Nivel 7: Echoes of the Void (ataque extra hace daño necrótico, teletransporte 15 ft tras atacar)
Nivel 11: Hollow Stride (moverse a través criaturas/objetos, no provoca OA, daño a quien atraviesa)
Nivel 15: Void Warden (aura 10 ft: enemigos desventaja salvaciones, aliados ventaja vs miedo/encanto)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.randomness import pick
from .....model.combatant import Combatant
from .....model.attack import Attack
from .....core.enums import AttackRange, DamageType
from ....conditions import Condition
from ..features import RangerFeatures
from ....traits.base import Trait
from .....core.classes.ranger import proficiency_bonus
from .....model.actions import CombatAction, ActionType
from .....core.abilities import Abilities


#: Conjuros extra del Hollow Warden por nivel (siempre preparados, no cuentan contra límite)
HOLLOW_WARDEN_SPELLS: dict[int, tuple[str, ...]] = {
    3: ("detect_evil_and_good", "protection_from_evil_and_good"),
    5: ("see_invisibility", "silence"),
    9: ("speak_with_dead", "vampiric_touch"),
    13: ("death_ward", "dimension_door"),
    17: ("circle_of_power", "scrying"),
}


@dataclass
class HollowWardenFeatures(Trait):
    """Rasgos del Hollow Warden (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Estado por combate
    _spectral_armor_active: bool = field(default=False, init=False, repr=False)
    _spectral_armor_force: bool = field(default=False, init=False, repr=False)
    _echoes_used: bool = field(default=False, init=False, repr=False)
    _hollow_stride_used: bool = field(default=False, init=False, repr=False)
    _void_warden_active: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._spectral_armor_active = False
        self._spectral_armor_force = False
        self._echoes_used = False
        self._hollow_stride_used = False
        self._void_warden_active = False

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Al empezar el turno del Ranger, resetear flags de uso único por turno."""
        self._echoes_used = False
        self._hollow_stride_used = False

    # ---------------------------------------------------------------------
    # Nivel 3: Hollow Magic
    # ---------------------------------------------------------------------
    def get_extra_spells(self) -> tuple[str, ...]:
        """Devuelve los conjuros extra del Hollow Warden para el nivel actual."""
        spells = []
        for lvl, sp_list in HOLLOW_WARDEN_SPELLS.items():
            if self.level >= lvl:
                spells.extend(sp_list)
        return tuple(spells)

    # ---------------------------------------------------------------------
    # Nivel 3: Warden's Gaze
    # ---------------------------------------------------------------------
    def wardens_gaze_perception_bonus(self) -> int:
        """Ventaja en Percepción e Investigación (implementado como +PB bonificador)."""
        if self.level < 3:
            return 0
        return proficiency_bonus(self.level)

    def wardens_gaze_detect_invisible_range(self) -> int:
        """Detecta criaturas invisibles/etéreas a 30 ft."""
        return 30 if self.level >= 3 else 0

    # ---------------------------------------------------------------------
    # Nivel 3: Spectral Armor
    # ---------------------------------------------------------------------
    def spectral_armor_ac(self) -> int:
        """CA base 13 + DES mientras no lleve armadura pesada."""
        if self.level < 3:
            return 0
        return 13

    def spectral_armor_active(self) -> bool:
        """Indica si la armadura espectral está activa."""
        return self._spectral_armor_active

    def activate_spectral_armor(self, use_force: bool = False) -> None:
        """Activa Spectral Armor. Si use_force=True, gasta slot nivel 1+ para resistencia a fuerza."""
        self._spectral_armor_active = True
        self._spectral_armor_force = use_force

    def deactivate_spectral_armor(self) -> None:
        """Desactiva Spectral Armor."""
        self._spectral_armor_active = False
        self._spectral_armor_force = False

    def spectral_armor_resistances(self) -> list[DamageType]:
        """Resistencias concedidas por Spectral Armor."""
        if not self._spectral_armor_active:
            return []
        res = [DamageType.NECROTIC]
        if self._spectral_armor_force:
            res.append(DamageType.FORCE)
        return res

    # ---------------------------------------------------------------------
    # Nivel 7: Echoes of the Void
    # ---------------------------------------------------------------------
    def echoes_extra_damage(self) -> int:
        """Daño necrótico extra en un ataque por turno: 1d6 + PB."""
        if self.level < 7 or self._echoes_used:
            return 0
        # 1d6 + PB - se resuelve en el hook de ataque
        return 1  # indicador de que aplica

    def echoes_teleport_distance(self) -> int:
        """Distancia de teletransporte tras atacar: 15 ft."""
        return 15 if self.level >= 7 else 0

    def can_echoes(self) -> bool:
        """Verifica si Echoes of the Void puede usarse (una vez por turno)."""
        if self.level < 7:
            return False
        if self._echoes_used:
            return False
        return True

    def on_attack_hit(self, ctx: Any = None, rng: Any = None) -> dict[str, Any] | None:
        """Hook: se llama cuando el Ranger impacta un ataque.
        
        Si Echoes of the Void está disponible, añade daño necrótico y permite teletransporte.
        Devuelve dict con extra_damage y teleport_distance si se activó.
        """
        if not self.can_echoes():
            return None
        self._echoes_used = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Echoes of the Void (+1d6 necrótico, teletransporte 15 ft)")
        return {
            "extra_damage": f"1d6",
            "damage_type": DamageType.NECROTIC,
            "teleport_distance": self.echoes_teleport_distance(),
        }

    # ---------------------------------------------------------------------
    # Nivel 11: Hollow Stride
    # ---------------------------------------------------------------------
    def hollow_stride_can_phase(self) -> bool:
        """Puede moverse a través de criaturas/objetos (no provoca OA)."""
        return self.level >= 11 and not self._hollow_stride_used

    def hollow_stride_damage(self) -> str:
        """Daño a criaturas atravesadas: 2d6 fuerza."""
        return "2d6" if self.level >= 11 else "0"

    def hollow_stride_damage_type(self) -> DamageType:
        return DamageType.FORCE

    def use_hollow_stride(self) -> None:
        """Marca Hollow Stride como usado este turno."""
        self._hollow_stride_used = True

    # ---------------------------------------------------------------------
    # Nivel 15: Void Warden
    # ---------------------------------------------------------------------
    def void_warden_aura_radius(self) -> int:
        """Radio del aura: 10 ft."""
        return 10 if self.level >= 15 else 0

    def void_warden_active(self) -> bool:
        return self._void_warden_active

    def activate_void_warden(self) -> None:
        self._void_warden_active = True

    def deactivate_void_warden(self) -> None:
        self._void_warden_active = False

    def void_warden_enemy_save_disadvantage(self) -> bool:
        """Enemigos en aura tienen desventaja en tiradas de salvación."""
        return self._void_warden_active and self.level >= 15

    def void_warden_ally_advantage_fear_charm(self) -> bool:
        """Aliados en aura tienen ventaja vs miedo/encanto."""
        return self._void_warden_active and self.level >= 15


def _get_hollow_warden_trait(actor: Any) -> HollowWardenFeatures | None:
    """Obtiene el rasgo HollowWardenFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, HollowWardenFeatures):
            return trait
    return None


def apply_hollow_warden(pj: Any, level: int | None = None) -> HollowWardenFeatures:
    """Aplica la subclase Hollow Warden al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = HollowWardenFeatures(
        name="Hollow Warden",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("hollow_warden", apply_hollow_warden)