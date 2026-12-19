"""Beast Master (PHB 2024) – Ranger Subclass: Primal Companion.

Compañero Primal (Land/Sea/Sky) que escala con el nivel del Ranger.
Actúa en el turno del Ranger (sin iniciativa propia).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.dice import roll_dice
from .....core.randomness import pick
from .....model.combatant import Combatant
from .....model.attack import Attack
from .....core.enums import AttackRange, DamageType
from .....core.abilities import Abilities
from ..features import RangerFeatures
from ....traits.base import Trait
from ....traits.defense import _ve_al_atacante
from .....core.classes.ranger import (
    PRIMAL_COMPANION_KINDS,
    PRIMAL_COMPANION_DAMAGE_TYPES,
    PRIMAL_COMPANION_SIZE,
    PRIMAL_COMPANION_SPEEDS,
    PRIMAL_COMPANION_ABILITIES,
    PRIMAL_COMPANION_SENSES,
    primal_companion_max_hp,
    primal_companion_ac,
    primal_companion_attack_bonus,
    primal_companion_spell_save_dc,
    primal_companion_beasts_strike_damage,
    primal_companion_charge_extra_damage,
    proficiency_bonus,
)
from .....model.actions import CombatAction, ActionType


#: Nombres de visualización por kind
PRIMAL_COMPANION_NAMES: dict[str, str] = {
    "land": "Bestia de la Tierra",
    "sea": "Bestia del Mar",
    "sky": "Bestia del Cielo",
}

#: Descripciones de rasgos especiales por kind
PRIMAL_COMPANION_TRAITS: dict[str, list[str]] = {
    "land": ["Primal Bond", "Charge"],
    "sea": ["Primal Bond", "Amphibious", "Grapple on Hit"],
    "sky": ["Primal Bond", "Flyby"],
}


@dataclass
class BeastMasterFeatures(Trait):
    """Rasgos del Beast Master (nivel 3/7/11/15)."""

    level: int = 3
    owner: Any = field(default=None, repr=False, compare=False)
    companion: Combatant | None = None
    beast_kind: str = "land"
    beast_damage_type: str = "slashing"

    # Estado por combate
    _charge_used_this_turn: bool = field(default=False, init=False, repr=False)
    _hunters_mark_extra_done: bool = field(default=False, init=False, repr=False)
    _force_damage_chosen: bool = field(default=False, init=False, repr=False)
    _beast_commanded_this_turn: bool = field(default=False, init=False, repr=False)

    def __post_init__(self):
        if self.owner is not None:
            self.owner = self.owner

    def reset(self) -> None:
        """Nuevo combate: limpia estado temporal."""
        self._charge_used_this_turn = False
        self._hunters_mark_extra_done = False
        self._force_damage_chosen = False
        self._beast_commanded_this_turn = False

    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Hook: al final del turno del Ranger, la bestia actúa si no fue ordenada.

        PHB 2024: la bestia actúa durante el turno del Ranger. Su única acción
        es Dodge, salvo que el Ranger use Bonus Action o sacrifique un ataque
        para ordenar Beast's Strike. Si el Ranger está Incapacitated, la bestia
        actúa por su cuenta.
        """
        # Solo actuar al final del turno del dueño (el Ranger)
        if actor is not self.owner:
            return
        if self.level < 3 or self.companion is None or not self.companion.alive:
            return

        # Si el Ranger está incapacitado, la bestia actúa por su cuenta
        if self._owner_incapacitated():
            self._beast_acts_independently(ctx)
            return

        # Si la bestia no fue ordenada este turno, hace Dodge
        if not self._beast_commanded_this_turn:
            self._beast_dodges(ctx)

        # Resetear flag para siguiente turno
        self._beast_commanded_this_turn = False

    def _owner_incapacitated(self) -> bool:
        """Verifica si el Ranger tiene la condición Incapacitated."""
        if not self.owner:
            return False
        from .....rules.conditions import Condition
        return Condition.INCAPACITATED in getattr(self.owner, "conditions", {})

    def _beast_dodges(self, ctx: Any) -> None:
        """La bestia toma la acción Dodge (por defecto)."""
        if ctx and hasattr(ctx, "log"):
            from ....core.log import log_line as _log_line
            _log_line(ctx, f"  → {self.companion.name} esquiva (Dodge por defecto)")
        # Dodge: hasta el inicio de su siguiente turno, ataques contra ella tienen desventaja
        # y tiene ventaja en salvaciones de DEX. Se modela via flags en el combatiente.
        self.companion.dodging = True

    def _beast_acts_independently(self, ctx: Any) -> None:
        """Bestia actúa por su cuenta cuando el Ranger está incapacitado."""
        # Elige entre sus acciones elegibles (Beast's Strike, Dodge, Help)
        # Simplificado: ataca si hay objetivo, si no Dodge
        if ctx and hasattr(ctx, "target") and ctx.target is not None:
            self.command_companion(ctx, use_bonus_action=False)
        else:
            self._beast_dodges(ctx)

    def on_creature_death(self, muerto: Any, *, source: Any = None,
                          ctx: Any = None, rng: Any = None) -> None:
        """Hook: si el Ranger muere, la bestia desaparece del combate."""
        if muerto is self.owner and self.companion is not None:
            if ctx and hasattr(ctx, "log"):
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"  → {self.companion.name} desaparece (su Ranger ha muerto)")
            # Marcar bestia como muerta/retirada
            self.companion.hp = 0
            self.companion.alive = False

    def can_summon_companion(self) -> bool:
        """Nivel 3: invocar compañero (1/descanso largo; en simulación: al crear PJ)."""
        return self.level >= 3 and self.companion is None

    def _build_companion(self, ctx: Any = None) -> Combatant:
        """Construye el Combatant del Primal Companion con cifras finales."""
        lvl = self.level
        ranger = self.owner

        # Obtener mod SAB y PB del Ranger
        wis_mod = ranger.abilities.mod("wis")
        pb = proficiency_bonus(lvl)

        # PG máximos
        hp = primal_companion_max_hp(self.beast_kind, lvl)

        # CA = 13 + mod SAB
        ac = primal_companion_ac(wis_mod)

        # Bono de ataque = PB + mod SAB (ataque con hechizo)
        atk_bonus = primal_companion_attack_bonus(pb, wis_mod)

        # CD conjuros = 8 + PB + mod SAB
        spell_dc = primal_companion_spell_save_dc(pb, wis_mod)

        # Daño Beast's Strike
        dmg_str = primal_companion_beasts_strike_damage(
            self.beast_kind, wis_mod, self.beast_damage_type
        )

        # Habilidades base
        str_val, dex_val, con_val, int_val, wis_val, cha_val = PRIMAL_COMPANION_ABILITIES[self.beast_kind]
        abilities = Abilities(str=str_val, dex=dex_val, con=con_val, int=int_val, wis=wis_val, cha=cha_val)

        # Tamaño
        size = PRIMAL_COMPANION_SIZE[self.beast_kind]

        # Velocidades
        speeds = PRIMAL_COMPANION_SPEEDS[self.beast_kind]

        # Tipo de daño elegido
        dmg_type = DamageType[self.beast_damage_type.upper()]

        # Ataque Beast's Strike (cuerpo a cuerpo, 5 ft, bono = ataque con hechizo)
        beasts_strike = Attack(
            name="Beast's Strike",
            damage=dmg_str,
            ability="wis",  # usa mod SAB del Ranger (ataque con hechizo)
            proficient=True,
            attack_bonus=atk_bonus,  # bono fijo = PB + mod SAB
            range_type=AttackRange.MELEE,
            damage_type=dmg_type,
        )

        companion = Combatant(
            name=PRIMAL_COMPANION_NAMES[self.beast_kind],
            max_hp=hp,
            ac=ac,
            abilities=abilities,
            attacks=[beasts_strike],
            proficiency=pb,
            creature_type="beast",
            size=size,
            combatant_type="PLAYER",  # Aliado
        )
        companion.hp = hp

        # Velocidades
        companion.speed = speeds.get("walk", 0)
        if "climb" in speeds:
            companion.climb_speed = speeds["climb"]
        if "swim" in speeds:
            companion.swim_speed = speeds["swim"]
        if "fly" in speeds:
            companion.fly_speed = speeds["fly"]

        # Guardar referencias para rasgos
        companion.ranger_owner = ranger
        companion.primal_companion_kind = self.beast_kind
        companion.primal_companion_damage_type = self.beast_damage_type
        companion.primal_companion_spell_dc = spell_dc
        companion.primal_companion_pb = pb
        companion.primal_companion_wis_mod = wis_mod

        # Sentidos
        sense_type, sense_dist = PRIMAL_COMPANION_SENSES[self.beast_kind]
        if sense_type == "darkvision":
            companion.darkvision = sense_dist

        if ctx is not None:
            from ....core.log import log_line as _log_line
            _log_line(ctx, f"{ranger.name} invoca a {companion.name} ({self.beast_kind}, daño {self.beast_damage_type})")

        return companion

    def summon_companion(self, ctx: Any = None) -> bool:
        """Invoca al Primal Companion."""
        if not self.can_summon_companion():
            return False

        self.companion = self._build_companion(ctx)
        return True

    # --- Primal Bond: la bestia suma PB del Ranger a pruebas y salvaciones ---
    def apply_primal_bond(self, companion: Combatant) -> None:
        """Aplica Primal Bond: suma PB a cualquier prueba/salvación de la bestia."""
        # Se aplica en el motor al hacer pruebas/salvaciones via trait hook
        pass

    # --- Ordenar a la bestia ---
    def command_companion(self, ctx: Any = None, use_bonus_action: bool = True) -> bool:
        """Ordena a la bestia usar Beast's Strike.

        Si use_bonus_action=True: el Ranger gasta su Bonus Action.
        Si use_bonus_action=False: el Ranger sacrifica un ataque (desde nivel 5).
        """
        from .....engine.combat import attack_roll
        if self.level < 3 or self.companion is None or not self.companion.alive:
            return False

        # Marcar que la bestia fue ordenada este turno (evita Dodge por defecto)
        self._beast_commanded_this_turn = True

        # La bestia hace Beast's Strike contra el objetivo del Ranger
        if ctx is not None and hasattr(ctx, "target") and ctx.target is not None:
            target = ctx.target
            # Verificar que la bestia tenga el ataque
            for atk in self.companion.attacks:
                if atk.name == "Beast's Strike":
                    # Nivel 7: elegir Force en lugar de tipo normal (player choice via flag)
                    if self.level >= 7 and self._force_damage_chosen:
                        atk.damage_type = DamageType.FORCE

                    # Realizar el ataque
                    attack_roll(
                        self.companion,
                        target,
                        atk,
                        getattr(ctx, "rng", None),
                        log=getattr(ctx, "log", None),
                        ctx=ctx,
                    )

                    # Nivel 11 Bestial Fury: segundo ataque
                    if self.level >= 11:
                        # Segundo Beast's Strike
                        attack_roll(
                            self.companion,
                            target,
                            atk,
                            getattr(ctx, "rng", None),
                            log=getattr(ctx, "log", None),
                            ctx=ctx,
                        )

                        # Hunter's Mark extra: primera vez por turno que impacta a criatura marcada
                        if not self._hunters_mark_extra_done:
                            # Verificar si el objetivo tiene Hunter's Mark del Ranger
                            if self._target_has_hunters_mark(target, ctx):
                                self._apply_hunters_mark_extra(target, ctx)
                                self._hunters_mark_extra_done = True

                    break

        return True

    def _target_has_hunters_mark(self, target: Combatant, ctx: Any) -> bool:
        """Verifica si el objetivo tiene Hunter's Mark del Ranger."""
        if not hasattr(self.owner, "hunters_mark_target"):
            return False
        return self.owner.hunters_mark_target is target

    def _apply_hunters_mark_extra(self, target: Combatant, ctx: Any) -> None:
        """Aplica daño extra de Hunter's Mark (nivel 11)."""
        # Hunter's Mark = 1d6 (o d10 con Foe Slayer). Usar el dado del simulador.
        from ....core.log import log_line as _log_line
        extra = roll_dice("1d6", ctx.rng if ctx else None)
        if ctx and hasattr(ctx, "log"):
            _log_line(ctx, f"  → Bestial Fury + Hunter's Mark: +{extra} force")
        # Infligir daño force extra
        from ....damage import inflict_damage
        inflict_damage(target, extra, DamageType.FORCE, ctx, attacker=self.companion)

    # --- Nivel 7: Exceptional Training ---
    def choose_beasts_strike_force_damage(self, use_force: bool) -> None:
        """Player choice (nivel 7): next Beast's Strike uses force damage instead of normal type."""
        self._force_damage_chosen = use_force

    def beast_bonus_action_options(self) -> list[str]:
        """Acciones de Bonus Action propia de la bestia (nivel 7): Dodge, Help."""
        # Dash y Disengage no tienen efecto sin posiciones
        options = ["Dodge"]
        # Help si hay enemigo vivo
        if hasattr(self.owner, "enemies_alive") and self.owner.enemies_alive:
            options.append("Help")
        return options

    def beast_takes_bonus_action(self, ctx: Any) -> bool:
        """La bestia usa su Bonus Action (Dodge/Help) tras ser ordenada."""
        if self.level < 7:
            return False
        options = self.beast_bonus_action_options()
        if not options:
            return False
        choice = pick(options, ctx.rng if ctx else None)
        if choice == "Help":
            # Help: el siguiente ataque de un aliado contra enemigo al alcance tiene ventaja
            # Reutilizar implementación existente de Help
            if ctx and hasattr(ctx, "log"):
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"  → {self.companion.name} usa Help (Bonus Action)")
            # Marcar que hay Help disponible para aliados
            self.companion.help_granted = True
        return True

    # --- Nivel 15: Share Spells ---
    def companion_shares_spells(self) -> bool:
        """Nivel 15: hechizos de 'solo tú' afectan al compañero a 30 ft."""
        return self.level >= 15


