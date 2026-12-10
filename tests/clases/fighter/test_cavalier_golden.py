"""Escenario dorado: subclase_fighter_cavalier_18

Nivel 18: Cavalier con Bonus Proficiency, Born to the Saddle, Unwavering Mark,
Warding Maneuver (1d8), Hold the Line, Ferocious Charger, Vigilant Defender.
"""
from __future__ import annotations

import json
from pathlib import Path
import random

from dnd_sim import (
    PlayerCharacter, Abilities, Attack, apply_class, Combatant,
    load_monster,
)
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.engine.combat.encounter import run_combat

FIXTURES = Path(__file__).parents[2] / "fixtures"


def _pj_cavalier_18():
    """Crea Cavalier nivel 18 con todo configurado."""
    pj = PlayerCharacter(
        name="Cavalier",
        max_hp=170,
        ac=19,
        level=18,
        proficiency=6,
        abilities=Abilities(str=18, dex=12, con=16, int=10, wis=12, cha=14),
        attacks=[
            Attack("Lanza", "1d12", "str", "melee", properties={"reach"}),
            Attack("Lanza", "1d12", "str", "melee", properties={"reach"}),
            Attack("Lanza", "1d12", "str", "melee", properties={"reach"}),
            Attack("Lanza", "1d12", "str", "melee", properties={"reach"}),
        ]
    )
    apply_class(pj, "fighter", "cavalier", skills=("athletics", "animal_handling"), level=18)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_fighter_cavalier_18():
    """Escenario dorado: Cavalier 18 vs Gladiador + Ogro."""
    pj = _pj_cavalier_18()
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
    data["subclase_fighter_cavalier_18"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_fighter_cavalier_18" in data_check


if __name__ == "__main__":
    test_subclase_fighter_cavalier_18()
    print("Escenario dorado guardado correctamente")