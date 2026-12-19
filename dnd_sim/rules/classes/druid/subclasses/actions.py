"""Acciones de subclases del Druida."""
from __future__ import annotations

from typing import Any

from dnd_sim.core.randomness import pick
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.model.actions import ActionType, CombatAction, CombatContext
from dnd_sim.rules.saves import saving_throw
from dnd_sim.core.enums import DamageType, parse_damage_type
from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage
from dnd_sim.rules.conditions import Condition, apply_condition
from dnd_sim.rules.traits.base import Trait
from dnd_sim.rules.classes.common import _de


class NatureSanctuaryAction(CombatAction):
    """Nature's Sanctuary (Land nivel 14): acción Mágica, sanctuary effect."""

    name = "Nature's Sanctuary"
    type = ActionType.ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .land import LandFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, LandFeatures):
                return t.level >= 14 and not t.natures_sanctuary_used
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .land import LandFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, LandFeatures):
                t.natures_sanctuary_used = True
                # Sanctuary: los enemigos deben hacer Wis save para atacar al druida
                # Duración: 1 minuto (10 rondas) o hasta que el druida ataque/lance hechizo dañino
                apply_condition(actor, Condition(
                    type="sanctuary",
                    source=actor,
                    duration_rounds=10,
                    save_dc=trait.spell_save_dc if (trait := _de(actor, LandFeatures)) else 15,
                    save_ability="wis",
                ), ctx)
                _log_line(ctx, f"{actor.name} activa Nature's Sanctuary")
                break


# =============================================================================
# CIRCLE OF THE MOON
# =============================================================================

class MoonCombatWildShapeAction(CombatAction):
    """Combat Wild Shape (Moon nivel 3): Wild Shape como acción Bonus (ya es bonus base)."""

    name = "Combat Wild Shape"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .moon import MoonFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, MoonFeatures):
                return t.level >= 3
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        # Moon usa Wild Shape normal (ya es Bonus Action)
        pass


class MoonPrimalStrikeAction(CombatAction):
    """Primal Strike (Moon nivel 6): ataques en Wild Shape son mágicos."""

    name = "Primal Strike"
    type = ActionType.ACTION  # pasivo: se usa como rasgo pasivo


class MoonElementalWildShapeAction(CombatAction):
    """Elemental Wild Shape (Moon nivel 10): puede asumir forma de elemental."""

    name = "Elemental Wild Shape"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .moon import MoonFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, MoonFeatures):
                return t.level >= 10 and t.wild_shape_uses_current > 0
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        # Elementales: air, earth, fire, water elemental (CR 5)
        # Gasta 2 usos de Wild Shape
        pass


class MoonThousandFormsAction(CombatAction):
    """Thousand Forms (Moon nivel 14): alter self a voluntad."""

    name = "Thousand Forms"
    type = ActionType.ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .moon import MoonFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, MoonFeatures):
                return t.level >= 14
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        # Alter self: cambiar apariencia, tamaño, voz
        # Dato sin efecto en combate
        pass


# =============================================================================
# CIRCLE OF THE SEA
# =============================================================================

class WrathOfTheSeaAction(CombatAction):
    """Wrath of the Sea (Sea nivel 3): acción Bonus, aura 10ft, cold/thunder, push 15ft Con save."""

    name = "Wrath of the Sea"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .sea import SeaFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SeaFeatures):
                return t.level >= 3 and not t.wrath_active
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .sea import SeaFeatures
        from dnd_sim.core.classes import SEA_WRATH_DAMAGE

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SeaFeatures):
                t.wrath_active = True
                t.wrath_damage = SEA_WRATH_DAMAGE.get(t.level, "1d6")
                _log_line(ctx, f"{actor.name} activa Wrath of the Sea ({t.wrath_damage} cold/thunder, push 15ft)")
                break


class SeasGiftAction(CombatAction):
    """Sea's Gift (Sea nivel 6): swim/fly speed, water breathing."""

    name = "Sea's Gift"
    type = ActionType.ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .sea import SeaFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SeaFeatures):
                return t.level >= 6 and not t.seas_gift_active
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .sea import SeaFeatures
        from dnd_sim.core.classes import SEA_SWIM_SPEED, SEA_FLY_SPEED, SEA_WATER_BREATHING

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SeaFeatures):
                t.seas_gift_active = True
                actor.speed = getattr(actor, "speed", 30)
                actor.speed_swim = SEA_SWIM_SPEED
                actor.speed_fly = SEA_FLY_SPEED if t.level >= 10 else 0
                actor.water_breathing = SEA_WATER_BREATHING
                _log_line(ctx, f"{actor.name} activa Sea's Gift (swim {SEA_SWIM_SPEED}, fly {actor.speed_fly})")
                break


class OceanicGiftAction(CombatAction):
    """Oceanic Gift (Sea nivel 10): comparte Sea's Gift con aliados."""

    name = "Oceanic Gift"
    type = ActionType.ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .sea import SeaFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SeaFeatures):
                return t.level >= 10 and t.seas_gift_active
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        # Compartir Sea's Gift con aliados a 30ft (PB aliados)
        pass


