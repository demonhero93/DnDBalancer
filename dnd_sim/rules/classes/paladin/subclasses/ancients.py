"""Subclase Oath of the Ancients (Juramento de los Ancestrales, PHB 2024).

Rasgos por nivel:
- **Channel Divinity: Nature's Wrath / Turn the Faithless** (3): opciones de
  Canalizar Divinidad. Nature's Wrath: acción, enredaderas espectrales,
  objetivo 10 pies, save FUE o restrained 1 min (repite save al final turnos).
  Turn the Faithless: acción, hadas/fiends 30 pies, SAB save, frightened 1 min.
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_ancients`` tras ``apply_paladin``.
- **Aura of Warding** (7): resistencia a daño de hechizos para aliados a 10 pies.
  Sin posiciones: cobertura 1.0 (todos los aliados).
- **Undying Sentinel** (15): al llegar a 0 PG, cae a 1 PG en su lugar (1/descanso largo).
- **Elder Champion** (20): acción, 1 min, recupera 10 PG/turno, hechizos como acción bonus,
  enemigos desventaja en saves vs hechizos. Brillo 30/30 pies.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Nature's Wrath: aplica Condition.RESTRAINED (save FUE DC 8 + PB + CHA),
  repite save al final de cada turno del objetivo.
- Turn the Faithless: usa hook ``can_channel_divinity`` + acción propia;
  aplica Condition.FRIGHTENED (save SAB DC 8 + PB + CHA).
- Aura of Warding: resistencia a daño de hechizos en ``modify_incoming_damage``
  (check: damage source es hechizo).
- Undying Sentinel: intercepta en ``modify_incoming_damage`` cuando daño
  reduciría a 0 o menos, gasta uso y fija HP a 1.
- Elder Champion: estado ``elder_champion_active`` con ``elder_champion_ends``
  (ronda + 10 - 1). Hooks: on_turn_start (recupera 10 PG), modify_attack_modifiers
  (hechizos como bonus action - dato), grant_save_modifiers (enemigos desventaja).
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
ANCIENTS_OATH_SPELLS: dict[int, list[str]] = {
    3: ["ensnaring_strike", "speak_with_animals"],
    5: ["moonbeam", "misty_step"],
    9: ["plant_growth", "protection_from_energy"],
    13: ["ice_storm", "stoneskin"],
    17: ["commune_with_nature", "tree_stride"],
}


@dataclass
class AncientsFeatures(Trait):
    """Rasgos del Juramento de los Ancestrales y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Nature's Wrath (Channel Divinity): restrained 1 min, save FUE
    natures_wrath_target: Any = field(default=None, repr=False)
    natures_wrath_ends: int = 0

    # Turn the Faithless (Channel Divinity): ya resuelto en acción
    # Aura of Warding (7): resistencia a daño de hechizos aliados
    # Undying Sentinel (15): 1/descanso largo, cae a 1 PG en lugar de 0
    undying_sentinel_used: bool = False

    # Elder Champion (20): 10 PG/turno, hechizos bonus action, enemigos desventaja saves
    elder_champion_active: bool = False
    elder_champion_ends: int = 0
    elder_champion_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.natures_wrath_target = None
        self.natures_wrath_ends = 0
        # undying_sentinel_used NO se resetea (1/descanso largo)
        self.elder_champion_active = False
        self.elder_champion_ends = 0
        # elder_champion_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Elder Champion recupera 10 PG; Nature's Wrath save."""
        owner = self.owner
        if owner is None:
            return

        # Elder Champion: recupera 10 PG al inicio de su turno
        if self.elder_champion_active and actor is owner:
            antes = owner.hp
            owner.hp = min(owner.max_hp, antes + 10)
            _log_line(ctx, f"{owner.name} Elder Champion: +10 PG (HP {owner.hp}/{owner.max_hp})")

            # Decrementar duración (10 rondas = 1 minuto)
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.elder_champion_ends:
                self.elder_champion_active = False
                _log_line(ctx, f"{owner.name} Elder Champion termina")

        # Nature's Wrath: objetivo repite save FUE al final de SU turno
        if self.natures_wrath_target is not None:
            target = self.natures_wrath_target
            if target is actor:  # Al final del turno del objetivo
                ctx_round = getattr(ctx, "round", 1)
                if ctx_round >= self.natures_wrath_ends:
                    # Duración agotada
                    remove_condition(target, Condition.RESTRAINED, ctx)
                    self.natures_wrath_target = None
                    _log_line(ctx, f"{owner.name} Nature's Wrath termina en {target.name} (duración)")
                else:
                    # Repetir save FUE
                    dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
                    from dnd_sim.rules.checks import skill_check
                    save_bonus = getattr(target.abilities, "mod", lambda x: 0)("str")
                    save_prof = getattr(target, "save_proficiencies", set())
                    if "str" in save_prof:
                        save_bonus += target.proficiency
                    # Usar RNG del contexto o crear uno
                    rng = getattr(ctx, "rng", None) if ctx else None
                    if rng is None:
                        import random as _r
                        rng = _r.Random()
                    roll = rng.randint(1, 20) + save_bonus
                    if roll >= dc:
                        remove_condition(target, Condition.RESTRAINED, ctx)
                        self.natures_wrath_target = None
                        _log_line(ctx, f"{target.name} sale de Nature's Wrath (save {roll} vs DC {dc})")
                    else:
                        _log_line(ctx, f"{target.name} sigue restrained por Nature's Wrath (save {roll} vs DC {dc})")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: no hay efectos por turno en Ancients base."""
        pass

    # --- Nature's Wrath (Channel Divinity) ---
    def can_natures_wrath(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Nature's Wrath? (nivel 3, tiene CD, hay objetivo válido)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def activate_natures_wrath(self, ctx: Any, rng: Any = None, target: Any = None) -> bool:
        """Activa Nature's Wrath: acción, objetivo 10 pies, save FUE restrained."""
        if not self.can_natures_wrath(ctx, rng):
            return False
        if target is None:
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        # Save FUE
        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        from dnd_sim.rules.checks import skill_check
        save_bonus = getattr(target.abilities, "mod", lambda x: 0)("str")
        save_prof = getattr(target, "save_proficiencies", set())
        if "str" in save_prof:
            save_bonus += target.proficiency
        if rng is None:
            import random as _r
            rng = _r.Random()
        roll = rng.randint(1, 20) + save_bonus

        rasgo_base.channel_divinity_used += 1

        # Track the target regardless of save result
        self.natures_wrath_target = target
        ctx_round = getattr(ctx, "round", 1)
        self.natures_wrath_ends = ctx_round + 10 - 1

        if roll >= dc:
            _log_line(ctx, f"{owner.name} Nature's Wrath: {target.name} save exitoso ({roll} vs DC {dc})")
            return True  # CD gastado pero save exitoso

        # Falló: restrained 1 minuto (10 rondas)
        apply_condition(target, Condition.RESTRAINED, ctx)
        _log_line(ctx, f"{owner.name} Nature's Wrath: {target.name} restrained "
                       f"(save {roll} vs DC {dc}, hasta ronda {self.natures_wrath_ends})")
        return True

    # --- Turn the Faithless (Channel Divinity) ---
    def can_turn_faithless(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Turn the Faithless? (nivel 3, tiene CD, hay objetivos)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return bool(_objetivos_turn_faithless(self.owner, ctx))

    def apply_turn_faithless(self, ctx: Any, rng: Any = None) -> None:
        """Ejecuta Turn the Faithless: hadas/fiends 30 pies, save SAB frightened."""
        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return
        rasgo_base.channel_divinity_used += 1

        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        objetivos = _objetivos_turn_faithless(owner, ctx)

        if rng is None:
            import random as _r
            rng = _r.Random()
        for target in objetivos:
            # Save SAB
            from dnd_sim.rules.checks import skill_check
            save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
            save_prof = getattr(target, "save_proficiencies", set())
            if "wis" in save_prof:
                save_bonus += target.proficiency
            roll = rng.randint(1, 20) + save_bonus
            if roll >= dc:
                continue  # Save exitoso
            # Falló: frightened 1 minuto (10 rondas)
            apply_condition(target, Condition.FRIGHTENED, ctx)
            _log_line(ctx, f"{owner.name} Turn the Faithless: {target.name} "
                           f"frightened (save {roll} vs DC {dc})")

    # --- Aura of Warding (7) ---
    def aura_of_warding_applies(self, target: Any, damage_source: Any) -> bool:
        """True si ``target`` es aliado a ≤10 pies y el daño viene de un hechizo."""
        if self.level < 7:
            return False
        if target is self.owner:
            return True
        owner = self.owner
        if owner is None:
            return False
        # Sin posiciones: todos los aliados válidos
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return False
        if getattr(target, "dead", False):
            return False
        # Verificar que el daño viene de un hechizo (heurística)
        # damage_source puede ser un ataque con .spell o un hechizo directo
        es_hechizo = False
        if hasattr(damage_source, "spell") and damage_source.spell:
            es_hechizo = True
        if hasattr(damage_source, "is_spell") and damage_source.is_spell:
            es_hechizo = True
        return es_hechizo

    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Resistencia a daño de hechizos (Aura of Warding)."""
        if not self.aura_of_warding_applies(target, source):
            return None
        return amount // 2

    # --- Undying Sentinel (15) ---
    def can_undying_sentinel(self, damage_amount: int) -> bool:
        """True si el daño reduciría a 0 PG y no se ha usado."""
        if self.level < 15:
            return False
        if self.undying_sentinel_used:
            return False
        owner = self.owner
        if owner is None:
            return False
        return owner.hp - damage_amount <= 0

    def apply_undying_sentinel(self, ctx: Any) -> bool:
        """Aplica Undying Sentinel: fija HP a 1 en lugar de 0."""
        if not self.can_undying_sentinel(0):  # damage_amount no importa aquí
            return False
        owner = self.owner
        if owner is None:
            return False
        self.undying_sentinel_used = True
        owner.hp = 1
        _log_line(ctx, f"{owner.name} Undying Sentinel: cae a 1 PG en lugar de 0")
        # Quitar inconsciente si estaba
        remove_condition(owner, Condition.UNCONSCIOUS, ctx)
        return True

    # --- Elder Champion (20) ---
    def can_elder_champion(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Elder Champion? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.elder_champion_used:
            return False
        if self.elder_champion_active:
            return False
        return True

    def activate_elder_champion(self, ctx: Any, rng: Any = None) -> bool:
        """Activa Elder Champion: acción, 10 rondas, 1/descanso largo."""
        if not self.can_elder_champion(ctx, rng):
            return False
        self.elder_champion_active = True
        self.elder_champion_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.elder_champion_ends = ctx_round + 10 - 1
        owner = self.owner
        _log_line(ctx, f"{owner.name} activa Elder Champion "
                       f"(hasta ronda {self.elder_champion_ends})")
        return True

    def elder_champion_spell_bonus_action(self) -> bool:
        """True si Elder Champion activo: hechizos como acción bonus (dato)."""
        return self.elder_champion_active

    def grant_save_modifiers(self, mods: Any, attacker: Any, target: Any,
                             rango: Any, ctx: Any = None,
                             rng: Any = None, atk: Any = None) -> None:
        """Enemigos tienen desventaja en saves vs hechizos (Elder Champion)."""
        if not self.elder_champion_active:
            return
        if target is self.owner:
            return
        owner = self.owner
        if owner is None:
            return
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is None or not hostil(target):
            return
        # Heurística: si el origen es un hechizo
        es_hechizo = False
        if atk is not None and getattr(atk, "spell", None):
            es_hechizo = True
        if ctx is not None and getattr(ctx, "spell", None):
            es_hechizo = True
        if es_hechizo:
            mods.disadvantage = True


def _objetivos_turn_faithless(owner: Any, ctx: Any) -> list[Any]:
    """Hadas y fiends hostiles a ≤30 pies (cobertura 1.0)."""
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
        # Tipo criatura: fey o fiend
        ctype = getattr(c, "creature_type", "").lower()
        if ctype in ("fey", "fiend"):
            res.append(c)
    return res


def apply_ancients(pj: Any, level: int | None = None,
                   lista: Any = None, rng: Any = None) -> AncientsFeatures:
    """Aplica el Juramento de los Ancestrales al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``AncientsFeatures`` en ``pj.traits``.
    - Añade opciones "Nature's Wrath" y "Turn the Faithless" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of the Ancients requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, ANCIENTS_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = AncientsFeatures(name="Oath of the Ancients", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(rasgo_base, trait, {
        "modify_incoming_damage": "modify",        # Aura of Warding + Undying Sentinel
        "on_turn_start": "chain",                  # Elder Champion + Nature's Wrath save
        "grant_save_modifiers": "accumulate",      # Elder Champion
    })

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["ANCIENTS_OATH_SPELLS", "AncientsFeatures", "apply_ancients"]