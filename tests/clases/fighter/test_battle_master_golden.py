"""Escenario dorado: subclase_fighter_battle_master_18

Nivel 18: Battle Master con Combat Superiority (6 d12), Know Your Enemy,
Improved Combat Superiority (d10), Relentless (maniobra extra).
Maniobras: Riposte, Precision Attack, Trip Attack, Menacing Attack, Disarming Attack, Brace.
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


def _pj_battle_master_18():
    """Crea Battle Master nivel 18 con maniobras configuradas (necesita 9)."""
    pj = PlayerCharacter(
        name="MaestroBatalla",
        max_hp=160,
        ac=18,
        level=18,
        proficiency=6,
        abilities=Abilities(str=18, dex=14, con=16, int=12, wis=12, cha=10),
        attacks=[
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
        ],
    )
    apply_class(
        pj,
        "fighter",
        "battle_master",
        skills=("athletics", "intimidation"),
        level=18,
        maneuvers=(
            "Riposte",
            "Precision Attack",
            "Trip Attack",
            "Menacing Attack",
            "Disarming Attack",
            "Parry",
            "Pushing Attack",
            "Rally",
            "Commander's Strike",
        ),
    )
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_fighter_battle_master_18():
    """Escenario dorado: Battle Master 18 vs Gladiador + Ogro."""
    pj = _pj_battle_master_18()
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
    data["subclase_fighter_battle_master_18"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_fighter_battle_master_18" in data_check


if __name__ == "__main__":
    test_subclase_fighter_battle_master_18()
    print("Escenario dorado guardado correctamente")
