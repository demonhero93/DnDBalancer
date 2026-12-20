"""Monster Slayer (PHB 2024) – Ranger Subclass: cazador de monstruos sobrenaturales.

Nivel 3: Monster Slayer Magic (conjuros extra siempre preparados)
Nivel 3: Hunter's Sense (bonus action: conocer inmunidades/resistencias/vulnerabilidades, PB/descanso)
Nivel 3: Slayer's Prey (bonus action: marcar criatura, +1d6 daño 1/turno, PB/descanso)
Nivel 7: Supernatural Defense (reacción: añadir 1d6 a salvación/prueba fallida, PB/descanso)
Nivel 11: Magic-User's Nemesis (reacción: forzar salvación Sab a lanzador que te objetivo, fallo = conjuro falla)
Nivel 15: Slayer's Counter (reacción: al hacer salvación por presa, atacar a la presa; éxito = salvación automática)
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


#: Conjuros extra del Monster Slayer por nivel (siempre preparados, no cuentan contra límite)
MONSTER_SLAYER_SPELLS: dict[int, tuple[str, ...]] = {
    3: ("protection_from_evil_and_good", "zone_of_truth"),
    5: ("magic_circle", "dispel_magic"),
    9: ("banishment", "guardian_of_faith"),
    13: ("hold_monster", "scrying"),
    17: ("true_seeing", "plane_shift"),
}


@dataclass
class MonsterSlayerFeatures(Trait):
    """Rasgos del Monster Slayer (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Estado por combate
    _hunters_sense_uses: int = field(default=0, init=False, repr=False)
    _hunters_sense_max: int = field(default=0, init=False, repr=False)
    _slayers_prey_target: Combatant | None = field(default=None, init=False, repr=False)
    _slayers_prey_uses: int = field(default=0, init=False, repr=False)
    _slayers_prey_max: int = field(default=0, init=False, repr=False)
    _slayers_prey_damage_done: bool = field(default=False, init=False, repr=False)
    _supernatural_defense_uses: int = field(default=0, init=False, repr=False)
    _supernatural_defense_max: int = field(default=0, init=False, repr=False)
    _magic_users_nemesis_used: bool = field(default=False, init=False, repr=False)
    _slayers_counter_used: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._hunters_sense_uses = 0
        self._slayers_prey_target = None
        self._slayers_prey_uses = 0
        self._slayers_prey_damage_done = False
        self._supernatural_defense_uses = 0
        self._magic_users_nemesis_used = False
        self._slayers_counter_used = False

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Al empezar el turno, resetear flags de uso por turno."""
        self._slayers_prey_damage_done = False
        self._magic_users_nemesis_used = False
        self._slayers_counter_used = False

    # ---------------------------------------------------------------------
    # Nivel 3: Monster Slayer Magic
    # ---------------------------------------------------------------------
    def get_extra_spells(self) -> tuple[str, ...]:
        """Devuelve los conjuros extra del Monster Slayer para el nivel actual."""
        spells = []
        for lvl, sp_list in MONSTER_SLAYER_SPELLS.items():
            if self.level >= lvl:
                spells.extend(sp_list)
        return tuple(spells)

    # ---------------------------------------------------------------------
    # Nivel 3: Hunter's Sense
    # ---------------------------------------------------------------------
    def can_use_hunters_sense(self) -> bool:
        """Verifica si Hunter's Sense está disponible (bonus action, PB/descanso)."""
        if self.level < 3:
            return False
        if self._hunters_sense_max == 0:
            pb = getattr(self.owner, "proficiency", 0) or 0
            self._hunters_sense_max = max(1, pb)
        return self._hunters_sense_uses < self._hunters_sense_max

    def use_hunters_sense(self, target: Combatant, ctx: Any = None) -> dict[str, Any] | None:
        """Usa Hunter's Sense: revela inmunidades, resistencias y vulnerabilidades del objetivo.
        
        Devuelve un dict con la información o None si no se puede usar.
        """
        if not self.can_use_hunters_sense():
            return None
        
        self._hunters_sense_uses += 1
        
        # Obtener información del objetivo
        immunities = getattr(target, "damage_immunities", []) or []
        resistances = getattr(target, "damage_resistances", []) or []
        vulnerabilities = getattr(target, "damage_vulnerabilities", []) or []
        
        info = {
            "immunities": immunities,
            "resistances": resistances,
            "vulnerabilities": vulnerabilities,
        }
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Hunter's Sense en {target.name}: "
                           f"Inm={immunities}, Res={resistances}, Vuln={vulnerabilities}")
        
        return info

    # ---------------------------------------------------------------------
    # Nivel 3: Slayer's Prey
    # ---------------------------------------------------------------------
    def can_mark_slayers_prey(self) -> bool:
        """Verifica si Slayer's Prey está disponible (bonus action, PB/descanso)."""
        if self.level < 3:
            return False
        if self._slayers_prey_max == 0:
            pb = getattr(self.owner, "proficiency", 0) or 0
            self._slayers_prey_max = max(1, pb)
        return self._slayers_prey_uses < self._slayers_prey_max and self._slayers_prey_target is None

    def mark_slayers_prey(self, target: Combatant, ctx: Any = None) -> bool:
        """Marca al objetivo como Slayer's Prey. Una vez por turno, +1d6 daño.
        
        Devuelve True si se marcó correctamente.
        """
        if not self.can_mark_slayers_prey():
            return False
        
        self._slayers_prey_target = target
        self._slayers_prey_uses += 1
        self._slayers_prey_damage_done = False
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"{self.owner.name} marca a {target.name} como Slayer's Prey (+1d6 daño 1/turno)")
        
        return True

    def apply_slayers_prey_damage(self, attack: Attack, target: Combatant, ctx: Any) -> None:
        """Aplica el daño extra de Slayer's Prey si el objetivo es la presa marcada."""
        if self.level < 3 or self._slayers_prey_target is None:
            return
        if target is not self._slayers_prey_target:
            return
        if self._slayers_prey_damage_done:
            return
        
        extra = roll_dice("1d6", ctx.rng if ctx else None)
        attack.extra_damage = getattr(attack, "extra_damage", []) + [
            (extra, DamageType.FORCE, False)
        ]
        self._slayers_prey_damage_done = True
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → Slayer's Prey: +{extra} fuerza")

    def on_target_death(self, target: Combatant) -> None:
        """Si muere el objetivo de Slayer's Prey, liberar la marca."""
        if target is self._slayers_prey_target:
            self._slayers_prey_target = None
            self._slayers_prey_damage_done = False

    def get_slayers_prey_target(self) -> Combatant | None:
        """Devuelve el objetivo actual de Slayer's Prey."""
        return self._slayers_prey_target

    # ---------------------------------------------------------------------
    # Nivel 7: Supernatural Defense
    # ---------------------------------------------------------------------
    def can_use_supernatural_defense(self) -> bool:
        """Verifica si Supernatural Defense está disponible (reacción, PB/descanso)."""
        if self.level < 7:
            return False
        if self._supernatural_defense_max == 0:
            pb = getattr(self.owner, "proficiency", 0) or 0
            self._supernatural_defense_max = max(1, pb)
        return self._supernatural_defense_uses < self._supernatural_defense_max

    def use_supernatural_defense(self, ctx: Any = None) -> int:
        """Usa Supernatural Defense: añade 1d6 a una tirada de salvación o prueba de característica fallida.
        
        Devuelve el valor del d6 tirado (0 si no se pudo usar).
        """
        if not self.can_use_supernatural_defense():
            return 0
        
        self._supernatural_defense_uses += 1
        bonus = roll_dice("1d6", ctx.rng if ctx else None)
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Supernatural Defense (+{bonus} a la tirada)")
        
        return bonus

    # ---------------------------------------------------------------------
    # Nivel 11: Magic-User's Nemesis
    # ---------------------------------------------------------------------
    def can_use_magic_users_nemesis(self) -> bool:
        """Verifica si Magic-User's Nemesis está disponible (reacción, 1/turno)."""
        if self.level < 11:
            return False
        return not self._magic_users_nemesis_used

    def magic_users_nemesis_dc(self) -> int:
        """CD de Sabiduría para Magic-User's Nemesis: 8 + PB + mod SAB."""
        if self.level < 11:
            return 0
        pb = proficiency_bonus(self.level)
        wis_mod = getattr(self.owner, "abilities", None)
        if wis_mod:
            wis_mod = (wis_mod.wis - 10) // 2
        else:
            wis_mod = 0
        return 8 + pb + wis_mod

    def use_magic_users_nemesis(self, ctx: Any = None) -> bool:
        """Usa Magic-User's Nemesis: fuerza salvación de Sabiduría al lanzador.
        
        Devuelve True si se usó la reacción.
        """
        if not self.can_use_magic_users_nemesis():
            return False
        
        self._magic_users_nemesis_used = True
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Magic-User's Nemesis (CD {self.magic_users_nemesis_dc()})")
        
        return True

    # ---------------------------------------------------------------------
    # Nivel 15: Slayer's Counter
    # ---------------------------------------------------------------------
    def can_use_slayers_counter(self) -> bool:
        """Verifica si Slayer's Counter está disponible (reacción, 1/turno)."""
        if self.level < 15:
            return False
        if self._slayers_counter_used:
            return False
        # Requiere que haya una presa marcada viva
        return self._slayers_prey_target is not None and self._slayers_prey_target.alive

    def use_slayers_counter(self, attacker: Combatant, ctx: Any = None) -> bool:
        """Usa Slayer's Counter: cuando la presa te fuerza una salvación, atacas a la presa.
        
        Si el ataque impacta, la salvación tiene éxito automáticamente.
        Devuelve True si se usó la reacción.
        """
        if not self.can_use_slayers_counter():
            return False
        
        self._slayers_counter_used = True
        prey = self._slayers_prey_target
        
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.owner.name} usa Slayer's Counter contra {prey.name}!")
        
        # El motor de combate manejará el ataque y el resultado de la salvación
        return True


