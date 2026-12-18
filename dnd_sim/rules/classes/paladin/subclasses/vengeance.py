"""Subclase Oath of Vengeance (Juramento de Venganza, PHB 2024).

Rasgos por nivel:
- **Channel Divinity: Abjure Enemy / Vow of Enmity** (3): opciones de
  Canalizar Divinidad. Abjure Enemy: acción, objetivo 60 pies, save SAB
  o frightened 1 min (repite save al final turnos, no se acerca).
  Vow of Enmity: acción bonus, objetivo 10 pies, ventaja en ataques
  contra él 1 min (puede cambiar objetivo con acción bonus).
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_vengeance`` tras ``apply_paladin``.
- **Relentless Avenger** (7): reacción al ser atacado cuerpo a cuerpo:
  mover hasta 10 pies (sin oportunidad) y atacar al agresor si alcanza.
- **Soul of Vengeance** (15): reacción cuando enemigo votado (Vow of Enmity)
  falla ataque contra ti: atacas al enemigo (si alcanza).
- **Avenging Angel** (20): acción, 1 hora, alas volar 60 pies, aura 30 pies
  miedo (save SAB frightened 1 min), ataques cuerpo a cuerpo alcance +10 pies.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30/60 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Abjure Enemy: aplica Condition.FRIGHTENED (save SAB DC 8 + PB + CHA),
  repite save al final de cada turno del objetivo; objetivo no se acerca
  (dato: frightened ya da desventaja y no puede acercarse voluntariamente).
- Vow of Enmity: marca ``vow_of_enmity_target`` con ventaja en ataques
  contra él; puede cambiar con acción bonus.
- Relentless Avenger: hook ``on_reaction`` o ``after_being_attacked``;
  mueve (sin oportunidad) y contraataca si alcanza. En simulación sin
  posiciones: si el atacante es cuerpo a cuerpo, contraataca automático.
- Soul of Vengeance: cuando ``vow_of_enmity_target`` falla ataque contra
  el Paladín, reacción para atacar de vuelta.
- Avenging Angel: estado ``avenging_angel_active`` con ``avenging_angel_ends``
  (ronda + 600 - 1 = 1 hora = 600 rondas). Hooks: on_turn_start (aura miedo),
  modify_attack_reach (alcance +10 pies), grant_save_modifiers (enemigos desventaja).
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

#: Hechizos de juramento (PHB 2024) por nivel de acceso.
VENGEANCE_OATH_SPELLS: dict[int, list[str]] = {
    3: ["bane", "hunter's_mark"],
    5: ["hold_person", "misty_step"],
    9: ["haste", "protection_from_energy"],
    13: ["banishment", "dimension_door"],
    17: ["hold_monster", "scrying"],
}


@dataclass
class VengeanceFeatures(Trait):
    """Rasgos del Juramento de Venganza y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Vow of Enmity (Channel Divinity): objetivo con ventaja en ataques
    vow_of_enmity_target: Any = field(default=None, repr=False)
    vow_of_enmity_ends: int = 0

    # Abjure Enemy (Channel Divinity): objetivo frightened
    abjure_enemy_target: Any = field(default=None, repr=False)
    abjure_enemy_ends: int = 0

    # Relentless Avenger (7): reacción contraataque
    # Soul of Vengeance (15): reacción contraatque a voto
    # Avenging Angel (20): alas, aura miedo, alcance +10 pies
    avenging_angel_active: bool = False
    avenging_angel_ends: int = 0
    avenging_angel_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.vow_of_enmity_target = None
        self.vow_of_enmity_ends = 0
        self.abjure_enemy_target = None
        self.abjure_enemy_ends = 0
        self.avenging_angel_active = False
        self.avenging_angel_ends = 0
        # avenging_angel_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Avenging Angel aura miedo; Abjure Enemy save."""
        owner = self.owner
        if owner is None:
            return

        # Avenging Angel: aura miedo 30 pies al inicio de turno
        if self.avenging_angel_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.avenging_angel_ends:
                self.avenging_angel_active = False
                _log_line(ctx, f"{owner.name} Avenging Angel termina")
            else:
                dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
                for c in getattr(ctx, "combatants", []) or []:
                    if c is owner or getattr(c, "dead", False):
                        continue
                    hostil = getattr(owner, "is_hostile_to", None)
                    if hostil is not None and not hostil(c):
                        continue
                    # Save SAB
                    save_bonus = getattr(c.abilities, "mod", lambda x: 0)("wis")
                    save_prof = getattr(c, "save_proficiencies", set())
                    if "wis" in save_prof:
                        save_bonus += c.proficiency
                    rng = getattr(ctx, "rng", None) if ctx else None
                    if rng is None:
                        import random as _r

                        rng = _r.Random()
                    roll = rng.randint(1, 20) + save_bonus
                    if roll < dc:
                        apply_condition(c, Condition.FRIGHTENED, ctx)
                        _log_line(
                            ctx,
                            f"{owner.name} Avenging Angel: {c.name} "
                            f"frightened (save {roll} vs DC {dc})",
                        )

        # Abjure Enemy: objetivo repite save SAB al final de SU turno
        if self.abjure_enemy_target is not None:
            target = self.abjure_enemy_target
            if target is actor:  # Al final del turno del objetivo
                ctx_round = getattr(ctx, "round", 1)
                if ctx_round >= self.abjure_enemy_ends:
                    remove_condition(target, Condition.FRIGHTENED, ctx)
                    self.abjure_enemy_target = None
                    _log_line(ctx, f"{owner.name} Abjure Enemy termina en {target.name} (duración)")
                else:
                    # Repetir save SAB
                    dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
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
                        self.abjure_enemy_target = None
                        _log_line(
                            ctx, f"{target.name} sale de Abjure Enemy (save {roll} vs DC {dc})"
                        )
                    else:
                        _log_line(
                            ctx,
                            f"{target.name} sigue frightened por Abjure Enemy (save {roll} vs DC {dc})",  # noqa: E501
                        )

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: decrementar Vow of Enmity."""
        if self.vow_of_enmity_target is not None and actor is self.owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.vow_of_enmity_ends:
                self.vow_of_enmity_target = None
                _log_line(ctx, f"{actor.name} Vow of Enmity termina")

    # --- Vow of Enmity (Channel Divinity) ---
    def can_vow_of_enmity(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Vow of Enmity? (nivel 3, tiene CD)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        return not (rasgo_base is None or rasgo_base.channel_divinity_current <= 0)

    def activate_vow_of_enmity(self, ctx: Any, rng: Any, target: Any) -> bool:
        """Activa Vow of Enmity: acción bonus, objetivo 10 pies, ventaja ataques 1 min."""
        if not self.can_vow_of_enmity(ctx, rng):
            return False
        if target is None:
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        rasgo_base.channel_divinity_used += 1
        self.vow_of_enmity_target = target
        ctx_round = getattr(ctx, "round", 1)
        self.vow_of_enmity_ends = ctx_round + 10 - 1
        _log_line(
            ctx,
            f"{owner.name} Vow of Enmity sobre {target.name} "
            f"(hasta ronda {self.vow_of_enmity_ends})",
        )
        return True

    def vow_of_enmity_advantage(self, attacker: Any, target: Any) -> bool:
        """True si ``attacker`` es el Paladín y ``target`` es el voto."""
        if self.vow_of_enmity_target is None:
            return False
        if attacker is not self.owner:
            return False
        return target is self.vow_of_enmity_target

    # --- Abjure Enemy (Channel Divinity) ---
    def can_abjure_enemy(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Abjure Enemy? (nivel 3, tiene CD)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        return not (rasgo_base is None or rasgo_base.channel_divinity_current <= 0)

    def activate_abjure_enemy(self, ctx: Any, rng: Any, target: Any) -> bool:
        """Activa Abjure Enemy: acción, objetivo 60 pies, save SAB frightened 1 min."""
        if not self.can_abjure_enemy(ctx, rng):
            return False
        if target is None:
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        # Save SAB
        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
        save_prof = getattr(target, "save_proficiencies", set())
        if "wis" in save_prof:
            save_bonus += target.proficiency
        roll = rng.randint(1, 20) + save_bonus

        rasgo_base.channel_divinity_used += 1

        if roll >= dc:
            _log_line(
                ctx, f"{owner.name} Abjure Enemy: {target.name} save exitoso ({roll} vs DC {dc})"
            )
            return True

        # Falló: frightened 1 minuto (10 rondas)
        apply_condition(target, Condition.FRIGHTENED, ctx)
        ctx_round = getattr(ctx, "round", 1)
        self.abjure_enemy_target = target
        self.abjure_enemy_ends = ctx_round + 10 - 1
        _log_line(
            ctx,
            f"{owner.name} Abjure Enemy: {target.name} frightened "
            f"(save {roll} vs DC {dc}, hasta ronda {self.abjure_enemy_ends})",
        )
        return True

    # --- Relentless Avenger (7) ---
    def can_relentless_avenger(self, attacker: Any, ctx: Any) -> bool:
        """True si puede contraatacar: nivel 7+, atacado cuerpo a cuerpo."""
        if self.level < 7:
            return False
        if attacker is self.owner:
            return False
        # Verificar que el ataque fue cuerpo a cuerpo (heurística: range == "melee")
        atk = getattr(ctx, "last_attack", None)
        return not (atk is not None and getattr(atk, "range", "") != "melee")

    def apply_relentless_avenger(self, attacker: Any, ctx: Any, rng: Any) -> bool:
        """Reacción: mueve (sin oportunidad) y ataca al agresor si alcanza."""
        if not self.can_relentless_avenger(attacker, ctx):
            return False
        owner = self.owner
        # Sin posiciones: si es melee, contraataca automático
        # Usar ataque base del Paladín
        from dnd_sim.model.actions import AttackAction

        # Buscar primer ataque del Paladín
        atk_action = None
        for action in getattr(owner, "actions", []) or []:
            if isinstance(action, AttackAction):
                atk_action = action
                break
        if atk_action is None:
            return False
        # Ejecutar contraataque
        _log_line(ctx, f"{owner.name} Relentless Avenger contraataca a {attacker.name}")
        # Simular ataque (reutilizar lógica de ataque)
        from dnd_sim.engine.combat.attack import resolve_attack

        # Crear contexto mínimo para el contraataque
        class MiniCtx:
            pass

        mini_ctx = MiniCtx()
        mini_ctx.actor = owner
        mini_ctx.target = attacker
        mini_ctx.combatants = getattr(ctx, "combatants", [])
        mini_ctx.rng = rng
        mini_ctx.round = getattr(ctx, "round", 1)
        resolve_attack(mini_ctx, atk_action)
        return True

    # --- Soul of Vengeance (15) ---
    def can_soul_of_vengeance(self, attacker: Any, ctx: Any) -> bool:
        """True si enemigo votado falla ataque contra el Paladín."""
        if self.level < 15:
            return False
        if self.vow_of_enmity_target is None:
            return False
        if attacker is not self.vow_of_enmity_target:
            return False
        # ctx.last_attack_result debería indicar si falló
        hit = getattr(ctx, "last_attack_hit", True)
        return not hit

    def apply_soul_of_vengeance(self, attacker: Any, ctx: Any, rng: Any) -> bool:
        """Reacción: ataca al enemigo votado que falló."""
        if not self.can_soul_of_vengeance(attacker, ctx):
            return False
        owner = self.owner
        from dnd_sim.model.actions import AttackAction

        atk_action = None
        for action in getattr(owner, "actions", []) or []:
            if isinstance(action, AttackAction):
                atk_action = action
                break
        if atk_action is None:
            return False
        _log_line(ctx, f"{owner.name} Soul of Vengeance contraataca a {attacker.name}")
        from dnd_sim.engine.combat.attack import resolve_attack

        class MiniCtx:
            pass

        mini_ctx = MiniCtx()
        mini_ctx.actor = owner
        mini_ctx.target = attacker
        mini_ctx.combatants = getattr(ctx, "combatants", [])
        mini_ctx.rng = rng
        mini_ctx.round = getattr(ctx, "round", 1)
        resolve_attack(mini_ctx, atk_action)
        return True

    # --- Avenging Angel (20) ---
    def can_avenging_angel(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Avenging Angel? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.avenging_angel_used:
            return False
        return not self.avenging_angel_active

    def activate_avenging_angel(self, ctx: Any, rng: Any) -> bool:
        """Activa Avenging Angel: acción, 1 hora, 1/descanso largo."""
        if not self.can_avenging_angel(ctx, rng):
            return False
        self.avenging_angel_active = True
        self.avenging_angel_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.avenging_angel_ends = ctx_round + 600 - 1  # 1 hora = 600 rondas
        owner = self.owner
        _log_line(
            ctx, f"{owner.name} activa Avenging Angel (hasta ronda {self.avenging_angel_ends})"
        )
        return True

    def avenging_angel_flying(self) -> bool:
        """True si Avenging Angel activo: velocidad de vuelo 60 pies (dato)."""
        return self.avenging_angel_active

    def avenging_angel_reach_bonus(self) -> int:
        """Bonus de alcance +10 pies a ataques cuerpo a cuerpo (Avenging Angel)."""
        return 10 if self.avenging_angel_active else 0

    def grant_save_modifiers(
        self,
        mods: Any,
        attacker: Any,
        target: Any,
        rango: Any,
        ctx: Any = None,
        rng: Any = None,
        atk: Any = None,
    ) -> None:
        """Enemigos en aura 30 pies tienen desventaja en saves (Avenging Angel)."""
        if not self.avenging_angel_active:
            return
        if target is self.owner:
            return
        owner = self.owner
        if owner is None:
            return
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is None or not hostil(target):
            return
        # Heurística: save vs hechizo o efecto del Paladín
        mods.disadvantage = True


def apply_vengeance(
    pj: Any, level: int | None = None, lista: Any = None, rng: Any = None
) -> VengeanceFeatures:
    """Aplica el Juramento de Venganza al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``VengeanceFeatures`` en ``pj.traits``.
    - Añade opciones "Abjure Enemy" y "Vow of Enmity" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of Vengeance requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, VENGEANCE_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = VengeanceFeatures(name="Oath of Vengeance", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(
        rasgo_base,
        trait,
        {
            "modify_attack_modifiers": "accumulate",  # Vow of Enmity ventaja
            "on_turn_start": "chain",  # Avenging Angel + Abjure Enemy save
            "on_any_turn_end": "chain",  # Vow of Enmity duración
            "grant_save_modifiers": "accumulate",  # Avenging Angel
        },
    )

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["VENGEANCE_OATH_SPELLS", "VengeanceFeatures", "apply_vengeance"]
