"""Escenarios dorados: Druida nivel 17 y 20 con subclases.

Estos tests ejecutan combates completos y guardan resultados en dorado.json
para detección de regresiones.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

import pytest
from dnd_sim import Abilities, Attack, PlayerCharacter, apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.engine.combat.encounter import run_combat
from dnd_sim.rules.classes.druid.subclasses.dreams import apply_dreams
from dnd_sim.rules.classes.druid.subclasses.land import apply_land
from dnd_sim.rules.classes.druid.subclasses.moon import apply_moon
from dnd_sim.rules.classes.druid.subclasses.sea import apply_sea
from dnd_sim.rules.classes.druid.subclasses.shepherd import apply_shepherd
from dnd_sim.rules.classes.druid.subclasses.spores import apply_spores
from dnd_sim.rules.classes.druid.subclasses.stars import apply_stars
from dnd_sim.rules.classes.druid.subclasses.wildfire import apply_wildfire

FIXTURES = Path(__file__).parents[2] / "fixtures"
DORADO = Path(__file__).parents[2] / "tools" / "dorado.json"


def _load_monster(index: str):
    """Carga monstruo desde fixtures."""
    json.loads((FIXTURES / f"{index}.json").read_text(encoding="utf-8"))
    from dnd_sim.data.loader import load_monster as load

    return load(index)


def _pj_druid_land_17():
    """Druida Circle of the Land (Temperate) nivel 17."""
    pj = PlayerCharacter(
        name="DruidaLand17",
        max_hp=140,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=12, dex=14, con=16, int=12, wis=18, cha=12),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_land(pj, land_type="temperate")
    return pj


def _pj_druid_moon_17():
    """Druida Circle of the Moon nivel 17 (CR 4 forms)."""
    pj = PlayerCharacter(
        name="DruidaMoon17",
        max_hp=130,
        ac=14,
        level=17,
        proficiency=6,
        abilities=Abilities(str=14, dex=14, con=16, int=10, wis=18, cha=10),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_moon(pj)
    return pj


def _pj_druid_sea_17():
    """Druida Circle of the Sea nivel 17."""
    pj = PlayerCharacter(
        name="DruidaSea17",
        max_hp=135,
        ac=15,
        level=17,
        proficiency=6,
        abilities=Abilities(str=12, dex=14, con=16, int=12, wis=18, cha=12),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_sea(pj)
    return pj


def _pj_druid_stars_17():
    """Druida Circle of the Stars nivel 17."""
    pj = PlayerCharacter(
        name="DruidaStars17",
        max_hp=130,
        ac=15,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=14, con=16, int=14, wis=18, cha=14),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_stars(pj)
    return pj


def _pj_druid_spores_17():
    """Druida Circle of Spores nivel 17."""
    pj = PlayerCharacter(
        name="DruidaSpores17",
        max_hp=140,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=12, dex=12, con=18, int=10, wis=18, cha=10),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_spores(pj)
    return pj


def _pj_druid_dreams_17():
    """Druida Circle of the Dreams nivel 17."""
    pj = PlayerCharacter(
        name="DruidaDreams17",
        max_hp=135,
        ac=15,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=14, con=16, int=12, wis=18, cha=14),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_dreams(pj)
    return pj


def _pj_druid_shepherd_17():
    """Druida Circle of the Shepherd nivel 17."""
    pj = PlayerCharacter(
        name="DruidaShepherd17",
        max_hp=140,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=12, dex=12, con=16, int=10, wis=18, cha=12),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_shepherd(pj)
    return pj


def _pj_druid_wildfire_17():
    """Druida Circle of the Wildfire nivel 17."""
    pj = PlayerCharacter(
        name="DruidaWildfire17",
        max_hp=140,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=12, dex=12, con=16, int=10, wis=18, cha=10),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=17)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=17, lista=lista)
    apply_wildfire(pj)
    return pj


def _pj_druid_archdruid_20():
    """Druida Archdruid nivel 20 (Circle of the Moon por Elemental Wild Shape)."""
    pj = PlayerCharacter(
        name="DruidaArchdruid20",
        max_hp=150,
        ac=17,
        level=20,
        proficiency=6,
        abilities=Abilities(str=14, dex=16, con=18, int=14, wis=20, cha=14),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=20)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=20, lista=lista)
    apply_moon(pj)  # Moon por Elemental Wild Shape
    return pj


def _pj_druid_archdruid_land_20():
    """Druida Archdruid nivel 20 (Circle of the Land)."""
    pj = PlayerCharacter(
        name="DruidaArchdruidLand20",
        max_hp=155,
        ac=18,
        level=20,
        proficiency=6,
        abilities=Abilities(str=12, dex=16, con=18, int=14, wis=20, cha=14),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=20)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=20, lista=lista)
    apply_land(pj, land_type="temperate")
    return pj


def _pj_druid_archdruid_wildfire_20():
    """Druida Archdruid nivel 20 (Circle of the Wildfire)."""
    pj = PlayerCharacter(
        name="DruidaArchdruidWildfire20",
        max_hp=150,
        ac=17,
        level=20,
        proficiency=6,
        abilities=Abilities(str=12, dex=16, con=18, int=14, wis=20, cha=12),
        attacks=[Attack("Bastón", "1d6", "str", "melee")],
    )
    lista = load_class_spell_list("druid", nivel_lanzador=20)
    apply_class(pj, "druid", skills=("medicine", "nature"), level=20, lista=lista)
    apply_wildfire(pj)
    return pj


def _campeon_aliado_17():
    """Guerrero 17, 3 ataques."""
    pj = PlayerCharacter(
        name="Campeon17",
        max_hp=160,
        ac=18,
        level=17,
        proficiency=6,
        abilities=Abilities(str=18, dex=12, con=16, int=10, wis=10, cha=10),
        attacks=[
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
        ],
    )
    apply_class(pj, "fighter", skills=("athletics", "intimidation"), level=17)
    return pj


def _campeon_aliado_20():
    """Guerrero 20, 4 ataques."""
    pj = PlayerCharacter(
        name="Campeon20",
        max_hp=180,
        ac=19,
        level=20,
        proficiency=6,
        abilities=Abilities(str=20, dex=14, con=18, int=10, wis=12, cha=10),
        attacks=[
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
        ],
    )
    apply_class(pj, "fighter", skills=("athletics", "intimidation"), level=20)
    return pj


@pytest.mark.parametrize(
    "circle_factory,scenario_name",
    [
        (_pj_druid_land_17, "subclase_druid_land_17"),
        (_pj_druid_moon_17, "subclase_druid_moon_17"),
        (_pj_druid_sea_17, "subclase_druid_sea_17"),
        (_pj_druid_stars_17, "subclase_druid_stars_17"),
        (_pj_druid_spores_17, "subclase_druid_spores_17"),
        (_pj_druid_dreams_17, "subclase_druid_dreams_17"),
        (_pj_druid_shepherd_17, "subclase_druid_shepherd_17"),
        (_pj_druid_wildfire_17, "subclase_druid_wildfire_17"),
    ],
)
def test_druid_subclase_17(circle_factory, scenario_name):
    """Escenario dorado: Druida [Circle] 17 + Campeon vs enemigos variados."""
    pj = circle_factory()
    campeon = _campeon_aliado_17()
    gladiador = _load_monster("gladiator")
    ogro = _load_monster("ogre")
    elementals = _load_monster("earth-elemental")

    combatants = [pj, campeon, gladiador, ogro, elementals]
    rng = random.Random(42)

    resultado = run_combat(combatants, rng, max_rounds=20)

    # Verificaciones básicas
    assert resultado.winner == "PJ"
    assert pj.name in resultado.survivors
    assert campeon.name in resultado.survivors

    # Guardar dorado
    if DORADO.exists() and DORADO.stat().st_size > 0:
        data = json.loads(DORADO.read_text(encoding="utf-8"))
    else:
        data = {}
    data[scenario_name] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert scenario_name in data_check


def test_druid_archdruid_20():
    """Escenario dorado: Archdruid 20 (Moon) + Campeon vs enemigos poderosos."""
    pj = _pj_druid_archdruid_20()
    campeon = _campeon_aliado_20()
    gladiador = _load_monster("gladiator")
    ogro = _load_monster("ogre")
    elemental = _load_monster("fire-elemental")
    mamut = _load_monster("mammoth")

    combatants = [pj, campeon, gladiador, ogro, elemental, mamut]
    rng = random.Random(123)

    resultado = run_combat(combatants, rng, max_rounds=25)

    assert resultado.winner == "PJ"
    assert pj.name in resultado.survivors
    assert campeon.name in resultado.survivors

    # Guardar dorado
    scenario_name = "subclase_druid_archdruid_20_moon"
    if DORADO.exists() and DORADO.stat().st_size > 0:
        data = json.loads(DORADO.read_text(encoding="utf-8"))
    else:
        data = {}
    data[scenario_name] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert scenario_name in data_check


@pytest.mark.parametrize(
    "archdruid_factory,scenario_name",
    [
        (_pj_druid_archdruid_land_20, "subclase_druid_archdruid_20_land"),
        (_pj_druid_archdruid_wildfire_20, "subclase_druid_archdruid_20_wildfire"),
    ],
)
def test_druid_archdruid_20_variantes(archdruid_factory, scenario_name):
    """Escenario dorado: Archdruid 20 con distintas subclases + Campeon."""
    pj = archdruid_factory()
    campeon = _campeon_aliado_20()
    gladiador = _load_monster("gladiator")
    ogro = _load_monster("ogre")
    elemental = _load_monster("fire-elemental")
    mamut = _load_monster("mammoth")

    combatants = [pj, campeon, gladiador, ogro, elemental, mamut]
    rng = random.Random(456)

    resultado = run_combat(combatants, rng, max_rounds=25)

    assert resultado.winner == "PJ"
    assert pj.name in resultado.survivors
    assert campeon.name in resultado.survivors

    # Guardar dorado
    if DORADO.exists() and DORADO.stat().st_size > 0:
        data = json.loads(DORADO.read_text(encoding="utf-8"))
    else:
        data = {}
    data[scenario_name] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert scenario_name in data_check


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
