"""Tests de subclases del Druida (Circle of the Land/Moon/Sea/Stars/Spores)."""

from __future__ import annotations

import random

import pytest
from dnd_sim import Abilities, Attack, Combatant, PlayerCharacter
from dnd_sim.core.enums import AttackRange
from dnd_sim.rules.classes.druid import apply_druid
from dnd_sim.rules.classes.druid.features import DruidFeatures
from dnd_sim.rules.classes.druid.subclasses.land import LandFeatures, apply_land
from dnd_sim.rules.classes.druid.subclasses.moon import MoonFeatures, apply_moon
from dnd_sim.rules.classes.druid.subclasses.sea import SeaFeatures, apply_sea
from dnd_sim.rules.classes.druid.subclasses.spores import SporesFeatures, apply_spores
from dnd_sim.rules.classes.druid.subclasses.stars import StarsFeatures, apply_stars
from tests.helpers import contexto


def _pj_druid(level: int = 5):
    """Crea PJ con Druida base (sin subclase)."""
    pj = PlayerCharacter(
        name="DruidaTest",
        max_hp=45,
        ac=14,
        level=level,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=12, dex=12, con=14, int=10, wis=16, cha=10),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    apply_druid(pj, skills=("medicine", "nature"), level=level)
    return pj


# =============================================================================
# CIRCLE OF THE LAND
# =============================================================================


def test_apply_land_requiere_nivel_3():
    """apply_land falla si nivel < 3."""
    pj = _pj_druid(2)
    with pytest.raises(ValueError, match="apply_land requiere nivel >= 3"):
        apply_land(pj)


@pytest.mark.parametrize("apply_fn", [apply_moon, apply_sea, apply_stars, apply_spores])
def test_apply_requiere_nivel_3(apply_fn):
    """moon/sea/stars/spores también exigen nivel >= 3 (guard unificado)."""
    pj = _pj_druid(2)
    with pytest.raises(ValueError, match="requiere nivel >= 3"):
        apply_fn(pj)


def test_apply_land_circle_spells_siempre_preparados():
    """Circle Spells se añaden a preparados y no cuentan contra límite."""
    from dnd_sim.model.actions import ActionType
    from dnd_sim.rules.spells import Spell

    pj = _pj_druid(5)

    # Crear lista mock con hechizos de Circle of the Land (temperate) - índices válidos de la API druid  # noqa: E501
    mock_land_spells = [
        Spell(
            name="Wind Wall",
            index="wind-wall",
            level=3,
            school="evocation",
            kind="attack",
            action_type=ActionType.ACTION,
        ),
        Spell(
            name="Plant Growth",
            index="plant-growth",
            level=3,
            school="transmutation",
            kind="attack",
            action_type=ActionType.ACTION,
        ),
        Spell(
            name="Spike Growth",
            index="spike-growth",
            level=2,
            school="transmutation",
            kind="attack",
            action_type=ActionType.ACTION,
        ),
        Spell(
            name="Conjure Animals",
            index="conjure-animals",
            level=3,
            school="conjuration",
            kind="attack",
            action_type=ActionType.ACTION,
        ),
    ]
    apply_land(pj, land_type="temperate", lista=mock_land_spells)

    caster = pj.spellcasting_pc
    prepared_indices = {s.index for s in caster.preparados}

    # Circle Spells nivel 3 (temperate): wind-wall, plant-growth, spike-growth, conjure-animals
    # Al menos uno debe estar preparado
    assert any(
        idx in prepared_indices
        for idx in ["wind-wall", "plant-growth", "spike-growth", "conjure-animals"]
    )

    # Truco extra: shortcut, contador sin modelar (no se añade un4º truco real)
    assert caster.trucos_conocidos == len(caster.trucos) + 1


