"""Circle of Spores (Circulo de las Esporas) - PHB 2024.

Features por nivel:
- 3: Halo of Spores (reacción, necrotic 10ft),
      Symbiotic Entity (Bonus action, gasta Wild Shape -> temp HP + bonus damage),
      Circle Spells, Cantrip extra
- 6: Fungal Infestation (reacción, animar muerto como zombie)
- 10: Spreading Spores (Bonus action, area 10ft Halo of Spores)
- 14: Fungal Body (inmunidad poison/critical, fly 10ft)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from dnd_sim.core.classes import SPORES_FLY_SPEED
from dnd_sim.core.dice import roll_dice
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.rules.classes.common import _encadenar_hook
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction

from ..features import DruidFeatures as _DruidFeatures


@dataclass
class SporesFeatures(_DruidFeatures):
    """Rasgos del Circle of Spores."""

    # Halo of Spores (nivel 3)
    halo_uses: int = 0
    halo_uses_max: int = 0

    # Symbiotic Entity (nivel 3)
    symbiotic_active: bool = False
    symbiotic_damage_bonus: bool = False

    # Fungal Infestation (nivel 6)
    fungal_uses: int = 0
    fungal_uses_max: int = 0

    # Spreading Spores (nivel 10)
    spreading_active: bool = False

    # Fungal Body (nivel 14)
    fungal_body: bool = False


def _añadir_spores_spells(pj: Any, caster: Any, nivel: int) -> None:
    """Añade Circle Spells del Spores a preparados."""
    # Circle Spells del Spores (PHB 2024) - índices válidos de la API druid:
    # 3: charm person, protection from poison
    # 5: blight, confusion
    # 7: protection from energy, conjure fey
    # 9: blight, contagion
    SPORES_SPELLS: dict[int, list[str]] = {
        3: ["charm-person", "protection-from-poison"],
        5: ["blight", "confusion"],
        7: ["protection-from-energy", "conjure-fey"],
        9: ["blight", "contagion"],
    }

    domain_indices = set()
    for clvl, spells in SPORES_SPELLS.items():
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


def apply_spores(pj, level: int | None = None, rng=None) -> SporesFeatures:
    """Aplica Circle of Spores al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "spores")

    trait.circle = "spores"
    domain = SporesFeatures(name="Circle of Spores", level=trait.level)
    domain.owner = pj

    # Circle Spells + cantrip extra (nivel 3)
    if trait.level >= 3:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            _añadir_spores_spells(pj, caster, trait.level)
            caster.trucos_conocidos = len(caster.trucos) + 1

    # Halo of Spores (nivel 3): reacción, necrotic 10ft
    if trait.level >= 3:
        domain.halo_uses_max = max(1, trait.owner.abilities.mod("wis") if trait.owner else 1)
        domain.halo_uses = domain.halo_uses_max
        from .actions import HaloOfSporesAction

        pj.actions.append(HaloOfSporesAction())

        def on_reaction(actor: Any, ctx: Any = None, rng: Any = None) -> None:
            if actor is not domain.owner:
                return
            if domain.halo_uses <= 0:
                return
            # Se resuelve en la acción
            pass

        domain.on_reaction = on_reaction
        _encadenar_hook(trait, domain, "on_reaction")

    # Symbiotic Entity (nivel 3): Bonus action, gasta Wild Shape -> temp HP + bonus damage
    if trait.level >= 3:
        domain.symbiotic_active = False
        domain.symbiotic_damage_bonus = False
        from .actions import SymbioticEntityAction

        pj.actions.append(SymbioticEntityAction())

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
            if not domain.symbiotic_active:
                return
            if not domain.symbiotic_damage_bonus:
                return
            if rango and rango.value != "melee":
                return
            # +1d6 poison/necrotic (pick)
            from dnd_sim.core.randomness import pick

            extra = roll_dice("1d6", ctx.rng)
            dtype = pick(ctx.rng, [("poison", "veneno"), ("necrotic", "necrótico")])[0]
            from dnd_sim.core.enums import parse_damage_type
            from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage

            dt = parse_damage_type(dtype)
            final = apply_damage_modifiers(extra, dt, target, magical=True)
            inflict_damage(target, final, dt, source=attacker, ctx=ctx, rng=ctx.rng, magical=True)
            _log_line(ctx, f"  Symbiotic Entity: {final} {dtype} extra")

        domain.after_dealing_hit = after_dealing_hit
        _encadenar_hook(trait, domain, "after_dealing_hit")

    # Fungal Infestation (nivel 6): reacción, animar muerto
    if trait.level >= 6:
        domain.fungal_uses_max = max(1, trait.owner.abilities.mod("wis") if trait.owner else 1)
        domain.fungal_uses = domain.fungal_uses_max
        from .actions import FungalInfestationAction

        pj.actions.append(FungalInfestationAction())

    # Spreading Spores (nivel 10): Bonus action, area 10ft Halo
    if trait.level >= 10:
        domain.spreading_active = False
        from .actions import SpreadingSporesAction

        pj.actions.append(SpreadingSporesAction())

    # Fungal Body (nivel 14): inmunidad poison/critical, fly 10ft
    if trait.level >= 14:
        domain.fungal_body = True

        def grant_immunities(mods: Any, target: Any, ctx: Any = None) -> None:
            if target is not domain.owner:
                return
            # Inmunidad poison, critical
            mods.critical_immunity = True
            # poison immunity se maneja en conditions

        def grant_resistances(
            mods: Any, target: Any, damage_type: Any, source: Any = None, ctx: Any = None
        ) -> None:
            if target is not domain.owner:
                return
            if damage_type.value == "poison":
                mods.immunity = True

        def grant_fly_speed(mods: Any, target: Any, ctx: Any = None) -> None:
            if target is not domain.owner:
                return
            mods.fly_speed = SPORES_FLY_SPEED

        _encadenar_hook(trait, domain, "grant_damage_resistance")
        _encadenar_hook(trait, domain, "grant_condition_immunity")
        _encadenar_hook(trait, domain, "grant_movement_modifiers")

    # Reset en descanso corto/largo
    def reset_spores(actor: Any, ctx: Any = None, rng: Any = None) -> None:
        if actor is not domain.owner:
            return
        domain.halo_uses = domain.halo_uses_max
        domain.fungal_uses = domain.fungal_uses_max

    _encadenar_hook(trait, domain, "on_short_rest")
    _encadenar_hook(trait, domain, "on_long_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["SporesFeatures", "apply_spores"]
