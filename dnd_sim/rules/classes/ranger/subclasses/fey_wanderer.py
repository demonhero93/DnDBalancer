"""Fey Wanderer (Ranger, Tasha's Cauldron of Everything / PHB 2024) – Subclase feérica.

Nivel 3: Fey Wanderer Magic (conjuros extra siempre preparados)
Nivel 3: Dreadful Strikes (1d4 psíquico 1/turno, 1d6 en nivel 11+)
Nivel 3: Otherworldly Glamour (añade mod SAB a carisma)
Nivel 7: Beguiling Twist (ventaja vs encantado/asustado, reacción para encantar/asustar a otro)
Nivel 11: Fey Reinforcements (invocar espíritu feérico, 1 gratis/descanso largo, luego slot 4+)
Nivel 15: Misty Wanderer (misty step como bonus action, lleva criaturas, usos = mod SAB mínimo 1)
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
from ....conditions import apply_condition, Condition
from ..features import RangerFeatures
from ....traits.base import Trait
from .....core.classes.ranger import proficiency_bonus
from .....model.actions import CombatAction, ActionType
from .....core.abilities import Abilities


#: Conjuros extra del Fey Wanderer por nivel (siempre preparados, no cuentan contra límite)
FEY_WANDERER_SPELLS: dict[int, tuple[str, ...]] = {
    3: ("charm_person", "detect_magic"),
    5: ("misty_step", "calm_emotions"),
    9: ("dispel_magic", "plant_growth"),
    13: ("dimension_door", "greater_invisibility"),
    17: ("modify_memory", "mislead"),
}


@dataclass
class FeyWandererFeatures(Trait):
    """Rasgos del Fey Wanderer (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)

    # Estado por combate
    _dreadful_strikes_used: bool = field(default=False, init=False, repr=False)
    _misty_wanderer_used: int = field(default=0, init=False, repr=False)
    _fey_reinforcements_summoned_free: bool = field(default=False, init=False, repr=False)
    _fey_spirit: Combatant | None = field(default=None, init=False, repr=False)
    _beguiling_twist_used: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._dreadful_strikes_used = False
        self._misty_wanderer_used = 0
        self._beguiling_twist_used = False

    # ---------------------------------------------------------------------
    # Nivel 3: Fey Wanderer Magic
    # ---------------------------------------------------------------------
    def get_extra_spells(self) -> tuple[str, ...]:
        """Devuelve los conjuros extra del Fey Wanderer para el nivel actual."""
        spells = []
        for lvl, sp_list in FEY_WANDERER_SPELLS.items():
            if self.level >= lvl:
                spells.extend(sp_list)
        return tuple(spells)

    # ---------------------------------------------------------------------
    # Nivel 3: Dreadful Strikes
    # ---------------------------------------------------------------------
    def dreadful_strikes_damage(self) -> str:
        """Daño extra de Dreadful Strikes: 1d4 (nivel 3-10), 1d6 (nivel 11+)."""
        return "1d6" if self.level >= 11 else "1d4"

    def can_dreadful_strikes(self) -> bool:
        """Verifica si Dreadful Strikes puede aplicarse (1/turno)."""
        return self.level >= 3 and not self._dreadful_strikes_used

    def apply_dreadful_strikes(self, target: Combatant, ctx: Any = None) -> int:
        """Aplica el daño psíquico de Dreadful Strikes. Devuelve el daño infligido."""
        if not self.can_dreadful_strikes():
            return 0
        self._dreadful_strikes_used = True
        dmg = roll_dice(self.dreadful_strikes_damage(), ctx.rng if ctx else None)
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → Dreadful Strikes: +{dmg} psíquico a {target.name}")
        from ....damage import inflict_damage
        inflict_damage(target, dmg, DamageType.PSYCHIC, source=self.owner, ctx=ctx, magical=True)
        return dmg

    def on_weapon_hit(self, target: Combatant, ctx: Any = None, rng: Any = None) -> None:
        """Hook: se llama cuando el Ranger impacta con un ataque con arma."""
        if self.can_dreadful_strikes():
            self.apply_dreadful_strikes(target, ctx)

    # ---------------------------------------------------------------------
    # Nivel 3: Otherworldly Glamour
    # ---------------------------------------------------------------------
    def otherworldly_glamour_bonus(self) -> int:
        """Bonificador a pruebas de Carisma: modificador de Sabiduría."""
        if self.level < 3 or not self.owner:
            return 0
        return self.owner.abilities.mod("wis")

    # ---------------------------------------------------------------------
    # Nivel 7: Beguiling Twist
    # ---------------------------------------------------------------------
    def has_beguiling_twist(self) -> bool:
        """Nivel 7: tiene Beguiling Twist."""
        return self.level >= 7

    def beguiling_twist_advantage(self) -> bool:
        """Ventaja en salvaciones vs encantado y asustado."""
        return self.has_beguiling_twist()

    def can_beguiling_twist_reaction(self, target: Combatant, ctx: Any) -> bool:
        """Verifica si se puede usar la reacción de Beguiling Twist.
        
        Condiciones:
        - Nivel 7+
        - No se ha usado esta ronda
        - El objetivo (Ranger o aliado a ≤120 ft) tiene éxito en salvación vs encantado/asustado
        """
        if not self.has_beguiling_twist():
            return False
        if self._beguiling_twist_used:
            return False
        # En simulación sin posiciones: asumimos que está a ≤120 ft si es aliado vivo
        return True

    def apply_beguiling_twist(self, target: Combatant, ctx: Any = None, rng: Any = None) -> bool:
        """Usa la reacción: objetivo a ≤120 ft hace salvación SAB o queda encantado/asustado (pick).
        
        Devuelve True si se aplicó el efecto.
        """
        if not self.can_beguiling_twist_reaction(target, ctx):
            return False
        self._beguiling_twist_used = True

        # CD = 8 + PB + mod SAB del Ranger
        pb = proficiency_bonus(self.level)
        wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
        dc = 8 + pb + wis_mod

        # Elegir aleatoriamente entre encantado o asustado
        condition = pick(rng, [Condition.CHARMED, Condition.FRIGHTENED])

        from ....saves import saving_throw
        success = saving_throw(target, "wis", dc, rng, ctx=ctx, magical=True)

        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"  → Beguiling Twist: {target.name} CD {dc} Sab {'éxito' if success else 'fallo'} vs {condition.value}")

        if not success:
            apply_condition(target, condition, source=self.owner, duration_rounds=1, ctx=ctx)
            return True
        return False

    def on_ally_save_success(self, ally: Combatant, save_type: str, condition: Condition, ctx: Any = None, rng: Any = None) -> None:
        """Hook: se llama cuando un aliado (incluyendo al Ranger) tiene éxito en salvación vs encantado/asustado.
        
        Puede usar reacción para forzar salvación a otra criatura.
        """
        if not self.has_beguiling_twist():
            return
        if save_type != "wis":
            return
        if condition not in (Condition.CHARMED, Condition.FRIGHTENED):
            return
        if self._beguiling_twist_used:
            return

        # Decidir si usar la reacción (pick uniforme)
        if not pick(rng, [True, False]):
            return

        # Buscar objetivo válido (enemigo vivo a ≤120 ft - simplificado: primer enemigo vivo)
        if not ctx or not hasattr(ctx, "all_combatants"):
            return
        for c in ctx.all_combatants():
            if c.alive and c.combatant_type != self.owner.combatant_type:
                self.apply_beguiling_twist(c, ctx, rng)
                break

    def on_turn_start(self, actor: Any = None, ctx: Any = None) -> None:
        """Recupera la reacción de Beguiling Twist al empezar el turno del Ranger."""
        self._beguiling_twist_used = False
        self._dreadful_strikes_used = False

    # ---------------------------------------------------------------------
    # Nivel 11: Fey Reinforcements
    # ---------------------------------------------------------------------
    def can_fey_reinforcements(self) -> bool:
        """Nivel 11: puede invocar espíritu feérico."""
        return self.level >= 11

    def _build_fey_spirit(self, ctx: Any = None) -> Combatant:
        """Construye el espíritu feérico (Combatant)."""
        lvl = self.level
        ranger = self.owner

        # Stats base del espíritu feérico
        # PG: 5 × nivel del Ranger
        hp = 5 * lvl
        # CA: 14 + PB del Ranger
        pb = proficiency_bonus(lvl)
        ac = 14 + pb
        # Velocidad: 30 ft, volar 30 ft
        # Habilidades: FUE 10, DES 16, CON 14, INT 14, SAB 15, CAR 16
        abilities = Abilities(str=10, dex=16, con=14, int=14, wis=15, cha=16)

        # Ataque: Fey Touch (cuerpo a cuerpo, 5 ft, +PB+3 a impactar, 1d6+3 + 1d6 psíquico)
        atk_bonus = 3 + pb
        fey_touch = Attack(
            name="Fey Touch",
            damage=f"1d6 + {3 + pb} + 1d6",
            ability="dex",
            proficient=True,
            attack_bonus=atk_bonus,
            range_type=AttackRange.MELEE,
            damage_type=DamageType.PSYCHIC,  # daño psíquico
        )

        spirit = Combatant(
            name="Fey Spirit",
            max_hp=hp,
            ac=ac,
            abilities=abilities,
            attacks=[fey_touch],
            proficiency=pb,
            creature_type="fey",
            size="medium",
            combatant_type="PLAYER",
        )
        spirit.hp = hp
        spirit.speed = 30
        spirit.fly_speed = 30

        # Inmunidad a encantado y asustado
        spirit.condition_immunities = {Condition.CHARMED, Condition.FRIGHTENED}

        # Sentidos: Darkvision 60, PP 12 + mod SAB
        spirit.darkvision = 60
        spirit.passive_perception = 12 + abilities.mod("wis")

        # Guardar referencias
        spirit.ranger_owner = ranger
        spirit.fey_spirit_pb = pb

        if ctx is not None:
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"{ranger.name} invoca un Espíritu Feérico (Fey Reinforcements)")

        return spirit

    def summon_fey_spirit(self, ctx: Any = None, free: bool = True) -> bool:
        """Invoca al espíritu feérico.
        
        free=True: 1 gratis por descanso largo.
        free=False: cuesta slot de nivel 4+.
        """
        if not self.can_fey_reinforcements():
            return False
        if self._fey_spirit is not None and self._fey_spirit.alive:
            return False  # Ya hay uno invocado

        if free and self._fey_reinforcements_summoned_free:
            return False

        if not free:
            if not self._spend_spell_slot(ctx, min_level=4):
                return False

        self._fey_spirit = self._build_fey_spirit(ctx)
        self._fey_reinforcements_summoned_free = free
        return True

    def _spend_spell_slot(self, ctx: Any, min_level: int) -> bool:
        """Gasta un slot de hechizo de nivel >= min_level."""
        ranger = self.owner
        if not hasattr(ranger, "spell_slots"):
            return False
        spell_slots = ranger.spell_slots
        for lvl in spell_slots.niveles_disponibles(min_level):
            spell_slots.spend(lvl)
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → {ranger.name} gasta slot nivel {lvl} para Fey Reinforcements")
            return True
        return False

    def command_fey_spirit(self, ctx: Any = None) -> bool:
        """Ordena al espíritu feérico (bonus action): elige atacar o ayudar."""
        if self._fey_spirit is None or not self._fey_spirit.alive:
            return False

        # Opciones: Attack (Fey Touch), Help, Dodge
        options = ["Attack", "Help"]
        # Dodge si no hay enemigos
        if not (hasattr(self.owner, "enemies_alive") and self.owner.enemies_alive):
            options.append("Dodge")

        choice = pick(ctx.rng if ctx else None, options)

        if choice == "Attack":
            # Atacar a objetivo del Ranger
            if ctx is not None and hasattr(ctx, "target") and ctx.target is not None:
                target = ctx.target
                for atk in self._fey_spirit.attacks:
                    if atk.name == "Fey Touch":
                        from .....engine.combat import attack_roll
                        attack_roll(
                            self._fey_spirit,
                            target,
                            atk,
                            getattr(ctx, "rng", None),
                            log=getattr(ctx, "log", None),
                            ctx=ctx,
                        )
                        break
        elif choice == "Help":
            self._fey_spirit.help_granted = True
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Espíritu Feérico usa Help")
        else:  # Dodge
            self._fey_spirit.state.dodging = True
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Espíritu Feérico esquiva")

        return True

    def on_fey_spirit_turn(self, ctx: Any = None) -> None:
        """Turno del espíritu feérico (actúa después del Ranger)."""
        if self._fey_spirit is None or not self._fey_spirit.alive:
            return

        # Si el Ranger está incapacitado, el espíritu actúa por su cuenta
        if self._owner_incapacitated():
            self.command_fey_spirit(ctx)
        else:
            # Por defecto esquiva si no fue ordenado
            self._fey_spirit.state.dodging = True
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Espíritu Feérico esquiva (por defecto)")

    def _owner_incapacitated(self) -> bool:
        if not self.owner:
            return False
        conditions = getattr(self.owner, "conditions", None)
        if conditions is None:
            return False
        return conditions.has(Condition.INCAPACITATED)

    def on_creature_death(self, muerto: Any, *, source: Any = None, ctx: Any = None, rng: Any = None) -> None:
        """Si el espíritu muere, se retira. Si el Ranger muere, el espíritu desaparece."""
        if muerto is self.owner and self._fey_spirit is not None:
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Espíritu Feérico desaparece (su Ranger ha muerto)")
            self._fey_spirit.hp = 0
            self._fey_spirit.dead = True
            self._fey_spirit = None
        elif muerto is self._fey_spirit:
            if ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Espíritu Feérico ha sido reducido a 0 PG y desaparece")
            self._fey_spirit = None

    # ---------------------------------------------------------------------
    # Nivel 15: Misty Wanderer
    # ---------------------------------------------------------------------
    def misty_wanderer_max_uses(self) -> int:
        """Usos = mod SAB (mínimo 1) por descanso largo."""
        if self.level < 15 or not self.owner:
            return 0
        return max(1, self.owner.abilities.mod("wis"))

    def can_misty_wanderer(self) -> bool:
        """Verifica si puede usar Misty Wanderer."""
        if self.level < 15:
            return False
        return self._misty_wanderer_used < self.misty_wanderer_max_uses()

    def use_misty_wanderer(self, ctx: Any = None, rng: Any = None, bring_allies: bool = True) -> bool:
        """Usa Misty Step como bonus action. Puede llevar criaturas voluntarias a 5 pies.
        
        Devuelve True si se usó.
        """
        if not self.can_misty_wanderer():
            return False

        self._misty_wanderer_used += 1

        # Teletransportar al Ranger (simplificado: log)
        if ctx and hasattr(ctx, "log"):
            from .....core.log import log_line as _log_line
            _log_line(ctx, f"{self.owner.name} usa Misty Wanderer (misty step como bonus action)")

        # Llevar aliados a 5 pies (simplificado: log)
        if bring_allies and ctx and hasattr(ctx, "all_combatants"):
            allies_brought = 0
            for c in ctx.all_combatants():
                if c is not self.owner and c.alive and c.combatant_type == self.owner.combatant_type:
                    # En simulación sin posiciones, asumimos que están a 5 pies
                    allies_brought += 1
            if allies_brought > 0 and ctx and hasattr(ctx, "log"):
                from .....core.log import log_line as _log_line
                _log_line(ctx, f"  → Lleva {allies_brought} aliado(s) consigo")

        return True


