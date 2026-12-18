"""Escenario dorado: subclase_rogue_soulknife_17
  # noqa: E501
Nivel 17: Soulknife con Psionic Power (PB d6 dice), Psychic Blades (melee/ranged, psychic, no
two-weapon),
Soul Blades (homing +60ft ranged, teleport), Psychic Veil (invisible 1h, 1/turno),
Rend Mind (stun on Sneak, CON save, 1/turno), Knack (skill expertise + d6, 1/turno).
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


def _pj_soulknife_17():
    """Crea Soulknife nivel 17 con todo configurado."""
    pj = PlayerCharacter(
        name="Soulknife",
        max_hp=110,
        ac=16,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=18, con=14, int=16, wis=14, cha=14),
        attacks=[
            Attack(
                "Psychic Blade",
                "1d6",
                "dex",
                "melee",
                damage_type="psychic",
                properties={"finesse"},
            ),
        ],
    )
    apply_class(pj, "rogue", "soulknife", skills=("stealth", "insight"), level=17)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_rogue_soulknife_17():
    """Escenario dorado: Soulknife 17 vs Gladiador + Ogro."""
    pj = _pj_soulknife_17()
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
    data["subclase_rogue_soulknife_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_rogue_soulknife_17" in data_check


if __name__ == "__main__":
    test_subclase_rogue_soulknife_17()
    print("Escenario dorado guardado correctamente")
