"""Circle of the Stars (Circulo de las Estrellas) - PHB 2024.

Features por nivel:
- 3: Star Map (focus), Starry Form (Bonus action: archer/chalice/dragon),
      Circle Spells, Cantrip extra
- 6: Cosmic Omen (reacción, d6 weal/woe a attack/save)
- 10: Twinkling Constellations (vuelo 20ft en Starry Form)
- 14: Full of Stars (resistencia B/P/S, vuelo en Starry Form)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from dnd_sim.core.classes import STARS_FLY_SPEED
from dnd_sim.rules.classes.common import _encadenar_hook
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction

from ..features import DruidFeatures as _DruidFeatures


@dataclass
class StarsFeatures(_DruidFeatures):
    """Rasgos del Circle of the Stars."""

    # Starry Form (nivel 3)
    starry_form_active: bool = False
    starry_form_type: str | None = None  # "archer", "chalice", "dragon"

    # Cosmic Omen (nivel 6)
    cosmic_omen_uses: int = 0
    cosmic_omen_max: int = 0

    # Twinkling Constellations (nivel 10)
    twinkling_constellations: bool = False

    # Full of Stars (nivel 14)
    full_of_stars: bool = False


def _añadir_stars_spells(pj: Any, caster: Any, nivel: int) -> None:
    """Añade Circle Spells del Stars a preparados."""
    # Circle Spells del Stars (PHB 2024) - índices válidos de la API druid:
    # 3: faerie fire, moonbeam
    # 5: wind wall, call lightning
    # 7: divination, confusion
    # 9: divination, insect plague
    STARS_SPELLS: dict[int, list[str]] = {
        3: ["faerie-fire", "moonbeam"],
        5: ["wind-wall", "call-lightning"],
        7: ["divination", "confusion"],
        9: ["divination", "insect-plague"],
    }

    domain_indices = set()
    for clvl, spells in STARS_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    from dnd_sim.data.class_spells import load_class_spell_list

    lista_clase = load_class_spell_list("druid", nivel_lanzador=nivel)

    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and hechizo_soportado(spell):
            ya_preparado = any(getattr(s, "index", None) == idx for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)
                pj_action = PJSpellAction(spell=spell, caster=caster)
                ya_accion = any(getattr(a, "spell", None) is spell for a in pj.actions)
                if not ya_accion:
                    pj.actions.append(pj_action)


def apply_stars(pj, level: int | None = None, rng=None) -> StarsFeatures:
    """Aplica Circle of the Stars al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "stars")

    trait.circle = "stars"
    domain = StarsFeatures(name="Circle of the Stars", level=trait.level)
    domain.owner = pj

    # Star Map (nivel 3): focus para hechizos de druida (dato)
    # Circle Spells + cantrip extra
    if trait.level >= 3:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            _añadir_stars_spells(pj, caster, trait.level)
            caster.trucos_conocidos = len(caster.trucos) + 1

    # Starry Form (nivel 3): Bonus action, pick archer/chalice/dragon
    if trait.level >= 3:
        domain.starry_form_active = False
        from .actions import StarryFormAction

        pj.actions.append(StarryFormAction())

        # Hook: efectos según forma (firma = motor: target, attacker, rango, ctx, atk, damage)
        def after_dealing_hit(
            target: Any,
            attacker: Any,
            rango: Any = None,
            ctx: Any = None,
            atk: Any = None,
            damage: int | None = None,
        ) -> None:
            if attacker is not domain.owner:
                return
            if not domain.starry_form_active:
                return
            if domain.starry_form_type == "archer":
                # Archer: ranged spell attack 60ft, 1d8+mod radiant
                pass
            elif domain.starry_form_type == "chalice":
                # Chalice: heal 1d8+mod a criatura a 30ft al curar
                pass
            elif domain.starry_form_type == "dragon":
                # Dragon: concentración advantage, bonus a Int/Wis/Con checks
                pass

        domain.after_dealing_hit = after_dealing_hit
        # No encadenar after_dealing_hit: la función local no tiene self y el chain
        # pasaría el trait base como primer arg rompiendo la firma.
        # on_heal no existe en HOOK_NAMES (motor no lo despacha).

    # Cosmic Omen (nivel 6): reacción, d6 weal/woe
    if trait.level >= 6:
        domain.cosmic_omen_max = max(1, trait.owner.abilities.mod("wis") if trait.owner else 1)
        domain.cosmic_omen_uses = domain.cosmic_omen_max
        from .actions import CosmicOmenAction

        pj.actions.append(CosmicOmenAction())

        def on_reaction(actor: Any, ctx: Any = None, rng: Any = None) -> None:
            if actor is not domain.owner:
                return
            if domain.cosmic_omen_uses <= 0:
                return
            # weal/woe se resuelve en la acción
            pass

        domain.on_reaction = on_reaction
        # on_reaction no existe en HOOK_NAMES (motor no lo despacha).

    # Twinkling Constellations (nivel 10): vuelo 20ft en Starry Form
    if trait.level >= 10:
        domain.twinkling_constellations = True

        def grant_fly_speed(mods: Any, target: Any, ctx: Any = None) -> None:
            if target is not domain.owner:
                return
            if domain.starry_form_active:
                mods.fly_speed = STARS_FLY_SPEED

        # grant_movement_modifiers no existe en HOOK_NAMES (motor no lo despacha).

    # Full of Stars (nivel 14): resistencia B/P/S, vuelo en Starry Form
    if trait.level >= 14:
        domain.full_of_stars = True

        def grant_resistances(
            mods: Any, target: Any, damage_type: Any, source: Any = None, ctx: Any = None
        ) -> None:
            if target is not domain.owner:
                return
            if domain.starry_form_active and damage_type.value in (
                "bludgeoning",
                "piercing",
                "slashing",
            ):
                mods.resistance = True

        # grant_damage_resistance no existe en HOOK_NAMES (motor no lo despacha).

    # Reset en descanso corto/largo: recargar Cosmic Omen
    def reset_cosmic_omen(actor: Any, ctx: Any = None, rng: Any = None) -> None:
        if actor is not domain.owner:
            return
        domain.cosmic_omen_uses = domain.cosmic_omen_max

    _encadenar_hook(trait, domain, "on_short_rest")
    _encadenar_hook(trait, domain, "on_long_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["StarsFeatures", "apply_stars"]
