"""Escenario dorado: subclase_fighter_psi_warrior_18

Nivel 18: Psi Warrior con Psionic Power (6 d8),
Protective Field (reaction, reduce daño),
Psionic Strike (1d8 fuerza), Telekinetic Movement (12m, 1 uso/turno),
Bulwark of Force (media cobertura, 1/ronda),
Telekinetic Master (telequinesis, 1/descanso largo -> 1/combate).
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


def _pj_psi_warrior_18():
    """Crea Psi Warrior nivel 18 con todo configurado."""
    pj = PlayerCharacter(
        name="PsiWarrior",
        max_hp=160,
        ac=18,
        level=18,
        proficiency=6,
        abilities=Abilities(str=16, dex=14, con=16, int=16, wis=12, cha=10),
        attacks=[
            Attack("Espada psiónica", "1d10", "str", "melee"),
            Attack("Espada psiónica", "1d10", "str", "melee"),
            Attack("Espada psiónica", "1d10", "str", "melee"),
            Attack("Espada psiónica", "1d10", "str", "melee"),
        ],
    )
    apply_class(pj, "fighter", "psi_warrior", skills=("athletics", "insight"), level=18)
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_fighter_psi_warrior_18():
    """Escenario dorado: Psi Warrior 18 vs Gladiador + Ogro."""
    pj = _pj_psi_warrior_18()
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
    data["subclase_fighter_psi_warrior_18"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_fighter_psi_warrior_18" in data_check


if __name__ == "__main__":
    test_subclase_fighter_psi_warrior_18()
    print("Escenario dorado guardado correctamente")
