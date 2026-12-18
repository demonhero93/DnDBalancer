"""Escenario dorado: subclase_monk_long_death_17

Nivel 17: Long Death con Touch of Death (reap souls, temp HP), Hour of Reaping (frighten 30ft),
Mastery of Death (evade death, 5 ki), Touch of the Long Death (3 ki, 10d10 necrotic).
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


def _pj_long_death_17():
    """Crea Long Death nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="LongDeath",
        max_hp=135,
        ac=17,
        level=17,
        proficiency=6,
        abilities=Abilities(str=16, dex=18, con=14, int=10, wis=16, cha=14),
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
    apply_class(pj, "monk", "long_death", skills=("acrobatics", "insight"), level=17)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_monk_long_death_17():
    """Escenario dorado: Long Death 17 vs Gladiador + Ogro."""
    pj = _pj_long_death_17()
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
    data["subclase_monk_long_death_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_monk_long_death_17" in data_check


if __name__ == "__main__":
    test_subclase_monk_long_death_17()
    print("Escenario dorado guardado correctamente")
