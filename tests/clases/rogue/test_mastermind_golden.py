"""Escenario dorado: subclase_rogue_mastermind_17

Nivel 17: Mastermind con Master of Intrigue (tools, languages, mimicry),
Master of Tactics (bonus action Help 30ft, Sneak Attack), Insightful Manipulator (compare stats),
Misdirection (reaction, redirect attack to ally), Soul of Deceit (thoughts shield, false thoughts).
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
from dnd_sim.engine.combat.encounter import run_combat

FIXTURES = Path(__file__).parents[2] / "fixtures"


def _pj_mastermind_17():
    """Crea Mastermind nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="Mastermind",
        max_hp=200,
        ac=20,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=18, con=16, int=18, wis=16, cha=18),
        attacks=[
            Attack(
                "Daga",
                "1d4",
                "dex",
                "melee",
                properties={"finesse", "light"},
                attack_bonus=9,
                damage_bonus=4,
            ),
            Attack(
                "Ballesta de mano",
                "1d6",
                "dex",
                "ranged",
                properties={"ammunition", "light", "loading"},
                attack_bonus=9,
                damage_bonus=4,
            ),
        ],
    )
    apply_class(pj, "rogue", "mastermind", skills=("insight", "deception"), level=17)
    return pj


def _gladiador():
    g = load_monster("gladiator")
    g.max_hp = 50
    g.hp = 50
    return g


def _ogro():
    o = load_monster("ogre")
    o.max_hp = 50
    o.hp = 50
    return o


def test_subclase_rogue_mastermind_17():
    """Escenario dorado: Mastermind 17 vs Gladiador + Ogro."""
    pj = _pj_mastermind_17()
    gladiador = _gladiador()
    ogro1 = _ogro()

    combatants = [pj, gladiador, ogro1]
    rng = random.Random(42)

    resultado = run_combat(combatants, rng, max_rounds=20)

    # Verificaciones básicas
    assert resultado.winner == "PJ"
    assert pj.name in resultado.survivors

    # Guardar dorado
    DORADO = Path(__file__).parents[2] / "tools" / "dorado.json"
    if DORADO.exists() and DORADO.stat().st_size > 0:
        data = json.loads(DORADO.read_text(encoding="utf-8"))
    else:
        data = {}
    data["subclase_rogue_mastermind_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_rogue_mastermind_17" in data_check


if __name__ == "__main__":
    test_subclase_rogue_mastermind_17()
    print("Escenario dorado guardado correctamente")
