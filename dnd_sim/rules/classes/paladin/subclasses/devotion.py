"""Subclase Oath of Devotion (Juramento de Devoción, PHB 2024).

Rasgos por nivel:
- **Channel Divinity: Sacred Weapon / Turn the Unholy** (3): opciones de
  Canalizar Divinidad. Sacred Weapon: acción bonus, arma +CHA a ataques,
  1 minuto. Turn the Unholy: acción, muertos/fiends 30 pies, SAB save,
  frightened 1 minuto.
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_devotion`` tras ``apply_paladin``.
- **Aura of Devotion** (7): inmunidad a Encantado para aliados a 10 pies.
  Sin posiciones: cobertura 1.0 (todos los aliados).
- **Purity of Spirit** (15): ventaja en salvaciones vs hechizos;
  resistencia a daño necrótico, radiante, veneno (fiends/undead).
- **Holy Nimbus** (20): acción, 1 minuto, 30 pies, radiante a enemigos
  (10 + mod CHA), save SAB o ciego 1 turno. Brillo 30/30 pies.
  Usa hook ``on_turn_start`` para daño aura.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Sacred Weapon: bonus +CHA a attack_modifiers (hook modify_attack_modifiers),
  arma emite luz brillante 20/20 pies (dato).
- Turn the Unholy: usa hook ``can_channel_divinity`` + acción propia;
  aplica Condition.FRIGHTENED (save SAB DC 8 + PB + CHA).
- Aura of Devotion: en ``grant_attack_modifiers`` o hook de condiciones,
  inmunidad a FRIGHTENED/CHARMED para aliados.
- Purity of Spirit: resistencia a daño necrotic/radiant/poison en
  ``modify_incoming_damage``; ventaja en saves vs hechizos en
  ``modify_save_modifiers``.
- Holy Nimbus: estado ``holy_nimbus_active`` con ``holy_nimbus_ends``
  (ronda + 10 - 1). Daño al inicio del turno del Paladín a enemigos.
  Una vez por descanso largo (reset limpia, no recarga en combate).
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
DEVOTION_OATH_SPELLS: dict[int, list[str]] = {
    3: ["protection_from_evil_and_good", "sanctuary"],
    5: ["aid", "zone_of_truth"],
    9: ["beacon_of_hope", "dispel_magic"],
    13: ["freedom_of_movement", "guardian_of_faith"],
    17: ["commune", "flame_strike"],
}


@dataclass
class DevotionFeatures(Trait):
    """Rasgos del Juramento de Devoción y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Sacred Weapon (Channel Divinity): arma +CHA a ataques, 1 min (10 rondas)
    sacred_weapon_active: bool = False
    sacred_weapon_ends: int = 0

    # Turn the Unholy (Channel Divinity): ya resuelto en acción
    # Aura of Devotion (7): inmunidad a Encantado/Asustado aliados
    # Purity of Spirit (15): ventaja saves vs hechizos, resistencias
    # Holy Nimbus (20): aura radiante + ciega
    holy_nimbus_active: bool = False
    holy_nimbus_ends: int = 0
    holy_nimbus_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.sacred_weapon_active = False
        self.sacred_weapon_ends = 0
        self.holy_nimbus_active = False
        self.holy_nimbus_ends = 0
        # holy_nimbus_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Holy Nimbus daño a enemigos."""
        if not self.holy_nimbus_active:
            return
        if actor is not self.owner:
            return
        if ctx is None or not hasattr(ctx, "combatants"):
            return

        owner = self.owner
        cha_mod = getattr(owner.abilities, "mod", lambda x: 0)("cha")
        dmg = 10 + max(0, cha_mod)

        for c in ctx.combatants:
            if c is owner:
                continue
            hostil = getattr(owner, "is_hostile_to", None)
            if hostil is None or not hostil(c):
                continue
            if getattr(c, "dead", False):
                continue
            # Daño radiante
            antes = c.hp
            c.hp = max(0, antes - dmg)
            _log_line(ctx, f"{owner.name} Holy Nimbus en {c.name}: "
                           f"{dmg} radiante (HP {c.hp}/{c.max_hp})")
            if c.hp <= 0 and antes > 0:
                apply_condition(c, Condition.UNCONSCIOUS, ctx)

        # Decrementar duración (10 rondas = 1 minuto)
        ctx_round = getattr(ctx, "round", 1)
        if ctx_round >= self.holy_nimbus_ends:
            self.holy_nimbus_active = False
            _log_line(ctx, f"{owner.name} Holy Nimbus termina")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: decrementar Sacred Weapon."""
        if self.sacred_weapon_active and actor is self.owner:
            ctx_round = getattr(ctx, "round", 1) if ctx else 1
            if ctx_round >= self.sacred_weapon_ends:
                self.sacred_weapon_active = False
                _log_line(ctx, f"{actor.name} Sacred Weapon termina")

    # --- Sacred Weapon (Channel Divinity) ---
    def can_sacred_weapon(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Sacred Weapon? (nivel 3, tiene CD, no activo)."""
        if self.level < 3:
            return False
        if self.sacred_weapon_active:
            return False
        # Verificar usos de Canalizar Divinidad en el rasgo base
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def activate_sacred_weapon(self, ctx: Any, rng: Any = None) -> bool:
        """Activa Sacred Weapon: acción bonus, 10 rondas."""
        if not self.can_sacred_weapon(ctx, rng):
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None:
            return False
        rasgo_base.channel_divinity_used += 1
        self.sacred_weapon_active = True
        ctx_round = getattr(ctx, "round", 1)
        self.sacred_weapon_ends = ctx_round + 10 - 1  # 10 rondas
        owner = self.owner
        _log_line(ctx, f"{owner.name} activa Sacred Weapon "
                       f"(hasta ronda {self.sacred_weapon_ends})")
        return True

    def sacred_weapon_attack_bonus(self) -> int:
        """Bonus +CHA a ataques mientras Sacred Weapon activo."""
        if not self.sacred_weapon_active:
            return 0
        owner = self.owner
        if owner is None:
            return 0
        cha_mod = getattr(owner.abilities, "mod", lambda x: 0)("cha")
        return max(0, cha_mod)

    # --- Turn the Unholy (Channel Divinity) ---
    def can_turn_unholy(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Turn the Unholy? (nivel 3, tiene CD, hay objetivos)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return bool(_objetivos_turn_unholy(self.owner, ctx))

    def apply_turn_unholy(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Turn the Unholy: muertos/fiends 30 pies, save SAB frightened."""
        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return
        rasgo_base.channel_divinity_used += 1

        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        objetivos = _objetivos_turn_unholy(owner, ctx)

        for target in objetivos:
            # Save SAB
            from ....checks import skill_check
            save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
            # Proficiencia en save si la tiene
            save_prof = getattr(target, "save_proficiencies", set())
            if "wis" in save_prof:
                save_bonus += target.proficiency
            roll = rng.randint(1, 20) + save_bonus
            if roll >= dc:
                continue  # Save exitoso
            # Falló: frightened 1 minuto (10 rondas)
            apply_condition(target, Condition.FRIGHTENED, ctx)
            # Forzar que huya del Paladín (dato: frightened da desventaja
            # y no puede acercarse voluntariamente al origen)
            _log_line(ctx, f"{owner.name} Turn the Unholy: {target.name} "
                           f"frightened (save {roll} vs DC {dc})")

    # --- Aura of Devotion (7) ---
    def aura_of_devotion_immunity(self, target: Any) -> bool:
        """True si ``target`` es aliado a ≤10 pies (cobertura 1.0)."""
        if self.level < 7:
            return False
        owner = self.owner
        if owner is None:
            return False
        # Sin posiciones: todos los aliados válidos
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return False
        if getattr(target, "dead", False):
            return False
        return True

    # --- Purity of Spirit (15) ---
    def purity_of_spirit_resistances(self) -> tuple[str, ...]:
        """Tipos de daño a los que da resistencia (necrotic, radiant, poison)."""
        if self.level < 15:
            return ()
        return ("necrotic", "radiant", "poison")

    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Resistencia a necrotic/radiant/poison (Purity of Spirit)."""
        if target is not self.owner:
            return None
        if self.level < 15:
            return None
        dt = str(damage_type).lower()
        if dt in ("necrotic", "radiant", "poison"):
            return amount // 2
        return None

    def modify_save_modifiers(self, mods: Any, attacker: Any, target: Any,
                              rango: Any, ctx: Any = None,
                              rng: Any = None, atk: Any = None) -> None:
        """Ventaja en salvaciones vs hechizos (Purity of Spirit)."""
        if target is not self.owner:
            return
        if self.level < 15:
            return
        # Heurística: si el origen es un hechizo (atk y atk.spell o ctx.spell)
        es_hechizo = False
        if atk is not None and getattr(atk, "spell", None):
            es_hechizo = True
        if ctx is not None and getattr(ctx, "spell", None):
            es_hechizo = True
        if es_hechizo:
            mods.advantage = True

    # --- Holy Nimbus (20) ---
    def can_holy_nimbus(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Holy Nimbus? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.holy_nimbus_used:
            return False
        if self.holy_nimbus_active:
            return False
        return True

    def activate_holy_nimbus(self, ctx: Any, rng: Any = None) -> bool:
        """Activa Holy Nimbus: acción, 10 rondas, 1/descanso largo."""
        if not self.can_holy_nimbus(ctx, rng):
            return False
        self.holy_nimbus_active = True
        self.holy_nimbus_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.holy_nimbus_ends = ctx_round + 10 - 1
        owner = self.owner
        _log_line(ctx, f"{owner.name} activa Holy Nimbus "
                       f"(hasta ronda {self.holy_nimbus_ends})")
        return True


def _objetivos_turn_unholy(owner: Any, ctx: Any) -> list[Any]:
    """Muertos y fiends hostiles a ≤30 pies (cobertura 1.0)."""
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
        # Tipo criatura: undead o fiend
        ctype = getattr(c, "creature_type", "").lower()
        if ctype in ("undead", "fiend"):
            res.append(c)
    return res


def apply_devotion(pj: Any, level: int | None = None,
                   lista: Any = None, rng: Any = None) -> DevotionFeatures:
    """Aplica el Juramento de Devoción al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``DevotionFeatures`` en ``pj.traits``.
    - Añade opciones "Sacred Weapon" y "Turn the Unholy" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of Devotion requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        from ..features import _añadir_hechizos_dominio_genérico
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, DEVOTION_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = DevotionFeatures(name="Oath of Devotion", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(rasgo_base, trait, {
        "modify_attack_modifiers": "accumulate",   # Sacred Weapon
        "modify_incoming_damage": "modify",        # Purity of Spirit (resistencia)
        "modify_save_modifiers": "accumulate",     # Purity of Spirit
        "on_turn_start": "chain",                  # Holy Nimbus
        "on_any_turn_end": "chain",                # Sacred Weapon duración
    })

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["DEVOTION_OATH_SPELLS", "DevotionFeatures", "apply_devotion"]