def _get_monster_slayer_trait(actor: Any) -> MonsterSlayerFeatures | None:
    """Obtiene el rasgo MonsterSlayerFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, MonsterSlayerFeatures):
            return trait
    return None


class HuntersSenseAction(CombatAction):
    """Hunter's Sense (Bonus Action): revelar inmunidades/resistencias/vulnerabilidades."""

    def __init__(self) -> None:
        self.name = "Hunter's Sense"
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
        trait = _get_monster_slayer_trait(actor)
        return trait is not None and trait.can_use_hunters_sense()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_monster_slayer_trait(actor)
        if trait is None:
            return
        
        # En la simulación, elegimos un objetivo aleatorio entre los enemigos
        target = getattr(context, "target", None)
        if target is None:
            # Buscar un enemigo
            for c in getattr(context, "all_combatants", lambda: [])():
                if c.alive and c.combatant_type != actor.combatant_type:
                    target = c
                    break
        
        if target:
            trait.use_hunters_sense(target, context)


class SlayersPreyAction(CombatAction):
    """Slayer's Prey (Bonus Action): marcar criatura para daño extra."""

    def __init__(self) -> None:
        self.name = "Slayer's Prey"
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
        trait = _get_monster_slayer_trait(actor)
        return trait is not None and trait.can_mark_slayers_prey()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_monster_slayer_trait(actor)
        if trait is None:
            return
        
        target = getattr(context, "target", None)
        if target is None:
            for c in getattr(context, "all_combatants", lambda: [])():
                if c.alive and c.combatant_type != actor.combatant_type:
                    target = c
                    break
        
        if target:
            trait.mark_slayers_prey(target, context)


