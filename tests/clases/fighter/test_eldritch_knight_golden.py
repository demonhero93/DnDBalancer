"""Escenario dorado: subclase_fighter_eldritch_knight_18

Nivel 18: Eldritch Knight con Spellcasting, Weapon Bond, War Magic (ataque + BA cantrip),
Eldritch Strike (desventaja en save tras hit), Arcane Charge (teleport + acción extra).
Cantrips: fire-bolt, ray-of-frost. Spells: magic-missile, fireball, lightning-bolt.
"""
from __future__ import annotations

import json
from pathlib import Path
import random

from dnd_sim import (
    PlayerCharacter, Abilities, Attack, Combatant,
    load_monster,
)
from dnd_sim.data.spell_parser import parse_spell
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.engine.combat.encounter import run_combat
from dnd_sim.rules.classes.fighter.subclasses.eldritch_knight import apply_eldritch_knight
from dnd_sim import Spellcasting
from dnd_sim import apply_fighter

FIXTURES = Path(__file__).parents[2] / "fixtures"
SPELLS = FIXTURES / "spells"


def _lista():
    """Carga la lista de hechizos desde fixtures locales (mismo método que tests regulares)."""
    out = []
    for ruta in sorted(SPELLS.glob("*.json")):
        spell = parse_spell(json.loads(ruta.read_text(encoding="utf-8")),
                            "EK", Spellcasting(level=5))
        if spell is not None and hechizo_soportado(spell):
            out.append(spell)
    return out


def _spell(index: str):
    return next(s for s in _lista() if getattr(s, "index", None) == index)


def _pj_eldritch_knight_18():
    """Crea Eldritch Knight nivel 18 con todo configurado (usa fixtures locales)."""
    from dnd_sim import Abilities, Attack, apply_fighter
    pj = PlayerCharacter(
        name="EldritchKnight",
        max_hp=150,
        ac=18,
        level=18,
        proficiency=6,
        abilities=Abilities(str=16, dex=14, con=14, int=16, wis=12, cha=10),
        attacks=[
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
            Attack("Espada larga", "1d10", "str", "melee"),
        ]
    )
    apply_fighter(pj, level=18, rng=random.Random(0))
    apply_eldritch_knight(
        pj, level=18, lista=_lista(),
        spells=[_spell(i) for i in ("magic-missile", "fireball", "lightning-bolt")],
        cantrips=[_spell(i) for i in ("fire-bolt", "ray-of-frost")])
    return pj


def _gladiador():
    return load_monster("gladiator")


def _ogro():
    return load_monster("ogre")


def test_subclase_fighter_eldritch_knight_18():
    """Escenario dorado: Eldritch Knight 18 vs Gladiador + Ogro."""
    pj = _pj_eldritch_knight_18()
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
    data["subclase_fighter_eldritch_knight_18"] = {
        "winner": resultado.winner,
        "rounds": resultado.rounds,
        "survivors": resultado.survivors,
        "action_uses": resultado.action_uses,
    }
    DORADO.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    # Verificar que el dorado se guardó
    data_check = json.loads(DORADO.read_text(encoding="utf-8"))
    assert "subclase_fighter_eldritch_knight_18" in data_check


if __name__ == "__main__":
    test_subclase_fighter_eldritch_knight_18()
    print("Escenario dorado guardado correctamente")