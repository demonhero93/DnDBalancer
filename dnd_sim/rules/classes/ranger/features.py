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
        self.foe_slayer_used_this_turn = False

    @property
    def spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros (nivel 2)."""
        return self.level >= 2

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
            # Modificador de habilidad al daño del segundo ataque (off-hand)
            # Se maneja en el motor de ataque; este método devuelve 0 para ataque principal
            return 0
        if style == "Druidic Warrior":
            # Dos trucos de druida (no aplicable en combate directo)
            return 0
        return 0

    def two_weapon_fighting_offhand_bonus(self, attacker: Any) -> int:
        """Bonificador de daño para ataque off-hand con Two-Weapon Fighting (PHB 2024).
        
        Añade el modificador de la característica relevante (FUE o DES) al daño
        del ataque con arma en la mano secundaria.
        """
        if getattr(self.owner, "fighting_style", None) != "Two-Weapon Fighting":
            return 0
        owner = self.owner or attacker
        # Usar el modificador del ataque (FUE para melee, DES para ranged/finesse)
        # Simplificado: asumimos DES para ranger típico
        from ....core.classes.third_caster import third_caster_characteristic
        char = third_caster_characteristic("ranger")  # "wis"
        # En D&D 5e, Two-Weapon Fighting usa el mismo mod que el ataque principal
        # Para simplificar, devolvemos 0 aquí y el motor de ataque debe usar
        # el mod de la característica del ataque. Este método es un hook.
        return 0  # Placeholder: el motor debe añadir el mod de ataque al off-hand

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

    # --- Primeval Awareness (3) ---
    def can_use_primeval_awareness(self) -> bool:
        """Nivel 3: gastar un slot de hechizo para detectar tipos de criaturas (1 milla)."""
        return self.level >= 3 and self.spellcasting

    def use_primeval_awareness(self, spell_slot_level: int = 1) -> bool:
        """Usa Primeval Awareness gastando un slot de hechizo.
        
        Args:
            spell_slot_level: Nivel del slot gastado (1-5). Duración = 1 min × nivel.
        """
        if not self.can_use_primeval_awareness():
            return False
        # En una simulación completa, esto consumiría un slot de hechizo del caster
        # Aquí solo validamos que se pueda usar
        return True

    # --- Tactical Mind (5) ---
    def can_use_tactical_mind(self) -> bool:
        """Nivel 5: al fallar una prueba de habilidad, gastar uso de Channel Nature para +1d6."""
        return self.level >= 5 and self.can_channel_nature()

    def use_tactical_mind(self, rng: Any = None) -> int:
        """Usa Tactical Mind: gasta un uso de Channel Nature para añadir 1d6 a prueba fallida.
        
        Returns:
            Valor del d6 tirado (1-6), o 0 si no se puede usar.
        """
        if not self.can_use_tactical_mind():
            return 0
        self.channel_nature_used += 1
        if rng is None:
            import random
            rng = random.Random()
        return rng.randint(1, 6)

    # --- Tactical Master (9) ---
    def can_use_tactical_master(self) -> bool:
        """Nivel 9: al impactar con ataque, añadir efecto (empujar, derribar, etc.)."""
        return self.level >= 9

    def tactical_master_options(self, attacker: Any, target: Any, ctx: Any = None) -> list[str]:
        """Opciones de Tactical Master disponibles (PHB 2024).
        
        Returns:
            Lista de efectos: "push" (empujar 15 pies), "prone" (derribar),
            "slow" (velocidad 0 hasta fin siguiente turno).
        """
        if not self.can_use_tactical_master():
            return []
        return ["push", "prone", "slow"]

    def apply_tactical_master(self, effect: str, attacker: Any, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Aplica efecto de Tactical Master al objetivo.
        
        Args:
            effect: "push", "prone", o "slow"
            attacker: El ranger que ataca
            target: Objetivo del efecto
            ctx: Contexto de combate
            rng: Generador aleatorio
            
        Returns:
            True si se aplicó el efecto.
        """
        if not self.can_use_tactical_master():
            return False
        if effect not in ("push", "prone", "slow"):
            return False
        
        from ....core.dice import roll_dice
        
        # El objetivo debe hacer una salvación de FUE (CD = 8 + PB + mod SAB)
        pb = getattr(attacker, "proficiency", 0) or 0
        wis_mod = getattr(attacker, "wis_mod", 0) or 0
        dc = 8 + pb + wis_mod
        
        # Simplificado: asumimos que el objetivo falla la salvación
        # En una implementación completa, se haría saving_throw(target, "str", dc, ...)
        
        if effect == "push":
            # Empujar 15 pies
            if ctx is not None:
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"Tactical Master: {target.name} empujado 15 pies")
        elif effect == "prone":
            # Derribar (condición Prone)
            from ...conditions import apply_condition
            apply_condition(target, "prone", source=attacker, duration_rounds=1)
            if ctx is not None:
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"Tactical Master: {target.name} derribado (Prone)")
        elif effect == "slow":
            # Velocidad 0 hasta fin del siguiente turno del ranger
            from ...conditions import apply_condition
            apply_condition(target, "restrained", source=attacker, duration_rounds=1)  # proxy para speed 0
            if ctx is not None:
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"Tactical Master: {target.name} velocidad reducida a 0")
        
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
    # PHB 2024: una vez por turno, puedes convertir un fallo en éxito en una tirada
    # de ataque contra tu Favored Foe, O añadir tu PB al daño de un ataque que impacte.

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        super().reset()
        self.channel_nature_used = 0
        self.favored_foe_target = None
        self.favored_foe_damage_bonus = 0
        self.tireless_used = False
        self.natures_veil_used = 0
        self.natures_veil_max = 0
        self.foe_slayer_used_this_turn = False

    def can_use_foe_slayer(self, target: Any) -> bool:
        """Nivel 20: una vez por turno contra Favored Foe."""
        return (self.level >= 20 
                and not self.foe_slayer_used_this_turn 
                and target is self.favored_foe_target)

    def use_foe_slayer_attack(self, attacker: Any, target: Any, hit: bool, ctx: Any = None) -> tuple[bool, int]:
        """Usa Foe Slayer en una tirada de ataque contra Favored Foe.
        
        Args:
            attacker: El ranger
            target: Objetivo (debe ser Favored Foe)
            hit: Si el ataque impactó originalmente
            ctx: Contexto de combate
            
        Returns:
            Tuple (nuevo_hit, daño_extra). Si falló, convierte a hit (True, 0).
            Si impactó, añade PB al daño (True, PB).
        """
        if not self.can_use_foe_slayer(target):
            return hit, 0
        
        pb = getattr(attacker, "proficiency", 0) or 0
        self.foe_slayer_used_this_turn = True
        
        if not hit:
            # Convertir fallo en éxito
            if ctx is not None:
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"Foe Slayer: {attacker.name} convierte fallo en éxito contra {target.name}")
            return True, 0
        else:
            # Añadir PB al daño
            if ctx is not None:
                from ....core.log import log_line as _log_line
                _log_line(ctx, f"Foe Slayer: {attacker.name} añade +{pb} daño contra {target.name}")
            return True, pb

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: Foe Slayer se recarga."""
        super().on_turn_start(actor, ctx)
        self.foe_slayer_used_this_turn = False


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