class MagicUsersNemesisAction(CombatAction):
    """Magic-User's Nemesis (Reaction): forzar salvación de Sabiduría a lanzador."""

    def __init__(self) -> None:
        self.name = "Magic-User's Nemesis"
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
        trait = _get_monster_slayer_trait(actor)
        return trait is not None and trait.can_use_magic_users_nemesis()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_monster_slayer_trait(actor)
        if trait is None:
            return
        trait.use_magic_users_nemesis(context)


class SlayersCounterAction(CombatAction):
    """Slayer's Counter (Reaction): atacar a la presa cuando te fuerza una salvación."""

    def __init__(self) -> None:
        self.name = "Slayer's Counter"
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
        trait = _get_monster_slayer_trait(actor)
        return trait is not None and trait.can_use_slayers_counter()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_monster_slayer_trait(actor)
        if trait is None:
            return
        
        attacker = getattr(context, "attacker", None)
        if attacker:
            trait.use_slayers_counter(attacker, context)


def apply_monster_slayer(pj: Any, level: int | None = None) -> MonsterSlayerFeatures:
    """Aplica la subclase Monster Slayer al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = MonsterSlayerFeatures(
        name="Monster Slayer",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Registrar acciones de combate
    if lvl >= 3:
        pj.actions = list(getattr(pj, "actions", []) or []) + [HuntersSenseAction(), SlayersPreyAction()]
    if lvl >= 11:
        pj.actions = list(pj.actions) + [MagicUsersNemesisAction()]
    if lvl >= 15:
        pj.actions = list(pj.actions) + [SlayersCounterAction()]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("monster_slayer", apply_monster_slayer)