def test_apply_land_natural_recovery_short_rest():
    """Natural Recovery (nivel 6): recupera slots en descanso corto."""
    pj = _pj_druid(6)
    apply_land(pj, land_type="arid")

    caster = pj.spellcasting_pc
    slots = caster.slots
    # Gastar un slot nivel 1
    slots.actuales[0] = 0  # gastar 1 slot nivel 1 (índice 0 = nivel 1)

    from dnd_sim.rules.classes.druid.features import DruidFeatures
    from dnd_sim.rules.classes.druid.subclasses.land import LandFeatures

    next(t for t in pj.traits if isinstance(t, LandFeatures))
    base_trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))

    # Simular short rest con ctx que tiene log
    class MockCtx:
        log = []

    ctx = MockCtx()

    # Llamar al hook on_short_rest del trait base (que tiene encadenado natural_recovery)
    base_trait.on_short_rest(pj, ctx, random.Random(123))

    # Debe haber recuperado el slot
    assert slots.actuales[0] >= 1


def test_apply_land_lands_stride_nivel_10():
    """Land's Stride (nivel 10): ignora terreno difícil (dato)."""
    pj = _pj_druid(10)
    apply_land(pj)

    land_trait = next(t for t in pj.traits if isinstance(t, LandFeatures))
    assert land_trait.lands_stride


def test_apply_land_natures_ward_nivel_14():
    """Nature's Ward (nivel 14): inmunidad poison/disease, ventaja vs charm/frighten."""
    pj = _pj_druid(14)
    apply_land(pj)

    land_trait = next(t for t in pj.traits if isinstance(t, LandFeatures))
    assert land_trait.natures_ward


def test_apply_land_natures_sanctuary_nivel_14():
    """Nature's Sanctuary (nivel 14): acción Mágica, sanctuary effect."""
    pj = _pj_druid(14)
    apply_land(pj)

    # Debe haber acción Nature's Sanctuary
    action_names = [a.name for a in pj.actions]
    assert "Nature's Sanctuary" in action_names


# =============================================================================
# CIRCLE OF THE MOON
# =============================================================================


def test_apply_moon_circle_forms_cr():
    """Circle Forms: CR superior según tabla Moon."""
    pj = _pj_druid(6)
    apply_moon(pj)

    moon_trait = next(t for t in pj.traits if isinstance(t, MoonFeatures))
    # Nivel 6 -> CR 2
    assert moon_trait.circle_forms_cr[6] == 2.0


def test_apply_moon_primal_strike_nivel_6():
    """Primal Strike (nivel 6): ataques en Wild Shape son mágicos."""
    pj = _pj_druid(6)
    apply_moon(pj)

    moon_trait = next(t for t in pj.traits if isinstance(t, MoonFeatures))
    assert moon_trait.primal_strike


def test_apply_moon_elemental_wild_shape_nivel_10():
    """Elemental Wild Shape (nivel 10): gasta 2 usos para elemental CR 5."""
    pj = _pj_druid(10)
    apply_moon(pj)

    moon_trait = next(t for t in pj.traits if isinstance(t, MoonFeatures))
    assert moon_trait.elemental_wild_shape


def test_apply_moon_thousand_forms_nivel_14():
    """Thousand Forms (nivel 14): alter self a voluntad (dato)."""
    pj = _pj_druid(14)
    apply_moon(pj)

    moon_trait = next(t for t in pj.traits if isinstance(t, MoonFeatures))
    assert moon_trait.thousand_forms


# =============================================================================
# CIRCLE OF THE SEA
# =============================================================================


def test_apply_sea_wrath_of_the_sea_nivel_3():
    """Wrath of the Sea (nivel 3): Bonus action, aura 10ft, cold/thunder, push 15ft Con save."""
    pj = _pj_druid(5)
    apply_sea(pj)

    sea_trait = next(t for t in pj.traits if isinstance(t, SeaFeatures))
    assert sea_trait.wrath_damage == "1d6"  # nivel 5 -> 1d6 (igual que nivel 3)

    # Acción Wrath of the Sea
    action_names = [a.name for a in pj.actions]
    assert "Wrath of the Sea" in action_names


def test_apply_sea_seas_gift_nivel_6():
    """Sea's Gift (nivel 6): swim/fly 40ft, water breathing."""
    pj = _pj_druid(6)
    apply_sea(pj)

    sea_trait = next(t for t in pj.traits if isinstance(t, SeaFeatures))
    assert not sea_trait.seas_gift_active  # se activa con acción

    action_names = [a.name for a in pj.actions]
    assert "Sea's Gift" in action_names