class GiftOfTheSeaAction(CombatAction):
    """Gift of the Sea (Sea nivel 14): resistencia cold/lightning/thunder."""

    name = "Gift of the Sea"
    type = ActionType.ACTION  # pasivo: se usa como rasgo pasivo

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .sea import SeaFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SeaFeatures):
                return t.level >= 14
        return False


# =============================================================================
# CIRCLE OF THE STARS
# =============================================================================

class StarryFormAction(CombatAction):
    """Starry Form (Stars nivel 3): acción Bonus, pick archer/chalice/dragon."""

    name = "Starry Form"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .stars import StarsFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, StarsFeatures):
                return t.level >= 3 and not t.starry_form_active
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .stars import StarsFeatures
        from dnd_sim.core.classes import STARRY_FORMS

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, StarsFeatures):
                t.starry_form_active = True
                t.starry_form_type = pick(ctx.rng, STARRY_FORMS)  # archer, chalice, dragon
                _log_line(ctx, f"{actor.name} asume Starry Form: {t.starry_form_type}")
                break


class CosmicOmenAction(CombatAction):
    """Cosmic Omen (Stars nivel 6): reacción, d6 a attack/save."""

    name = "Cosmic Omen"
    type = ActionType.REACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .stars import StarsFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, StarsFeatures):
                return t.level >= 6 and t.cosmic_omen_uses > 0
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .stars import StarsFeatures
        from dnd_sim.core.classes import COSMIC_OMEN_DIE
        from dnd_sim.core.dice import roll_dice

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, StarsFeatures):
                t.cosmic_omen_uses -= 1
                bonus = roll_dice(COSMIC_OMEN_DIE, ctx.rng)
                # weal (ventaja) o woe (desventaja) - pick aleatorio
                is_weal = pick(ctx.rng, [True, False])
                if is_weal:
                    # Añadir bonus a attack roll o save del aliado
                    pass
                else:
                    # Restar bonus a attack roll o save del enemigo
                    pass
                _log_line(ctx, f"{actor.name} Cosmic Omen: {'weal' if is_weal else 'woe'} {bonus}")
                break


# TwinklingConstellations and FullOfStars son features pasivas, no acciones.
# Se implementan como hooks en apply_stars, no como acciones.


# =============================================================================
# CIRCLE OF SPORES
# =============================================================================

class HaloOfSporesAction(CombatAction):
    """Halo of Spores (Spores nivel 3): reacción, necrotic damage 10ft."""

    name = "Halo of Spores"
    type = ActionType.REACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .spores import SporesFeatures
        from dnd_sim.core.classes import SPORES_HALO_DAMAGE
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SporesFeatures):
                return t.level >= 3 and t.halo_uses > 0
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .spores import SporesFeatures
        from dnd_sim.core.classes import SPORES_HALO_DAMAGE
        from dnd_sim.core.dice import roll_dice
        from dnd_sim.core.log import log_line as _log_line

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SporesFeatures):
                t.halo_uses -= 1
                damage = roll_dice(SPORES_HALO_DAMAGE.get(t.level, "1d4"), ctx.rng)
                # Aplicar a enemigos a 10ft (Con save mitad)
                _log_line(ctx, f"{actor.name} Halo of Spores: {damage} necrotic")
                break


class SymbioticEntityAction(CombatAction):
    """Symbiotic Entity (Spores nivel 3): acción Bonus, gasta Wild Shape -> temp HP + bonus damage."""

    name = "Symbiotic Entity"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .spores import SporesFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SporesFeatures):
                return t.level >= 3 and not t.symbiotic_active and t.wild_shape_uses_current > 0
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .spores import SporesFeatures

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SporesFeatures):
                t.wild_shape_uses_current -= 1
                t.symbiotic_active = True
                # Temp HP = 1d6 * level (roll once)
                from dnd_sim.core.dice import roll_dice
                temp_hp = roll_dice("1d6", ctx.rng) * t.level
                actor.temp_hp = max(getattr(actor, "temp_hp", 0), temp_hp)
                t.symbiotic_damage_bonus = True
                _log_line(ctx, f"{actor.name} Symbiotic Entity: {temp_hp} temp HP, +1d6 poison/necrotic to melee")
                break


class FungalInfestationAction(CombatAction):
    """Fungal Infestation (Spores nivel 6): animar muerto como zombie."""

    name = "Fungal Infestation"
    type = ActionType.REACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .spores import SporesFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SporesFeatures):
                return t.level >= 6 and t.fungal_uses > 0
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        pass


class SpreadingSporesAction(CombatAction):
    """Spreading Spores (Spores nivel 10): acción Bonus, area 10ft Halo of Spores."""

    name = "Spreading Spores"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .spores import SporesFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, SporesFeatures):
                return t.level >= 10 and not t.spreading_active
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        pass


# FungalBody es una feature pasiva, no una acción.
# Se implementa como hooks en apply_spores.


# =============================================================================
# CIRCLE OF THE DREAMS (XGE)
# =============================================================================

