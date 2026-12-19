"""Subclase Fathomless (Insondable) - TCE p72 / PHB'24.

Pacto con lo insondable: entidad de las profundidades, Plano Elemental del Agua.
Rasgos por nivel:
- Nivel 1: Expanded Spell List, Tentacle of the Deeps, Gift of the Sea
- Nivel 6: Oceanic Soul, Guardian Coil
- Nivel 10: Grasping Tentacles (Evard's Black Tentacles)
- Nivel 14: Fathomless Plunge
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from ....traits.base import Trait
from ....conditions import Condition, apply_condition
from ...common import _de, _es_aliado_vivo
from ..features import WarlockFeatures, _rasgo, _añadir_hechizos_origen

#: Hechizos expandidos por nivel (siempre preparados, no cuentan contra límite).
FATHOMLESS_EXPANDED_SPELLS: dict[int, list[str]] = {
    1: ["create-or-destroy-water", "thunderwave"],
    2: ["gust-of-wind", "silence"],
    3: ["lightning-bolt", "sleet-storm"],
    4: ["control-water", "summon-elemental"],
    5: ["bigbys-hand", "cone-of-cold"],
}

# Niveles de activación
TENTACLE_LEVEL = 1
GIFT_OF_THE_SEA_LEVEL = 1
OCEANIC_SOUL_LEVEL = 6
GUARDIAN_COIL_LEVEL = 6
GRASPING_TENTACLES_LEVEL = 10
FATHOMLESS_PLUNGE_LEVEL = 14


@dataclass
class FathomlessFeatures(Trait):
    """Rasgos del Pacto con lo Insondable (Fathomless)."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Tentacle of the Deeps (nivel 1)
    tentacle_uses_max: int = 0
    tentacle_uses_current: int = 0
    tentacle_active: bool = False
    tentacle_position: Any = None  # target creature or coordinates

    # Guardian Coil (nivel 6)
    guardian_coil_active: bool = False

    # Grasping Tentacles (nivel 10)
    grasping_tentacles_used: bool = False

    # Fathomless Plunge (nivel 14)
    fathomless_plunge_used: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.tentacle_active = False
        self.tentacle_position = None
        self.guardian_coil_active = False
        # Grasping Tentacles y Fathomless Plunge se recargan en descanso largo/corto

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga usos de Tentacle, Grasping Tentacles en descanso largo."""
        if actor is not self.owner:
            return
        self.tentacle_uses_current = self.tentacle_uses_max
        self.grasping_tentacles_used = False
        _log_line(ctx, f"{self.owner.name} recupera usos de Tentacle of the Deeps y Grasping Tentacles (descanso largo)")

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Fathomless Plunge en descanso corto."""
        if actor is not self.owner:
            return
        self.fathomless_plunge_used = False
        _log_line(ctx, f"{self.owner.name} recupera Fathomless Plunge (descanso corto)")

    # --- Tentacle of the Deeps ---
    def tentacle_available(self) -> bool:
        """True si tiene usos disponibles y no hay tentáculo activo (o puede reemplazar)."""
        rasgo = _rasgo(self.owner)
        if not rasgo or rasgo.level < TENTACLE_LEVEL:
            return False
        return self.tentacle_uses_current > 0

    def activate_tentacle(self, actor: Any, target: Any, ctx: Any, rng: Any) -> bool:
        """Crea tentáculo a 60 ft, ataca a criatura a 10 ft del tentáculo."""
        if not self.tentacle_available():
            return False

        self.tentacle_uses_current -= 1
        self.tentacle_active = True
        self.tentacle_position = target  # simplificado: el tentáculo está en el objetivo

        # Ataque inmediato al crear
        rasgo = _rasgo(actor)
        if not rasgo:
            return False

        # 1d8 frío (2d8 en nivel 10+)
        damage_dice = "2d8" if rasgo.level >= 10 else "1d8"
        damage = roll_dice(damage_dice, rng)
        dc = rasgo.spell_save_dc

        # Aplicar daño frío y reducir velocidad
        from ....core.enums import DamageType, parse_damage_type
        dt = parse_damage_type("cold")
        from ....rules.damage import apply_damage_modifiers, inflict_damage
        final_damage = apply_damage_modifiers(damage, dt, target, magical=True)
        inflict_damage(target, final_damage, dt, source=actor, ctx=ctx, rng=rng, magical=True)

        # Reducir velocidad 10 ft hasta inicio del próximo turno del warlock
        if not hasattr(target, "speed_reduction"):
            target.speed_reduction = 0
        target.speed_reduction += 10
        # Marcar para restaurar en on_turn_start del warlock
        if not hasattr(target, "tentacle_speed_reduced_by"):
            target.tentacle_speed_reduced_by = set()
        target.tentacle_speed_reduced_by.add(self.owner)

        _log_line(ctx, f"{actor.name} invoca Tentacle of the Deeps: {final_damage} frío a {target.name}, velocidad -10 ft")
        return True

    def move_tentacle_and_attack(self, actor: Any, target: Any, ctx: Any, rng: Any) -> bool:
        """Bonus action: mover tentáculo 30 ft y atacar."""
        if not self.tentacle_active:
            return False
        rasgo = _rasgo(actor)
        if not rasgo:
            return False

        # Mover hasta 30 ft (simplificado: puede atacar cualquier objetivo a 60 ft del warlock)
        self.tentacle_position = target

        damage_dice = "2d8" if rasgo.level >= 10 else "1d8"
        damage = roll_dice(damage_dice, rng)
        dt = parse_damage_type("cold")
        from ....rules.damage import apply_damage_modifiers, inflict_damage
        final_damage = apply_damage_modifiers(damage, dt, target, magical=True)
        inflict_damage(target, final_damage, dt, source=actor, ctx=ctx, rng=rng, magical=True)

        # Reducir velocidad
        if not hasattr(target, "speed_reduction"):
            target.speed_reduction = 0
        target.speed_reduction += 10
        if not hasattr(target, "tentacle_speed_reduced_by"):
            target.tentacle_speed_reduced_by = set()
        target.tentacle_speed_reduced_by.add(self.owner)

        _log_line(ctx, f"{actor.name} mueve Tentacle of the Deeps: {final_damage} frío a {target.name}, velocidad -10 ft")
        return True

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Restaura velocidad reducida por tentáculo al inicio del turno del warlock."""
        if actor is not self.owner:
            return
        # Restaurar velocidad de criaturas afectadas por nuestro tentáculo
        for c in getattr(ctx, "combatants", []) if ctx else []:
            if getattr(c, "tentacle_speed_reduced_by", None) and self.owner in c.tentacle_speed_reduced_by:
                c.speed_reduction = max(0, getattr(c, "speed_reduction", 0) - 10)
                c.tentacle_speed_reduced_by.discard(self.owner)

    # --- Guardian Coil (nivel 6) ---
    def guardian_coil_available(self, target: Any) -> bool:
        """True si Guardian Coil puede usarse (nivel 6+, tentáculo activo, objetivo a 10 ft)."""
        if self.level < GUARDIAN_COIL_LEVEL:
            return False
        if not self.tentacle_active:
            return False
        # Simplificado: objetivo a 10 ft del tentáculo = mismo combate
        return True

    def activate_guardian_coil(self, actor: Any, target: Any, ctx: Any, damage: int) -> int:
        """Reacción: reduce daño 1d8 (2d8 en nivel 10+) a objetivo a 10 ft del tentáculo."""
        if not self.guardian_coil_available(target):
            return damage

        rasgo = _rasgo(actor)
        if not rasgo:
            return damage

        reduction_dice = "2d8" if rasgo.level >= 10 else "1d8"
        reduction = roll_dice(reduction_dice, getattr(ctx, "rng", None))
        reduced = max(0, damage - reduction)
        _log_line(ctx, f"{actor.name} usa Guardian Coil: reduce daño {damage} -> {reduced} (reduction {reduction})")
        return reduced

    # --- Grasping Tentacles (nivel 10) ---
    def grasping_tentacles_available(self) -> bool:
        """True si Evard's Black Tentacles libre (1/descanso largo)."""
        return self.level >= GRASPING_TENTACLES_LEVEL and not self.grasping_tentacles_used

    def cast_grasping_tentacles(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Lanza Evard's Black Tentacles gratis, da PG temporales = nivel, concentración inquebrantable."""
        if not self.grasping_tentacles_available():
            return False

        self.grasping_tentacles_used = True

        # PG temporales = nivel de warlock
        temp_hp = self.level
        actor.temp_hp = max(getattr(actor, "temp_hp", 0), temp_hp)

        # Encontrar el hechizo Evard's Black Tentacles en preparados
        caster = getattr(actor, "spellcasting_pc", None)
        if caster:
            for spell in caster.preparados:
                if getattr(spell, "index", "") == "evards-black-tentacles":
                    # Marcar: concentración inquebrantable, no gasta slot
                    spell.grasping_tentacles_free = True
                    spell.unbreakable_concentration = True
                    _log_line(ctx, f"{actor.name} usa Grasping Tentacles: Evard's Black Tentacles gratis, {temp_hp} PG temporales, concentración inquebrantable")
                    return True

        _log_line(ctx, f"{actor.name} usa Grasping Tentacles: {temp_hp} PG temporales (hechizo no encontrado)")
        return True

    # --- Fathomless Plunge (nivel 14) ---
    def fathomless_plunge_available(self) -> bool:
        """True si Fathomless Plunge disponible (1/descanso corto/largo)."""
        return self.level >= FATHOMLESS_PLUNGE_LEVEL and not self.fathomless_plunge_used

    def activate_fathomless_plunge(self, actor: Any, targets: list, ctx: Any) -> bool:
        """Teleporta al warlock y hasta 5 aliados a 30 ft hasta 1 milla a agua conocida."""
        if not self.fathomless_plunge_available():
            return False
        if len(targets) > 5:
            targets = targets[:5]

        self.fathomless_plunge_used = True
        # En simulación sin mapa: teletransporte exitoso, sin efecto mecánico extra
        names = ", ".join(getattr(t, "name", str(t)) for t in targets)
        _log_line(ctx, f"{actor.name} usa Fathomless Plunge: teletransporta a {names} a cuerpo de agua conocido (1 milla)")
        return True


def _rasgo(actor: Any) -> WarlockFeatures | None:
    """Primer WarlockFeatures del actor (o None)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, WarlockFeatures):
            return trait
    return None


def apply_fathomless(pj, level=None, rng=None) -> FathomlessFeatures:
    """Aplica Fathomless al PJ (requiere nivel >= 1)."""
    from ..features import WarlockFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Fathomless requiere WarlockFeatures base.")

    trait = FathomlessFeatures(name="Fathomless", level=lvl)
    trait.owner = pj

    # Tentacle uses = proficiency bonus (recuperan en descanso largo)
    proficiency_bonus = __import__("dnd_sim.core.shared", fromlist=["proficiency_bonus"]).proficiency_bonus
    trait.tentacle_uses_max = proficiency_bonus(lvl)
    trait.tentacle_uses_current = trait.tentacle_uses_max

    # Añadir hechizos expandidos siempre preparados
    expanded_spells = []
    for spell_lvl, spells in FATHOMLESS_EXPANDED_SPELLS.items():
        if spell_lvl <= lvl:
            expanded_spells.extend(spells)
    trait.bonus_spells = expanded_spells

    if caster := getattr(pj, "spellcasting_pc", None):
        from dnd_sim.data.class_spells import load_class_spell_list
        spell_list = load_class_spell_list("warlock")
        _añadir_hechizos_origen(pj, caster, lvl, spell_list, expanded_spells)

    # Gift of the Sea (nivel 1): velocidad nado 40 ft, respirar bajo agua
    pj.swim_speed = 40
    pj.can_breathe_underwater = True
    _log_line(None, f"{pj.name} gana Gift of the Sea: velocidad nado 40 ft, respira bajo agua")

    # Oceanic Soul (nivel 6): resistencia al frío, comunicación bajo agua
    if lvl >= OCEANIC_SOUL_LEVEL:
        from ....core.enums import DamageType
        pj.resistances.add(DamageType.COLD)
        pj.can_communicate_underwater = True
        _log_line(None, f"{pj.name} gana Oceanic Soul: resistencia al frío, comunicación bajo agua")

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["FathomlessFeatures", "apply_fathomless", "FATHOMLESS_EXPANDED_SPELLS"]