def test_apply_sea_gift_of_the_sea_nivel_14():
    """Gift of the Sea (nivel 14): resistencia cold/lightning/thunder."""
    pj = _pj_druid(14)
    apply_sea(pj)

    sea_trait = next(t for t in pj.traits if isinstance(t, SeaFeatures))
    assert sea_trait.gift_of_the_sea


# =============================================================================
# CIRCLE OF THE STARS
# =============================================================================


def test_apply_stars_starry_form_nivel_3():
    """Starry Form (nivel 3): Bonus action, pick archer/chalice/dragon."""
    pj = _pj_druid(5)
    apply_stars(pj)

    stars_trait = next(t for t in pj.traits if isinstance(t, StarsFeatures))
    assert not stars_trait.starry_form_active  # se activa con acción

    action_names = [a.name for a in pj.actions]
    assert "Starry Form" in action_names


def test_apply_stars_cosmic_omen_nivel_6():
    """Cosmic Omen (nivel 6): reacción, d6 weal/woe."""
    pj = _pj_druid(6)
    apply_stars(pj)

    stars_trait = next(t for t in pj.traits if isinstance(t, StarsFeatures))
    assert stars_trait.cosmic_omen_max >= 1
    assert stars_trait.cosmic_omen_uses == stars_trait.cosmic_omen_max

    action_names = [a.name for a in pj.actions]
    assert "Cosmic Omen" in action_names


def test_apply_stars_twinkling_constellations_nivel_10():
    """Twinkling Constellations (nivel 10): vuelo 20ft en Starry Form."""
    pj = _pj_druid(10)
    apply_stars(pj)

    stars_trait = next(t for t in pj.traits if isinstance(t, StarsFeatures))
    assert stars_trait.twinkling_constellations


def test_apply_stars_full_of_stars_nivel_14():
    """Full of Stars (nivel 14): resistencia B/P/S, vuelo en Starry Form."""
    pj = _pj_druid(14)
    apply_stars(pj)

    stars_trait = next(t for t in pj.traits if isinstance(t, StarsFeatures))
    assert stars_trait.full_of_stars


# =============================================================================
# CIRCLE OF SPORES
# =============================================================================


def test_apply_spores_halo_of_spores_nivel_3():
    """Halo of Spores (nivel 3): reacción, necrotic 10ft."""
    pj = _pj_druid(5)
    apply_spores(pj)

    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    assert spores_trait.halo_uses_max >= 1
    assert spores_trait.halo_uses == spores_trait.halo_uses_max

    action_names = [a.name for a in pj.actions]
    assert "Halo of Spores" in action_names


def test_apply_spores_symbiotic_entity_nivel_3():
    """Symbiotic Entity (nivel 3): Bonus action, gasta Wild Shape -> temp HP + bonus damage."""
    pj = _pj_druid(5)
    apply_spores(pj)

    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    assert not spores_trait.symbiotic_active

    action_names = [a.name for a in pj.actions]
    assert "Symbiotic Entity" in action_names


def test_apply_spores_fungal_infestation_nivel_6():
    """Fungal Infestation (nivel 6): reacción, animar muerto."""
    pj = _pj_druid(6)
    apply_spores(pj)

    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    assert spores_trait.fungal_uses_max >= 1


def test_apply_spores_spreading_spores_nivel_10():
    """Spreading Spores (nivel 10): Bonus action, area 10ft Halo."""
    pj = _pj_druid(10)
    apply_spores(pj)

    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    assert not spores_trait.spreading_active


def test_apply_spores_fungal_body_nivel_14():
    """Fungal Body (nivel 14): inmunidad poison/critical, fly 10ft."""
    pj = _pj_druid(14)
    apply_spores(pj)

    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    assert spores_trait.fungal_body


# =============================================================================
# Comportamiento de hooks (Item 7 del plan de optimización)
# =============================================================================


def _ctx_con_rng(seed=1, level=5):
    """Crea contexto de prueba con rng para ejecutar hooks de rasgo."""
    pj = PlayerCharacter(
        name="HookTest",
        max_hp=45,
        ac=14,
        level=level,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=12, dex=12, con=14, int=10, wis=16, cha=10),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    apply_druid(pj, skills=("medicine", "nature"), level=level)
    ctx = contexto(pj, [pj], seed=seed)
    return pj, ctx


