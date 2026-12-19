"""Subclase Oath of Redemption (Juramento de la Redención, XGTE).

Rasgos por nivel:
- **Channel Divinity: Emissary of Peace / Rebuke the Violent** (3): opciones de
  Canalizar Divinidad. Emissary of Peace: acción bonus, 1 min, ventaja en
  Persuasión, enemigos 30 pies save SAB o no pueden atacarte (turno).
  Rebuke the Violent: reacción al recibir daño, atacante save SAB o daño
  radiante = daño recibido (máx 5 * nivel).
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_redemption`` tras ``apply_paladin``.
- **Aura of the Guardian** (7): reacción al aliado 10 pies recibir daño:
  el Paladín toma el daño en su lugar (resistencias aplican).
- **Protective Spirit** (15): al inicio turno, cura 1d6 + mod CHA a aliados
  30 pies con PG < mitad (1/turno por aliado).
- **Emissary of Redemption** (20): acción, 1 min, resistencia a TODO daño,
  si atacado con melee, atacante save SAB o daño radiante = daño infligido.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Emissary of Peace: ventaja Persuasión (dato), enemigos save SAB o no pueden
  atacar al Paladín (hook modify_attack_modifiers: desventaja o auto-fallo).
- Rebuke the Violent: reacción, daño radiante = daño recibido (cap 5*nivel).
- Aura of the Guardian: como Divine Allegiance (Crown), intercepta daño a aliado.
- Protective Spirit: cura 1d6 + CHA a aliados bloodied 30 pies al inicio turno.
- Emissary of Redemption: resistencia a TODO daño, reflejo melee (save SAB,
  daño radiante = daño infligido).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    PALADIN_SUBCLASS_LEVEL,
)
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....spells import aplicar_lanzamiento
from ..features import PaladinFeatures, _rasgo, _añadir_hechizos_dominio_genérico, _encadenar_hooks
from ....conditions import Condition, apply_condition, remove_condition
from ....traits.base import Trait

_RNG_CREACION = random.Random(0)

#: Hechizos de juramento (XGTE) por nivel de acceso.
REDEMPTION_OATH_SPELLS: dict[int, list[str]] = {
    3: ["sanctuary", "sleep"],
    5: ["calm_emotions", "hold_person"],
    9: ["counterspell", "hypnotic_pattern"],
    13: ["oath_of_devotion", "stoneskin"],
    17: ["hold_monster", "wall_of_force"],
}


@dataclass
class RedemptionFeatures(Trait):
    """Rasgos del Juramento de la Redención y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Emissary of Peace (Channel Divinity): 1 min, ventaja Persuasión, enemigos no atacan
    emissary_of_peace_active: bool = False
    emissary_of_peace_ends: int = 0

    # Rebuke the Violent (Channel Divinity): reacción, reflejo daño radiante
    # Aura of the Guardian (7): reacción tomar daño por aliado
    # Protective Spirit (15): cura 1d6 + CHA a bloodied al inicio turno
    protective_spirit_used: list = field(default_factory=list, repr=False)

    # Emissary of Redemption (20): resistencia todo, reflejo melee radiante
    emissary_of_redemption_active: bool = False
    emissary_of_redemption_ends: int = 0
    emissary_of_redemption_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.emissary_of_peace_active = False
        self.emissary_of_peace_ends = 0
        self.protective_spirit_used.clear()
        self.emissary_of_redemption_active = False
        self.emissary_of_redemption_ends = 0
        # emissary_of_redemption_used NO se resetea (1/descanso largo)

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: reset protective_spirit_used."""
        if actor is self.owner:
            self.protective_spirit_used.clear()

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Protective Spirit cura bloodied; Emissary of Redemption duración."""
        owner = self.owner
        if owner is None:
            return

        # Protective Spirit (15): cura 1d6 + CHA a aliados bloodied 30 pies
        if self.level >= 15:
            cha_mod = max(0, getattr(owner.abilities, "mod", lambda x: 0)("cha"))
            if cha_mod > 0 and ctx and hasattr(ctx, "combatants"):
                rng = getattr(ctx, "rng", None)
                for c in ctx.combatants:
                    if getattr(c, "dead", False):
                        continue
                    if c in self.protective_spirit_used:
                        continue
                    hostil = getattr(owner, "is_hostile_to", None)
                    if hostil is not None and hostil(c):
                        continue
                    if c.hp > 0 and c.hp <= c.max_hp // 2:
                        heal = roll_dice("1d6", rng) + cha_mod
                        antes = c.hp
                        c.hp = min(c.max_hp, antes + heal)
                        self.protective_spirit_used.append(c)
                        _log_line(ctx, f"{owner.name} Protective Spirit: {c.name} "
                                       f"+{heal} PG (HP {c.hp}/{c.max_hp})")

        # Emissary of Peace: duración 1 min (10 rondas)
        if self.emissary_of_peace_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.emissary_of_peace_ends:
                self.emissary_of_peace_active = False
                _log_line(ctx, f"{owner.name} Emissary of Peace termina")

        # Emissary of Redemption: duración 1 min (10 rondas)
        if self.emissary_of_redemption_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.emissary_of_redemption_ends:
                self.emissary_of_redemption_active = False
                _log_line(ctx, f"{owner.name} Emissary of Redemption termina")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: reset protective_spirit_used."""
        if actor is self.owner:
            self.protective_spirit_used.clear()

    # --- Emissary of Peace (Channel Divinity) ---
    def can_emissary_of_peace(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Emissary of Peace? (nivel 3, tiene CD, no activo)."""
        if self.level < 3:
            return False
        if self.emissary_of_peace_active:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def activate_emissary_of_peace(self, ctx: Any, rng: Any) -> bool:
        """Activa Emissary of Peace: acción bonus, 1 min."""
        if not self.can_emissary_of_peace(ctx, rng):
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        rasgo_base.channel_divinity_used += 1
        self.emissary_of_peace_active = True
        ctx_round = getattr(ctx, "round", 1)
        self.emissary_of_peace_ends = ctx_round + 10 - 1
        _log_line(ctx, f"{owner.name} activa Emissary of Peace "
                       f"(hasta ronda {self.emissary_of_peace_ends})")
        return True

    def emissary_of_peace_protects(self, attacker: Any) -> bool:
        """True si atacante debe save SAB o no puede atacar al Paladín."""
        if not self.emissary_of_peace_active:
            return False
        if attacker is self.owner:
            return False
        owner = self.owner
        if owner is None:
            return False
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is None or not hostil(attacker):
            return False
        return True

    # --- Rebuke the Violent (Channel Divinity) ---
    def can_rebuke_the_violent(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Rebuke the Violent? (nivel 3, tiene CD)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def apply_rebuke_the_violent(self, attacker: Any, damage: int, ctx: Any, rng: Any) -> int:
        """Reacción: atacante save SAB o daño radiante = daño recibido (cap 5*nivel)."""
        if not self.can_rebuke_the_violent(ctx, rng):
            return 0

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return 0

        rasgo_base.channel_divinity_used += 1

        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        save_bonus = getattr(attacker.abilities, "mod", lambda x: 0)("wis")
        save_prof = getattr(attacker, "save_proficiencies", set())
        if "wis" in save_prof:
            save_bonus += attacker.proficiency
        roll = rng.randint(1, 20) + save_bonus

        reflected = min(damage, 5 * self.level)

        if roll >= dc:
            _log_line(ctx, f"{owner.name} Rebuke the Violent: {attacker.name} save exitoso "
                           f"({roll} vs DC {dc})")
            return 0

        # Falló: daño radiante reflejado
        _log_line(ctx, f"{owner.name} Rebuke the Violent: {attacker.name} "
                       f"{reflected} radiante reflejado (save {roll} vs DC {dc})")
        return reflected

    # --- Aura of the Guardian (7) ---
    def can_aura_of_the_guardian(self, target: Any, damage: int, ctx: Any) -> bool:
        """True si puede usar Aura of the Guardian: aliado 10 pies, daño > 0."""
        if self.level < 7:
            return False
        if target is self.owner:
            return False
        owner = self.owner
        if owner is None:
            return False
        if damage <= 0:
            return False
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return False
        if getattr(target, "dead", False):
            return False
        return True

    def apply_aura_of_the_guardian(self, target: Any, damage: int, damage_type: Any, ctx: Any) -> int:
        """Intercepta daño: el Paladín lo toma en su lugar. Retorna daño tomado."""
        owner = self.owner
        if owner is None:
            return 0
        _log_line(ctx, f"{owner.name} Aura of the Guardian: toma {damage} daño por {target.name}")
        return damage

    # --- Protective Spirit (15) ---
    # Se maneja en on_turn_start

    # --- Emissary of Redemption (20) ---
    def can_emissary_of_redemption(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Emissary of Redemption? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.emissary_of_redemption_used:
            return False
        if self.emissary_of_redemption_active:
            return False
        return True

    def activate_emissary_of_redemption(self, ctx: Any, rng: Any) -> bool:
        """Activa Emissary of Redemption: acción, 1 min, 1/descanso largo."""
        if not self.can_emissary_of_redemption(ctx, rng):
            return False
        self.emissary_of_redemption_active = True
        self.emissary_of_redemption_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.emissary_of_redemption_ends = ctx_round + 10 - 1
        owner = self.owner
        _log_line(ctx, f"{owner.name} activa Emissary of Redemption "
                       f"(hasta ronda {self.emissary_of_redemption_ends})")
        return True

    def emissary_of_redemption_resistances(self) -> tuple[str, ...]:
        """Resistencias a TODO daño (Emissary of Redemption)."""
        if not self.emissary_of_redemption_active:
            return ()
        return ("all",)

    def emissary_of_redemption_reflect(self, attacker: Any, damage: int, ctx: Any, rng: Any) -> int:
        """Reflejo melee: atacante save SAB o daño radiante = daño infligido."""
        if not self.emissary_of_redemption_active:
            return 0
        owner = self.owner
        if owner is None:
            return 0
        # Solo ataques melee (heurística)
        # ctx.last_attack_range o similar
        is_melee = True  # default asumiendo melee para reflejo
        if not is_melee:
            return 0

        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        save_bonus = getattr(attacker.abilities, "mod", lambda x: 0)("wis")
        save_prof = getattr(attacker, "save_proficiencies", set())
        if "wis" in save_prof:
            save_bonus += attacker.proficiency
        roll = rng.randint(1, 20) + save_bonus

        if roll >= dc:
            return 0

        _log_line(ctx, f"{owner.name} Emissary of Redemption: {attacker.name} "
                       f"{damage} radiante reflejado (save {roll} vs DC {dc})")
        return damage

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Emissary of Peace: enemigos tienen desventaja o no pueden atacar al Paladín."""
        if self.emissary_of_peace_active and self.emissary_of_peace_protects(attacker):
            # Enemigos no pueden atacar al Paladín (auto-fallo)
            # Representado como desventaja extrema o AC bonus
            mods.attack_bonus = getattr(mods, "attack_bonus", 0) - 20

    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Aura of the Guardian: intercepta daño a aliado.
        Emissary of Redemption: resistencia a TODO daño."""
        owner = self.owner
        if owner is None:
            return None

        # Aura of the Guardian: interceptar daño a aliado
        if target is not owner and self.level >= 7:
            if self.can_aura_of_the_guardian(target, amount, ctx):
                taken = self.apply_aura_of_the_guardian(target, amount, damage_type, ctx)
                # El daño original al objetivo se anula
                return 0

        # Emissary of Redemption: resistencia a TODO daño
        if self.emissary_of_redemption_active and target is owner:
            return amount // 2

        return None


def apply_redemption(pj: Any, level: int | None = None,
                     lista: Any = None, rng: Any = None) -> RedemptionFeatures:
    """Aplica el Juramento de la Redención al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``RedemptionFeatures`` en ``pj.traits``.
    - Añade opciones "Emissary of Peace" y "Rebuke the Violent" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of Redemption requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, REDEMPTION_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = RedemptionFeatures(name="Oath of Redemption", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(rasgo_base, trait, {
        "modify_attack_modifiers": "accumulate",
        "modify_incoming_damage": "modify",
        "on_turn_start": "chain",
    })

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["REDEMPTION_OATH_SPELLS", "RedemptionFeatures", "apply_redemption"]