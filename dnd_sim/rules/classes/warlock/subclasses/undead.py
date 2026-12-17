"""Subclase Undead (No-muerto) - RHW p24.

Pacto con una entidad no-muerta: liche, vampiro u otra entidad de la no-muerte.
Rasgos por nivel:
- Nivel 3: Form of Dread, Undead Spells
- Nivel 6: Grave Touched
- Nivel 10: Necrotic Husk
- Nivel 14: Superior Dread
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from ....traits.base import Trait
from ....conditions import Condition, apply_condition, remove_condition
from ...common import _de, _es_aliado_vivo
from ..features import WarlockFeatures, _rasgo, _añadir_hechizos_origen

#: Niveles de activación de los rasgos.
FORM_OF_DREAD_LEVEL = 3
GRAVE_TOUCHED_LEVEL = 6
NECROTIC_HUSK_LEVEL = 10
SUPERIOR_DREAD_LEVEL = 14

#: Hechizos No-muertos siempre preparados (PHB 2024 / RHW).
UNDEAD_EXPANDED_SPELLS: dict[int, list[str]] = {
    3: ["bane", "blindness-deafness", "phantasmal-force", "ray-of-sickness"],
    5: ["speak-with-dead", "summon-undead"],
    7: ["greater-invisibility", "phantasmal-killer"],
    9: ["antilife-shell", "cloudkill"],
}


@dataclass
class UndeadFeatures(Trait):
    """Rasgos del Pacto con los No-muertos."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Form of Dread (nivel 3)
    form_of_dread_active: bool = False
    form_of_dread_uses_max: int = 0
    form_of_dread_uses_current: int = 0
    form_of_dread_ends_round: int = 0

    # Grave Touched (nivel 6)
    grave_touched_arcane_necrosis_pending: bool = False  # una vez por turno

    # Necrotic Husk (nivel 10)
    necrotic_husk_unholy_resuscitation_available: bool = True

    # Superior Dread (nivel 14)
    superior_dread_active: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.form_of_dread_active = False
        self.form_of_dread_ends_round = 0
        self.grave_touched_arcane_necrosis_pending = False

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga recursos en descanso largo."""
        if actor is not self.owner:
            return
        from .....core.shared import proficiency_bonus
        # Form of Dread uses = CHA mod (mín 1)
        rasgo = _rasgo(self.owner)
        if rasgo:
            self.form_of_dread_uses_max = max(1, rasgo.cha_mod)
            self.form_of_dread_uses_current = self.form_of_dread_uses_max
        # Unholy Resuscitation se recarga en descanso largo o corto
        self.necrotic_husk_unholy_resuscitation_available = True
        _log_line(ctx, f"{self.owner.name} recupera usos de Form of Dread y Unholy Resuscitation (descanso largo)")

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Unholy Resuscitation en descanso corto."""
        if actor is not self.owner:
            return
        if not self.necrotic_husk_unholy_resuscitation_available:
            self.necrotic_husk_unholy_resuscitation_available = True
            _log_line(ctx, f"{self.owner.name} recupera Unholy Resuscitation (descanso corto)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno."""
        if actor is not self.owner:
            return
        # Expirar Form of Dread
        if self.form_of_dread_active:
            round_num = getattr(ctx, "round", 0)
            if round_num >= self.form_of_dread_ends_round:
                self.form_of_dread_active = False
                self.form_of_dread_ends_round = 0
                _log_line(ctx, f"{self.owner.name} Form of Dread termina")
        # Reset Arcane Necrosis flag (una vez por turno)
        self.grave_touched_arcane_necrosis_pending = False

    # --- Form of Dread (nivel 3) ---
    def form_of_dread_available(self) -> bool:
        """True si Form of Dread disponible."""
        return self.level >= FORM_OF_DREAD_LEVEL and self.form_of_dread_uses_current > 0

    def activate_form_of_dread(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Activa Form of Dread: PG temporales, inmunidad a Frightened, Frightful Avatar."""
        if not self.form_of_dread_available():
            return False

        self.form_of_dread_uses_current -= 1
        self.form_of_dread_active = True
        round_num = getattr(ctx, "round", 0)
        self.form_of_dread_ends_round = round_num + 10  # 1 minuto = 10 rondas

        # Facsimile of Life: PG temporales = 1d10 + nivel
        temp_hp = roll_dice("1d10", rng).value + self.level
        actor.temp_hp = max(getattr(actor, "temp_hp", 0), temp_hp)

        # Fearless Form: inmunidad a Frightened (se maneja via condition_immunities)
        if not hasattr(actor, "condition_immunities"):
            actor.condition_immunities = set()
        from ....core.enums import Condition
        actor.condition_immunities.add(Condition.FRIGHTENED)
        # Si ya estaba asustado, quitar la condición
        if actor.conditions.has(Condition.FRIGHTENED):
            remove_condition(actor, Condition.FRIGHTENED, ctx)

        _log_line(ctx, f"{actor.name} activa Form of Dread: {temp_hp} PG temporales, inmunidad a Frightened, Frightful Avatar activo (1 min)")
        return True

    # --- Frightful Avatar (parte de Form of Dread) ---
    def frightful_avatar_trigger(self, actor: Any, target: Any, ctx: Any, rng: Any) -> bool:
        """Al impactar con ataque: objetivo hace salvación SAB o Frightened 1 ronda."""
        if not self.form_of_dread_active:
            return False
        # Una vez por turno
        if getattr(self, "_frightful_avatar_used_this_turn", False):
            return False

        self._frightful_avatar_used_this_turn = True
        rasgo = _rasgo(actor)
        if not rasgo:
            return False

        dc = rasgo.spell_save_dc
        # Salvación de Sabiduría
        from ....rules.saves import saving_throw
        sr = saving_throw(target, "wis", dc, rng, ctx=ctx, magical=True)
        if not sr.success:
            from ....conditions import Condition, apply_condition
            apply_condition(target, Condition.FRIGHTENED, ctx, source=actor, duration_rounds=1)
            _log_line(ctx, f"Frightful Avatar: {target.name} falla salvación SAB (CD {dc}) -> Frightened 1 ronda")
            return True
        return False

    def on_attack_hit(self, actor: Any, target: Any, ctx: Any, rng: Any) -> None:
        """Hook llamado al impactar: Frightful Avatar + Dreaded Necrosis."""
        if actor is not self.owner:
            return

        # Frightful Avatar (solo si Form of Dread activo)
        if self.form_of_dread_active:
            self._frightful_avatar_used_this_turn = False
            self.frightful_avatar_trigger(actor, target, ctx, rng)

        # Dreaded Necrosis (nivel 6): dado extra de necrótico 1/turno con Form of Dread
        if self.level >= GRAVE_TOUCHED_LEVEL and self.form_of_dread_active:
            from .....core.enums import DamageType, parse_damage_type
            # Verificar si el daño incluye necrótico (simplificado: asumimos que sí si el ataque es del warlock)
            # En implementación real, se verificaría el tipo de daño del ataque
            from .....core.dice import roll_dice
            extra = roll_dice("1d8", rng).value  # dado adicional
            _log_line(ctx, f"Dreaded Necrosis: {extra} daño necrótico extra a {target.name}")

    # --- Grave Touched (nivel 6) ---
    def grave_touched_arcane_necrosis(self, spell_damage_type: str) -> tuple[str, bool]:
        """Arcane Necrosis: ignora resistencia necrótica + cambia tipo a necrótico 1/turno.
        
        Returns: (nuevo_tipo_daño, ignora_resistencia)
        """
        if self.level < GRAVE_TOUCHED_LEVEL:
            return spell_damage_type, False
        if self.grave_touched_arcane_necrosis_pending:
            return spell_damage_type, False

        self.grave_touched_arcane_necrosis_pending = True
        if spell_damage_type != "necrotic":
            return "necrotic", True  # cambia a necrótico, ignora resistencia
        return spell_damage_type, True  # ya es necrótico, ignora resistencia

    # --- Necrotic Husk (nivel 10) ---
    def necrotic_husk_resistance(self) -> tuple[bool, bool]:
        """Necrotic Resilience: resistencia a necrótico siempre, inmunidad con Form of Dread."""
        if self.level < NECROTIC_HUSK_LEVEL:
            return False, False
        return True, self.form_of_dread_active  # (resistencia, inmunidad)

    def on_reduced_to_zero_hp(self, owner: Any, amount: int, damage_type: Any, source: Any, crit: bool, ctx: Any, rng: Any) -> int | None:
        """Unholy Resuscitation (nivel 10): al llegar a 0 PG sin morir."""
        if self.level < NECROTIC_HUSK_LEVEL:
            return None
        if not self.necrotic_husk_unholy_resuscitation_available:
            return None

        self.necrotic_husk_unholy_resuscitation_available = False
        _log_line(ctx, f"{owner.name} activa Unholy Resuscitation!")

        # Daño necrótico 2d10 + mod CHA en emanación 30 ft
        rasgo = _rasgo(owner)
        cha_mod = rasgo.cha_mod if rasgo else 0
        dmg = roll_dice("2d10", rng).value + cha_mod

        from ....core.enums import DamageType
        dt = DamageType.NECROTIC

        # Salvación de CON CD del warlock para cada criatura a 30 ft
        from ....rules.saves import saving_throw
        dc = rasgo.spell_save_dc if rasgo else 10

        # En simulación sin posiciones: todos los combatientes a 30 ft = todos
        for c in getattr(ctx, "combatants", []):
            if c is owner:
                continue
            if not getattr(c, "alive", True):
                continue
            sr = saving_throw(c, "con", dc, rng, ctx=ctx, magical=True)
            final_dmg = dmg if not sr.success else dmg // 2
            from ....core.damage import apply_damage_modifiers, inflict_damage
            final = apply_damage_modifiers(final_dmg, dt, c, magical=True)
            inflict_damage(c, final, dt, source=owner, ctx=ctx, rng=rng, magical=True)

        # Owner HP = 2 × nivel, gana 1 nivel de agotamiento
        new_hp = 2 * self.level
        return new_hp

    # --- Superior Dread (nivel 14) ---
    def superior_dread_active_check(self) -> bool:
        return self.level >= SUPERIOR_DREAD_LEVEL and self.form_of_dread_active

    def superior_dread_resistances(self) -> list[str]:
        """Dread Resistance: resistencia a contundente, perforante, cortante."""
        if not self.superior_dread_active_check():
            return []
        return ["bludgeoning", "piercing", "slashing"]

    def superior_dread_ghostly_flight(self) -> tuple[bool, bool, bool]:
        """Ghostly Flight: (fly_speed, hover, phase_through)."""
        if not self.superior_dread_active_check():
            return False, False, False
        return True, True, True  # fly = speed, hover = True, phase = True

    def superior_dread_profane_casting(self, spell_school: str) -> bool:
        """Profane Casting: conjuración/necromancia sin componentes V/S/M (excepto costosos/consumidos)."""
        if not self.superior_dread_active_check():
            return False
        return spell_school.lower() in ("conjuration", "necromancy")


def _get_undead_trait(actor: Any) -> UndeadFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, UndeadFeatures):
            return trait
    return None


def _build_undead_expanded_spells(level: int) -> list[str]:
    spells = []
    for spell_lvl, spells in UNDEAD_EXPANDED_SPELLS.items():
        if spell_lvl <= level:
            spells.extend(spells)
    return spells


def apply_undead(pj, level=None, rng=None) -> UndeadFeatures:
    """Aplica Undead al PJ (requiere nivel >= 3)."""
    from ..features import WarlockFeatures, _añadir_hechizos_origen
    from .....core.shared import proficiency_bonus

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Undead requiere WarlockFeatures base.")

    trait = UndeadFeatures(name="No-muerto", level=lvl)
    trait.owner = pj

    # Form of Dread (nivel 3): usos = mod CHA (mín 1)
    from .....core.shared import proficiency_bonus
    rasgo = _rasgo(pj)
    if rasgo:
        trait.form_of_dread_uses_max = max(1, rasgo.cha_mod)
        trait.form_of_dread_uses_current = trait.form_of_dread_uses_max

    # Hechizos expandidos siempre preparados
    expanded_spells = _build_undead_expanded_spells(lvl)
    trait.bonus_spells = expanded_spells

    caster = getattr(pj, "spellcasting_pc", None)
    if caster:
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("warlock")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, expanded_spells)

    # Undead Endurance (nivel 6): inmunidad a sueño mágico
    if lvl >= GRAVE_TOUCHED_LEVEL:
        pj.immune_to_magical_sleep = True
        _log_line(None, f"{pj.name} gana Undead Endurance: inmune a sueño mágico, no necesita dormir")

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["UndeadFeatures", "apply_undead", "UNDEAD_EXPANDED_SPELLS"]