class BalmOfSummerCourtAction(CombatAction):
    """Balm of the Summer Court (Dreams nivel 3): Bonus Action, gasta d6s del pool -> cura + temp HP."""

    name = "Balm of the Summer Court"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .dreams import DreamsFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, DreamsFeatures):
                return t.level >= 3 and t.balm_dice_current > 0
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .dreams import DreamsFeatures
        from dnd_sim.core.classes import balm_max_dice_spent
        from dnd_sim.core.dice import roll_dice
        from dnd_sim.rules.spells.actions import HealAction
        from dnd_sim.core.log import log_line as _log_line

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, DreamsFeatures):
                # Determinar cuántos dados gastar: máx level//2, pero no más de los disponibles
                max_spend = balm_max_dice_spent(t.level)
                dice_to_spend = min(max_spend, t.balm_dice_current)

                # Roll dice
                total_heal = 0
                for _ in range(dice_to_spend):
                    total_heal += roll_dice("1d6", ctx.rng)

                # Curar al actor (self) o a un aliado - por simplicidad, self-target
                # En implementación completa, se elegiría objetivo
                target = actor

                # Aplicar curación
                from dnd_sim.rules.damage import inflict_damage
                from dnd_sim.core.enums import DamageType
                # Usar HealAction lógica simplificada
                actual_heal = min(total_heal, target.max_hp - target.hp)
                target.hp += actual_heal

                # Temp HP: 1 por dado gastado
                temp_hp = dice_to_spend
                target.temp_hp = max(getattr(target, "temp_hp", 0), temp_hp)

                t.balm_dice_current -= dice_to_spend

                _log_line(ctx, f"{actor.name} Balm of the Summer Court: gasta {dice_to_spend}d6 -> cura {actual_heal} HP, {temp_hp} temp HP (pool restante: {t.balm_dice_current})")
                break


class SpiritTotemAction(CombatAction):
    """Spirit Totem (Shepherd nivel 3): Bonus Action, invoca espíritu (bear/hawk/unicorn) con aura 30ft, 1 min, 1/short rest."""

    name = "Spirit Totem"
    type = ActionType.BONUS_ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .shepherd import ShepherdFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, ShepherdFeatures):
                return t.level >= 3 and t.spirit_totem_uses > 0 and not t.spirit_totem_active
        return False

    def execute(self, ctx: CombatContext) -> None:
        actor = ctx.actor
        from .shepherd import ShepherdFeatures
        from dnd_sim.core.classes import (
            SHEPHERD_SPIRIT_TYPES,
            SHEPHERD_TOTEM_RADIUS,
            SHEPHERD_TOTEM_DURATION_ROUNDS,
            SHEPHERD_TOTEM_RANGE,
        )
        from dnd_sim.core.randomness import pick

        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, ShepherdFeatures):
                t.spirit_totem_uses -= 1
                t.spirit_totem_active = True
                # Pick spirit type (en implementación completa, el jugador elige)
                t.spirit_totem_type = pick(ctx.rng, SHEPHERD_SPIRIT_TYPES)
                t.spirit_totem_rounds_remaining = SHEPHERD_TOTEM_DURATION_ROUNDS
                # Posición: por simplicidad, en el actor (en implementación completa, punto elegido a 60ft)
                t.spirit_totem_position = getattr(actor, "position", (0, 0))

                spirit_names = {"bear": "Oso", "hawk": "Halcón", "unicorn": "Unicornio"}
                spirit_name = spirit_names.get(t.spirit_totem_type, t.spirit_totem_type)
                _log_line(ctx, f"{actor.name} invoca Spirit Totem: {spirit_name} (aura {SHEPHERD_TOTEM_RADIUS}ft, {SHEPHERD_TOTEM_DURATION_ROUNDS} rondas)")
                t.aplicar_aura(ctx)
                break


class SummonWildfireSpiritAction(CombatAction):
    """Summon Wildfire Spirit (Wildfire nivel 3): Acción, gasta 1 uso de Wild Shape."""

    name = "Summon Wildfire Spirit"
    type = ActionType.ACTION

    def is_usable(self, actor: Any, ctx: CombatContext) -> bool:
        from .wildfire import WildfireFeatures
        for t in getattr(actor, "traits", None) or ():
            if isinstance(t, WildfireFeatures):
                return t.can_summon_spirit()
        return False

    def execute(self, ctx: CombatContext) -> None:
        from .wildfire import WildfireFeatures
        for t in getattr(ctx.actor, "traits", None) or ():
            if isinstance(t, WildfireFeatures):
                t.summon_spirit(ctx)
                break


__all__ = [
    "NatureSanctuaryAction",
    "MoonCombatWildShapeAction", "MoonPrimalStrikeAction",
    "MoonElementalWildShapeAction", "MoonThousandFormsAction",
    "WrathOfTheSeaAction", "SeasGiftAction", "OceanicGiftAction", "GiftOfTheSeaAction",
    "StarryFormAction", "CosmicOmenAction",
    "HaloOfSporesAction", "SymbioticEntityAction", "FungalInfestationAction",
    "SpreadingSporesAction",
    "BalmOfSummerCourtAction",
    "SpiritTotemAction",
    "SummonWildfireSpiritAction",
]