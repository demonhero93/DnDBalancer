"""Escenario dorado: subclase_fighter_arcane_archer_18

Nivel 18: Arcane Archer con Arcane Shot (4 usos, 8 opciones), Magic Arrow (+2),
Curving Shot (redirige fallo), Ever-Ready Shot (recarga 1 uso).
Arcane Shots: Banishing, Beguiling, Bursting, Enfeebling, Grasping, Piercing, Seeking, Shadow.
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


def _pj_arcane_archer_18():
    """Crea Arcane Archer nivel 18 con todo configurado (necesita 6 Arcane Shots)."""
    pj = PlayerCharacter(
        name="ArcaneArcher",
        max_hp=150,
        ac=17,
        level=18,
        proficiency=6,
        abilities=Abilities(str=14, dex=18, con=14, int=14, wis=12, cha=10),
        attacks=[
            Attack("Arco largo", "1d8", "dex", "ranged", properties={"ammunition", "two_handed"}),
            Attack("Arco largo", "1d8", "dex", "ranged", properties={"ammunition", "two_handed"}),
            Attack("Arco largo", "1d8", "dex", "ranged", properties={"ammunition", "two_handed"}),
        ],
    )
    apply_class(
        pj,
        "fighter",
        "arcane_archer",
        skills=("athletics", "acrobatics"),
        level=18,
        arcane_shots=(
            "Banishing Arrow",
            "Bursting Arrow",
            "Enfeebling Arrow",
            "Seeking Arrow",
            "Grasping Arrow",
            "Piercing Arrow",
        ),
    )
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_fighter_arcane_archer_18():
    """Escenario dorado: Arcane Archer 18 vs Gladiador + Ogro."""
    pj = _pj_arcane_archer_18()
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
    data["subclase_fighter_arcane_archer_18"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_fighter_arcane_archer_18" in data_check


if __name__ == "__main__":
    test_subclase_fighter_arcane_archer_18()
    print("Escenario dorado guardado correctamente")
