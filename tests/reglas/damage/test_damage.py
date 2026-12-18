import json
import random
import re
from pathlib import Path

import pytest
from dnd_sim import (
    Abilities,
    Attack,
    Combatant,
    DamageType,
    Monster,
    PlayerCharacter,
    apply_damage_modifiers,
    simulate,
)
from dnd_sim.data.loader import load_monster
from dnd_sim.engine.combat import run_combat

FIXTURE = Path(__file__).parents[2] / "fixtures" / "frozen" / "ogre.json"


def _target(resistances=(), vulnerabilities=(), immunities=()) -> Combatant:
    return Monster(
        name="Objetivo",
        max_hp=20,
        ac=10,
        resistances=set(resistances),
        vulnerabilities=set(vulnerabilities),
        immunities=set(immunities),
    )


def test_resistance_halves_damage_floor():
    t = _target(resistances={"bludgeoning"})
    assert apply_damage_modifiers(7, "bludgeoning", t) == 3


def test_vulnerability_doubles_damage():
    t = _target(vulnerabilities={"fire"})
    assert apply_damage_modifiers(7, "fire", t) == 14


def test_immunity_zero():
    t = _target(immunities={"poison"})
    assert apply_damage_modifiers(7, "poison", t) == 0


def test_resistance_then_vulnerability_same_type():
    t = _target(resistances={"acid"}, vulnerabilities={"acid"})
    assert apply_damage_modifiers(7, "acid", t) == 6


def test_no_modifiers_unchanged():
    t = _target()
    assert apply_damage_modifiers(7, "thunder", t) == 7


def test_strings_are_converted():
    t = Monster(name="T", max_hp=10, ac=10, resistances={"fire"})
    assert DamageType.FIRE in t.resistances
    atk = Attack("Golpe", "1d8", damage_type="fire")
    assert atk.damage_type == DamageType.FIRE


def test_invalid_damage_type_raises():
    with pytest.raises(ValueError):
        DamageType("fuego")
    with pytest.raises(ValueError):
        apply_damage_modifiers(5, "nope", _target())


def test_immune_target_takes_zero_damage(monkeypatch):
    atk = Attack("Espada", "1d6", ability="str", damage_type="slashing")
    attacker = PlayerCharacter(
        name="Atacante",
        max_hp=20,
        ac=10,
        abilities=Abilities(str=16),
        attacks=[atk],
    )
    target = Monster(
        name="Inmune",
        max_hp=20,
        ac=5,
        immunities={"slashing"},
    )
    stats = simulate([attacker, target], n=20, seed=1)
    assert stats["hp_left_avg"]["Inmune"] == 20.0


def test_regression_guerrero_vs_ogro(monkeypatch):
    monkeypatch.setattr("dnd_sim.rules.utility.UTILITY_ACTION_PROBABILITY", 0.0)
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda index: data)

    guerrero = PlayerCharacter(
        name="Guerrero",
        max_hp=28,
        ac=18,
        proficiency=2,
        abilities=Abilities(str=16, dex=12, con=14, int=10, wis=12, cha=8),
        attacks=[Attack("Espada larga", "1d8", ability="str")],
    )
    ogro = load_monster("ogre")

    stats = simulate([guerrero, ogro], n=1000, seed=1)
    assert stats["win_rate"]["PJ"] == pytest.approx(0.057, abs=1e-9)
    assert stats["win_rate"]["NPC"] == pytest.approx(0.943, abs=1e-9)
    assert stats["rounds_avg"] == pytest.approx(5.958, abs=1e-9)
    assert stats["hp_left_avg"]["Guerrero"] == pytest.approx(0.533, abs=1e-9)
    assert stats["hp_left_avg"]["Ogre"] == pytest.approx(36.562, abs=1e-9)


def test_regression_guerrero_vs_owlbear(monkeypatch):
    monkeypatch.setattr("dnd_sim.rules.utility.UTILITY_ACTION_PROBABILITY", 0.0)
    data = json.loads(
        (Path(__file__).parents[2] / "fixtures" / "frozen" / "owlbear.json").read_text(
            encoding="utf-8"
        )
    )
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda index: data)

    guerrero = PlayerCharacter(
        name="Guerrero",
        max_hp=28,
        ac=18,
        proficiency=2,
        abilities=Abilities(str=16, dex=12, con=14, int=10, wis=12, cha=8),
        attacks=[Attack("Espada larga", "1d8", ability="str")],
    )
    buho = load_monster("owlbear")

    stats = simulate([guerrero, buho], n=1000, seed=1)
    assert stats["win_rate"]["PJ"] == pytest.approx(0.001, abs=1e-9)
    assert stats["win_rate"]["NPC"] == pytest.approx(0.999, abs=1e-9)
    assert stats["rounds_avg"] == pytest.approx(2.609, abs=1e-9)
    assert stats["hp_left_avg"]["Guerrero"] == pytest.approx(0.006, abs=1e-9)
    assert stats["hp_left_avg"]["Owlbear"] == pytest.approx(48.495, abs=1e-9)


