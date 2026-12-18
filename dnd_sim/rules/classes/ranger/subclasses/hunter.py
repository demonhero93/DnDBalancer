"""Hunter (PHB 2024) – Ranger Subclass.

Cazador especializado en dañar a enemigos específicos. Tres ramas a nivel 3:
- Horde Breaker: ataque extra contra criatura distinta a 5 pies
- Giant Killer: reacción contra grande/enorme que te ataca
- Colossus Slayer: +1d8 a criatura bajo máx PG (1/turno)

Nivel 7: Defensive Tactics (Escape the Horde, Multiattack Defense, Steel Will)
Nivel 11: Multiattack (Volley / Whirlwind Attack)
Nivel 15: Superior Hunter's Defense (Evasion, Stand Against the Tide, Uncanny Dodge)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .....core.dice import roll_dice
from .....core.enums import AttackRange, DamageType
from .....model.actions import ActionType, CombatAction
from .....model.attack import Attack
from .....model.combatant import Combatant
from ....traits.base import Trait


class HunterPrey(Enum):
    """Opciones de Prey del Hunter (nivel 3)."""

    HORDE_BREAKER = "horde_breaker"  # Ataque extra vs criatura distinta a 5 pies
    GIANT_KILLER = "giant_killer"  # Reacción vs Grande/Enorme que te ataca
    COLOSSUS_SLAYER = "colossus_slayer"  # +1d8 vs criatura bajo máx PG (1/turno)


class DefensiveTactic(Enum):
    """Opciones de Defensive Tactics (nivel 7)."""

    ESCAPE_THE_HORDE = "escape_the_horde"  # Oportunidad sin provocar al salir
    MULTIATTACK_DEFENSE = "multiattack_defense"  # +4 AC vs 2º+ ataque mismo turno
    STEEL_WILL = "steel_will"  # Ventaja salv vs miedo


class SuperiorDefense(Enum):
    """Opciones de Superior Hunter's Defense (nivel 15)."""

    EVASION = "evasion"  # Éxito = 0 daño, fallo = mitad (Dex)
    STAND_AGAINST_TIDE = "stand_against_tide"  # Reacción: forzara ataque a otro
    UNCANNY_DODGE = "uncanny_dodge"  # Reacción: mitad daño un ataque


