"""Swarmkeeper (Ranger, Tasha's Cauldron of Everything / PHB 2024) – Subclase de enjambre.

Nivel 3: Swarmkeeper Magic (conjuros extra siempre preparados)
Nivel 3: Gathered Swarm (1/turno al impactar: mover objetivo 15 ft, moverse 5 ft sin provocar, o 1d6 fuerza)
Nivel 3: Writhing Tide (concentración, 1 min: velocidad de vuelo 10 ft, puede flotar)
Nivel 7: Swarmkeeper's Defense (reacción al ser golpeado: atacante salvación Des o 1d6 fuerza + empuje 15 ft;
  O reacción al fallar salvación: repetir con ventaja)
Nivel 11: Writhing Tide mejorado (velocidad de vuelo 30 ft, puede flotar, mueve a través de espacios)
Nivel 15: Swarmkeeper's Counter (reacción al recibir daño: teletransportarse 30 ft + atacante salvación Des o 2d6 fuerza)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.dice import roll_dice
from .....core.randomness import pick
from .....model.combatant import Combatant
from .....model.attack import Attack
from .....core.enums import DamageType
from ....conditions import Condition
from ..features import RangerFeatures
from ....traits.base import Trait
from .....core.classes.ranger import proficiency_bonus
from .....model.actions import CombatAction, ActionType
from .....core.abilities import Abilities


#: Conjuros extra del Swarmkeeper por nivel (siempre preparados, no cuentan contra límite)
SWARMKEEPER_SPELLS: dict[int, tuple[str, ...]] = {
    3: ("faerie_fire", "mage_hand"),
    5: ("cloud_of_daggers", "web"),
    9: ("gaseous_form", "wind_wall"),
    13: ("arcane_eye", "confusion"),
    17: ("insect_plague", "scrying"),
}


@dataclass
class SwarmkeeperFeatures(Trait):
    """Rasgos del Swarmkeeper (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Estado por combate
    _gathered_swarm_used: bool = field(default=False, init=False, repr=False)
    _writhing_tide_active: bool = field(default=False, init=False, repr=False)
    _swarmkeeper_defense_used: bool = field(default=False, init=False, repr=False)
    _swarmkeeper_counter_used: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._gathered_swarm_used = False
        self._swarmkeeper_defense_used = False
        self._swarmkeeper_counter_used = False
        # Terminar Writhing Tide quita el vuelo y resetea el flag
        self.end_writhing_tide()

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Al empezar el turno, resetear flags de uso por turno."""
        self._gathered_swarm_used = False
        self._swarmkeeper_defense_used = False
        self._swarmkeeper_counter_used = False

    # ---------------------------------------------------------------------
    # Nivel 3: Swarmkeeper Magic
    # ---------------------------------------------------------------------
    def get_extra_spells(self) -> tuple[str, ...]:
        """Devuelve los conjuros extra del Swarmkeeper para el nivel actual."""
        spells = []
        for lvl, sp_list in SWARMKEEPER_SPELLS.items():
            if self.level >= lvl:
                spells.extend(sp_list)
        return tuple(spells)

    # ---------------------------------------------------------------------
    # Nivel 3: Gathered Swarm
    # ---------------------------------------------------------------------
    def can_gathered_swarm(self) -> bool:
        """Verifica si Gathered Swarm puede usarse (1/turno al impactar)."""
        if self.level < 3:
            return False
        if self._gathered_swarm_used:
            return False
        return True

    def gathered_swarm_damage(self) -> str:
        """Daño de fuerza de Gathered Swarm: 1d6."""
        return "1d6"

    def apply_gathered_swarm(self, target: Combatant, option: str, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica el efecto de Gathered Swarm.
        
        Opciones:
        - "push": mover objetivo 15 ft (simplificado: log)
        - "move": moverse 5 ft sin provocar (simplificado: log)
        - "damage": 1d6 fuerza al objetivo
        
        Devuelve True si se aplicó.
        """
        if not self.can_gathered_swarm():
            return False
        
        self._gathered_swarm_used = True
        
        if option == "damage":
            dmg = roll_dice(self.gathered_swarm_damage(), rng)
            from ....damage import inflict_damage
            inflict_damage(target, dmg, DamageType.FORCE, source=self.owner, ctx=ctx, magical=True)
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Gathered Swarm: {target.name} recibe {dmg} fuerza")
        elif option == "push":
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Gathered Swarm: {target.name} empujado 15 ft")
        elif option == "move":
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Gathered Swarm: {self.owner.name} se mueve 5 ft sin provocar")
        
        return True

    def on_weapon_hit(self, target: Combatant, ctx: Any = None, rng: Any = None) -> None:
        """Hook: se llama cuando el Ranger impacta con un ataque con arma.
        
        Elige aleatoriamente una opción de Gathered Swarm (pick uniforme entre opciones válidas).
        """
        if not self.can_gathered_swarm():
            return
        
        # Elegir opción: push, move, o damage
        options = ["push", "move", "damage"]
        # Si no hay enemigos vivos además del objetivo, push es menos útil
        if not (hasattr(self.owner, "enemies_alive") and self.owner.enemies_alive):
            options = ["move", "damage"]
        
        choice = pick(rng, options)
        self.apply_gathered_swarm(target, choice, ctx, rng)

    # ---------------------------------------------------------------------
    # Nivel 3: Writhing Tide
    # ---------------------------------------------------------------------
    def writhing_tide_fly_speed(self) -> int:
        """Velocidad de vuelo de Writhing Tide: 10 ft (nivel 3-10), 30 ft (nivel 11+)."""
        if self.level < 3:
            return 0
        if self.level >= 11:
            return 30
        return 10

    def can_activate_writhing_tide(self) -> bool:
        """Verifica si puede activar Writhing Tide (bonus action, concentración, 1 min)."""
        if self.level < 3:
            return False
        if self._writhing_tide_active:
            return False
        return True

    def activate_writhing_tide(self, ctx: Any = None) -> bool:
        """Activa Writhing Tide: gana velocidad de vuelo, puede flotar.
        
        Devuelve True si se activó.
        """
        if not self.can_activate_writhing_tide():
            return False
        
        self._writhing_tide_active = True
        
        # Aplicar velocidad de vuelo al Ranger
        if self.owner:
            self.owner.fly_speed = self.writhing_tide_fly_speed()
            self.owner.can_hover = True
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} activa Writhing Tide (vuelo {self.writhing_tide_fly_speed()} ft, flotar)")
        
        return True

    def end_writhing_tide(self) -> None:
        """Termina Writhing Tide (fin de concentración)."""
        if self._writhing_tide_active:
            self._writhing_tide_active = False
            if self.owner:
                self.owner.fly_speed = 0
                self.owner.can_hover = False

    def writhing_tide_can_move_through_spaces(self) -> bool:
        """Nivel 11+: puede moverse a través de espacios de otras criaturas."""
        return self.level >= 11 and self._writhing_tide_active

    def on_concentration_lost(self) -> None:
        """Hook: se pierde la concentración (termina Writhing Tide)."""
        self.end_writhing_tide()

    # ---------------------------------------------------------------------
    # Nivel 7: Swarmkeeper's Defense
    # ---------------------------------------------------------------------
    def can_swarmkeeper_defense_when_hit(self) -> bool:
        """Verifica si puede usar Swarmkeeper's Defense al ser golpeado (reacción, 1/turno)."""
        if self.level < 7:
            return False
        if self._swarmkeeper_defense_used:
            return False
        return True

    def swarmkeeper_defense_dc(self) -> int:
        """CD de Destreza para Swarmkeeper's Defense: 8 + PB + mod SAB."""
        if self.level < 7 or not self.owner:
            return 0
        pb = proficiency_bonus(self.level)
        wis_mod = self.owner.abilities.mod("wis")
        return 8 + pb + wis_mod

    def use_swarmkeeper_defense_when_hit(self, attacker: Combatant, ctx: Any = None, rng: Any = None) -> bool:
        """Usa Swarmkeeper's Defense al ser golpeado: atacante hace salvación Des o 1d6 fuerza + empuje 15 ft.
        
        Devuelve True si se usó la reacción.
        """
        if not self.can_swarmkeeper_defense_when_hit():
            return False
        
        self._swarmkeeper_defense_used = True
        
        dc = self.swarmkeeper_defense_dc()
        
        from ....saves import saving_throw
        success = saving_throw(attacker, "dex", dc, rng, ctx=ctx, magical=True)
        
        if not success:
            dmg = roll_dice("1d6", rng)
            from ....damage import inflict_damage
            inflict_damage(attacker, dmg, DamageType.FORCE, source=self.owner, ctx=ctx, magical=True)
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Swarmkeeper's Defense: {attacker.name} falla CD {dc} Des, recibe {dmg} fuerza y es empujado 15 ft")
        else:
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Swarmkeeper's Defense: {attacker.name} supera CD {dc} Des")
        
        return True

    def can_swarmkeeper_defense_reroll_save(self) -> bool:
        """Verifica si puede usar Swarmkeeper's Defense para repetir salvación fallida (reacción, 1/turno)."""
        if self.level < 7:
            return False
        if self._swarmkeeper_defense_used:
            return False
        return True

    def use_swarmkeeper_defense_reroll_save(self, ctx: Any = None) -> bool:
        """Usa Swarmkeeper's Defense para repetir una salvación fallida con ventaja.
        
        Devuelve True si se usó la reacción.
        """
        if not self.can_swarmkeeper_defense_reroll_save():
            return False
        
        self._swarmkeeper_defense_used = True
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Swarmkeeper's Defense (repite salvación con ventaja)")
        
        return True

    def on_failed_save(self, ctx: Any = None, rng: Any = None) -> bool:
        """Hook: se llama cuando el Ranger falla una salvación.
        
        Puede usar Swarmkeeper's Defense para repetir con ventaja.
        Decide aleatoriamente (pick uniforme).
        """
        if not self.can_swarmkeeper_defense_reroll_save():
            return False
        
        # Decidir con pick uniforme si usar la reacción
        if not pick(rng, [True, False]):
            return False
        
        return self.use_swarmkeeper_defense_reroll_save(ctx)

    # ---------------------------------------------------------------------
    # Nivel 15: Swarmkeeper's Counter
    # ---------------------------------------------------------------------
    def can_swarmkeeper_counter(self) -> bool:
        """Verifica si puede usar Swarmkeeper's Counter (reacción al recibir daño, 1/turno)."""
        if self.level < 15:
            return False
        if self._swarmkeeper_counter_used:
            return False
        return True

    def swarmkeeper_counter_dc(self) -> int:
        """CD de Destreza para Swarmkeeper's Counter: 8 + PB + mod SAB."""
        if self.level < 15 or not self.owner:
            return 0
        pb = proficiency_bonus(self.level)
        wis_mod = self.owner.abilities.mod("wis")
        return 8 + pb + wis_mod

    def use_swarmkeeper_counter(self, attacker: Combatant, ctx: Any = None, rng: Any = None) -> bool:
        """Usa Swarmkeeper's Counter: teletransportarse hasta 30 ft + atacante salvación Des o 2d6 fuerza.
        
        Devuelve True si se usó la reacción.
        """
        if not self.can_swarmkeeper_counter():
            return False
        
        self._swarmkeeper_counter_used = True
        
        dc = self.swarmkeeper_counter_dc()
        
        from ....saves import saving_throw
        success = saving_throw(attacker, "dex", dc, rng, ctx=ctx, magical=True)
        
        if not success:
            dmg = roll_dice("2d6", rng)
            from ....damage import inflict_damage
            inflict_damage(attacker, dmg, DamageType.FORCE, source=self.owner, ctx=ctx, magical=True)
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Swarmkeeper's Counter: {self.owner.name} se teletransporta 30 ft, {attacker.name} falla CD {dc} Des, recibe {dmg} fuerza")
        else:
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Swarmkeeper's Counter: {self.owner.name} se teletransporta 30 ft, {attacker.name} supera CD {dc} Des")
        
        return True

    def on_take_damage(self, attacker: Combatant, damage: int, ctx: Any = None, rng: Any = None) -> bool:
        """Hook: se llama cuando el Ranger recibe daño.
        
        Puede usar Swarmkeeper's Counter.
        Decide aleatoriamente (pick uniforme).
        """
        if not self.can_swarmkeeper_counter():
            return False
        
        # Decidir con pick uniforme si usar la reacción
        if not pick(rng, [True, False]):
            return False
        
        return self.use_swarmkeeper_counter(attacker, ctx, rng)


