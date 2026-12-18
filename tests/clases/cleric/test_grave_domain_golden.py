"""Escenario dorado: subclase_cleric_grave_17

Nivel 17: Clérigo Grave con Keeper of Souls, Path to the Grave, Sentinel,
Circle of Mortality, Eyes of the Grave.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

from dnd_sim import (
    Abilities,
    Attack,
    PlayerCharacter,
    apply_class,
    load_monster,
)
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.engine.combat.encounter import run_combat
from dnd_sim.rules.classes.cleric.subclasses.grave import apply_grave

FIXTURES = Path(__file__).parents[2] / "fixtures"


def _pj_grave_17():
    """Crea Clérigo Grave nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="ClerigoGrave",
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

    apply_grave(pj, level=17, lista=lista_clerigo)
    return pj


def _campeon_aliado():
    """Guerrero 17, 3 ataques (para Path to the Grave vulnerability)."""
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


def _zombie():
    """No-muerto CR 0.25 - para Keeper of Souls (hit_dice = 2)."""
    return load_monster("zombie")


def _ghoul():
    """No-muerto CR 1 - para Keeper of Souls (hit_dice = 2)."""
    return load_monster("ghoul")


def test_subclase_cleric_grave_17():
    """Escenario dorado: Clérigo Grave 17 + Campeon vs Gladiador + 2 Ogros + Zombie + Ghoul."""
    pj = _pj_grave_17()
    campeon = _campeon_aliado()
    gladiador = _gladiador()
    ogro1 = _ogro()
    ogro2 = _ogro()
    zombie = _zombie()
    ghoul = _ghoul()

    combatants = [pj, campeon, gladiador, ogro1, ogro2, zombie, ghoul]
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
    data["subclase_cleric_grave_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_cleric_grave_17" in data_check


if __name__ == "__main__":
    test_subclase_cleric_grave_17()
    print("Escenario dorado guardado correctamente")