@dataclass
class HunterFeatures(Trait):
    """Rasgos del Hunter (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Elecciones
    prey: HunterPrey | None = None
    defensive_tactic: DefensiveTactic | None = None
    superior_defense: SuperiorDefense | None = None

    # Estado por combate
    _colossus_slayer_used: bool = field(default=False, init=False, repr=False)
    _multiattack_defense_count: int = field(default=0, init=False, repr=False)
    _uncanny_dodge_used: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._colossus_slayer_used = False
        self._multiattack_defense_count = 0
        self._uncanny_dodge_used = False

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Al empezar el turno, resetear estado por turno."""
        self._colossus_slayer_used = False
        self._multiattack_defense_count = 0
        self._uncanny_dodge_used = False

    # --- Hunter's Prey (3) ---
    def apply_hunters_prey(self, attack: Attack, target: Combatant, ctx: Any) -> None:
        """Aplica el daño extra del Hunter's Prey elegido."""
        if self.level < 3 or self.prey is None:
            return

        if (
            self.prey == HunterPrey.COLOSSUS_SLAYER
            and not self._colossus_slayer_used
            and target.hp < target.max_hp
        ):
            # +1d8 si objetivo no está a máx PG, 1/turno
            extra = roll_dice("1d8", ctx.rng if ctx else None)
            # Añadir como daño extra al ataque (simplificado: log + daño directo)
            from .....core.log import log_line as _log_line

            if ctx and hasattr(ctx, "log"):
                _log_line(ctx, f"  → Colossus Slayer: +{extra} perforante")
            # El daño extra se aplica manualmente en el motor de combate
            attack.extra_damage = getattr(attack, "extra_damage", []) + [
                (extra, DamageType.PIERCING, False)
            ]
            self._colossus_slayer_used = True

    def can_horde_breaker(self, attacker: Combatant, target: Combatant, ctx: Any) -> bool:
        """Horde Breaker: segundo ataque vs criatura distinta a 5 pies del objetivo original."""
        if self.level < 3 or self.prey != HunterPrey.HORDE_BREAKER:
            return False
        if not ctx or not hasattr(ctx, "all_combatants"):
            return False
        # Buscar criatura distinta a 5 pies (simplificado: distinto objetivo vivo)
        for c in ctx.all_combatants():
            if c is not target and c.alive and c.combatant_type != attacker.combatant_type:
                return True
        return False

    def horde_breaker_target(
        self, attacker: Combatant, target: Combatant, ctx: Any
    ) -> Combatant | None:
        """Devuelve un objetivo válido para Horde Breaker."""
        if not self.can_horde_breaker(attacker, target, ctx):
            return None
        for c in ctx.all_combatants():
            if c is not target and c.alive and c.combatant_type != attacker.combatant_type:
                return c
        return None

    def giant_killer_trigger(self, attacker: Combatant, target: Combatant, ctx: Any) -> bool:
        """Giant Killer: reacción cuando Grande/Enorme te ataca."""
        if self.level < 3 or self.prey != HunterPrey.GIANT_KILLER:
            return False
        # Comprobar tamaño Grande o Enorme
        size = getattr(attacker, "size", "medium").lower()
        return size in ("large", "huge", "gargantuan")

    # --- Defensive Tactics (7) ---
    def escape_the_horde(self) -> bool:
        """Escape the Horde: movimiento no provoca oportunidades."""
        return self.level >= 7 and self.defensive_tactic == DefensiveTactic.ESCAPE_THE_HORDE

    def multiattack_defense_bonus(self) -> int:
        """Multiattack Defense: +4 AC vs 2º+ ataque del mismo atacante."""
        if (
            self.level >= 7
            and self.defensive_tactic == DefensiveTactic.MULTIATTACK_DEFENSE
            and self._multiattack_defense_count >= 1
        ):
            return 4
        return 0

    def on_attacked(self, attacker: Combatant, ctx: Any) -> None:
        """Llamado cuando el Hunter es atacado (para Multiattack Defense)."""
        if self.level >= 7 and self.defensive_tactic == DefensiveTactic.MULTIATTACK_DEFENSE:
            self._multiattack_defense_count += 1

    def steel_will(self) -> bool:
        """Steel Will: ventaja en salvaciones vs miedo."""
        return self.level >= 7 and self.defensive_tactic == DefensiveTactic.STEEL_WILL

    # --- Multiattack (11) ---
    def volley(self, attacker: Combatant, ctx: Any) -> list[Combatant]:
        """Volley: acción, ataque a rango a todas en 10 pies de un punto."""
        if self.level < 11:
            return []
        # Simplificado: devuelve todos los enemigos a rango
        if not ctx or not hasattr(ctx, "all_combatants"):
            return []
        targets = []
        for c in ctx.all_combatants():
            if c.alive and c.combatant_type != attacker.combatant_type:
                targets.append(c)
        return targets

    def whirlwind_attack(self, attacker: Combatant, ctx: Any) -> list[Combatant]:
        """Whirlwind Attack: acción, ataque cuerpo a cuerpo a todas a 5 pies."""
        if self.level < 11:
            return []
        if not ctx or not hasattr(ctx, "all_combatants"):
            return []
        targets = []
        for c in ctx.all_combatants():
            if c.alive and c.combatant_type != attacker.combatant_type:
                # Simplificado: todos los enemigos adyacentes
                targets.append(c)
        return targets

    # --- Superior Hunter's Defense (15) ---
    def evasion_save(self, success: bool, damage: int) -> int:
        """Evasion: éxito = 0, fallo = mitad (solo Dex)."""
        if self.level >= 15 and self.superior_defense == SuperiorDefense.EVASION:
            return 0 if success else damage // 2
        return damage

    def stand_against_tide(self, attacker: Combatant, ctx: Any) -> bool:
        """Stand Against the Tide: reacción, forzara ataque a otra criatura."""
        if self.level >= 15 and self.superior_defense == SuperiorDefense.STAND_AGAINST_TIDE:
            # El atacante debe hacer salv Sab o atacar a otro (simplificado: log)
            from .....core.log import log_line as _log_line

            if ctx and hasattr(ctx, "log"):
                _log_line(ctx, f"  → {self.owner.name} usa Stand Against the Tide!")
            return True
        return False

    def uncanny_dodge(self, damage: int) -> int:
        """Uncanny Dodge: reacción, mitad daño de un ataque."""
        if (
            self.level >= 15
            and self.superior_defense == SuperiorDefense.UNCANNY_DODGE
            and not self._uncanny_dodge_used
        ):
            self._uncanny_dodge_used = True
            return damage // 2
        return damage


