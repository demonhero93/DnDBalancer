"""Subclase Oath of the Watchers (Juramento de los Vigilantes, PHB 2024 / TCE).

Rasgos por nivel:
- **Channel Divinity: Abjure the Extraplanar / Watcher's Will** (3): opciones de
  Canalizar Divinidad. Abjure the Extraplanar: acción, aberraciones/celestiales/
  elementales/hadas/fiends/no-muertos 30 pies, save SAB o turned 1 min.
  Watcher's Will: acción bonus, 1 min, ventaja en saves INT/SAB/CHA a ti y
  aliados 30 pies.
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_watchers`` tras ``apply_paladin``.
- **Aura of the Sentinel** (7): iniciativa +PB a ti y aliados 10 pies.
- **Vigilant Rebuke** (15): reacción al ser atacado o aliado 30 pies atacado:
  ataque contra el agresor (si alcanza), daño fuerza.
- **Mortal Bulwark** (20): acción, 1 hora, truesight 120 pies, resistencia
  a daño de hechizos, ventaja en saves vs hechizos.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30/120 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Abjure the Extraplanar: turned = frightened + no puede acercarse + debe huir
  (usa Condition.FRIGHTENED). Tipos: aberration, celestial, elemental, fey, fiend, undead.
- Watcher's Will: ventaja en saves INT/SAB/CHA (hook modify_save_modifiers).
- Aura of the Sentinel: bonus iniciativa +PB (dato, motor no usa iniciativa).
- Vigilant Rebuke: reacción contra quien ataca al Paladín o aliado 30 pies.
  Hook ``on_reaction`` o ``after_being_attacked``.
- Mortal Bulwark: truesight 120ft (dato), resistencia daño hechizos
  (hook modify_incoming_damage), ventaja saves vs hechizos
  (hook modify_save_modifiers).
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
WATCHERS_OATH_SPELLS: dict[int, list[str]] = {
    3: ["alarm", "detect_magic"],
    5: ["moonbeam", "see_invisibility"],
    9: ["counterspell", "nondetection"],
    13: ["banishment", "locate_creature"],
    17: ["scrying", "hold_monster"],
}


@dataclass
class WatchersFeatures(Trait):
    """Rasgos del Juramento de los Vigilantes y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Abjure the Extraplanar (Channel Divinity): turned extraplanar
    abjure_target: Any = field(default=None, repr=False)
    abjure_ends: int = 0

    # Watcher's Will (Channel Divinity): ventaja saves INT/SAB/CHA
    watchers_will_active: bool = False
    watchers_will_ends: int = 0

    # Aura of the Sentinel (7): iniciativa +PB (dato)
    # Vigilant Rebuke (15): reacción contraataque
    vigilant_rebuke_used: bool = False  # 1/turno

    # Mortal Bulwark (20): truesight, resistencia hechizos, ventaja saves vs hechizos
    mortal_bulwark_active: bool = False
    mortal_bulwark_ends: int = 0
    mortal_bulwark_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.abjure_target = None
        self.abjure_ends = 0
        self.watchers_will_active = False
        self.watchers_will_ends = 0
        self.vigilant_rebuke_used = False
        self.mortal_bulwark_active = False
        self.mortal_bulwark_ends = 0
        # mortal_bulwark_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: duración Channel Divinity."""
        owner = self.owner
        if owner is None:
            return

        # Abjure the Extraplanar: objetivo repite save SAB al final de SU turno
        if self.abjure_target is not None:
            target = self.abjure_target
            if target is actor:
                ctx_round = getattr(ctx, "round", 1)
                if ctx_round >= self.abjure_ends:
                    remove_condition(target, Condition.FRIGHTENED, ctx)
                    self.abjure_target = None
                    _log_line(
                        ctx,
                        f"{owner.name} Abjure the Extraplanar termina en {target.name} (duración)",
                    )
                else:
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
                        self.abjure_target = None
                        _log_line(
                            ctx,
                            f"{target.name} sale de Abjure the Extraplanar (save {roll} vs DC {dc})",  # noqa: E501
                        )
                    else:
                        _log_line(
                            ctx,
                            f"{target.name} sigue turned por Abjure the Extraplanar (save {roll} vs DC {dc})",  # noqa: E501
                        )

        # Watcher's Will: duración 1 min (10 rondas)
        if self.watchers_will_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.watchers_will_ends:
                self.watchers_will_active = False
                _log_line(ctx, f"{owner.name} Watcher's Will termina")

        # Mortal Bulwark: duración 1 hora (600 rondas)
        if self.mortal_bulwark_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.mortal_bulwark_ends:
                self.mortal_bulwark_active = False
                _log_line(ctx, f"{owner.name} Mortal Bulwark termina")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: reset Vigilant Rebuke."""
        if actor is self.owner:
            self.vigilant_rebuke_used = False

    # --- Abjure the Extraplanar (Channel Divinity) ---
    EXTRAPLANAR_TYPES = ("aberration", "celestial", "elemental", "fey", "fiend", "undead")

    def can_abjure_extraplanar(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Abjure the Extraplanar? (nivel 3, tiene CD, hay objetivos)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return bool(_objetivos_abjure(self.owner, ctx))

    def activate_abjure_extraplanar(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Abjure the Extraplanar: extraplanares 30 pies, save SAB turned."""
        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return
        rasgo_base.channel_divinity_used += 1

        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        objetivos = _objetivos_abjure(owner, ctx)

        for target in objetivos:
            save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
            save_prof = getattr(target, "save_proficiencies", set())
            if "wis" in save_prof:
                save_bonus += target.proficiency
            roll = rng.randint(1, 20) + save_bonus
            if roll >= dc:
                continue
            apply_condition(target, Condition.FRIGHTENED, ctx)
            ctx_round = getattr(ctx, "round", 1)
            self.abjure_target = target
            self.abjure_ends = ctx_round + 10 - 1
            _log_line(
                ctx,
                f"{owner.name} Abjure the Extraplanar: {target.name} turned "
                f"(save {roll} vs DC {dc}, hasta ronda {self.abjure_ends})",
            )

    # --- Watcher's Will (Channel Divinity) ---
    def can_watchers_will(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Watcher's Will? (nivel 3, tiene CD, no activo)."""
        if self.level < 3:
            return False
        if self.watchers_will_active:
            return False
        rasgo_base = _rasgo(self.owner)
        return not (rasgo_base is None or rasgo_base.channel_divinity_current <= 0)

    def activate_watchers_will(self, ctx: Any, rng: Any) -> bool:
        """Activa Watcher's Will: acción bonus, 1 min, ventaja INT/SAB/CHA saves."""
        if not self.can_watchers_will(ctx, rng):
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        rasgo_base.channel_divinity_used += 1
        self.watchers_will_active = True
        ctx_round = getattr(ctx, "round", 1)
        self.watchers_will_ends = ctx_round + 10 - 1
        _log_line(
            ctx, f"{owner.name} activa Watcher's Will (hasta ronda {self.watchers_will_ends})"
        )
        return True

    def watchers_will_applies(self, target: Any, save_ability: str) -> bool:
        """True si ``target`` es el Paladín o aliado 30 pies y save es INT/SAB/CHA."""
        if not self.watchers_will_active:
            return False
        if target is self.owner:
            return True
        owner = self.owner
        if owner is None:
            return False
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return False
        if getattr(target, "dead", False):
            return False
        return save_ability.lower() in ("int", "wis", "cha")

    # --- Aura of the Sentinel (7) ---
    def aura_of_sentinel_initiative_bonus(self) -> int:
        """Bonus de iniciativa +PB a aliados 10 pies (dato)."""
        if self.level < 7:
            return 0
        return self.owner.proficiency if self.owner else 0

    # --- Vigilant Rebuke (15) ---
    def can_vigilant_rebuke(self, attacker: Any, target: Any, ctx: Any) -> bool:
        """¿Puede usar Vigilant Rebuke? (nivel 15, no usado, atacante o aliado 30 pies)."""
        if self.level < 15:
            return False
        if self.vigilant_rebuke_used:
            return False
        if attacker is self.owner:
            return False
        # El objetivo del ataque es el Paladín o un aliado
        if target is self.owner:
            return True
        owner = self.owner
        if owner is None:
            return False
        hostil = getattr(owner, "is_hostile_to", None)
        return bool(hostil is not None and not hostil(target))

    def apply_vigilant_rebuke(self, attacker: Any, ctx: Any, rng: Any) -> bool:
        """Reacción: ataque contra el agresor, daño fuerza."""
        owner = self.owner
        if not self.can_vigilant_rebuke(attacker, owner, ctx):
            return False

        self.vigilant_rebuke_used = True

        _log_line(ctx, f"{owner.name} Vigilant Rebuke contraataca a {attacker.name}")
        # TODO: Implementar resolución de ataque real cuando resolve_attack esté disponible
        # Por ahora, solo registramos la intención y retornamos éxito
        return True

    # --- Mortal Bulwark (20) ---
    def can_mortal_bulwark(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Mortal Bulwark? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.mortal_bulwark_used:
            return False
        return not self.mortal_bulwark_active

    def activate_mortal_bulwark(self, ctx: Any, rng: Any) -> bool:
        """Activa Mortal Bulwark: acción, 1 hora, 1/descanso largo."""
        if not self.can_mortal_bulwark(ctx, rng):
            return False
        self.mortal_bulwark_active = True
        self.mortal_bulwark_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.mortal_bulwark_ends = ctx_round + 600 - 1
        owner = self.owner
        _log_line(
            ctx, f"{owner.name} activa Mortal Bulwark (hasta ronda {self.mortal_bulwark_ends})"
        )
        return True

    def mortal_bulwark_truesight(self) -> int:
        """Truesight 120 pies (Mortal Bulwark)."""
        return 120 if self.mortal_bulwark_active else 0

    def modify_incoming_damage(
        self, target: Any, amount: int, damage_type: Any, source: Any, ctx: Any = None
    ) -> int | None:
        """Resistencia a daño de hechizos (Mortal Bulwark)."""
        if not self.mortal_bulwark_active:
            return None
        if target is not self.owner:
            return None
        # Verificar que el daño viene de un hechizo
        es_hechizo = False
        if hasattr(source, "spell") and source.spell:
            es_hechizo = True
        if hasattr(source, "is_spell") and source.is_spell:
            es_hechizo = True
        if es_hechizo:
            return amount // 2
        return None

    def modify_save_modifiers(
        self,
        mods: Any,
        attacker: Any,
        target: Any,
        rango: Any,
        ctx: Any = None,
        rng: Any = None,
        atk: Any = None,
    ) -> None:
        """Ventaja en saves INT/SAB/CHA (Watcher's Will) + ventaja saves vs hechizos (Mortal Bulwark)."""  # noqa: E501
        owner = self.owner
        if owner is None:
            return

        # Watcher's Will: ventaja en INT/WIS/CHA saves para Paladín y aliados
        if self.watchers_will_active and self.watchers_will_applies(target, ""):
            # Determinar qué save se está haciendo (heurística)
            save_ability = "wis"  # default
            if ctx and hasattr(ctx, "save_ability"):
                save_ability = ctx.save_ability
            elif atk and hasattr(atk, "save_ability"):
                save_ability = atk.save_ability
            if save_ability.lower() in ("int", "wis", "cha"):
                mods.advantage = True

        # Mortal Bulwark: ventaja en saves vs hechizos
        if self.mortal_bulwark_active and target is owner:
            es_hechizo = False
            if atk is not None and getattr(atk, "spell", None):
                es_hechizo = True
            if ctx is not None and getattr(ctx, "spell", None):
                es_hechizo = True
            if es_hechizo:
                mods.advantage = True


def _objetivos_abjure(owner: Any, ctx: Any) -> list[Any]:
    """Extraplanares hostiles a ≤30 pies (cobertura 1.0)."""
    if not ctx or not hasattr(ctx, "combatants"):
        return []
    res = []
    for c in ctx.combatants:
        if getattr(c, "dead", False):
            continue
        if c is owner:
            continue
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and not hostil(c):
            continue
        ctype = getattr(c, "creature_type", "").lower()
        if ctype in WatchersFeatures.EXTRAPLANAR_TYPES:
            res.append(c)
    return res


def apply_watchers(
    pj: Any, level: int | None = None, lista: Any = None, rng: Any = None
) -> WatchersFeatures:
    """Aplica el Juramento de los Vigilantes al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``WatchersFeatures`` en ``pj.traits``.
    - Añade opciones "Abjure the Extraplanar" y "Watcher's Will" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of the Watchers requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, WATCHERS_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = WatchersFeatures(name="Oath of the Watchers", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(
        rasgo_base,
        trait,
        {
            "modify_save_modifiers": "accumulate",  # Watcher's Will + Mortal Bulwark
            "modify_incoming_damage": "modify",  # Mortal Bulwark resistencia hechizos
            "on_turn_start": "chain",  # Duraciones CD + Mortal Bulwark
        },
    )

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["WATCHERS_OATH_SPELLS", "WatchersFeatures", "apply_watchers"]
