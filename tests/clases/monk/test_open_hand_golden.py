"""Escenario dorado: subclase_monk_open_hand_17

Nivel 17: Open Hand con Open Hand Technique (Push 15ft prone, Reaction negate, Move sin OA),
Wholeness of Body (cure 3dAM), Tranquility (sanctuary), Quivering Palm (3d10+save, 1/turno).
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


def _pj_open_hand_17():
    """Crea Open Hand nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="OpenHand",
        max_hp=140,
        ac=18,
        level=17,
        proficiency=6,
        abilities=Abilities(str=16, dex=18, con=16, int=10, wis=16, cha=10),
        attacks=[
            Attack(
                "Golpe sin armas",
                "1d10",
                "dex",
                "melee",
                damage_type="bludgeoning",
                properties={"finesse"},
            ),
        ],
    )
    apply_class(pj, "monk", "open_hand", skills=("acrobatics", "insight"), level=17)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_monk_open_hand_17():
    """Escenario dorado: Open Hand 17 vs Gladiador + Ogro."""
    pj = _pj_open_hand_17()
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
    data["subclase_monk_open_hand_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_monk_open_hand_17" in data_check


if __name__ == "__main__":
    test_subclase_monk_open_hand_17()
    print("Escenario dorado guardado correctamente")
