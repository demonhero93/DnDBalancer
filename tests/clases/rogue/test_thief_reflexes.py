"""Tests de Thief's Reflexes (Thief 17): segundo turno en la ronda 1."""

from __future__ import annotations

import random

import dnd_sim.engine.combat.encounter as encounter
from dnd_sim import Monster
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.thief import apply_thief
from helpers import pj_con_espada, pj_picaro


def _ladron(level=17):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    apply_thief(pj, level=level)
    return pj


def _estado(order, *, rnd=0, max_rounds=1):
    return encounter._EstadoCombate(
        rng=random.Random(0),
        order=order,
        verbose=False,
        max_rounds=max_rounds,
        policy=encounter.random_policy,
    )


def _capturar_turnos(monkeypatch):
    vistos = []

    def _turno(estado, actor, turno_extra=False):
        vistos.append((actor.name, turno_extra))
        return True

    monkeypatch.setattr(encounter, "_turno", _turno)
    monkeypatch.setattr(encounter, "lair_phase", lambda ctx: None)
    return vistos


def test_reflejos_de_ladron_anade_un_segundo_turno_en_la_ronda_1(monkeypatch):
    pj = _ladron()
    otro = pj_con_espada(name="Otro")
    pj.initiative, otro.initiative = 15, 12
    vistos = _capturar_turnos(monkeypatch)

    encounter._luchar(_estado([pj, otro]))

    assert vistos == [("Pícaro", False), ("Otro", False), ("Pícaro", True)]


def test_el_segundo_turno_usa_el_mismo_desempate_por_destreza(monkeypatch):
    pj = _ladron()
    otro = pj_con_espada(name="Otro")
    pj.initiative, otro.initiative = 15, 15
    pj.abilities.dex, otro.abilities.dex = 14, 16
    vistos = _capturar_turnos(monkeypatch)

    encounter._luchar(_estado([pj, otro]))

    assert vistos == [("Otro", False), ("Pícaro", False), ("Pícaro", True)]


def test_el_segundo_turno_solo_ocurre_en_la_ronda_1(monkeypatch):
    pj = _ladron()
    otro = Monster(name="Otro", max_hp=500, ac=10)
    pj.initiative, otro.initiative = 15, 12
    vistos = _capturar_turnos(monkeypatch)

    encounter._luchar(_estado([pj, otro], max_rounds=2))

    assert vistos == [
        ("Pícaro", False),
        ("Otro", False),
        ("Pícaro", True),
        ("Pícaro", False),
        ("Otro", False),
    ]


def test_un_ladron_de_nivel_16_no_tiene_el_segundo_turno(monkeypatch):
    pj = _ladron(level=16)
    otro = pj_con_espada(name="Otro")
    pj.initiative, otro.initiative = 15, 12
    vistos = _capturar_turnos(monkeypatch)

    encounter._luchar(_estado([pj, otro]))

    assert vistos == [("Pícaro", False), ("Otro", False)]


def test_sin_thief_el_orden_es_el_de_siempre(monkeypatch):
    pj = pj_picaro(level=17)
    apply_rogue(pj, level=17)
    otro = pj_con_espada(name="Otro")
    pj.initiative, otro.initiative = 15, 12
    vistos = _capturar_turnos(monkeypatch)

    encounter._luchar(_estado([pj, otro]))

    assert vistos == [("Pícaro", False), ("Otro", False)]


def test_el_segundo_turno_reinicia_el_uso_de_sneak(monkeypatch):
    pj = _ladron()
    enemigo = Monster(name="Enemigo", max_hp=500, ac=10)
    enemigo.initiative = 10
    pj.initiative = 15
    rogue = next(t for t in pj.traits if type(t).__name__ == "RogueFeatures")
    monkeypatch.setattr(encounter, "_pasada", lambda *a, **k: True)

    estado = _estado([pj, enemigo])
    assert encounter._turno(estado, pj)
    rogue.sneak_used_this_turn = True

    assert encounter._turno(estado, pj, turno_extra=True)
    assert not rogue.sneak_used_this_turn


def test_el_segundo_turno_es_completo_y_reinicia_la_reaccion(monkeypatch):
    pj = _ladron()
    otro = Monster(name="Otro", max_hp=500, ac=10)
    pj.initiative, otro.initiative = 15, 12
    llamadas = []

    original = encounter.begin_turn

    def _begin(actor, ctx):
        llamadas.append(actor.name)
        return original(actor, ctx)

    monkeypatch.setattr(encounter, "begin_turn", _begin)
    monkeypatch.setattr(encounter, "_pasada", lambda *a, **k: True)
    monkeypatch.setattr(encounter, "lair_phase", lambda ctx: None)

    encounter._luchar(_estado([pj, otro]))

    assert llamadas.count("Pícaro") == 2
    assert llamadas.count("Otro") == 1


def test_si_el_ladron_muere_antes_del_segundo_turno_no_lo_juega(monkeypatch):
    pj = _ladron()
    otro = Monster(name="Otro", max_hp=500, ac=10)
    aliado = pj_con_espada(name="Aliado")
    pj.initiative, aliado.initiative, otro.initiative = 20, 10, 5
    llamadas = []

    original = encounter.begin_turn

    def _begin(actor, ctx):
        llamadas.append(actor.name)
        return original(actor, ctx)

    def _pasada(estado, actor, *a, **k):
        if actor is pj:
            pj.hp = 0
            pj.dead = True
        return True

    monkeypatch.setattr(encounter, "begin_turn", _begin)
    monkeypatch.setattr(encounter, "_pasada", _pasada)
    monkeypatch.setattr(encounter, "lair_phase", lambda ctx: None)

    encounter._luchar(_estado([pj, aliado, otro]))

    assert llamadas.count("Pícaro") == 1
    assert llamadas.count("Otro") == 1