def test_attack_roll_log_modifier(monkeypatch, capsys):
    a = PlayerCharacter(
        name="A",
        max_hp=10,
        ac=5,
        abilities=Abilities(str=16),
        attacks=[Attack("Golpe", "1d8", ability="str", damage_type="fire")],
    )
    b = Monster(name="B", max_hp=20, ac=5, vulnerabilities={"fire"})
    res = run_combat([a, b], random.Random(1), verbose=True)
    assert any("(vulnerable:" in line for line in res.log)


def test_etiqueta_de_modificadores_se_deriva_del_dano_final():
    from dnd_sim.engine.combat import _tag_modificadores

    assert (
        _tag_modificadores(7, 3, "bludgeoning", _target(resistances={"bludgeoning"}))
        == " (resistencia: 7 -> 3)"
    )
    assert (
        _tag_modificadores(5, 10, "fire", _target(vulnerabilities={"fire"}))
        == " (vulnerable: 5 -> 10)"
    )
    assert _tag_modificadores(7, 0, "poison", _target(immunities={"poison"})) == " (inmune)"
    assert _tag_modificadores(7, 7, "fire", _target(vulnerabilities={"fire"})) == ""
    assert _tag_modificadores(0, 0, "fire", _target(immunities={"fire"})) == ""


def test_un_petrificado_resiste_y_el_log_lo_dice():
    from dnd_sim.engine.combat import attack_roll
    from dnd_sim.rules.conditions import Condition, apply_condition

    atacante = PlayerCharacter(
        name="A",
        max_hp=10,
        ac=5,
        abilities=Abilities(str=16),
        attacks=[Attack("Golpe", "1d8", ability="str", damage_type="slashing", attack_bonus=30)],
    )
    petrificado = Monster(name="B", max_hp=30, ac=5)
    apply_condition(petrificado, Condition.PETRIFIED, None)
    log: list = []

    attack_roll(atacante, petrificado, atacante.attacks[0], random.Random(7), log, verbose=True)

    etiqueta = next((linea for linea in log if "(resistencia:" in linea), "")
    assert etiqueta, f"el log debe decir que resiste: {log}"
    perdido = int(re.search(r"\(resistencia: \d+ -> (\d+)\)", etiqueta).group(1))
    assert perdido > 0 and petrificado.hp == 30 - perdido, (
        "el daño que resta PV debe ser exactamente el que indica el log"
    )


def _guerrero_y_ogro(monkeypatch):
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda index: data)
    guerrero = PlayerCharacter(
        name="Guerrero",
        max_hp=28,
        ac=18,
        proficiency=2,
        abilities=Abilities(str=16, dex=12, con=14, int=10, wis=12, cha=8),
        attacks=[Attack("Espada larga", "1d8", ability="str")],
    )
    return guerrero, load_monster("ogre")


def test_danio_medio_por_combatiente_y_equipo(monkeypatch):
    guerrero, ogro = _guerrero_y_ogro(monkeypatch)
    stats = simulate([guerrero, ogro], n=50, seed=1)

    assert stats["teams"]["Guerrero"] == "PJ"
    assert stats["teams"]["Ogre"] == "NPC"

    assert stats["damage_dealt_avg"]["Ogre"] > 0
    assert stats["damage_received_avg"]["Guerrero"] > 0
    assert stats["damage_received_avg"]["Ogre"] > 0

    assert stats["damage_dealt_avg"]["Ogre"] == pytest.approx(
        stats["damage_received_avg"]["Guerrero"], rel=1e-9
    )


def test_informe_final_con_apartados_de_pj_y_monstruros(monkeypatch, capsys):
    from dnd_sim.engine.stats import print_report

    guerrero, ogro = _guerrero_y_ogro(monkeypatch)
    stats = simulate([guerrero, ogro], n=20, seed=1)
    print_report(stats)
    salida = capsys.readouterr().out

    assert "Daño medio de combate:" in salida
    assert "PJ:" in salida
    assert "Monstruos:" in salida
    assert "Guerrero:" in salida
    assert "Ogre:" in salida
    assert "Usos medios por combate" not in salida
