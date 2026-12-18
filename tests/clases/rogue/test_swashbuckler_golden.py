"""Escenario dorado: subclase_rogue_swashbuckler_17

Nivel 17: Swashbuckler con Fancy Footwork (no OA vs target),
Rakish Audacity (CHA init, Sneak solo),
Panache (bonus action, Cha vs Wis, charm/taunt 1 min),
Elegant Maneuver (bonus action, adv Acrobatics),
Master Duelist (reroll attack miss, 1/turno).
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


def _pj_swashbuckler_17():
    """Crea Swashbuckler nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="Swashbuckler",
        max_hp=110,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=18, con=14, int=12, wis=12, cha=18),
        attacks=[
            Attack("Espada corta", "1d6", "dex", "melee", properties={"finesse", "light"}),
            Attack("Daga", "1d4", "dex", "ranged", properties={"finesse", "light", "thrown"}),
        ],
    )
    apply_class(pj, "rogue", "swashbuckler", skills=("acrobatics", "persuasion"), level=17)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_rogue_swashbuckler_17():
    """Escenario dorado: Swashbuckler 17 vs Gladiador + Ogro."""
    pj = _pj_swashbuckler_17()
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
    data["subclase_rogue_swashbuckler_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_rogue_swashbuckler_17" in data_check


if __name__ == "__main__":
    test_subclase_rogue_swashbuckler_17()
    print("Escenario dorado guardado correctamente")
