"""Subclase Oath of Conquest (Juramento de la Conquista, XGTE).

Rasgos por nivel:
- **Channel Divinity: Conquering Presence / Guided Strike** (3): opciones de
  Canalizar Divinidad. Conquering Presence: acción, criaturas 30 pies, save SAB
  o frightened 1 min (no se acercan). Guided Strike: acción bonus, +10 a un
  ataque (tras ver el d20).
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_conquest`` tras ``apply_paladin``.
- **Aura of Conquest** (7): criaturas frightened 10 pies, daño psíquico
  1/turno al inicio del turno del Paladín (si frightened).
- **Scornful Rebuke** (15): al recibir daño, atacante sufre daño psíquico
  = mod CHA (reacción no requerida).
- **Invincible Conqueror** (20): acción, 1 min, resistencias a todo daño,
  ventaja en ataques, crítico 19-20, si reduce a 0 PG hace save CON DC 10
  o cae a 1 PG (1/turno).

Decisiones de simulación:
- Sin posiciones: "a ≤10/30 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Conquering Presence: frightened (Condition.FRIGHTENED), save SAB DC 8 + PB + CHA.
- Guided Strike: +10 al ataque tras ver el d20 (hook modify_attack_modifiers
  o after_attack_roll). 1 uso/turno.
- Aura of Conquest: frightened a enemigos 10 pies (hook on_turn_start),
  daño psíquico = mod CHA al inicio turno Paladín a frightened.
- Scornful Rebuke: daño psíquico = mod CHA al recibir daño (hook
  modify_incoming_damage o after_taking_damage).
- Invincible Conqueror: resistencias a todo daño, ventaja ataques, crítico 19-20,
  cheat death (save CON DC 10, 1/turno).
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    MAX_LEVEL,
    MIN_LEVEL,
    PALADIN_SUBCLASS_LEVEL,
)
from .....core.log import log_line as _log_line
from ....conditions import Condition, apply_condition, remove_condition
from ....traits.base import Trait
from ..features import _añadir_hechizos_dominio_genérico, _encadenar_hooks, _rasgo

_RNG_CREACION = random.Random(0)

#: Hechizos de juramento (XGTE) por nivel de acceso.
CONQUEST_OATH_SPELLS: dict[int, list[str]] = {
    3: ["armor_of_agathys", "command"],
    5: ["hold_person", "spiritual_weapon"],
    9: ["bestow_curse", "fear"],
    13: ["dominate_person", "stoneskin"],
    17: ["cloudkill", "dominate_monster"],
}


@dataclass
class ConquestFeatures(Trait):
    """Rasgos del Juramento de la Conquista y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Conquering Presence (Channel Divinity): frightened 1 min
    conquering_presence_targets: list = field(default_factory=list, repr=False)
    conquering_presence_ends: int = 0

    # Guided Strike (Channel Divinity): +10 a ataque
    guided_strike_pending: bool = False

    # Aura of Conquest (7): frightened 10 pies, daño psíquico inicio turno
    # Scornful Rebuke (15): daño psíquico = mod CHA al recibir daño

    # Invincible Conqueror (20): resistencias todo, ventaja ataques, crítico 19-20, cheat death
    invincible_conqueror_active: bool = False
    invincible_conqueror_ends: int = 0
    invincible_conqueror_used: bool = False  # 1/descanso largo
    cheat_death_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.conquering_presence_targets.clear()
        self.conquering_presence_ends = 0
        self.guided_strike_pending = False
        self.invincible_conqueror_active = False
        self.invincible_conqueror_ends = 0
        self.cheat_death_used_this_turn = False
        # invincible_conqueror_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Aura of Conquest daño psíquico; Invincible Conqueror duración."""
        owner = self.owner
        if owner is None:
            return

        # Aura of Conquest: daño psíquico a frightened al inicio de turno
        if self.level >= 7:
            cha_mod = max(0, getattr(owner.abilities, "mod", lambda x: 0)("cha"))
            if cha_mod > 0 and ctx and hasattr(ctx, "combatants"):
                for c in ctx.combatants:
                    if getattr(c, "dead", False):
                        continue
                    if c is owner:
                        continue
                    hostil = getattr(owner, "is_hostile_to", None)
                    if hostil is not None and not hostil(c):
                        continue
                    # Verificar si está frightened
                    if getattr(c, "conditions", None) and c.conditions.has(Condition.FRIGHTENED):
                        antes = c.hp
                        c.hp = max(0, antes - cha_mod)
                        _log_line(
                            ctx,
                            f"{owner.name} Aura of Conquest: {c.name} "
                            f"{cha_mod} psíquico (HP {c.hp}/{c.max_hp})",
                        )
                        if c.hp <= 0 and antes > 0:
                            apply_condition(c, Condition.UNCONSCIOUS, ctx)

        # Invincible Conqueror: duración 1 min (10 rondas)
        if self.invincible_conqueror_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.invincible_conqueror_ends:
                self.invincible_conqueror_active = False
                _log_line(ctx, f"{owner.name} Invincible Conqueror termina")
            self.cheat_death_used_this_turn = False

        # Conquering Presence: objetivos repiten save SAB al final de SU turno
        if self.conquering_presence_targets:
            targets_to_remove = []
            for target in self.conquering_presence_targets:
                if target is actor:
                    ctx_round = getattr(ctx, "round", 1)
                    if ctx_round >= self.conquering_presence_ends:
                        remove_condition(target, Condition.FRIGHTENED, ctx)
                        targets_to_remove.append(target)
                        _log_line(
                            ctx,
                            f"{owner.name} Conquering Presence termina en {target.name} (duración)",
                        )
                    else:
                        dc = (
                            8
                            + owner.proficiency
                            + getattr(owner.abilities, "mod", lambda x: 0)("cha")
                        )
                        save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
                        save_prof = getattr(target, "save_proficiencies", set())
                        if "wis" in save_prof:
                            save_bonus += target.proficiency
                        rng = getattr(ctx, "rng", None) if ctx else None
                        if rng is None:
                            import random as _r

                            rng = _r.Random()
                        roll = rng.randint(1, 20) + save_bonus
                        if roll >= dc:
                            remove_condition(target, Condition.FRIGHTENED, ctx)
                            targets_to_remove.append(target)
                            _log_line(
                                ctx,
                                f"{target.name} sale de Conquering Presence (save {roll} vs DC {dc})",  # noqa: E501
                            )
                        else:
                            _log_line(
                                ctx,
                                f"{target.name} sigue frightened por Conquering Presence (save {roll} vs DC {dc})",  # noqa: E501
                            )
            for t in targets_to_remove:
                self.conquering_presence_targets.remove(t)

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: reset cheat death."""
        if actor is self.owner:
            self.cheat_death_used_this_turn = False

    # --- Conquering Presence (Channel Divinity) ---
    def can_conquering_presence(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Conquering Presence? (nivel 3, tiene CD, hay objetivos)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        return not (rasgo_base is None or rasgo_base.channel_divinity_current <= 0)

    def activate_conquering_presence(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Conquering Presence: criaturas 30 pies, save SAB frightened 1 min."""
        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return
        rasgo_base.channel_divinity_used += 1

        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        if not ctx or not hasattr(ctx, "combatants"):
            return

        for c in ctx.combatants:
            if getattr(c, "dead", False):
                continue
            if c is owner:
                continue
            hostil = getattr(owner, "is_hostile_to", None)
            if hostil is not None and not hostil(c):
                continue

            save_bonus = getattr(c.abilities, "mod", lambda x: 0)("wis")
            save_prof = getattr(c, "save_proficiencies", set())
            if "wis" in save_prof:
                save_bonus += c.proficiency
            roll = rng.randint(1, 20) + save_bonus

            if roll >= dc:
                continue
            apply_condition(c, Condition.FRIGHTENED, ctx)
            ctx_round = getattr(ctx, "round", 1)
            self.conquering_presence_targets.append(c)
            self.conquering_presence_ends = ctx_round + 10 - 1
            _log_line(
                ctx,
                f"{owner.name} Conquering Presence: {c.name} frightened "
                f"(save {roll} vs DC {dc}, hasta ronda {self.conquering_presence_ends})",
            )

    # --- Guided Strike (Channel Divinity) ---
    def can_guided_strike(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Guided Strike? (nivel 3, tiene CD)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        return not (rasgo_base is None or rasgo_base.channel_divinity_current <= 0)

    def activate_guided_strike(self, ctx: Any, rng: Any) -> bool:
        """Activa Guided Strike: +10 al siguiente ataque (tras ver d20)."""
        if not self.can_guided_strike(ctx, rng):
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        rasgo_base.channel_divinity_used += 1
        self.guided_strike_pending = True
        _log_line(ctx, f"{owner.name} Guided Strike: +10 al siguiente ataque")
        return True

    def guided_strike_bonus(self) -> int:
        """Bonus +10 si Guided Strike pendiente."""
        return 10 if self.guided_strike_pending else 0

    def consume_guided_strike(self) -> None:
        """Consume Guided Strike tras usarlo."""
        self.guided_strike_pending = False

    # --- Aura of Conquest (7) ---
    def aura_of_conquest_frighten_applies(self, target: Any) -> bool:
        """True si target es enemigo a ≤10 pies (cobertura 1.0)."""
        if self.level < 7:
            return False
        if target is self.owner:
            return False
        owner = self.owner
        if owner is None:
            return False
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and not hostil(target):
            return False
        return not getattr(target, "dead", False)

    # --- Scornful Rebuke (15) ---
    def scornful_rebuke_damage(self) -> int:
        """Daño psíquico = mod CHA (Scornful Rebuke)."""
        if self.level < 15:
            return 0
        owner = self.owner
        if owner is None:
            return 0
        return max(0, getattr(owner.abilities, "mod", lambda x: 0)("cha"))

    # --- Invincible Conqueror (20) ---
    def can_invincible_conqueror(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Invincible Conqueror? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.invincible_conqueror_used:
            return False
        return not self.invincible_conqueror_active

    def activate_invincible_conqueror(self, ctx: Any, rng: Any) -> bool:
        """Activa Invincible Conqueror: acción, 1 min, 1/descanso largo."""
        if not self.can_invincible_conqueror(ctx, rng):
            return False
        self.invincible_conqueror_active = True
        self.invincible_conqueror_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.invincible_conqueror_ends = ctx_round + 10 - 1
        owner = self.owner
        _log_line(
            ctx,
            f"{owner.name} activa Invincible Conqueror "
            f"(hasta ronda {self.invincible_conqueror_ends})",
        )
        return True

    def invincible_conqueror_resistances(self) -> tuple[str, ...]:
        """Resistencias a TODO daño (Invincible Conqueror)."""
        if not self.invincible_conqueror_active:
            return ()
        # Resistencia a todo: representamos como tupla especial
        return ("all",)

    def invincible_conqueror_advantage_attacks(self) -> bool:
        """Ventaja en ataques (Invincible Conqueror)."""
        return self.invincible_conqueror_active

    def invincible_conqueror_crit_range(self) -> int:
        """Críticos en 19-20 (Invincible Conqueror)."""
        return 19 if self.invincible_conqueror_active else 20

    def can_cheat_death(self, damage: int) -> bool:
        """True si Invincible Conqueror activo, no usado este turno, daño reduciría a 0."""
        if not self.invincible_conqueror_active:
            return False
        if self.cheat_death_used_this_turn:
            return False
        owner = self.owner
        if owner is None:
            return False
        return owner.hp - damage <= 0

    def apply_cheat_death(self, ctx: Any, rng: Any) -> bool:
        """Save CON DC 10: éxito = cae a 1 PG; fallo = inconsciente normal."""
        owner = self.owner
        if owner is None:
            return False

        self.cheat_death_used_this_turn = True
        dc = 10
        con_mod = getattr(owner.abilities, "mod", lambda x: 0)("con")
        save_prof = getattr(owner, "save_proficiencies", set())
        if "con" in save_prof:
            con_mod += owner.proficiency
        roll = rng.randint(1, 20) + con_mod

        if roll >= dc:
            owner.hp = 1
            _log_line(
                ctx,
                f"{owner.name} Invincible Conqueror cheat death: "
                f"save CON {roll} vs DC {dc}, cae a 1 PG",
            )
            remove_condition(owner, Condition.UNCONSCIOUS, ctx)
            return True
        else:
            _log_line(
                ctx,
                f"{owner.name} Invincible Conqueror cheat death falla: save CON {roll} vs DC {dc}",
            )
            return False

    def modify_attack_modifiers(
        self,
        mods: Any,
        attacker: Any,
        target: Any,
        rango: Any,
        ctx: Any = None,
        rng: Any = None,
        atk: Any = None,
    ) -> None:
        """Guided Strike +10; Invincible Conqueror ventaja + crítico 19-20."""
        owner = self.owner
        if owner is None:
            return

        # Guided Strike: +10 al ataque si pendiente y el atacante es el Paladín
        if self.guided_strike_pending and attacker is owner:
            mods.attack_bonus = getattr(mods, "attack_bonus", 0) + 10
            self.consume_guided_strike()

        # Invincible Conqueror: ventaja en ataques + crítico 19-20
        if self.invincible_conqueror_active and attacker is owner:
            mods.advantage = True
            mods.crit_range = min(getattr(mods, "crit_range", 20), 19)

    def modify_incoming_damage(
        self, target: Any, amount: int, damage_type: Any, source: Any, ctx: Any = None
    ) -> int | None:
        """Invincible Conqueror: resistencia a TODO daño; cheat death."""
        owner = self.owner
        if owner is None:
            return None

        # Invincible Conqueror: resistencia a TODO daño
        if self.invincible_conqueror_active and target is owner:
            # Cheat death: si daño reduciría a 0
            if self.can_cheat_death(amount) and self.apply_cheat_death(
                ctx, getattr(ctx, "rng", None)
            ):
                return 0  # Daño anulado (cae a 1 PG via cheat death)
            return amount // 2  # Resistencia a todo

        return None


def apply_conquest(
    pj: Any, level: int | None = None, lista: Any = None, rng: Any = None
) -> ConquestFeatures:
    """Aplica el Juramento de la Conquista al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``ConquestFeatures`` en ``pj.traits``.
    - Añade opciones "Conquering Presence" y "Guided Strike" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of Conquest requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, CONQUEST_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = ConquestFeatures(name="Oath of Conquest", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(
        rasgo_base,
        trait,
        {
            "modify_attack_modifiers": "accumulate",
            "modify_incoming_damage": "modify",
            "on_turn_start": "chain",
        },
    )

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["CONQUEST_OATH_SPELLS", "ConquestFeatures", "apply_conquest"]
