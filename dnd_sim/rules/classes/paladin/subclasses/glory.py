"""Subclase Oath of Glory (Juramento de la Gloria, PHB 2024 / TCE).

Rasgos por nivel:
- **Channel Divinity: Peerless Athlete / Inspiring Smite** (3): opciones de
  Canalizar Divinidad. Peerless Athlete: acción bonus, 1 hora, ventaja en
  Atletismo/Acrobacia, velocidad +10 pies, salto largo/alto sin carrera.
  Inspiring Smite: acción bonus tras impactar, daño radiante + PG temporales
  a aliados 30 pies (1d6 + nivel).
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_glory`` tras ``apply_paladin``.
- **Aura of Alacrity** (7): aliados 10 pies velocidad +10 pies.
- **Glorious Defense** (15): reacción al aliado 30 pies ser atacado:
  +CHA a CA contra ese ataque; si falla, aliado ataca de vuelta (reacción).
- **Living Legend** (20): acción, 1 hora, ventaja en checks, re-roll attacks
  fallidos, críticos 19-20, PG temporales = nivel al inicio turnos.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Peerless Athlete: ventaja en Atletismo/Acrobacia (dato, motor no usa checks),
  velocidad +10 pies (dato), salto (dato). Estado ``peerless_athlete_active``
  con ``peerless_athlete_ends`` (ronda + 600 - 1 = 1 hora).
- Inspiring Smite: daño radiante extra (2d6 + nivel) al objetivo, PG temporales
  = 1d6 + nivel a aliados 30 pies (incluye al Paladín). Usa hook tras impacto.
- Aura of Alacrity: velocidad +10 pies a aliados (dato, motor no usa movimiento).
- Glorious Defense: reacción, +CHA a CA contra un ataque. Si falla, aliado
  usa reacción para atacar al agresor. Hook ``on_reaction`` o ``modify_attack_modifiers``.
- Living Legend: estado ``living_legend_active`` con ``living_legend_ends``
  (ronda + 600 - 1 = 1 hora). Ventaja en checks (dato), re-roll attacks
  (hook modify_attack_modifiers), críticos 19-20, PG temporales al inicio turno.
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

#: Hechizos de juramento (PHB 2024) por nivel de acceso.
GLORY_OATH_SPELLS: dict[int, list[str]] = {
    3: ["guiding_bolt", "heroism"],
    5: ["enhance_ability", "magic_weapon"],
    9: ["haste", "protection_from_energy"],
    13: ["compulsion", "freedom_of_movement"],
    17: ["commune", "flame_strike"],
}


@dataclass
class GloryFeatures(Trait):
    """Rasgos del Juramento de la Gloria y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Peerless Athlete (Channel Divinity): 1 hora, ventajas movimiento
    peerless_athlete_active: bool = False
    peerless_athlete_ends: int = 0

    # Inspiring Smite (Channel Divinity): daño radiante + PG temporales
    # Aura of Alacrity (7): velocidad +10 pies aliados (dato)
    # Glorious Defense (15): reacción +CHA a CA aliado, contraataque
    glorious_defense_used: bool = False  # 1/turno

    # Living Legend (20): 1 hora, ventaja checks, re-roll, críticos 19-20, PG temporales
    living_legend_active: bool = False
    living_legend_ends: int = 0
    living_legend_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.peerless_athlete_active = False
        self.peerless_athlete_ends = 0
        self.glorious_defense_used = False
        self.living_legend_active = False
        self.living_legend_ends = 0
        # living_legend_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Living Legend PG temporales; Peerless Athlete duración."""
        owner = self.owner
        if owner is None:
            return

        # Living Legend: PG temporales = nivel al inicio de cada turno
        if self.living_legend_active and actor is owner:
            temp_hp = self.level
            owner.temp_hp = max(getattr(owner, "temp_hp", 0), temp_hp)
            _log_line(ctx, f"{owner.name} Living Legend: {temp_hp} PG temporales "
                           f"(total {owner.temp_hp})")

            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.living_legend_ends:
                self.living_legend_active = False
                _log_line(ctx, f"{owner.name} Living Legend termina")

        # Peerless Athlete: duración 1 hora (600 rondas)
        if self.peerless_athlete_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.peerless_athlete_ends:
                self.peerless_athlete_active = False
                _log_line(ctx, f"{owner.name} Peerless Athlete termina")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: reset Glorious Defense usado."""
        if actor is self.owner:
            self.glorious_defense_used = False

    # --- Peerless Athlete (Channel Divinity) ---
    def can_peerless_athlete(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Peerless Athlete? (nivel 3, tiene CD, no activo)."""
        if self.level < 3:
            return False
        if self.peerless_athlete_active:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def activate_peerless_athlete(self, ctx: Any, rng: Any) -> bool:
        """Activa Peerless Athlete: acción bonus, 1 hora."""
        if not self.can_peerless_athlete(ctx, rng):
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        rasgo_base.channel_divinity_used += 1
        self.peerless_athlete_active = True
        ctx_round = getattr(ctx, "round", 1)
        self.peerless_athlete_ends = ctx_round + 600 - 1  # 1 hora = 600 rondas
        _log_line(ctx, f"{owner.name} activa Peerless Athlete "
                       f"(hasta ronda {self.peerless_athlete_ends})")
        return True

    # --- Inspiring Smite (Channel Divinity) ---
    def can_inspiring_smite(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Inspiring Smite? (nivel 3, tiene CD)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def apply_inspiring_smite(self, ctx: Any, rng: Any, target: Any, extra_damage: int) -> None:
        """Ejecuta Inspiring Smite: daño radiante extra + PG temporales a aliados 30 pies."""
        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return

        rasgo_base.channel_divinity_used += 1

        # Daño radiante extra al objetivo (2d6 + nivel)
        radiante = roll_dice("2d6", rng) + self.level
        # El daño se aplica en attack_effects via after_dealing_hit
        # Aquí solo registramos para que el hook lo use
        ctx.inspiring_smite_damage = radiante

        # PG temporales a aliados 30 pies (1d6 + nivel)
        temp_hp = roll_dice("1d6", rng) + self.level
        for c in getattr(ctx, "combatants", []) or []:
            if getattr(c, "dead", False):
                continue
            hostil = getattr(owner, "is_hostile_to", None)
            if hostil is not None and hostil(c):
                continue
            c.temp_hp = max(getattr(c, "temp_hp", 0), temp_hp)
            _log_line(ctx, f"{owner.name} Inspiring Smite: {c.name} gana {temp_hp} PG temporales")

        _log_line(ctx, f"{owner.name} Inspiring Smite: +{radiante} radiante a {target.name}, "
                       f"aliados +{temp_hp} PG temporales")

    # --- Aura of Alacrity (7) ---
    def aura_of_alacrity_bonus_speed(self) -> int:
        """Bonus de velocidad +10 pies a aliados 10 pies (dato)."""
        return 10 if self.level >= 7 else 0

    # --- Glorious Defense (15) ---
    def can_glorious_defense(self, attacker: Any, target: Any, ctx: Any, damage: int = 1) -> bool:
        """¿Puede usar Glorious Defense? (nivel 15, no usado este turno, aliado 30 pies)."""
        if self.level < 15:
            return False
        if self.glorious_defense_used:
            return False
        if target is self.owner:
            return False
        owner = self.owner
        if owner is None:
            return False
        if damage <= 0:
            return False
        # Sin posiciones: todos los aliados válidos
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return False
        if getattr(target, "dead", False):
            return False
        return True

    def apply_glorious_defense(self, attacker: Any, target: Any, ctx: Any, rng: Any) -> int:
        """Reacción: +CHA a CA contra este ataque; si falla, aliado contraataca."""
        if not self.can_glorious_defense(attacker, target, ctx):
            return 0

        owner = self.owner
        cha_mod = max(0, getattr(owner.abilities, "mod", lambda x: 0)("cha"))
        self.glorious_defense_used = True

        _log_line(ctx, f"{owner.name} Glorious Defense: +{cha_mod} CA a {target.name}")

        # El hook modify_attack_modifiers aplicará el bonus a CA
        # Si el ataque falla, el aliado contraataca con su reacción
        # Esto se maneja en el hook modify_attack_modifiers o after_attack_resolved
        ctx.glorious_defense_triggered = True
        ctx.glorious_defense_ally = target
        ctx.glorious_defense_attacker = attacker

        return cha_mod

    # --- Living Legend (20) ---
    def can_living_legend(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Living Legend? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.living_legend_used:
            return False
        if self.living_legend_active:
            return False
        return True

    def activate_living_legend(self, ctx: Any, rng: Any) -> bool:
        """Activa Living Legend: acción, 1 hora, 1/descanso largo."""
        if not self.can_living_legend(ctx, rng):
            return False
        self.living_legend_active = True
        self.living_legend_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.living_legend_ends = ctx_round + 600 - 1  # 1 hora = 600 rondas
        owner = self.owner
        _log_line(ctx, f"{owner.name} activa Living Legend "
                       f"(hasta ronda {self.living_legend_ends})")
        return True

    def living_legend_attack_advantage(self) -> bool:
        """Ventaja en ataques (Living Legend) - re-roll fallos (dato)."""
        return self.living_legend_active

    def living_legend_crit_range(self) -> int:
        """Críticos en 19-20 (Living Legend)."""
        return 19 if self.living_legend_active else 20

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Hooks combinados: Peerless Athlete, Inspiring Smite, Glorious Defense, Living Legend."""
        owner = self.owner
        if owner is None:
            return

        # Peerless Athlete: ventajas Atletismo/Acrobacia (dato, no implementado en motor)
        # Inspiring Smite: daño extra se maneja en after_dealing_hit
        # Glorious Defense: +CHA a CA si reaccionó
        if self.glorious_defense_used and getattr(ctx, "glorious_defense_triggered", False):
            if target is getattr(ctx, "glorious_defense_ally", None):
                cha_mod = max(0, getattr(owner.abilities, "mod", lambda x: 0)("cha"))
                mods.ac_bonus = getattr(mods, "ac_bonus", 0) + cha_mod

        # Living Legend: re-roll fallos (dato), críticos 19-20
        if self.living_legend_active and attacker is owner:
            mods.crit_range = min(getattr(mods, "crit_range", 20), 19)

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None, damage: int = 0) -> None:
        """Inspiring Smite: daño radiante extra tras impactar."""
        owner = self.owner
        if attacker is not owner:
            return
        if not getattr(ctx, "inspiring_smite_damage", 0):
            return
        extra = ctx.inspiring_smite_damage
        # Aplicar daño radiante extra
        target.hp = max(0, target.hp - extra)
        _log_line(ctx, f"{owner.name} Inspiring Smite daño extra: {extra} radiante a {target.name}")
        if target.hp <= 0:
            from ....conditions import Condition, apply_condition
            apply_condition(target, Condition.UNCONSCIOUS, ctx)
        # Limpiar para que no se aplique dos veces
        ctx.inspiring_smite_damage = 0


def apply_glory(pj: Any, level: int | None = None,
                lista: Any = None, rng: Any = None) -> GloryFeatures:
    """Aplica el Juramento de la Gloria al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``GloryFeatures`` en ``pj.traits``.
    - Añade opciones "Peerless Athlete" e "Inspiring Smite" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of Glory requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, GLORY_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = GloryFeatures(name="Oath of Glory", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(rasgo_base, trait, {
        "modify_attack_modifiers": "accumulate",
        "after_dealing_hit": "chain",
        "on_turn_start": "chain",
        "on_any_turn_end": "chain",
    })

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["GLORY_OATH_SPELLS", "GloryFeatures", "apply_glory"]