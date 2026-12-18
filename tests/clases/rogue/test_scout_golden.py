"""Escenario dorado: subclase_rogue_scout_17
  # noqa: E501
Nivel 17: Scout con Skirmisher (reaction move half speed, no OA), Survivalist (double
proficiency Nature/Survival),
Superior Mobility (speed +10ft), Ambush Master (initiative +adv, allies adv vs marked),
Sudden Strike (2nd Sneak Attack/turn, different target).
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


def _pj_scout_17():
    """Crea Scout nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="Scout",
        max_hp=200,
        ac=20,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=18, con=16, int=12, wis=16, cha=12),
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
                "Arco corto",
                "1d6",
                "dex",
                "ranged",
                properties={"ammunition", "two_handed"},
                attack_bonus=9,
                damage_bonus=4,
            ),
        ],
    )
    apply_class(pj, "rogue", "scout", skills=("perception", "stealth"), level=17)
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


def test_subclase_rogue_scout_17():
    """Escenario dorado: Scout 17 vs Gladiador + Ogro."""
    pj = _pj_scout_17()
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
    data["subclase_rogue_scout_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_rogue_scout_17" in data_check


if __name__ == "__main__":
    test_subclase_rogue_scout_17()
    print("Escenario dorado guardado correctamente")
