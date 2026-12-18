"""Escenario dorado: subclase_monk_sun_soul_17

Nivel 17: Sun Soul con Radiant Sun Bolt (ranged 30/120ft, radiant, scales),
Searing Arc Strike (2 ki, fire AoE), Searing Sunburst (3 ki, 40ft radiant AoE, 6d6+6d6),
Sun Shield (reaction, radiant反弹), Incendiary Flare (radiant + blind).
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


def _pj_sun_soul_17():
    """Crea Sun Soul nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="SunSoul",
        max_hp=200,
        ac=20,
        level=17,
        proficiency=6,
        abilities=Abilities(str=14, dex=18, con=16, int=10, wis=16, cha=14),
        attacks=[
            Attack(
                "Radiant Sun Bolt",
                "1d10",
                "dex",
                "ranged",
                damage_type="radiant",
                properties={"ammunition", "finesse"},
                attack_bonus=9,
                damage_bonus=4,
            ),
        ],
    )
    apply_class(pj, "monk", "sun_soul", skills=("acrobatics", "religion"), level=17)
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


def test_subclase_monk_sun_soul_17():
    """Escenario dorado: Sun Soul 17 vs Gladiador + Ogro."""
    pj = _pj_sun_soul_17()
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
    data["subclase_monk_sun_soul_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_monk_sun_soul_17" in data_check


if __name__ == "__main__":
    test_subclase_monk_sun_soul_17()
    print("Escenario dorado guardado correctamente")
