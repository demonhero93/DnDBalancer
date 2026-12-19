"""Assassinate en la primera ronda: ventaja y daño extra fijo."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import Condition, Monster, apply_condition
from dnd_sim.core.classes.rogue import assassinate_extra_damage
from dnd_sim.engine.combat.attack import attack_roll
import dnd_sim.engine.combat.attack as attack_mod
from dnd_sim.engine.combat.encounter import _EstadoCombate, _turno
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_assassin
import dnd_sim.rules.classes.rogue.features as rogue_features
from dnd_sim.rules.roll_modifiers import attack_modifiers

from helpers import RngExplota, contexto, pj_picaro


def _preparar(level=5):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    apply_assassin(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0, verbose=True)
    return pj, objetivo, ctx


def _ventaja(pj, objetivo, ctx):
    return attack_modifiers(pj, objetivo, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)


def test_assassinate_da_ventaja_en_ronda_1_si_el_objetivo_no_actuo():
    pj, objetivo, ctx = _preparar()
    ctx.round = 1
    assert "Assassinate" in _ventaja(pj, objetivo, ctx).advantage_sources


def test_assassinate_no_da_ventaja_si_el_objetivo_ya_actuo():
    pj, objetivo, ctx = _preparar()
    ctx.round = 1
    ctx.turn_taken = [objetivo]
    assert "Assassinate" not in _ventaja(pj, objetivo, ctx).advantage_sources


def test_assassinate_no_da_ventaja_fuera_de_la_ronda_1():
    pj, objetivo, ctx = _preparar()
    ctx.round = 2
    assert "Assassinate" not in _ventaja(pj, objetivo, ctx).advantage_sources


def test_assassinate_no_consume_rng():
    pj, objetivo, ctx = _preparar()
    ctx.round = 1
    ctx.rng = RngExplota()
    assert "Assassinate" in _ventaja(pj, objetivo, ctx).advantage_sources


def _golpe_forzado(pj, objetivo, ctx, *, natural=15, dano_dados=0,
                   eleccion=()):
    monkeypatch = pytest.MonkeyPatch()
    monkeypatch.setattr(
        attack_mod, "roll_d20",
        lambda *a, **k: SimpleNamespace(value=natural, rolls=[natural, natural],
                                        mode=SimpleNamespace()))
    monkeypatch.setattr(attack_mod, "roll_dice", lambda *a, **k: dano_dados)
    monkeypatch.setattr(rogue_features, "roll_dice", lambda *a, **k: dano_dados)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: eleccion)
    hp_antes = objetivo.hp
    attack_roll(pj, objetivo, pj.attacks[0], random.Random(0), ctx.log,
                ctx=ctx)
    monkeypatch.undo()
    return hp_antes - objetivo.hp


def test_assassinate_anade_dano_extra_igual_al_nivel_en_ronda_1():
    pj, objetivo, ctx = _preparar(level=5)
    ctx.round = 1
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe_forzado(pj, objetivo, ctx)
    assert dano == pj.dmg_bonus(pj.attacks[0]) + 5


def test_assassinate_no_anade_extra_en_ronda_2():
    pj, objetivo, ctx = _preparar(level=5)
    ctx.round = 2
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe_forzado(pj, objetivo, ctx)
    assert dano == pj.dmg_bonus(pj.attacks[0])


def test_assassinate_aplica_extra_a_un_objetivo_que_ya_actuo():
    pj, objetivo, ctx = _preparar(level=5)
    ctx.round = 1
    ctx.turn_taken = [objetivo]
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe_forzado(pj, objetivo, ctx)
    assert dano == pj.dmg_bonus(pj.attacks[0]) + 5


def test_el_critico_no_duplica_el_extra_de_assassinate():
    pj, objetivo, ctx = _preparar(level=5)
    ctx.round = 1
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe_forzado(pj, objetivo, ctx, natural=20)
    assert dano == pj.dmg_bonus(pj.attacks[0]) + 5


def test_el_extra_sigue_aplicando_sin_dados_de_sneak_attack():
    pj, objetivo, ctx = _preparar(level=14)
    ctx.round = 1
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    # Knock Out (6) + Poison (1) agotan los 7d6 del nivel 14.
    dano = _golpe_forzado(pj, objetivo, ctx,
                          eleccion=("knock_out", "poison"))
    assert dano == pj.dmg_bonus(pj.attacks[0]) + 14


def _politica_simple(ctx):
    return ctx.available_actions[0]


def test_el_motor_marca_el_turno_normal_y_no_el_extra():
    pj, objetivo, _ = _preparar(level=3)
    estado = _EstadoCombate(rng=random.Random(0), order=[pj, objetivo],
                            policy=_politica_simple)
    assert _turno(estado, pj) is True
    assert any(c is pj for c in estado.turn_taken)

    estado_extra = _EstadoCombate(rng=random.Random(0),
                                  order=[pj, objetivo],
                                  policy=_politica_simple)
    _turno(estado_extra, pj, turno_extra=True)
    assert estado_extra.turn_taken == []


def test_dano_extra_de_assassinate_es_el_nivel():
    assert assassinate_extra_damage(3) == 3
    assert assassinate_extra_damage(17) == 17
    assert assassinate_extra_damage(99) == 20
