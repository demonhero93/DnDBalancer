"""Regeneration del troll (rasgo de ficha con estado por turno).

La ficha dice tres cosas: recupera 15 PV al
inicio de su turno, no lo hace si ha recibido ácido o fuego, y muere si
empieza su turno con 0 PV (a 0 PV no se regenera). Cada frase es un hook
distinto de :mod:`dnd_sim.rules.traits`.
"""

import json
import random
from pathlib import Path

from dnd_sim import Abilities, PlayerCharacter
from dnd_sim.data.loader import load_monster
from dnd_sim.engine.combat import run_combat
from dnd_sim.rules.damage import inflict_damage
from dnd_sim.rules.usage import begin_turn

FIXTURES = Path(__file__).parents[2] / "fixtures"


# --- Utilidades ------------------------------------------------------------- #


def _datos(index: str) -> dict:
    return json.loads((FIXTURES / f"{index}.json").read_text(encoding="utf-8"))


def _troll(monkeypatch):
    data = _datos("troll")
    for sa in data.get("special_abilities") or []:
        if sa.get("name") == "Regeneration":
            sa["desc"] = str(sa.get("desc") or "").replace("Hit Points", "hit points")
    monkeypatch.setattr("dnd_sim.data.loader.get_monster", lambda index: data)
    return load_monster("troll")


from helpers import ctx_5 as _ctx  # noqa: E402
from helpers import pj_regeneracion as _pj  # noqa: E402

# --- Carga de la ficha ------------------------------------------------------ #


def test_el_troll_carga_su_regeneracion(monkeypatch):
    troll = _troll(monkeypatch)
    assert [type(t).__name__ for t in troll.traits] == ["Regeneration"]
    rasgo = troll.traits[0]
    assert rasgo.name == "Regeneration"
    assert rasgo.amount == 15


def test_otros_monstruos_con_regeneracion_usan_su_propia_cantidad():
    from dnd_sim.data.trait_parser import parse_traits

    oni = parse_traits(
        {
            "special_abilities": [
                {
                    "name": "Regeneration",
                    "desc": "The oni regains 10 hit points at the start of its turn.",
                },
            ]
        }
    )
    assert oni[0].amount == 10
    otro = parse_traits(
        {
            "special_abilities": [
                {
                    "name": "Regeneration",
                    "desc": "The creature regains 5 hit points at the start of its turn.",
                },
            ]
        }
    )
    assert otro[0].amount == 5
    sin_texto = parse_traits(
        {
            "special_abilities": [
                {"name": "Regeneration", "desc": "Se cura."},
            ]
        }
    )
    assert sin_texto[0].amount == 0


# --- Reglas ----------------------------------------------------------------- #


def test_la_regeneracion_cura_15_pv_al_inicio_del_turno(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = 20
    ctx = _ctx(troll, [troll])
    begin_turn(troll, ctx)
    assert troll.hp == 35
    assert any("regenera 15 PV" in linea for linea in ctx.log)


def test_la_regeneracion_no_pasa_de_los_pv_maximos(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = troll.max_hp - 3
    ctx = _ctx(troll, [troll])
    begin_turn(troll, ctx)
    assert troll.hp == troll.max_hp
    begin_turn(troll, _ctx(troll, [troll]))
    assert troll.hp == troll.max_hp


def test_el_acido_o_el_fuego_bloquea_un_solo_inicio_de_turno(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = 50
    ctx = _ctx(troll, [troll])
    begin_turn(troll, ctx)
    assert troll.hp == 65
    inflict_damage(troll, 5, "fire", ctx=ctx)
    assert troll.hp == 60
    begin_turn(troll, ctx)
    assert troll.hp == 60
    assert any("no regenera" in linea for linea in ctx.log)
    begin_turn(troll, ctx)
    assert troll.hp == 75


def test_el_daño_normal_no_bloquea_la_regeneracion(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = 50
    inflict_damage(troll, 5, "slashing")
    assert troll.hp == 45
    ctx = _ctx(troll, [troll])
    begin_turn(troll, ctx)
    assert troll.hp == 45 + 15
    assert not any("no regenera" in linea for linea in ctx.log)


def test_el_troll_a_0_pv_no_regenera_y_muere_en_su_turno(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = 0
    assert troll.alive, "a 0 PV sigue en pie hasta su próximo turno"
    ctx = _ctx(troll, [troll])
    begin_turn(troll, ctx)
    assert troll.hp == 0
    assert not troll.alive
    assert troll.dead
    assert ctx.skip_turn, "su turno queda anulado"
    assert any("muere" in linea for linea in ctx.log)


def test_el_troll_muere_en_su_turno_si_no_puede_regenerarse(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = 0
    inflict_damage(troll, 1, "fire")  # bloquea la curación
    assert troll.alive, "muere en su turno, no al recibir el golpe"
    ctx = _ctx(troll, [troll])
    begin_turn(troll, ctx)
    assert not troll.alive
    assert ctx.skip_turn, "su turno queda anulado"
    assert any("muere" in linea for linea in ctx.log)


def test_una_criatura_sin_regeneracion_muere_al_llegar_a_cero():
    pj = PlayerCharacter(name="PJ", max_hp=10, ac=10, abilities=Abilities(), attacks=[])
    pj.hp = 0
    assert not pj.alive


def test_el_estado_de_la_regeneracion_se_reinicia_en_cada_combate(monkeypatch):
    troll = _troll(monkeypatch)
    troll.hp = 0
    inflict_damage(troll, 1, "fire")
    begin_turn(troll, _ctx(troll, [troll]))
    assert not troll.alive
    troll.reset()
    assert troll.alive
    assert troll.hp == troll.max_hp


# --- Integración con el motor ----------------------------------------------- #


def test_la_regeneracion_aparece_en_un_combate_completo(monkeypatch):
    troll = _troll(monkeypatch)
    objetivo = _pj(hp=300)
    res = run_combat([objetivo, troll], random.Random(7), verbose=True, max_rounds=6)
    assert any("regenera" in linea for linea in res.log), (
        "el troll debe curarse al menos una vez en su turno"
    )
    assert any("Regeneration" in linea for linea in res.log)
    assert res.damage_dealt.get("Troll", 0) > 0
