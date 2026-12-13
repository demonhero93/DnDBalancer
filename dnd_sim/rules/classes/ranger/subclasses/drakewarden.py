"""Drakewarden (Ranger, Fizban's Treasury of Dragons) – Subclase con Drake Companion.

Invocación con acción (1 gratis/descanso largo, luego slot nivel 1+).
Turno: inmediatamente después del Ranger.
Órdenes: solo Bonus Action (Bite, Dodge, Help).
Infused Strikes (reacción): aliado a ≤30 ft impacta con arma → +1d6 esencia.
Nivel 7: Bond of Fang and Scale (Magic Fang + Resistance).
Nivel 11: Drake's Breath (cono 30 ft, 8d6/10d6, 1 gratis/descanso largo, luego slot 3+).
Nivel 15: Perfected Bond (Empowered Bite +2d6 esencia, Large, Reflexive Resistance).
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
from .....core.abilities import Abilities
from ..features import RangerFeatures
from ....traits.base import Trait
from ....traits.defense import _ve_al_atacante
from .....core.classes.ranger import (
    DRAKE_ESSENCE_TYPES,
    drake_companion_max_hp,
    drake_companion_ac,
    drake_companion_bite_bonus,
    drake_companion_bite_base_damage,
    drake_companion_essence_dice,
    drake_companion_size,
    drake_companion_breath_dice,
    drake_companion_breath_dc,
    proficiency_bonus,
)
from .....model.actions import CombatAction, ActionType


#: Nombres de visualización por esencia
DRAKE_ESSENCE_NAMES: dict[str, str] = {
    "acid": "Drake Ácido",
    "cold": "Drake Frío",
    "fire": "Drake Fuego",
    "lightning": "Drake Rayo",
    "poison": "Drake Veneno",
}


@dataclass
class DrakewardenFeatures(Trait):
    """Rasgos del Drakewarden (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)
    drake: Combatant | None = None
    drake_essence: str = "fire"
    drake_mobility: str = "fly"  # "swim" o "fly" (dato sin efecto)

    # Estado por combate
    _drake_summoned_free: bool = field(default=False, init=False, repr=False)
    _infused_strikes_used: bool = field(default=False, init=False, repr=False)
    _drake_commanded_this_turn: bool = field(default=False, init=False, repr=False)
    _breath_used_free: bool = field(default=False, init=False, repr=False)
    _reflexive_resistance_used: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._drake_summoned_free = False
        self._infused_strikes_used = False
        self._drake_commanded_this_turn = False
        self._breath_used_free = False
        self._reflexive_resistance_used = False
        self._drake_breath_essence = None

    # ---------------------------------------------------------------------
    # Invocación del Drake
    # ---------------------------------------------------------------------
    def can_summon_drake(self) -> bool:
        """Nivel 3: invocar drake (1 gratis/descanso largo; en simulación: al crear PJ).
        También permite reinvocar si el drake anterior murió.
        """
        return self.level >= 3 and (self.drake is None or not self.drake.alive)

    def _build_drake(self, ctx: Any = None) -> Combatant:
        """Construye el Combatant del Drake Companion con cifras finales."""
        lvl = self.level
        ranger = self.owner

        # Obtener mod SAB y PB del Ranger
        wis_mod = ranger.abilities.mod("wis")
        pb = proficiency_bonus(lvl)

        # PG máximos
        hp = drake_companion_max_hp(lvl)

        # CA = 14 + PB
        ac = drake_companion_ac(pb)

        # Bono de ataque = +3 + PB (NO usa ataque con hechizo)
        atk_bonus = drake_companion_bite_bonus(pb)

        # CD conjuros del Ranger (para Infused Strikes, aliento, etc.)
        spell_dc = 8 + pb + wis_mod

        # Daño Bite base + dados extra de esencia
        base_dmg = drake_companion_bite_base_damage(pb)
        essence_dice = drake_companion_essence_dice(lvl)
        if essence_dice == "0":
            dmg_str = base_dmg
        else:
            # Formato: "1d6 + PB + 1d6" (base + esencia)
            dmg_str = f"{base_dmg} + {essence_dice}"

        # Habilidades fijas del drake (Small dragon)
        # FUE 16 (+3), DES 12 (+1), CON 15 (+2), INT 8 (-1), SAB 14 (+2), CAR 8 (-1)
        abilities = Abilities(str=16, dex=12, con=15, int=8, wis=14, cha=8)

        # Tamaño
        size = drake_companion_size(lvl)

        # Tipo de daño de la esencia
        dmg_type = DamageType[self.drake_essence.upper()]

        # Ataque Bite (cuerpo a cuerpo, 5 ft, bono = +3 + PB)
        bite = Attack(
            name="Bite",
            damage=dmg_str,
            ability="str",  # usa FUE del drake (+3), pero bono fijo = +3 + PB
            proficient=True,
            attack_bonus=atk_bonus,  # bono fijo = +3 + PB
            range_type=AttackRange.MELEE,
            damage_type=dmg_type,  # perforante + esencia (se maneja en daño)
        )

        drake = Combatant(
            name=DRAKE_ESSENCE_NAMES[self.drake_essence],
            max_hp=hp,
            ac=ac,
            abilities=abilities,
            attacks=[bite],
            proficiency=pb,
            creature_type="dragon",
            size=size,
            combatant_type="PLAYER",  # Aliado
        )
        drake.hp = hp

        # Velocidad 40 ft
        drake.speed = 40

        # Inmunidad al daño de su esencia
        drake.damage_immunities = {dmg_type}

        # Salvaciones: DES = +1 + PB, SAB = +2 + PB; demás solo modificador
        drake.save_proficiencies = {"dex", "wis"}

        # Sentidos: Darkvision 60, PP 12
        drake.darkvision = 60
        drake.passive_perception = 12

        # Guardar referencias para rasgos
        drake.ranger_owner = ranger
        drake.drake_essence = self.drake_essence
        drake.drake_mobility = self.drake_mobility
        drake.drake_spell_dc = spell_dc
        drake.drake_pb = pb
        drake.drake_wis_mod = wis_mod
        drake.drake_essence_dice = essence_dice
        drake.drake_base_dmg = base_dmg

        if ctx is not None:
            from dnd_sim.core.log import log_line as _log_line
            _log_line(ctx, f"{ranger.name} invoca a {drake.name} (esencia {self.drake_essence})")

        return drake

    def summon_drake(self, ctx: Any = None, free: bool = True) -> bool:
        """Invoca al Drake Companion.
        
        free=True: uso gratuito (1/descanso largo).
        free=False: cuesta slot de nivel 1+ (el Ranger debe tener slots).
        """
        if not self.can_summon_drake():
            return False

        # Si es gratis pero ya se usó el gratis, fallar
        if free and self._drake_summoned_free:
            return False

        # Verificar slot si no es gratis
        if not free:
            if not self._spend_spell_slot(ctx, min_level=1):
                return False

        self.drake = self._build_drake(ctx)
        self._drake_summoned_free = free
        return True

    def _spend_spell_slot(self, ctx: Any, min_level: int) -> bool:
        """Gasta un slot de hechizo de nivel >= min_level. Devuelve True si éxito."""
        ranger = self.owner
        if not hasattr(ranger, "spell_slots"):
            return False
        spell_slots = ranger.spell_slots
        # Usar la API de SpellSlots: buscar niveles disponibles >= min_level
        for lvl in spell_slots.niveles_disponibles(min_level):
            spell_slots.spend(lvl)
            if ctx and hasattr(ctx, "log"):
                from dnd_sim.core.log import log_line as _log_line
                _log_line(ctx, f"  → {ranger.name} gasta slot nivel {lvl} para invocar drake")
            return True
        return False

    # ---------------------------------------------------------------------
    # Turno del Drake (inmediatamente después del Ranger)
    # ---------------------------------------------------------------------
    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Hook: al final del turno del Ranger, el drake actúa.

        Fizban's: el drake comparte iniciativa pero actúa inmediatamente después.
        Su única acción es Dodge, salvo que el Ranger gaste Bonus Action para ordenar.
        Si el Ranger está Incapacitated, el drake elige libremente su acción.
        """
        # Solo actuar al final del turno del dueño (el Ranger)
        if actor is not self.owner:
            return
        if self.level < 3 or self.drake is None or not self.drake.alive:
            return

        # Resetear flag de Infused Strikes al empezar el turno del drake
        self._infused_strikes_used = False

        # Si el Ranger está incapacitado, el drake actúa por su cuenta
        if self._owner_incapacitated():
            self._drake_acts_independently(ctx)
            # Resetear flag para siguiente turno
            self._drake_commanded_this_turn = False
            return

        # Si el drake no fue ordenado este turno, hace Dodge
        if not self._drake_commanded_this_turn:
            self._drake_dodges(ctx)

        # Resetear flag para siguiente turno
        self._drake_commanded_this_turn = False

    def _owner_incapacitated(self) -> bool:
        """Verifica si el Ranger tiene la condición Incapacitated."""
        if not self.owner:
            return False
        conditions = getattr(self.owner, "conditions", None)
        if conditions is None:
            return False
        return conditions.has(Condition.INCAPACITATED)

    def _drake_dodges(self, ctx: Any) -> None:
        """El drake toma la acción Dodge (por defecto)."""
        if ctx and hasattr(ctx, "log"):
            from dnd_sim.core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.drake.name} esquiva (Dodge por defecto)")
        self.drake.state.dodging = True

    def _drake_acts_independently(self, ctx: Any) -> None:
        """Drake actúa por su cuenta cuando el Ranger está incapacitado.
        Elige entre Bite, Dodge, Help (pick uniforme)."""
        options = ["Bite", "Dodge"]
        # Help si hay enemigo vivo
        if hasattr(self.owner, "enemies_alive") and self.owner.enemies_alive:
            options.append("Help")
        choice = pick(ctx.rng if ctx else None, options)
        if choice == "Bite":
            self.command_drake(ctx, use_bonus_action=False)
        elif choice == "Help":
            self._drake_help(ctx)
        else:
            self._drake_dodges(ctx)

    def _drake_help(self, ctx: Any) -> None:
        """El drake usa Help: siguiente ataque de aliado contra enemigo al alcance tiene ventaja."""
        if ctx and hasattr(ctx, "log"):
            from dnd_sim.core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.drake.name} usa Help")
        self.drake.help_granted = True

    # ---------------------------------------------------------------------
    # Órdenes al Drake (Bonus Action del Ranger)
    # ---------------------------------------------------------------------
    def command_drake(self, ctx: Any = None, use_bonus_action: bool = True) -> bool:
        """Ordena al drake: elige uniformemente entre Bite, Dodge, Help.
        
        Solo con Bonus Action (no sacrificar ataque).
        """
        if self.level < 3 or self.drake is None or not self.drake.alive:
            return False

        # Marcar que el drake fue ordenado este turno (evita Dodge por defecto)
        self._drake_commanded_this_turn = True

        # Opciones elegibles: Bite, Dodge, Help (si hay enemigo vivo)
        options = ["Bite", "Dodge"]
        if hasattr(self.owner, "enemies_alive") and self.owner.enemies_alive:
            options.append("Help")
        
        choice = pick(ctx.rng if ctx else None, options)

        if choice == "Bite":
            # El drake hace Bite contra el objetivo del Ranger
            if ctx is not None and hasattr(ctx, "target") and ctx.target is not None:
                target = ctx.target
                for atk in self.drake.attacks:
                    if atk.name == "Bite":
                        from .....engine.combat import attack_roll
                        attack_roll(
                            self.drake,
                            target,
                            atk,
                            getattr(ctx, "rng", None),
                            log=getattr(ctx, "log", None),
                            ctx=ctx,
                        )
                        break
        elif choice == "Dodge":
            self._drake_dodges(ctx)
        elif choice == "Help":
            self._drake_help(ctx)

        return True

    # ---------------------------------------------------------------------
    # Infused Strikes (Reacción del drake)
    # ---------------------------------------------------------------------
    def can_infused_strikes(self, attacker: Combatant, target: Combatant, atk: Any, ctx: Any) -> bool:
        """Verifica si Infused Strikes puede aplicarse.
        
        Condiciones (4.3 + decisión 8):
        - El drake está vivo e invocado
        - El atacante es aliado del Ranger (incluye al propio Ranger, NO el drake)
        - El ataque es con arma (no hechizo)
        - El ataque impactó
        - El drake no ha usado su reacción esta ronda
        - Distancia ≤ 30 ft y línea de visión (sin posiciones: asumido sí)
        """
        if self.drake is None or not self.drake.alive:
            return False
        if self._infused_strikes_used:
            return False
        # Aliado del Ranger (bando PLAYER), no el drake
        if attacker is self.drake:
            return False
        if not getattr(attacker, "combatant_type", "") == "PLAYER":
            return False
        # El ataque debe ser con arma, no hechizo
        if getattr(atk, "spell_attack", False):
            return False
        # Sin posiciones: asumimos ≤ 30 ft y línea de visión
        return True

    def apply_infused_strikes(self, target: Combatant, ctx: Any) -> None:
        """Aplica el daño extra de esencia (1d6) al objetivo."""
        if self._infused_strikes_used:
            return
        self._infused_strikes_used = True

        essence_dice = self.drake.drake_essence_dice if self.drake else "1d6"
        # Infused Strikes siempre usa 1d6 (no escala con nivel)
        extra = roll_dice("1d6", ctx.rng if ctx else None)
        dmg_type = DamageType[self.drake_essence.upper()]

        if ctx and hasattr(ctx, "log"):
            from dnd_sim.core.log import log_line as _log_line
            _log_line(ctx, f"  → Infused Strikes ({self.drake_essence}): +{extra} a {target.name}")

        from ....damage import inflict_damage
        inflict_damage(target, extra, dmg_type, source=self.drake, ctx=ctx, magical=True)

    def on_ally_weapon_hit(self, attacker: Combatant, target: Combatant, atk: Any, ctx: Any, rng: Any = None) -> None:
        """Hook: se llama cuando un aliado impacta con un ataque con arma.
        
        Verifica si el drake puede usar Infused Strikes (reacción).
        Decide con pick uniforme si la usa o no.
        """
        if not self.can_infused_strikes(attacker, target, atk, ctx):
            return
        # Decidir si usar la reacción (pick uniforme)
        if not pick(rng, [True, False]):
            return
        self.apply_infused_strikes(target, ctx)

    def on_drake_turn_start(self, ctx: Any = None) -> None:
        """Recupera la reacción del drake al empezar su turno."""
        self._infused_strikes_used = False
        self._reflexive_resistance_used = False

    # ---------------------------------------------------------------------
    # Muerte del Ranger o Drake
    # ---------------------------------------------------------------------
    def on_creature_death(self, muerto: Any, *, source: Any = None,
                          ctx: Any = None, rng: Any = None) -> None:
        """Hook: si el Ranger muere, el drake desaparece. Si el drake muere, se retira."""
        if muerto is self.owner and self.drake is not None:
            if ctx and hasattr(ctx, "log"):
                from dnd_sim.core.log import log_line as _log_line
                _log_line(ctx, f"  → {self.drake.name} desaparece (su Ranger ha muerto)")
            self.drake.hp = 0
            self.drake.dead = True
        elif muerto is self.drake:
            if ctx and hasattr(ctx, "log"):
                from dnd_sim.core.log import log_line as _log_line
                _log_line(ctx, f"  → {self.drake.name} ha sido reducido a 0 PG y desaparece")
            self.drake = None

    # ---------------------------------------------------------------------
    # Nivel 7: Bond of Fang and Scale
    # ---------------------------------------------------------------------
    def has_magic_fang(self) -> bool:
        """Nivel 7: el Bite causa +1d6 extra del tipo de esencia (ya incluido en essence_dice)."""
        return self.level >= 7

    def has_drake_resistance(self) -> bool:
        """Nivel 7: el Ranger tiene resistencia al tipo de esencia mientras el drake esté invocado."""
        return self.level >= 7 and self.drake is not None and self.drake.alive

    # ---------------------------------------------------------------------
    # Nivel 11: Drake's Breath
    # ---------------------------------------------------------------------
    def can_drakes_breath(self) -> bool:
        """Nivel 11: puede usar Drake's Breath."""
        return self.level >= 11

    def choose_drake_breath_essence(self, essence: str) -> None:
        """Player choice (nivel 11): next Drake's Breath uses this essence type instead of random pick."""
        self._drake_breath_essence = essence

    def use_drakes_breath(self, ctx: Any = None, free: bool = True) -> bool:
        """Usa Drake's Breath (acción del Ranger o del drake, mismo efecto).
        
        free=True: 1 gratis por descanso largo.
        free=False: cuesta slot nivel 3+.
        """
        if not self.can_drakes_breath():
            return False
        if free and self._breath_used_free:
            # Ya usó el gratis, necesita slot
            free = False
        
        if not free:
            if not self._spend_spell_slot(ctx, min_level=3):
                return False

        # Determinar dados de aliento
        breath_dice = drake_companion_breath_dice(self.level)
        if breath_dice == "0":
            return False

        # Tipo de daño: player choice (_drake_breath_essence) or random pick
        breath_type = getattr(self, "_drake_breath_essence", None) or pick(ctx.rng if ctx else None, list(DRAKE_ESSENCE_TYPES))
        dmg_type = DamageType[breath_type.upper()]

        # CD del aliento
        dc = drake_companion_breath_dc(self.drake.drake_pb, self.drake.drake_wis_mod)

        # Objetivos en cono 30 ft (sin posiciones: usa módulo de área)
        # Reutilizar lógica de área existente: selecciona hostiles vivos como objetivo
        from ....area import select_area_targets, AreaTargeting
        targeting = AreaTargeting(min_targets=1, max_targets=None)  # Puede alcanzar a todos los hostiles
        actor = self.drake if self.drake else self.owner
        targets = select_area_targets(actor, ctx, targeting)

        if not targets:
            return False

        if ctx and hasattr(ctx, "log"):
            from dnd_sim.core.log import log_line as _log_line
            _log_line(ctx, f"{self.owner.name} usa Drake's Breath ({breath_type}, {breath_dice}, CD {dc})")

        # Cada objetivo hace salvación DES
        for target in targets:
            from ....saves import saving_throw
            success = saving_throw(target, "dex", dc, ctx.rng if ctx else None, ctx=ctx, magical=True)
            dmg = roll_dice(breath_dice, ctx.rng if ctx else None)
            if success:
                dmg = dmg // 2
            from ....damage import inflict_damage
            inflict_damage(target, dmg, dmg_type, source=self.owner, ctx=ctx, magical=True)

        if free:
            self._breath_used_free = True
        return True

    # ---------------------------------------------------------------------
    # Nivel 15: Perfected Bond
    # ---------------------------------------------------------------------
    def has_empowered_bite(self) -> bool:
        """Nivel 15: el Bite causa otro +1d6 de esencia (total 2d6 extra con Magic Fang)."""
        return self.level >= 15

    def has_reflexive_resistance(self) -> bool:
        """Nivel 15: Reflexive Resistance - reacción para dar resistencia a daño."""
        return self.level >= 15

    def can_reflexive_resistance(self, target: Combatant, ctx: Any) -> bool:
        """Verifica si Reflexive Resistance puede usarse.
        
        Condiciones:
        - Nivel 15+
        - El Ranger o el drake reciben daño
        - Están a ≤ 30 ft uno del otro (sin posiciones: asumido sí si ambos vivos)
        - El Ranger no ha usado su reacción esta ronda
        """
        if not self.has_reflexive_resistance():
            return False
        if self._reflexive_resistance_used:
            return False
        if self.drake is None or not self.drake.alive:
            return False
        # Target debe ser el Ranger o el drake
        if target is not self.owner and target is not self.drake:
            return False
        # Sin posiciones: asumimos ≤ 30 ft
        return True

    def apply_reflexive_resistance(self, target: Combatant, ctx: Any) -> None:
        """Da resistencia al objetivo contra esta instancia de daño."""
        if self._reflexive_resistance_used:
            return
        self._reflexive_resistance_used = True
        # La resistencia se aplica via hook modify_incoming_damage en el target
        target.reflexive_resistance = True
        if ctx and hasattr(ctx, "log"):
            from dnd_sim.core.log import log_line as _log_line
            _log_line(ctx, f"  → Reflexive Resistance: {target.name} gana resistencia a este daño")

    # ---------------------------------------------------------------------
    # Hook: modify_incoming_damage (Nivel 7 Resistance + Nivel 15 Reflexive)
    # ---------------------------------------------------------------------
    def modify_incoming_damage(self, target: Combatant, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Hook: reduce daño entrante al Ranger o al drake.
        
        Nivel 7: Resistance al tipo de esencia del Ranger mientras drake vivo.
        Nivel 15: Reflexive Resistance (una vez por ronda, pick uniforme).
        """
        # Nivel 7: Bond of Fang and Scale - Resistance al tipo de esencia
        if self.has_drake_resistance() and target is self.owner:
            from dnd_sim.core.enums import DamageType, parse_damage_type
            essence_type = parse_damage_type(self.drake_essence)
            if damage_type == essence_type:
                if ctx and hasattr(ctx, "log"):
                    from dnd_sim.core.log import log_line as _log_line
                    _log_line(ctx, f"  → Resistance (Drake): {target.name} reduce daño {essence_type.value} a la mitad")
                return amount // 2
        
        # Nivel 15: Reflexive Resistance - reacción para dar resistencia
        if self.has_reflexive_resistance() and not self._reflexive_resistance_used:
            if target is self.owner or (self.drake and target is self.drake):
                # Decidir con pick uniforme si usar la reacción
                if pick(ctx.rng if ctx else None, [True, False]):
                    self.apply_reflexive_resistance(target, ctx)
                    return amount // 2
        
        return None


def _get_drakewarden_trait(actor: Any) -> DrakewardenFeatures | None:
    """Obtiene el rasgo Drakewarden del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, DrakewardenFeatures):
            return trait
    return None


