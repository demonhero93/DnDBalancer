"""Escenario dorado: subclase_monk_kensei_17

Nivel 17: Kensei con Path of the Kensei (2 armas kensei), Agile Parry (+2 CA),
Kensei's Shot (ranged +1d4), Way of the Brush (competencia), One with the Blade (magic, +1d4),
Deft Strike (1 ki, damage type change + alcance +20ft ranged).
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
from dnd_sim.core.enums import AttackRange
from dnd_sim.engine.combat.encounter import run_combat

FIXTURES = Path(__file__).parents[2] / "fixtures"


def _pj_kensei_17():
    """Crea Kensei nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="Kensei",
        max_hp=200,
        ac=20,  # Agile Parry + Dex
        level=17,
        proficiency=6,
        abilities=Abilities(str=16, dex=18, con=16, int=10, wis=16, cha=10),
        attacks=[
            Attack(
                "Katana kensei",
                "1d10",
                "dex",
                "melee",
                damage_type="slashing",
                properties={"finesse", "versatile"},
                attack_bonus=9,
                damage_bonus=4,
            ),
            Attack(
                "Arco largo kensei",
                "1d8",
                "dex",
                "ranged",
                damage_type="piercing",
                properties={"ammunition", "two_handed"},
                range_type=AttackRange.RANGED,
                attack_bonus=9,
                damage_bonus=4,
            ),
        ],
    )
    apply_class(
        pj,
        "monk",
        "kensei",
        skills=("acrobatics", "insight"),
        level=17,
        kensei_weapons=("Katana kensei", "Arco largo kensei"),
    )
    return pj


def _gladiador():
    g = load_monster("gladiator")
    g.max_hp = 50
    g.hp = 50
    return g


def _ogro():
    return load_monster("ogre")


def test_subclase_monk_kensei_17():
    """Escenario dorado: Kensei 17 vs Gladiador."""
    pj = _pj_kensei_17()
    gladiador = _gladiador()

    combatants = [pj, gladiador]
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
    data["subclase_monk_kensei_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_monk_kensei_17" in data_check


if __name__ == "__main__":
    test_subclase_monk_kensei_17()
    print("Escenario dorado guardado correctamente")