def _get_fey_wanderer_trait(actor: Any) -> FeyWandererFeatures | None:
    """Obtiene el rasgo Fey Wanderer del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, FeyWandererFeatures):
            return trait
    return None


class CommandFeySpiritAction(CombatAction):
    """Ordenar al espíritu feérico (Bonus Action): elige atacar, ayudar o esquivar."""

    def __init__(self) -> None:
        self.name = "Command Fey Spirit"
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
        trait = _get_fey_wanderer_trait(actor)
        return trait is not None and trait._fey_spirit is not None and trait._fey_spirit.alive

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_fey_wanderer_trait(actor)
        if trait is None:
            return
        trait.command_fey_spirit(context)


class MistyWandererAction(CombatAction):
    """Misty Wanderer (Bonus Action): misty step, lleva aliados a 5 pies."""

    def __init__(self) -> None:
        self.name = "Misty Wanderer"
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
        trait = _get_fey_wanderer_trait(actor)
        return trait is not None and trait.can_misty_wanderer()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_fey_wanderer_trait(actor)
        if trait is None:
            return
        trait.use_misty_wanderer(context)


class FeyReinforcementsAction(CombatAction):
    """Fey Reinforcements (Acción): invocar espíritu feérico."""

    def __init__(self) -> None:
        self.name = "Fey Reinforcements"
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
        trait = _get_fey_wanderer_trait(actor)
        return trait is not None and trait.can_fey_reinforcements() and (trait._fey_spirit is None or not trait._fey_spirit.alive)

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_fey_wanderer_trait(actor)
        if trait is None:
            return
        # Por defecto usa el gratis si disponible, sino slot
        free = not trait._fey_reinforcements_summoned_free
        trait.summon_fey_spirit(context, free=free)


def apply_fey_wanderer(pj: Any, level: int | None = None) -> FeyWandererFeatures:
    """Aplica la subclase Fey Wanderer al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = FeyWandererFeatures(
        name="Fey Wanderer",
        level=lvl,
        owner=pj,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Añadir acción bonus para ordenar al espíritu feérico (nivel 11+)
    if lvl >= 11:
        pj.actions = list(getattr(pj, "actions", []) or []) + [CommandFeySpiritAction()]

    # Añadir acción para Fey Reinforcements (nivel 11+)
    if lvl >= 11:
        pj.actions = list(pj.actions) + [FeyReinforcementsAction()]

    # Añadir acción bonus para Misty Wanderer (nivel 15+)
    if lvl >= 15:
        pj.actions = list(pj.actions) + [MistyWandererAction()]

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("fey_wanderer", apply_fey_wanderer)