class CommandDrakeAction(CombatAction):
    """Ordenar al drake (Bonus Action): elige uniformemente entre Bite, Dodge, Help."""

    def __init__(self) -> None:
        self.name = "Command Drake"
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
        trait = _get_drakewarden_trait(actor)
        return trait is not None and trait.drake is not None and trait.drake.alive

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_drakewarden_trait(actor)
        if trait is None:
            return
        # El Ranger elige uniformemente entre Bite, Dodge, Help (si hay enemigo)
        trait.command_drake(context)


class DrakesBreathAction(CombatAction):
    """Drake's Breath (Acción): cono 30 ft, salvación DES, daño de esencia."""

    def __init__(self) -> None:
        self.name = "Drake's Breath"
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
        trait = _get_drakewarden_trait(actor)
        return trait is not None and trait.can_drakes_breath()

    def execute(self, context: Any) -> None:
        actor = context.actor
        trait = _get_drakewarden_trait(actor)
        if trait is None:
            return
        # Por defecto usa el gratis si disponible, sino slot
        free = not trait._breath_used_free
        trait.use_drakes_breath(context, free=free)


def apply_drakewarden(
    pj: Any, level: int | None = None,
    drake_essence: str = "fire",
    drake_mobility: str = "fly",
) -> DrakewardenFeatures:
    """Aplica la subclase Drakewarden al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = DrakewardenFeatures(
        name="Drakewarden (Ranger, Fizban's)",
        level=lvl,
        owner=pj,
        drake_essence=drake_essence,
        drake_mobility=drake_mobility,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Añadir acción bonus para ordenar al drake
    pj.actions = list(getattr(pj, "actions", []) or []) + [CommandDrakeAction()]

    # Añadir acción para Drake's Breath (nivel 11+)
    if lvl >= 11:
        pj.actions = list(pj.actions) + [DrakesBreathAction()]

    # Invocar drake al crear el PJ (simula invocación gratuita pre-combate)
    trait.summon_drake(free=True)

    return trait


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("drakewarden", apply_drakewarden)