"""Tests de implementacion base del Druida (apply_druid, Wild Shape, etc.)."""
from __future__ import annotations

import random
from unittest.mock import patch

import pytest

from dnd_sim import PlayerCharacter, Abilities, Attack
from dnd_sim.rules.classes.druid import apply_druid
from dnd_sim.rules.classes.druid.features import DruidFeatures
from dnd_sim.rules.classes.druid.subclasses.land import apply_land
from dnd_sim.rules.classes.druid.subclasses.moon import apply_moon
from dnd_sim.rules.classes.druid.subclasses.sea import apply_sea
from dnd_sim.rules.classes.druid.subclasses.stars import apply_stars
from dnd_sim.rules.classes.druid.subclasses.spores import apply_spores
from dnd_sim.data.class_spells import load_class_spell_list

# Statblock mock para tests de Wild Shape (evita cargar de API)
MOCK_BEAST_STATBLOCK = {
    "hp": 15,
    "ac": 12,
    "abilities": {"str": 12, "dex": 14, "con": 12, "int": 2, "wis": 12, "cha": 6},
    "attacks": [Attack("Mordisco", "1d6+2", "str", "melee")],
    "speed": {"walk": 30},
    "size": "small",
    "traits": [],
    "saves": set(),
    "skills": set(),
}


def _pj_base(level: int = 5) -> PlayerCharacter:
    """Crea un PJ base para tests."""
    return PlayerCharacter(
        name="DruidaTest",
        max_hp=45,
        ac=14,
        level=level,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=12, dex=12, con=14, int=10, wis=16, cha=10),
        attacks=[Attack("Baston", "1d6", "str", "melee")],
    )


def _pj_with_druid(level: int = 5, wild_companion: bool = False, circle: str | None = None):
    """Crea PJ con clase Druida aplicada."""
    pj = _pj_base(level)
    apply_druid(pj, skills=("medicine", "nature"), level=level,
                wild_companion=wild_companion, circle=circle)
    return pj


def test_apply_druid_agrega_trait_y_acciones():
    """apply_druid anade DruidFeatures a traits y acciones Wild Shape."""
    pj = _pj_with_druid(5)

    # Trait base
    trait = next((t for t in pj.traits if isinstance(t, DruidFeatures)), None)
    assert trait is not None
    assert trait.name == "Druida"
    assert trait.level == 5
    assert trait.wild_shape_uses_max == 2
    assert trait.wild_shape_uses_current == 2

    # Acciones
    action_names = [a.name for a in pj.actions]
    assert "Wild Shape" in action_names
    # Wild Companion solo si wild_companion=True
    pj2 = _pj_with_druid(5, wild_companion=True)
    action_names2 = [a.name for a in pj2.actions]
    assert "Wild Companion" in action_names2


def test_apply_druid_salvaciones_y_habilidades():
    """Salvaciones INT/WIS, 2 habilidades elegidas."""
    pj = _pj_with_druid(5)
    assert set(pj.save_proficiencies) >= {"int", "wis"}
    assert len(pj.skill_proficiencies & {"medicine", "nature"}) == 2


def test_apply_druid_spellcasting():
    """Spellcasting completo con SAB, lista druid."""
    pj = _pj_with_druid(5)
    caster = pj.spellcasting_pc
    assert caster is not None
    assert caster.ability == "wis"
    assert caster.level == 5
    assert len(caster.trucos) == 3  # nivel 5
    assert len(caster.preparados) == 9  # nivel 5


def _mock_wild_shape(pj, action, ctx):
    """Helper para mockear Wild Shape en tests."""
    with patch("dnd_sim.rules.classes.druid.features.DruidFeatures._get_beast_statblock",
               return_value=MOCK_BEAST_STATBLOCK):
        action.execute(ctx)


def test_wild_shape_action_bonus():
    """Wild Shape es accion Bonus y gasta 1 uso."""
    pj = _pj_with_druid(5)
    rng = random.Random(123)

    from dnd_sim.rules.classes.druid.actions import WildShapeAction
    from dnd_sim.model.actions import CombatContext

    ctx = CombatContext(actor=pj, rng=rng, combatants=[pj])
    action = WildShapeAction()
    assert action.is_usable(pj, ctx)

    _mock_wild_shape(pj, action, ctx)

    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))
    assert trait.wild_shape_active
    assert trait.wild_shape_form is not None
    assert trait.wild_shape_uses_current == 1  # gasto 1 uso


def test_wild_shape_revert():
    """Revert Wild Shape restaura stats originales."""
    pj = _pj_with_druid(5)
    rng = random.Random(123)

    from dnd_sim.rules.classes.druid.actions import WildShapeAction, RevertWildShapeAction
    from dnd_sim.model.actions import CombatContext

    ctx = CombatContext(actor=pj, rng=rng, combatants=[pj])

    # Asumir forma
    action = WildShapeAction()
    _mock_wild_shape(pj, action, ctx)
    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))
    assert trait.wild_shape_active

    # Revertir
    RevertWildShapeAction().execute(ctx)
    assert not trait.wild_shape_active
    assert trait.wild_shape_form is None


def test_wild_shape_damage_pool():
    """Danio en Wild Shape reduce HP pool; exceso pasa al PJ."""
    pj = _pj_with_druid(5)
    rng = random.Random(123)

    from dnd_sim.rules.classes.druid.actions import WildShapeAction
    from dnd_sim.model.actions import CombatContext

    ctx = CombatContext(actor=pj, rng=rng, combatants=[pj])

    action = WildShapeAction()
    _mock_wild_shape(pj, action, ctx)
    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))

    hp_before = trait.wild_shape_hp_pool
    excess = trait.take_wild_shape_damage(5, ctx)
    assert excess == 0
    assert trait.wild_shape_hp_pool == hp_before - 5

    # Danio que mata la forma
    excess = trait.take_wild_shape_damage(trait.wild_shape_hp_pool + 10, ctx)
    assert excess == 10
    assert not trait.wild_shape_active


def test_wild_companion_gasta_uso_wild_shape():
    """Wild Companion gasta 1 uso de Wild Shape."""
    pj = _pj_with_druid(5, wild_companion=True)
    rng = random.Random(456)

    from dnd_sim.rules.classes.druid.actions import WildCompanionAction
    from dnd_sim.model.actions import CombatContext

    ctx = CombatContext(actor=pj, rng=rng, combatants=[pj])

    uses_before = next(t for t in pj.traits if isinstance(t, DruidFeatures)).wild_shape_uses_current
    WildCompanionAction().execute(ctx)

    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))
    assert trait.wild_companion_active
    assert trait.wild_shape_uses_current == uses_before - 1


def test_archdruid_unlimited_wild_shape():
    """Nivel 20: Archdruid -> Wild Shape ilimitado (usos no se agotan)."""
    pj = _pj_with_druid(20)
    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))

    assert trait.archdruid
    assert trait.archdruid_unlimited_wild_shape()


def test_beast_spells_nivel_18():
    """Nivel 18: Beast Spells permite lanzar en Wild Shape."""
    pj = _pj_with_druid(18)
    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))

    assert trait.beast_spells
    # can_cast_in_wild_shape requiere wild_shape_active
    trait.wild_shape_active = True
    assert trait.can_cast_in_wild_shape()


def test_timeless_body_nivel_18():
    """Nivel 18: Timeless Body (dato)."""
    pj = _pj_with_druid(18)
    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))

    assert trait.timeless_body


def test_subclase_guardada_en_trait():
    """Circle se guarda en trait.circle."""
    pj = _pj_with_druid(5, circle="land")
    trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))
    assert trait.circle == "land"