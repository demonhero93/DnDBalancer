"""Rasgos base del Ranger (PHB 2024)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ....core.classes.third_caster import (
    ThirdCasterFeatures,
    ConcentrationTrait,
    make_partial_caster_def,
)
from ....core.classes.ranger import (
    RANGER_SAVES,
    RANGER_SKILLS,
    RANGER_STYLES,
    RANGER_FEATURES,
    channel_nature_uses,
    ranger_prepared_spells,
    ranger_extra_attacks_for,
    MIN_LEVEL,
)
from dnd_sim.rules.spells import ClassSpellList
from dnd_sim.rules.spells.caster import aplicar_lanzamiento
from ....core.randomness import pick
from ...traits.base import Trait
from ...conditions import Condition
from ...damage import apply_damage_modifiers, inflict_damage
from ...saves import saving_throw
from ....core.dice import roll_dice
from ....core.enums import DamageType, parse_damage_type


@dataclass
class RangerFeatures(Trait, ThirdCasterFeatures, ConcentrationTrait):
    """Rasgos base del Ranger (nivel 1+)."""

    # Ranger es half caster, nivel 2+
    caster_class: str = "ranger"

    #: Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    #: Combatiente dueño del rasgo.
    owner: Any = field(default=None, repr=False, compare=False)

    def __post_init__(self):
        ConcentrationTrait.__init__(self)
        # Asegurar que owner se propague
        if self.owner is not None:
            self.owner = self.owner
        # Inicializar estado por combate
        self.channel_nature_used = 0
        self.favored_foe_target = None
        self.favored_foe_damage_bonus = 0
        self.tireless_used = False
        self.natures_veil_used = 0

    @property
    def spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros (nivel 2)."""
        return self.level >= 2

    @property
    def spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros (nivel 2)."""
        return self.level >= 2

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        super().reset()
        self.channel_nature_used = 0
        self.favored_foe_target = None
        self.favored_foe_damage_bonus = 0
        self.tireless_used = False
        self.natures_veil_used = 0
        self.natures_veil_max = 0

    # --- Favored Enemy (1) ---
    def favored_enemy_bonus(self) -> int:
        return 2 if self.level >= 1 else 0

    # --- Natural Explorer (1) ---
    def natural_explorer_benefits(self) -> dict[str, Any]:
        return {"difficult_terrain": False, "tracking_advantage": True}

    # --- Fighting Style (2) ---
    def fighting_style_bonus(self, attack: Any, ctx: Any = None) -> int:
        """Bonificación por estilo de combate. Devuelve bonificador a ataque/daño."""
        style = getattr(self.owner, "fighting_style", None)
        if style == "Archery" and getattr(attack, "range_type", None) == "ranged":
            return 2
        if style == "Defense":
            return 1  # +1 CA (se maneja en defense_ac_bonus)
        if style == "Dueling" and getattr(attack, "range_type", None) == "melee":
            # Una mano, sin arma de dos manos: +2 daño
            return 2
        if style == "Two-Weapon Fighting":
            # Modificador de habilidad al daño del segundo ataque
            return 0  # Se maneja en el motor de ataque
        if style == "Druidic Warrior":
            # Dos trucos de druida (no aplicable en combate directo)
            return 0
        return 0

    def defense_ac_bonus(self, target: Any, attacker: Any, rango: Any, ctx: Any = None) -> int:
        """+1 CA por estilo Defense."""
        if getattr(self.owner, "fighting_style", None) == "Defense":
            return 1
        return 0

    # --- Channel Nature (3) ---
    def can_channel_nature(self) -> bool:
        max_uses = channel_nature_uses(self.level)
        return self.level >= 3 and self.channel_nature_used < max_uses

    def use_channel_nature(self) -> bool:
        if not self.can_channel_nature():
            return False
        self.channel_nature_used += 1
        return True

    # --- Favored Foe (6) ---
    def can_mark_favored_foe(self) -> bool:
        """Nivel 6: Marcar un enemigo como Favored Foe (bonus action)."""
        return self.level >= 6 and self.favored_foe_target is None

    def mark_favored_foe(self, target: Any, ctx: Any = None) -> bool:
        """Marca al objetivo como Favored Foe. Una vez por turno, sin concentración."""
        if not self.can_mark_favored_foe():
            return False
        self.favored_foe_target = target
        pb = getattr(self.owner, "proficiency", 0) or 0
        self.favored_foe_damage_bonus = pb
        if ctx is not None:
            from ....core.log import log_line as _log_line
            _log_line(ctx, f"{self.owner.name} marca a {target.name} como Favored Foe (+{pb} daño)")
        return True

    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """Daño extra de Favored Foe (nivel 6) y estilo Dueling/Archery."""
        bonus = 0
        owner = self.owner or attacker
        if attacker is not owner:
            return 0

        # Favored Foe (6): daño extra al objetivo marcado
        if self.level >= 6 and target is self.favored_foe_target:
            bonus += self.favored_foe_damage_bonus

        # Fighting Style bonuses
        style = getattr(owner, "fighting_style", None)
        if style == "Dueling" and rango == "melee":
            # Arma de una mano, sin arma en la otra mano
            # Simplificado: asumimos que cumple la condición
            bonus += 2
        elif style == "Archery" and rango == "ranged":
            bonus += 2

        return bonus

    def on_target_death(self, target: Any, ctx: Any = None) -> None:
        """Si muere el objetivo de Favored Foe, liberar la marca."""
        if target is self.favored_foe_target:
            self.favored_foe_target = None
            self.favored_foe_damage_bonus = 0

    # --- Extra Attack (5) ---
    def extra_attacks(self) -> int:
        """Número de ataques extra (1/2/3 en 5/11/20)."""
        return ranger_extra_attacks_for(self.level) - 1

    # --- Tactical Mind (5) ---
    # En PHB 2024: cuando fallas una prueba de habilidad, puedes gastar un uso
    # de Channel Nature para añadir 1d6. No implementado (fuera de combate).

    # --- Tireless (11) ---
    def can_use_tireless(self) -> bool:
        """Nivel 11: recuperar un uso de Channel Nature (una vez por descanso)."""
        return self.level >= 11 and not self.tireless_used and self.channel_nature_used > 0

    def use_tireless(self) -> bool:
        if not self.can_use_tireless():
            return False
        self.channel_nature_used -= 1
        self.tireless_used = True
        return True

    # --- Hide in Plain Sight (10) ---
    def can_hide_in_plain_sight(self) -> bool:
        """Nivel 10: crear camuflaje (1 min = 10 rondas). Solo fuera de combate."""
        return self.level >= 10

    # --- Nature's Veil (14) ---
    def can_use_natures_veil(self) -> bool:
        """Nivel 14: acción bonus para volverse invisible hasta inicio siguiente turno."""
        return self.level >= 14 and self.natures_veil_used < self.natures_veil_max

    def use_natures_veil(self, ctx: Any = None) -> bool:
        """Usa Nature's Veil: invisible hasta inicio de su próximo turno."""
        if not self.can_use_natures_veil():
            return False
        self.natures_veil_used += 1
        # Aplicar condición Invisible
        from ...conditions import apply_condition
        apply_condition(self.owner, "invisible", source=self.owner, duration_rounds=1)
        if ctx is not None:
            from ....core.log import log_line as _log_line
            _log_line(ctx, f"{self.owner.name} usa Nature's Veil (invisible 1 turno)")
        return True

    @property
    def natures_veil_max(self) -> int:
        """Usos = bono de competencia."""
        pb = getattr(self.owner, "proficiency", 0) or 0
        return max(1, pb)

    # --- Feral Senses (18) ---
    def feral_senses_ignore_invisible(self) -> bool:
        """Nivel 18: no desventaja contra invisibles, conoce su ubicación."""
        return self.level >= 18

    # --- Foe Slayer (20) ---
    # En PHB 2024: una vez por turno, convertir fallo en éxito o añadir PB a daño.
    # Simplificado: bonificador a ataque/daño contra Favored Foe
    def foe_slayer_bonus(self) -> int:
        """Nivel 20: +PB a tiradas de ataque o daño contra Favored Foe."""
        if self.level >= 20 and self.favored_foe_target is not None:
            return getattr(self.owner, "proficiency", 0) or 0
        return 0


