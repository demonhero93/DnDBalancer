"""Tests de integración: apply_class con subclases de Druida (patrón Fighter Samurai)."""

from __future__ import annotations

import random

import pytest
from dnd_sim import Abilities, Attack, PlayerCharacter, apply_class
from dnd_sim.rules.classes import DRUID_CLASS
from dnd_sim.rules.classes.druid.features import DruidFeatures
from dnd_sim.rules.classes.druid.subclasses import (
    DreamsFeatures,
    LandFeatures,
    MoonFeatures,
    SeaFeatures,
    ShepherdFeatures,
    SporesFeatures,
    StarsFeatures,
    WildfireFeatures,
    apply_dreams,
    apply_land,
    apply_moon,
    apply_sea,
    apply_shepherd,
    apply_spores,
    apply_stars,
    apply_wildfire,
)


def _pj_druid_base(level: int = 5) -> PlayerCharacter:
    """Crea PJ con Druida base (sin subclase)."""
    return PlayerCharacter(
        name="DruidaTest",
        max_hp=45,
        ac=14,
        level=level,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=12, dex=12, con=14, int=10, wis=16, cha=10),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )


# Subclases que aceptan parámetro 'lista'
_SUBCLASES_CON_LISTA = {"land", "wildfire"}
# Subclases con parámetros extra específicos
_SUBCLASS_KWARGS = {
    "land": {"lista": [], "land_type": "temperate"},
    "wildfire": {"lista": []},
    "moon": {},
    "sea": {},
    "stars": {},
    "spores": {},
    "dreams": {},
    "shepherd": {},
}


@pytest.mark.parametrize(
    "subclass_name,apply_fn,FeatureClass",
    [
        ("land", apply_land, LandFeatures),
        ("moon", apply_moon, MoonFeatures),
        ("sea", apply_sea, SeaFeatures),
        ("stars", apply_stars, StarsFeatures),
        ("spores", apply_spores, SporesFeatures),
        ("dreams", apply_dreams, DreamsFeatures),
        ("shepherd", apply_shepherd, ShepherdFeatures),
        ("wildfire", apply_wildfire, WildfireFeatures),
    ],
)
def test_apply_class_y_apply_subclass_son_equivalentes(subclass_name, apply_fn, FeatureClass):
    """apply_class(pj, 'druid', subclass_name=...) == apply_druid + apply_<subclass>."""
    from dnd_sim.rules.classes.druid import apply_druid

    random.Random(0)
    extra_kwargs = _SUBCLASS_KWARGS[subclass_name]

    # Vía apply_class
    pj_a = _pj_druid_base(5)
    apply_class(
        pj_a,
        "druid",
        subclass_name=subclass_name,
        level=5,
        skills=("medicine", "nature"),
        **extra_kwargs,
    )

    # Vía apply_druid + apply_<subclass>
    pj_b = _pj_druid_base(5)
    apply_druid(pj_b, skills=("medicine", "nature"), level=5)
    apply_fn(pj_b, level=5, **extra_kwargs)

    # Comparar traits base
    base_a = next(t for t in pj_a.traits if isinstance(t, DruidFeatures))
    base_b = next(t for t in pj_b.traits if isinstance(t, DruidFeatures))
    assert (base_a.name, base_a.level, base_a.wild_shape_uses_max) == (
        base_b.name,
        base_b.level,
        base_b.wild_shape_uses_max,
    )

    # Comparar subclase
    sub_a = next(t for t in pj_a.traits if isinstance(t, FeatureClass))
    sub_b = next(t for t in pj_b.traits if isinstance(t, FeatureClass))
    assert (sub_a.name, sub_a.level, sub_a.circle) == (sub_b.name, sub_b.level, sub_b.circle)

    # Comparar skills
    assert set(pj_a.skill_proficiencies) == set(pj_b.skill_proficiencies)


def test_apply_class_druid_subclase_registrada_en_tabla():
    """Todas las subclases están registradas en DRUID_CLASS."""
    for key in ["land", "moon", "sea", "stars", "spores", "dreams", "shepherd", "wildfire"]:
        assert key in DRUID_CLASS.subclasses
        sub = DRUID_CLASS.subclasses[key]
        assert sub.class_name == "druid"
        assert sub.min_level == 3


def test_apply_class_druid_exige_nivel_minimo_subclase():
    """apply_class falla si nivel < 3 para cualquier subclase."""
    for subclass_name in [
        "land",
        "moon",
        "sea",
        "stars",
        "spores",
        "dreams",
        "shepherd",
        "wildfire",
    ]:
        pj = _pj_druid_base(2)
        with pytest.raises(ValueError, match="requiere nivel >= 3"):
            apply_class(
                pj,
                "druid",
                subclass_name=subclass_name,
                level=2,
                skills=("medicine", "nature"),
                **_SUBCLASS_KWARGS[subclass_name],
            )


def test_apply_subclass_directamente_exige_clase_base():
    """apply_<subclass> directo falla si no se aplicó la clase base (DruidFeatures)."""
    from dnd_sim import PlayerCharacter as PC

    pj = PC(
        name="NoDruid",
        max_hp=10,
        ac=10,
        level=5,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=10, cha=10),
    )
    # apply_land directo (sin apply_druid antes) debe fallar
    with pytest.raises(ValueError, match="requiere DruidFeatures base"):
        apply_land(pj, level=5, lista=[])


def test_apply_class_druid_aplica_clase_y_subclase():
    """apply_class aplica la clase base Y la subclase en una llamada."""
    from dnd_sim.rules.classes.druid.features import DruidFeatures
    from dnd_sim.rules.classes.druid.subclasses import LandFeatures

    pj = _pj_druid_base(5)
    apply_class(pj, "druid", subclass_name="land", level=5, skills=("medicine", "nature"), lista=[])

    # Debe tener ambos traits
    assert any(isinstance(t, DruidFeatures) for t in pj.traits)
    assert any(isinstance(t, LandFeatures) for t in pj.traits)
    # circle se guarda en el trait BASE (DruidFeatures), no en el de subclase
    base_trait = next(t for t in pj.traits if isinstance(t, DruidFeatures))
    assert base_trait.circle == "land"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