def _get_swarmkeeper_trait(actor: Any) -> SwarmkeeperFeatures | None:
    """Obtiene el rasgo SwarmkeeperFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, SwarmkeeperFeatures):
            return trait
    return None


class WrithingTideAction(CombatAction):
    """Writhing Tide (Bonus Action): activar velocidad de vuelo y flotar (concentración)."""

    def __init__(self) -> None:
        self.name = "Writhing Tide"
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
        trait = _get_swarmkeeper_trait(actor)
        return trait is not None and trait.can_activate_writhing_tide()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_swarmkeeper_trait(actor)
        if trait is None:
            return
        trait.activate_writhing_tide(context)


class SwarmkeepersDefenseAction(CombatAction):
    """Swarmkeeper's Defense (Reaction): al ser golpeado, forzar salvación Des al atacante (1d6 fuerza + empuje 15 ft)."""

    def __init__(self) -> None:
        self.name = "Swarmkeeper's Defense"
        self.action_type = ActionType.REACTION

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
        trait = _get_swarmkeeper_trait(actor)
        return trait is not None and trait.can_swarmkeeper_defense_when_hit()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_swarmkeeper_trait(actor)
        if trait is None:
            return
        attacker = getattr(context, "attacker", None)
        if attacker:
            trait.use_swarmkeeper_defense_when_hit(attacker, context)