def _objetivo(hp: int = 50) -> Combatant:
    """Crea un objetivo NPC con hp actual ajustable."""
    c = Combatant(
        name="Objetivo",
        max_hp=hp,
        ac=13,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=10, cha=10),
        attacks=[Attack("Garra", "1d4", "str", "melee")],
    )
    c.hp = hp
    return c


def test_sea_wrath_after_dealing_hit_aplica_dano_extra():
    """Wrath of the Sea: after_dealing_hit daña al objetivo si owner golpea."""
    pj, ctx = _ctx_con_rng()
    apply_sea(pj, level=14)
    sea_trait = next(t for t in pj.traits if isinstance(t, SeaFeatures))
    next(t for t in pj.traits if isinstance(t, DruidFeatures))

    # Activar Wrath
    sea_trait.wrath_active = True

    objetivo = _objetivo()
    hp_antes = objetivo.hp
    sea_trait.after_dealing_hit(objetivo, pj, AttackRange.MELEE, ctx, damage=5)
    assert objetivo.hp < hp_antes  # recibió daño extra cold/thunder


def test_sea_wrath_after_dealing_hit_no_owner_no_efecto():
    """Wrath of the Sea: after_dealing_hit no hace nada si el atacante no es el owner."""
    pj, ctx = _ctx_con_rng()
    apply_sea(pj, level=14)
    sea_trait = next(t for t in pj.traits if isinstance(t, SeaFeatures))
    sea_trait.wrath_active = True

    objetivo = _objetivo()
    otro = Combatant(
        name="Otro",
        max_hp=20,
        ac=13,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=10, cha=10),
    )
    otro.hp = 20
    hp_antes = objetivo.hp
    sea_trait.after_dealing_hit(objetivo, otro, AttackRange.MELEE, ctx, damage=5)
    assert objetivo.hp == hp_antes  # otro no es el owner


def test_spores_halo_on_reaction_sin_uses_no_hace_nada():
    """Halo of Spores: on_reaction no consume si no hay uses."""
    pj, ctx = _ctx_con_rng()
    apply_spores(pj, level=10)
    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    spores_trait.halo_uses = 0

    # No debe lanzar excepción ni dejar logs; estado inalterado
    uses_antes = spores_trait.halo_uses
    spores_trait.on_reaction(pj, ctx, ctx.rng)
    assert spores_trait.halo_uses == uses_antes


def test_spores_symbiotic_after_dealing_hit_aplica_bono():
    """Symbiotic Entity: after_dealing_hit daña si active + bono + melee."""
    pj, ctx = _ctx_con_rng()
    apply_spores(pj, level=3)
    spores_trait = next(t for t in pj.traits if isinstance(t, SporesFeatures))
    spores_trait.symbiotic_active = True
    spores_trait.symbiotic_damage_bonus = True

    objetivo = _objetivo()
    hp_antes = objetivo.hp
    spores_trait.after_dealing_hit(objetivo, pj, AttackRange.MELEE, ctx, damage=5)
    assert objetivo.hp < hp_antes  # +1d6 poison/necrotic


def test_stars_after_dealing_hit_sin_starry_form_no_efecto():
    """Starry Form: after_dealing_hit no hace nada sin Starry Form activo."""
    pj, ctx = _ctx_con_rng()
    apply_stars(pj, level=14)
    stars_trait = next(t for t in pj.traits if isinstance(t, StarsFeatures))
    stars_trait.starry_form_active = False

    objetivo = _objetivo()
    hp_antes = objetivo.hp
    stars_trait.after_dealing_hit(objetivo, pj, AttackRange.MELEE, ctx, damage=5)
    assert objetivo.hp == hp_antes


def test_stars_cosmic_omen_on_reaction_sin_uses_no_hace_nada():
    """Cosmic Omen: on_reaction no hace nada si no hay uses."""
    pj, ctx = _ctx_con_rng(level=6)
    apply_stars(pj, level=6)
    stars_trait = next(t for t in pj.traits if isinstance(t, StarsFeatures))
    stars_trait.cosmic_omen_uses = 0

    uses_antes = stars_trait.cosmic_omen_uses
    stars_trait.on_reaction(pj, ctx, ctx.rng)
    assert stars_trait.cosmic_omen_uses == uses_antes