def apply_beast_master(
    pj: Any, level: int | None = None,
    beast_kind: str = "land",
    beast_damage_type: str = "slashing",
) -> BeastMasterFeatures:
    """Aplica la subclase Beast Master al Ranger."""
    lvl = level if level is not None else getattr(pj, "level", 3)
    lvl = max(3, min(20, int(lvl)))

    trait = BeastMasterFeatures(
        name="Beast Master",
        level=lvl,
        owner=pj,
        beast_kind=beast_kind,
        beast_damage_type=beast_damage_type,
    )
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", []) or []) + [trait]

    # Añadir acción bonus para comandar compañero
    class CommandCompanionAction(CombatAction):
        name: str = "Command Companion"
        action_type: ActionType = ActionType.BONUS_ACTION

        def execute(self, context: Any) -> None:
            actor = context.actor
            trait = _get_beast_master_trait(actor)
            if trait is None:
                return
            # El Ranger elige uniformemente entre Beast's Strike, Dodge, Help (si hay enemigo)
            trait.command_companion(context)

    pj.actions = list(getattr(pj, "actions", []) or []) + [CommandCompanionAction()]

    return trait


def _get_beast_master_trait(actor: Any) -> BeastMasterFeatures | None:
    """Obtiene el rasgo BeastMasterFeatures del actor."""
    for trait in getattr(actor, "traits", []) or []:
        if isinstance(trait, BeastMasterFeatures):
            return trait
    return None


# Registro en el registro de subclases de Ranger
from . import register_ranger_subclass
register_ranger_subclass("beast_master", apply_beast_master)