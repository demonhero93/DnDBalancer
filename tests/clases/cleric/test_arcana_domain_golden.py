"""Escenario dorado: subclase_cleric_arcana_17

Nivel 17: Clérigo Arcana con Arcane Mastery activo, dos trucos Wizard, 4 hechizos nivel 6/7/8/9.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

from dnd_sim import Abilities, Attack, PlayerCharacter, apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.engine.combat.encounter import run_combat
from dnd_sim.rules.classes.cleric.subclasses.arcana import apply_arcana

FIXTURES = Path(__file__).parents[2] / "fixtures"


def _pj_arcana_17():
    """Crea Clérigo Arcana nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="ClerigoArcana",
        max_hp=130,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=12, dex=12, con=14, int=10, wis=16, cha=14),
        attacks=[],
    )
    lista_clerigo = load_class_spell_list("cleric", nivel_lanzador=17)
    apply_class(
        pj,
        "cleric",
        skills=("medicine", "religion"),
        level=17,
        lista=lista_clerigo,
        blessed_strikes="potent_spellcasting",
    )

    apply_arcana(
        pj,
        level=17,
        lista=lista_clerigo,
        arcane_initiate_cantrips=["fire-bolt", "ray-of-frost"],
        arcane_mastery_spells=["chain-lightning", "finger-of-death", "sunburst", "meteor-swarm"],
    )
    return pj


def _campeon_aliado():
    """Guerrero 17, 3 ataques."""
    pj = PlayerCharacter(
        name="Campeon",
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


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def _imp():
    """Fiend CR 1/2 - desterrable nivel 17."""
    from dnd_sim.core.abilities import Abilities
    from dnd_sim.model.attack import Attack
    from dnd_sim.model.combatant import Combatant

    c = Combatant(
        name="Imp",
        max_hp=20,
        ac=13,
        abilities=Abilities(dex=17, con=13),
        attacks=[Attack("Aguijón", "1d4+5", "dex", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "fiend"
    c.challenge_rating = "1/2"
    c.hp = 20
    return c


def _gargoyle():
    """Elemental CR 2 - desterrable nivel 17."""
    from dnd_sim.core.abilities import Abilities
    from dnd_sim.model.attack import Attack
    from dnd_sim.model.combatant import Combatant

    c = Combatant(
        name="Gargoyle",
        max_hp=40,
        ac=15,
        abilities=Abilities(str=15, con=11),
        attacks=[Attack("Garras", "1d6+4", "str", "melee")],
        combatant_type="NPC",
    )
    c.creature_type = "elemental"
    c.challenge_rating = "2"
    c.hp = 40
    return c


def load_monster(index: str):
    """Carga monstruo desde fixtures."""
    # Los fixtures están directamente en tests/fixtures/ (no en subcarpeta monsters/)
    json.loads((FIXTURES / f"{index}.json").read_text(encoding="utf-8"))
    from dnd_sim.data.loader import load_monster as load

    return load(index)


def test_subclase_cleric_arcana_17():
    """Escenario dorado: Clérigo Arcana 17 + Campeon vs Gladiador + Ogro + Imp + Gargoyle."""
    pj = _pj_arcana_17()
    campeon = _campeon_aliado()
    gladiador = _gladiador()
    ogro = _ogro()
    imp = _imp()
    gargoyle = _gargoyle()

    combatants = [pj, campeon, gladiador, ogro, imp, gargoyle]
    rng = random.Random(42)

    resultado = run_combat(combatants, rng, max_rounds=20)

    # Verificaciones básicas
    assert resultado.winner == "PJ"
    assert pj.name in resultado.survivors
    assert campeon.name in resultado.survivors

    # Guardar dorado
    DORADO = Path(__file__).parents[2] / "tools" / "dorado.json"
    if DORADO.exists() and DORADO.stat().st_size > 0:
        data = json.loads(DORADO.read_text(encoding="utf-8"))
    else:
        data = {}
    data["subclase_cleric_arcana_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_cleric_arcana_17" in data_check


if __name__ == "__main__":
    test_subclase_cleric_arcana_17()
    print("Escenario dorado guardado correctamente")