def _get_hunter_trait(actor: Any) -> HunterFeatures | None:
    """Obtiene el rasgo HunterFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, HunterFeatures):
            return trait
    return None


class VolleyAction(CombatAction):
    """Volley (Action): ataque a rango a todas las criaturas en 10 pies de un punto."""

    def __init__(self) -> None:
        self.name = "Volley"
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
        trait = _get_hunter_trait(actor)
        return trait is not None and trait.level >= 11

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_hunter_trait(actor)
        if trait is None:
            return
        # En simulación sin posiciones: ataca a todos los enemigos
        targets = trait.volley(actor, context)
        if not targets:
            return
        for target in targets:
            # Hacer un ataque por objetivo
            for atk in actor.attacks:
                if atk.range_type == AttackRange.RANGED:
                    from .....engine.combat import attack_roll

                    attack_roll(
                        actor,
                        target,
                        atk,
                        getattr(context, "rng", None),
                        log=getattr(context, "log", None),
                        ctx=context,
                    )
                    break


class WhirlwindAttackAction(CombatAction):
    """Whirlwind Attack (Action): ataque cuerpo a cuerpo a todas a 5 pies."""

    def __init__(self) -> None:
        self.name = "Whirlwind Attack"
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
        trait = _get_hunter_trait(actor)
        return trait is not None and trait.level >= 11

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_hunter_trait(actor)
        if trait is None:
            return
        targets = trait.whirlwind_attack(actor, context)
        if not targets:
            return
        for target in targets:
            for atk in actor.attacks:
                if atk.range_type == AttackRange.MELEE:
                    from .....engine.combat import attack_roll

                    attack_roll(
                        actor,
                        target,
                        atk,
                        getattr(context, "rng", None),
                        log=getattr(context, "log", None),
                        ctx=context,
                    )
                    break


class StandAgainstTideAction(CombatAction):
    """Stand Against the Tide (Reaction): forzar a atacante a atacar a otro."""

    def __init__(self) -> None:
        self.name = "Stand Against the Tide"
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
        trait = _get_hunter_trait(actor)
        return (
            trait is not None
            and trait.level >= 15
            and trait.superior_defense == SuperiorDefense.STAND_AGAINST_TIDE
        )

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_hunter_trait(actor)
        if trait is None:
            return
        attacker = getattr(context, "attacker", None)
        if attacker:
            trait.stand_against_tide(attacker, context)


def apply_hunter(pj: Any, level: int | None = None) -> HunterFeatures:
    """Aplica la subclase Hunter al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = HunterFeatures(
        name="Hunter",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Registrar acciones de combate
    if lvl >= 11:
        pj.actions = list(getattr(pj, "actions", []) or []) + [
            VolleyAction(),
            WhirlwindAttackAction(),
        ]
    if lvl >= 15:
        pj.actions = list(pj.actions) + [StandAgainstTideAction()]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass  # noqa: E402

register_ranger_subclass("hunter", apply_hunter)
