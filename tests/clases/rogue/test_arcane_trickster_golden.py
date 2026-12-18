"""Escenario dorado: subclase_rogue_arcane_trickster_17

Nivel 17: Arcane Trickster con Spellcasting (wizard, INT), Mage Hand Legerdemain,
Magical Ambush (desventaja save vs spells), Versatile Trickster (Mage Hand distraction),
Spell Thief (reaction, steal spell, use it).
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
SPELLS = FIXTURES / "spells"


def _lista():
    """Carga la lista de hechizos desde fixtures locales (mismo método que tests regulares)."""
    from dnd_sim import Spellcasting
    from dnd_sim.data.spell_parser import parse_spell
    from dnd_sim.rules.spells import hechizo_soportado

    out = []
    for ruta in sorted(SPELLS.glob("*.json")):
        spell = parse_spell(
            json.loads(ruta.read_text(encoding="utf-8")), "AT", Spellcasting(level=5)
        )
        if spell is not None and hechizo_soportado(spell):
            out.append(spell)
    return out


def _pj_arcane_trickster_17():
    """Crea Arcane Trickster nivel 17 con todo configurado (usa hechizos del pool)."""
    pj = PlayerCharacter(
        name="ArcaneTrickster",
        max_hp=200,
        ac=18,
        level=17,
        proficiency=6,
        abilities=Abilities(str=10, dex=18, con=16, int=18, wis=14, cha=16),
        attacks=[
            Attack(
                "Daga",
                "1d4",
                "dex",
                "melee",
                properties={"finesse", "light"},
                attack_bonus=9,
                damage_bonus=4,
            ),
            Attack(
                "Daga",
                "1d4",
                "dex",
                "ranged",
                properties={"finesse", "light", "thrown"},
                attack_bonus=9,
                damage_bonus=4,
            ),
        ],
    )
    apply_class(
        pj,
        "rogue",
        "arcane_trickster",
        skills=("stealth", "sleight_of_hand"),
        level=17,
        lista=_lista(),
    )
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


def test_subclase_rogue_arcane_trickster_17():
    """Escenario dorado: Arcane Trickster 17 vs Gladiador + Ogro."""
    pj = _pj_arcane_trickster_17()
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
    data["subclase_rogue_arcane_trickster_17"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_rogue_arcane_trickster_17" in data_check


if __name__ == "__main__":
    test_subclase_rogue_arcane_trickster_17()
    print("Escenario dorado guardado correctamente")
