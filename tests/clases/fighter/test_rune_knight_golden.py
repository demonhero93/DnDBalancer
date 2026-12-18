"""Escenario dorado: subclase_fighter_rune_knight_18

Nivel 18: Rune Knight con Rune Carver (5 runas:
Cloud, Fire, Frost, Stone, Hill),
Giant's Might (BA, Large, ventaja Fue, 1d6 extra),
Runic Shield (reaction, fuerza fallo),
Great Stature (Huge, alcance +5ft), Master of Runes (6 runas, 2/turno).
Runas: Cloud (teleport), Fire (daño + prone), Frost (restrain),
Stone (ventaja), Hill (resistance + move).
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


def _pj_rune_knight_18():
    """Crea Rune Knight nivel 18 con todo configurado."""
    pj = PlayerCharacter(
        name="RuneKnight",
        max_hp=170,
        ac=19,
        level=18,
        proficiency=6,
        abilities=Abilities(str=18, dex=12, con=16, int=14, wis=12, cha=10),
        attacks=[
            Attack("Greatsword", "2d6", "str", "melee", properties={"two_handed"}),
            Attack("Greatsword", "2d6", "str", "melee", properties={"two_handed"}),
            Attack("Greatsword", "2d6", "str", "melee", properties={"two_handed"}),
            Attack("Greatsword", "2d6", "str", "melee", properties={"two_handed"}),
        ],
    )
    apply_class(
        pj,
        "fighter",
        "rune_knight",
        skills=("athletics", "insight"),
        level=18,
        runes=("cloud", "fire", "frost", "stone", "hill"),
    )
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_fighter_rune_knight_18():
    """Escenario dorado: Rune Knight 18 vs Gladiador + Ogro."""
    pj = _pj_rune_knight_18()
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
    data["subclase_fighter_rune_knight_18"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_fighter_rune_knight_18" in data_check


if __name__ == "__main__":
    test_subclase_fighter_rune_knight_18()
    print("Escenario dorado guardado correctamente")