class SwarmkeepersCounterAction(CombatAction):
    """Swarmkeeper's Counter (Reaction): al recibir daño, teletransportarse 30 ft + atacante salvación Des o 2d6 fuerza."""

    def __init__(self) -> None:
        self.name = "Swarmkeeper's Counter"
        self.action_type = ActionType.REACTION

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
        trait = _get_swarmkeeper_trait(actor)
        return trait is not None and trait.can_swarmkeeper_counter()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_swarmkeeper_trait(actor)
        if trait is None:
            return
        attacker = getattr(context, "attacker", None)
        if attacker:
            trait.use_swarmkeeper_counter(attacker, context)


def apply_swarmkeeper(pj: Any, level: int | None = None) -> SwarmkeeperFeatures:
    """Aplica la subclase Swarmkeeper al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = SwarmkeeperFeatures(
        name="Swarmkeeper",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Registrar acciones de combate
    if lvl >= 3:
        pj.actions = list(getattr(pj, "actions", []) or []) + [WrithingTideAction()]
    if lvl >= 7:
        pj.actions = list(pj.actions) + [SwarmkeepersDefenseAction()]
    if lvl >= 15:
        pj.actions = list(pj.actions) + [SwarmkeepersCounterAction()]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("swarmkeeper", apply_swarmkeeper)