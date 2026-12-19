"""Horizon Walker (Ranger, Xanathar's Guide to Everything / PHB 2024) – Subclase de caminante planar.

Nivel 3: Horizon Walker Magic (conjuros extra siempre preparados)
Nivel 3: Detect Portal (acción, detecta portales a 1 milla)
Nivel 3: Planar Warrior (bonus action, 1/turno: arma hace daño fuerza + 1d8 fuerza, rango 30 ft si cuerpo a cuerpo)
Nivel 7: Ethereal Step (bonus action, etherealness sin slot 1/descanso largo, termina al final del turno)
Nivel 11: Distant Strike (acción de ataque: teletransporta hasta 10 pies antes de cada ataque, si ataca 2+ criaturas distintas, 1 ataque extra vs tercera)
Nivel 15: Spectral Defense (reacción al ser impactado: resistencia a todo daño hasta inicio de siguiente turno)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.dice import roll_dice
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


#: Conjuros extra del Horizon Walker por nivel (siempre preparados, no cuentan contra límite)
HORIZON_WALKER_SPELLS: dict[int, tuple[str, ...]] = {
    3: ("protection_from_evil_and_good", "misty_step"),
    5: ("blink", "dispel_magic"),
    9: ("banishment", "dimension_door"),
    13: ("teleportation_circle", "tree_stride"),
    17: ("true_seeing", "plane_shift"),
}


@dataclass
class HorizonWalkerFeatures(Trait):
    """Rasgos del Horizon Walker (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Estado por combate
    _planar_warrior_used: bool = field(default=False, init=False, repr=False)
    _ethereal_step_used: bool = field(default=False, init=False, repr=False)
    _distant_strike_attacked: set = field(default_factory=set, init=False, repr=False)
    _distant_strike_extra_used: bool = field(default=False, init=False, repr=False)
    _spectral_defense_used: bool = field(default=False, init=False, repr=False)
    _planar_warrior_active: bool = field(default=False, init=False, repr=False)
    _spectral_defense_active: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._planar_warrior_used = False
        self._ethereal_step_used = False
        self._distant_strike_attacked.clear()
        self._distant_strike_extra_used = False
        self._spectral_defense_used = False
        self._planar_warrior_active = False
        self._spectral_defense_active = False

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Al empezar el turno del Ranger, resetear flags de Planar Warrior y Spectral Defense."""
        self._planar_warrior_used = False
        self._planar_warrior_active = False
        self._spectral_defense_used = False
        self._spectral_defense_active = False
        self._distant_strike_attacked.clear()
        self._distant_strike_extra_used = False

    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Al final del turno, Ethereal Step termina."""
        if actor is not self.owner:
            return
        # Ethereal Step termina al final del turno en que se usó
        if self._ethereal_step_used:
            # La condición de ethereal se quita en el motor
            pass

    # ---------------------------------------------------------------------
    # Nivel 3: Horizon Walker Magic
    # ---------------------------------------------------------------------
    def get_extra_spells(self) -> tuple[str, ...]:
        """Devuelve los conjuros extra del Horizon Walker para el nivel actual."""
        spells = []
        for lvl, sp_list in HORIZON_WALKER_SPELLS.items():
            if self.level >= lvl:
                spells.extend(sp_list)
        return tuple(spells)

    # ---------------------------------------------------------------------
    # Nivel 3: Detect Portal
    # ---------------------------------------------------------------------
    def can_detect_portal(self) -> bool:
        """Nivel 3: puede usar Detect Portal (acción)."""
        return self.level >= 3

    def detect_portal(self, ctx: Any = None) -> bool:
        """Detecta portales a 1 milla. En simulación: solo log."""
        if not self.can_detect_portal():
            return False
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Detect Portal (detecta portales a 1 milla)")
        return True

    # ---------------------------------------------------------------------
    # Nivel 3: Planar Warrior
    # ---------------------------------------------------------------------
    def can_planar_warrior(self) -> bool:
        """Verifica si Planar Warrior puede usarse (bonus action, 1/turno)."""
        return self.level >= 3 and not self._planar_warrior_used

    def activate_planar_warrior(self, ctx: Any = None) -> bool:
        """Activa Planar Warrior: el próximo ataque con arma hace daño fuerza + 1d8 fuerza.
        
        Si el arma es de cuerpo a cuerpo, su rango se vuelve 30 ft.
        """
        if not self.can_planar_warrior():
            return False
        self._planar_warrior_used = True
        self._planar_warrior_active = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Planar Warrior (próximo ataque: fuerza + 1d8 fuerza, rango 30 ft)")
        return True

    def apply_planar_warrior(self, attack: Attack, target: Combatant, ctx: Any) -> None:
        """Aplica el daño extra de Planar Warrior al ataque."""
        if not self._planar_warrior_active:
            return
        
        # El daño extra es 1d8 fuerza
        extra = roll_dice("1d8", ctx.rng if ctx else None)
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → Planar Warrior: +{extra} fuerza a {target.name}")
        
        # Añadir como daño extra al ataque
        attack.extra_damage = getattr(attack, "extra_damage", []) + [
            (extra, DamageType.FORCE, False)
        ]
        
        # El daño del arma se convierte en fuerza (se maneja en el motor de combate)
        # Para simplificar: marcamos que el ataque hace daño fuerza
        attack.damage_type = DamageType.FORCE
        
        # Resetear para que solo afecte a un ataque
        self._planar_warrior_active = False

    def planar_warrior_range_bonus(self, attack: Attack) -> int:
        """Si el arma es cuerpo a cuerpo, devuelve 30 ft de rango extra."""
        if self._planar_warrior_active and attack.range_type == AttackRange.MELEE:
            return 30
        return 0

    def pre_resolve_attack_range(self, attacker: Any, atk: Any, *, ctx: Any, rng: Any) -> None:
        """Hook: se llama antes de resolver el rango del ataque.
        
        Si Planar Warrior está activo y el arma es de cuerpo a cuerpo,
        cambia el rango a RANGED (30 ft) para este ataque.
        """
        if self._planar_warrior_active and atk.range_type == AttackRange.MELEE:
            atk.range_type = AttackRange.RANGED

    # ---------------------------------------------------------------------
    # Nivel 7: Ethereal Step
    # ---------------------------------------------------------------------
    def can_ethereal_step(self) -> bool:
        """Nivel 7: puede usar Ethereal Step (bonus action, 1/descanso largo)."""
        return self.level >= 7 and not self._ethereal_step_used

    def use_ethereal_step(self, ctx: Any = None) -> bool:
        """Usa Ethereal Step: etherealness sin slot, termina al final del turno."""
        if not self.can_ethereal_step():
            return False
        self._ethereal_step_used = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Ethereal Step (etherealness hasta final de turno)")
        # El motor de combate debería aplicar la condición ETHEREAL
        # Aquí solo marcamos que se usó
        return True

    def ethereal_step_ends(self) -> bool:
        """Ethereal Step termina al final del turno actual."""
        return self._ethereal_step_used

    # ---------------------------------------------------------------------
    # Nivel 11: Distant Strike
    # ---------------------------------------------------------------------
    def can_distant_strike(self) -> bool:
        """Nivel 11: tiene Distant Strike."""
        return self.level >= 11

    def distant_strike_teleport_distance(self) -> int:
        """Distancia de teletransporte antes de cada ataque: 10 pies."""
        return 10 if self.can_distant_strike() else 0

    def on_distant_strike_attack(self, target: Combatant, ctx: Any = None) -> None:
        """Hook: se llama cuando el Ranger ataca con Distant Strike.
        
        Registra el objetivo atacado para determinar si califica para el ataque extra.
        """
        if not self.can_distant_strike():
            return
        # Usar id del combatiente para rastrear criaturas distintas
        target_id = id(target)
        self._distant_strike_attacked.add(target_id)

    def can_distant_strike_extra_attack(self) -> bool:
        """Verifica si puede hacer el ataque extra de Distant Strike.
        
        Condición: ha atacado a 2+ criaturas distintas este turno con Distant Strike,
        y no ha usado el ataque extra aún.
        """
        if not self.can_distant_strike():
            return False
        if self._distant_strike_extra_used:
            return False
        return len(self._distant_strike_attacked) >= 2

    def use_distant_strike_extra_attack(self, ctx: Any = None) -> bool:
        """Marca el ataque extra de Distant Strike como usado."""
        if not self.can_distant_strike_extra_attack():
            return False
        self._distant_strike_extra_used = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Distant Strike: ataque extra vs tercera criatura")
        return True

    # ---------------------------------------------------------------------
    # Nivel 15: Spectral Defense
    # ---------------------------------------------------------------------
    def can_spectral_defense(self) -> bool:
        """Verifica si Spectral Defense puede usarse (reacción, 1/turno)."""
        return self.level >= 15 and not self._spectral_defense_used

    def use_spectral_defense(self, ctx: Any = None) -> bool:
        """Usa Spectral Defense: resistencia a todo daño hasta inicio del siguiente turno."""
        if not self.can_spectral_defense():
            return False
        self._spectral_defense_used = True
        self._spectral_defense_active = True
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Spectral Defense (resistencia a todo daño)")
        return True

    def spectral_defense_active(self) -> bool:
        """Indica si Spectral Defense está activo (resistencia a todo daño)."""
        return self._spectral_defense_active

    def on_attacked(self, attacker: Combatant, ctx: Any = None, rng: Any = None) -> bool:
        """Hook: se llama cuando el Ranger es atacado.
        
        Decide aleatoriamente si usar Spectral Defense (pick uniforme).
        Devuelve True si se usó Spectral Defense.
        """
        if not self.can_spectral_defense():
            return False
        # Decidir con pick uniforme si usar la reacción
        if not pick(rng, [True, False]):
            return False
        return self.use_spectral_defense(ctx)


def _get_horizon_walker_trait(actor: Any) -> HorizonWalkerFeatures | None:
    """Obtiene el rasgo HorizonWalkerFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, HorizonWalkerFeatures):
            return trait
    return None


class PlanarWarriorAction(CombatAction):
    """Planar Warrior (Bonus Action): próximo ataque hace daño fuerza + 1d8 fuerza."""

    def __init__(self) -> None:
        self.name = "Planar Warrior"
        self.action_type = ActionType.BONUS_ACTION

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = kwargs.get("context") or kwargs.get("ctx")
        if ctx is None:
            for arg in args:
                if hasattr(arg, "actor") and hasattr(arg, "rng"):
                    ctx = arg
                    break
        if ctx is None:
            return False
        actor = getattr(ctx, "actor", None)
        if actor is None:
            return False
        trait = _get_horizon_walker_trait(actor)
        return trait is not None and trait.can_planar_warrior()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_horizon_walker_trait(actor)
        if trait is None:
            return
        trait.activate_planar_warrior(context)


class EtherealStepAction(CombatAction):
    """Ethereal Step (Bonus Action): etherealness sin slot hasta final de turno."""

    def __init__(self) -> None:
        self.name = "Ethereal Step"
        self.action_type = ActionType.BONUS_ACTION

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = kwargs.get("context") or kwargs.get("ctx")
        if ctx is None:
            for arg in args:
                if hasattr(arg, "actor") and hasattr(arg, "rng"):
                    ctx = arg
                    break
        if ctx is None:
            return False
        actor = getattr(ctx, "actor", None)
        if actor is None:
            return False
        trait = _get_horizon_walker_trait(actor)
        return trait is not None and trait.can_ethereal_step()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_horizon_walker_trait(actor)
        if trait is None:
            return
        trait.use_ethereal_step(context)


class DetectPortalAction(CombatAction):
    """Detect Portal (Acción): detecta portales a 1 milla."""

    def __init__(self) -> None:
        self.name = "Detect Portal"
        self.action_type = ActionType.ACTION

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = kwargs.get("context") or kwargs.get("ctx")
        if ctx is None:
            for arg in args:
                if hasattr(arg, "actor") and hasattr(arg, "rng"):
                    ctx = arg
                    break
        if ctx is None:
            return False
        actor = getattr(ctx, "actor", None)
        if actor is None:
            return False
        trait = _get_horizon_walker_trait(actor)
        return trait is not None and trait.can_detect_portal()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_horizon_walker_trait(actor)
        if trait is None:
            return
        trait.detect_portal(context)


def apply_horizon_walker(pj: Any, level: int | None = None) -> HorizonWalkerFeatures:
    """Aplica la subclase Horizon Walker al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = HorizonWalkerFeatures(
        name="Horizon Walker",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Añadir acciones de combate
    # Nivel 3: Detect Portal (Action), Planar Warrior (Bonus Action)
    pj.actions = list(getattr(pj, "actions", []) or []) + [DetectPortalAction(), PlanarWarriorAction()]

    # Nivel 7: Ethereal Step (Bonus Action)
    if lvl >= 7:
        pj.actions = list(pj.actions) + [EtherealStepAction()]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("horizon_walker", apply_horizon_walker)