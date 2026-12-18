"""Circle of the Sea (Circulo del Mar) - PHB 2024.

Features por nivel:
- 3: Wrath of the Sea (Bonus action, aura 10ft, cold/thunder, push 15ft Con save),
      Circle Spells, Cantrip extra
- 6: Sea's Gift (swim/fly 40ft, water breathing)
- 10: Oceanic Gift (comparte Sea's Gift con PB aliados)
- 14: Gift of the Sea (resistencia cold/lightning/thunder)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from dnd_sim.core.classes import (
    SEA_RESISTANCES,
    SEA_WRATH_DAMAGE,
    spell_save_dc,
)
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.rules.classes.common import _encadenar_hook
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction

from ..features import DruidFeatures as _DruidFeatures


@dataclass
class SeaFeatures(_DruidFeatures):
    """Rasgos del Circle of the Sea."""

    sea_type: str = "sea"  # fijo

    # Wrath of the Sea (nivel 3)
    wrath_active: bool = False
    wrath_damage: str = "1d6"

    # Sea's Gift (nivel 6)
    seas_gift_active: bool = False

    # Oceanic Gift (nivel 10)
    oceanic_gift_active: bool = False

    # Gift of the Sea (nivel 14)
    gift_of_the_sea: bool = False


def _añadir_sea_spells(pj: Any, caster: Any, nivel: int) -> None:
    """Añade Circle Spells del Sea a preparados."""
    # Circle Spells del Sea (PHB 2024) - índices válidos de la API druid:
    # 3: create or destroy water, thunderwave
    # 5: gust of wind, ice storm
    # 7: water walk, conjure elemental
    # 9: control water, ice storm
    SEA_SPELLS: dict[int, list[str]] = {
        3: ["create-or-destroy-water", "thunderwave"],
        5: ["gust-of-wind", "ice-storm"],
        7: ["water-walk", "conjure-elemental"],
        9: ["control-water", "ice-storm"],
    }

    domain_indices = set()
    for clvl, spells in SEA_SPELLS.items():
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


def apply_sea(pj, level: int | None = None, rng=None) -> SeaFeatures:
    """Aplica Circle of the Sea al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "sea")

    trait.circle = "sea"
    domain = SeaFeatures(name="Circle of the Sea", level=trait.level)
    domain.owner = pj

    # Circle Spells (nivel 3+) + cantrip extra
    if trait.level >= 3:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            _añadir_sea_spells(pj, caster, trait.level)
            caster.trucos_conocidos = len(caster.trucos) + 1

    # Wrath of the Sea (nivel 3): Bonus action, aura 10ft
    if trait.level >= 3:
        domain.wrath_active = False
        domain.wrath_damage = SEA_WRATH_DAMAGE.get(trait.level, "1d6")

        from .actions import WrathOfTheSeaAction

        pj.actions.append(WrathOfTheSeaAction())

        # Hook: al impactar con ataque cuerpo a cuerpo en aura -> damage + push
        def after_dealing_hit(
            target: Any,
            attacker: Any,
            rango: Any,
            ctx: Any = None,
            atk: Any = None,
            damage: int | None = None,
        ) -> None:
            if attacker is not domain.owner:
                return
            if not domain.wrath_active:
                return
            # Verificar distancia <= 10ft (simplificado: melee)
            if rango and rango.value != "melee":
                return
            # Aplicar daño extra cold/thunder
            from dnd_sim.core.dice import roll_dice
            from dnd_sim.core.enums import DamageType
            from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage

            extra = roll_dice(domain.wrath_damage, ctx.rng)
            # Split cold/thunder 50/50
            is_cold = ctx.rng.random() < 0.5
            dt = DamageType.COLD if is_cold else DamageType.THUNDER
            final = apply_damage_modifiers(extra, dt, target, magical=True)
            inflict_damage(target, final, dt, source=attacker, ctx=ctx, rng=ctx.rng, magical=True)

            # Push 15ft: Con save DC spell_save_dc
            from dnd_sim.rules.saves import saving_throw

            save = saving_throw(
                target,
                "con",
                spell_save_dc(domain.level, domain.owner.abilities.mod("wis")),
                ctx.rng,
                ctx=ctx,
            )
            if save != "success":
                # Push 15ft away (dato sin posiciones: log only)
                _log_line(
                    ctx, f"  Wrath of the Sea push: {target.name} falla Con save, pushed 15ft"
                )

        domain.after_dealing_hit = after_dealing_hit
        _encadenar_hook(trait, domain, "after_dealing_hit")

    # Sea's Gift (nivel 6): swim/fly 40ft, water breathing
    if trait.level >= 6:
        domain.seas_gift_active = False
        from .actions import SeasGiftAction

        pj.actions.append(SeasGiftAction())

    # Oceanic Gift (nivel 10): comparte Sea's Gift con PB aliados
    if trait.level >= 10:
        domain.oceanic_gift_active = False
        from .actions import OceanicGiftAction

        pj.actions.append(OceanicGiftAction())

    # Gift of the Sea (nivel 14): resistencia cold/lightning/thunder
    if trait.level >= 14:
        domain.gift_of_the_sea = True
        from .actions import GiftOfTheSeaAction

        pj.actions.append(GiftOfTheSeaAction())

        def grant_resistances(
            mods: Any, target: Any, damage_type: Any, source: Any = None, ctx: Any = None
        ) -> None:
            if target is not domain.owner:
                return
            if damage_type.value in SEA_RESISTANCES:
                mods.resistance = True

        _encadenar_hook(trait, domain, "grant_damage_resistance")

    # Encadenar hooks
    _encadenar_hook(trait, domain, "on_short_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["SeaFeatures", "apply_sea"]
