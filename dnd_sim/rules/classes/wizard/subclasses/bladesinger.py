"""Subclase Bladesinger (Escuela de Bladesinging) - TCE p76 / PHB 2024.

Rasgos por nivel (PHB 2024 / TCE):
- **Training in War and Song** (2): Prof. armadura ligera, arma 1 mano elegida,
  Performance. (Opción A: dato sin efecto en modelo).
- **Bladesong** (2): Bonus action, 1 min (10 rds), PB uses/LR.
  Beneficios: +INT a AC (mín +1), +10 ft speed, adv Acrobatics, +INT a Con saves concentración.
  Fin: incapacitado, armadura media/pesada, escudo, ataque a dos manos.
- **Extra Attack** (6): 2 ataques, puede sustituir 1 por truco.
- **Song of Defense** (10): Reacción al recibir daño, gasta slot, reduce 5×nivel slot.
- **Song of Victory** (14): +INT mod (mín +1) a daño arma cuerpo a cuerpo con Bladesong.

Diferencias TCE vs PHB 2024:
- PHB 2024 no tiene Bladesinger (está en TCE/SCAG/FRHoF).
- TCE: Bladesong usa bonus action, PB uses/LR.
- PHB 2024 (si existiera) podría cambiar usos a INT mod/LR o similar.
- Extra Attack + cantrip: TCE dice "in place of one of those attacks"; PHB 2024
  War Magic EK permite sustituir ataque por truco (similar).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.classes import ABJURATION_SCHOOL_SPELLS  # reuso tabla genérica
from ....spells import hechizo_soportado
from ....spells.caster import SpellSlots
from ....traits.base import Trait
from ....conditions import Condition, apply_condition
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


# Bladesong se trackea manualmente en el trait (no usa ConditionTracker)
# porque no es una condición estándar de D&D 5e.


@dataclass
class BladesingerFeatures(Trait):
    """Rasgos de la subclase Bladesinger."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Bladesong (nivel 2)
    bladesong_uses_max: int = 0
    bladesong_uses_current: int = 0
    bladesong_active: bool = False
    bladesong_condition: Any = field(default=None, repr=False)

    # Extra Attack (nivel 6): flag para acción custom
    extra_attack_granted: bool = False

    # Song of Defense (nivel 10): 1/reacción por turno
    song_of_defense_used_this_turn: bool = False

    # Bladesong duration tracking (manual, 10 rounds = 1 min)
    bladesong_rounds_remaining: int = 0

    def reset(self) -> None:
        """Nuevo combate: recarga Bladesong (long rest) y limpia flags por turno."""
        self.bladesong_uses_current = self.bladesong_uses_max
        self.bladesong_active = False
        self.bladesong_rounds_remaining = 0
        self.song_of_defense_used_this_turn = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        if actor is self.owner:
            self.song_of_defense_used_this_turn = False
            # Decrement Bladesong duration
            if self.bladesong_active:
                self.bladesong_rounds_remaining -= 1
                if self.bladesong_rounds_remaining <= 0:
                    self.end_bladesong(actor, ctx)

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        pass

    # --- Bladesong (nivel 2) ---

    def can_start_bladesong(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede iniciar Bladesong."""
        if self.level < 2:
            return False
        if self.bladesong_active:
            return False
        if self.bladesong_uses_current <= 0:
            return False
        if actor is not self.owner:
            return False
        if rng is None:
            return False
        # Condiciones de fin: armadura media/pesada, escudo, dos manos
        # Opción 3: no modelamos armadura/escudo en combatiente → skip
        return True

    def start_bladesong(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Inicia Bladesong: activa buffs por 10 rounds."""
        if not self.can_start_bladesong(actor, ctx, rng):
            return False

        self.bladesong_uses_current -= 1
        self.bladesong_active = True
        self.bladesong_rounds_remaining = 10

        int_mod = actor.abilities.mod("int") if hasattr(actor, "abilities") else 0
        bonus = max(1, int_mod)

        _log_line(ctx, f"{actor.name} inicia Bladesong (+{bonus} AC, +10 ft, "
                       f"adv Acrobatics, +{bonus} Con saves concentración, "
                       f"usos {self.bladesong_uses_current}/{self.bladesong_uses_max})")
        return True

    def end_bladesong(self, actor: Any, ctx: Any = None) -> None:
        """Termina Bladesong prematuramente."""
        if not self.bladesong_active:
            return
        self.bladesong_active = False
        self.bladesong_rounds_remaining = 0
        _log_line(ctx, f"{actor.name} Bladesong termina")

    def is_bladesong_active(self) -> bool:
        return self.bladesong_active

    def get_bladesong_ac_bonus(self) -> int:
        """Bonus a AC = INT mod (mín +1)."""
        if not self.bladesong_active:
            return 0
        int_mod = self.owner.abilities.mod("int") if self.owner and hasattr(self.owner, "abilities") else 0
        return max(1, int_mod)

    def get_bladesong_speed_bonus(self) -> int:
        """Bonus a velocidad = 10 ft."""
        return 10 if self.bladesong_active else 0

    def grant_ac_modifiers(self, mods: Any, target: Any, ctx: Any = None) -> None:
        """Hook: Bladesong bonus a AC."""
        if self.bladesong_active and target is self.owner:
            mods.ac_bonus = getattr(mods, "ac_bonus", 0) + self.get_bladesong_ac_bonus()

    def grant_save_advantage(self, target: Any, save_type: str, ctx: Any = None) -> bool:
        """Hook: Bladesong advantage en Dex (Acrobatics) y Con (concentración)."""
        if not self.bladesong_active or target is not self.owner:
            return False
        # Acrobatics = Dex check → advantage
        # Concentration = Con save → advantage (manejado en chequeo_concentracion_al_danio)
        if save_type == "dex" or save_type == "con":
            return True
        return False

    def grant_ability_check_bonus(self, actor: Any, ability: str, ctx: Any = None) -> int:
        """Hook: Bladesong advantage en Acrobatics (Dex)."""
        if not self.bladesong_active or actor is not self.owner:
            return 0
        # El motor usa este hook para checks; devolvemos bonus si es Acrobatics
        # Nota: advantage se maneja en grant_save_advantage para saves
        return 0

    # --- Extra Attack + Cantrip (nivel 6) ---

    def can_extra_attack_cantrip(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede usar Extra Attack con truco (nivel 6+)."""
        return (self.level >= 6
                and actor is self.owner
                and rng is not None
                and self.bladesong_active)  # Requiere Bladesong activo por flavour

    # --- Song of Defense (nivel 10) ---

    def can_song_of_defense(self, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Song of Defense: reacción al recibir daño, gasta slot."""
        if self.level < 10:
            return False
        if self.song_of_defense_used_this_turn:
            return False
        if target is not self.owner:
            return False
        if not self.bladesong_active:
            return False
        # rng es opcional para validación básica

        # Verificar que tiene slots gastables
        caster = getattr(self.owner, "spellcasting_pc", None)
        if not caster:
            return False
        slots: SpellSlots = caster.slots
        for i, current in enumerate(slots.actuales):
            if current > 0:
                return True
        return False

    def apply_song_of_defense(self, target: Any, damage: int, ctx: Any = None, rng: Any = None) -> int:
        """Reduce daño 5×nivel slot gastado. Retorna daño reducido."""
        if not self.can_song_of_defense(target, ctx, rng):
            return damage

        caster = getattr(self.owner, "spellcasting_pc", None)
        if not caster:
            return damage

        slots: SpellSlots = caster.slots
        # Elegir slot más alto disponible (greedy)
        for i in range(len(slots.actuales) - 1, -1, -1):
            if slots.actuales[i] > 0:
                slot_level = i + 1
                slots.actuales[i] -= 1
                reduction = 5 * slot_level
                reduced = max(0, damage - reduction)
                self.song_of_defense_used_this_turn = True
                _log_line(ctx, f"{self.owner.name} Song of Defense: gasta slot nivel {slot_level}, "
                               f"reduce daño {damage}→{reduced} (-{reduction})")
                return reduced

        return damage

    def modify_incoming_damage(self, target: Any, amount: int, damage_type: Any,
                               source: Any, ctx: Any = None) -> int | None:
        """Hook: Song of Defense reduce daño."""
        if self.level >= 10 and self.bladesong_active:
            reduced = self.apply_song_of_defense(target, amount, ctx, getattr(ctx, "rng", None))
            if reduced != amount:
                return reduced
        return None

    # --- Song of Victory (nivel 14) ---

    def get_song_of_victory_bonus(self) -> int:
        """Song of Victory: +INT mod (mín +1) a daño arma cuerpo a cuerpo."""
        if self.level < 14 or not self.bladesong_active:
            return 0
        int_mod = self.owner.abilities.mod("int") if self.owner and hasattr(self.owner, "abilities") else 0
        return max(1, int_mod)

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Song of Victory: añade daño a ataques de arma cuerpo a cuerpo."""
        if self.level < 14 or not self.bladesong_active:
            return
        if attacker is not self.owner:
            return
        if not atk or getattr(atk, "spell_attack", False):
            return
        if getattr(atk, "range", "melee") != "melee":
            return
        if int(damage or 0) <= 0:
            return

        bonus = self.get_song_of_victory_bonus()
        if bonus > 0:
            # Añadir daño extra del mismo tipo
            from ...damage import inflict_damage
            from ....core.enums import DamageType, parse_damage_type
            dt = getattr(atk, "damage_type", "slashing")
            if isinstance(dt, str):
                dt = parse_damage_type(dt)
            inflict_damage(target, bonus, dt, source=attacker, ctx=ctx, rng=getattr(ctx, "rng", None))
            _log_line(ctx, f"{attacker.name} Song of Victory: +{bonus} daño (INT)")


def apply_bladesinger(pj, level=None, lista=None, performance: bool = False) -> BladesingerFeatures:
    """Aplica la subclase Bladesinger al PJ.

    Parámetros:
    - ``performance``: si True, concede proficiencia en Performance (validada).
    """
    from ..features import WIZARD_SKILLS
    from ....spells import aplicar_lanzamiento
    from . import BladesingerFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    if lvl < 2:
        return None

    base_trait = None
    for trait in getattr(pj, "traits", None) or []:
        if isinstance(trait, WizardFeatures):
            base_trait = trait
            break

    if base_trait is None:
        raise ValueError("apply_bladesinger requiere WizardFeatures base")

    domain = BladesingerFeatures(name="Bladesinger", level=lvl)
    domain.owner = pj

    # Training in War and Song (nivel 2): Performance skill
    if performance:
        # Validar y añadir Performance
        from dnd_sim.core.skills import normalize_skill
        perf = normalize_skill("performance")
        pj.skill_proficiencies = set(pj.skill_proficiencies or set()) | {perf}
        _log_line(None, f"{pj.name} Bladesinger: gana proficiencia en Performance")

    # Bladesong uses = PB
    from dnd_sim.core.shared import proficiency_bonus
    domain.bladesong_uses_max = proficiency_bonus(lvl)
    domain.bladesong_uses_current = domain.bladesong_uses_max

    # Extra Attack (nivel 6): se maneja via Action custom en motor
    domain.extra_attack_granted = lvl >= 6

    # Añadir hechizos de escuela (Bladesinger no tiene escuela fija en TCE;
    # usamos Abjuration como placeholder o none)
    # _añadir_hechizos_escuela(pj, pj.spellcasting_pc, lvl, lista, "abjuration")

    # Encadenar hooks
    _encadenar_hook(base_trait, domain, "grant_ac_modifiers")
    _encadenar_hook(base_trait, domain, "grant_save_advantage")
    _encadenar_hook(base_trait, domain, "modify_incoming_damage")
    _encadenar_hook(base_trait, domain, "after_dealing_hit")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["BladesingerFeatures", "apply_bladesinger"]