def apply_ranger(
    pj: Any,
    level: int | None = None,
    *,
    style: str = "Archery",
    subclass: str | None = None,
    **kwargs,
) -> Any:
    """Aplica la clase Ranger a un PJ nivel 1-20.

    Args:
        pj: PlayerCharacter a modificar.
        level: Nivel del PJ (1-20). Si None, usa pj.level.
        style: Estilo de combate (Archery, Defense, etc.).
        subclass: Subclase a aplicar (opcional).
    """
    from ....core.classes.ranger import RANGER_SAVES, RANGER_SKILLS

    lvl = level or getattr(pj, "level", 1)
    pj.level = lvl

    # Salvaciones
    pj.saves = list(RANGER_SAVES)

    # Habilidades: elegir 3
    pj.skill_proficiencies = list(RANGER_SKILLS)[:3]

    # Estilo de combate
    pj.fighting_style = style

    # Rasgo base
    trait = RangerFeatures(level=lvl, owner=pj)
    pj.traits.append(trait)

    # Spellcasting (nivel 2+)
    if lvl >= 2:
        from ....data.class_spells import load_class_spell_list
        from ....rules.spells.caster import aplicar_lanzamiento
        from ....core.classes.ranger import make_ranger_spellcasting_def
        lista = load_class_spell_list("ranger", nivel_lanzador=lvl)
        import random
        rng = random.Random(0)
        def_ = make_ranger_spellcasting_def()
        caster = aplicar_lanzamiento(pj, lvl, def_, lista, rng=rng)
        pj.spellcasting_pc = caster

    # Subclase
    if subclass:
        from .subclasses import get_ranger_subclass
        sub_cls = get_ranger_subclass(subclass)
        if sub_cls:
            sub_cls(pj, lvl)

    return pj