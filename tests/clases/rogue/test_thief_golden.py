"""Escenario dorado: subclase_rogue_thief_17

Nivel 17: Thief con Fast Hands (BA Use Object), Second-Story Work (climb, jump),
Supreme Sneak (Stealth Attack: maintain invisibility if cover),
Use Magic Device (ignore class/race/level on scrolls/wands),
Thief's Reflexes (2 turns round 1).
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


def _pj_thief_17():
    """Crea Thief nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="Thief",
        max_hp=110,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=18, con=14, int=14, wis=12, cha=14),
        attacks=[
            Attack("Daga", "1d4", "dex", "melee", properties={"finesse", "light"}),
            Attack("Daga", "1d4", "dex", "ranged", properties={"finesse", "light", "thrown"}),
        ],
    )
    apply_class(pj, "rogue", "thief", skills=("stealth", "sleight_of_hand"), level=17)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_rogue_thief_17():
    """Escenario dorado: Thief 17 vs Gladiador + Ogro."""
    pj = _pj_thief_17()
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
    data["subclase_rogue_thief_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_rogue_thief_17" in data_check


if __name__ == "__main__":
    test_subclase_rogue_thief_17()
    print("Escenario dorado guardado correctamente")
