"""Tests de Homing Strikes (Soulknife 9)."""
from __future__ import annotations

from types import SimpleNamespace

from dnd_sim.core.dice import D20Result, RollMode
from dnd_sim.core.enums import AttackRange
from dnd_sim.engine.combat import attack as attack_mod
from dnd_sim.model.attack import Attack
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import soulknife as soul_mod
from dnd_sim.rules.classes.rogue.subclasses.soulknife import (
    apply_soulknife, hoja_psiquica)

from helpers import Monster, RngExplota, contexto, pj_picaro


def _preparar(level=9):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    rasgo = apply_soulknife(pj, level=level)
    objetivo = Monster("Muñeco", max_hp=60, ac=25)
    ctx = contexto(pj, [pj, objetivo], seed=3)
    return pj, rasgo, objetivo, ctx


def _decidir(rasgo, pj, objetivo, ctx, *, roll=10, total=16, ca=25,
              hit=False, atk=None):
    return rasgo.decidir_homing_strike(
        pj, objetivo, atk or hoja_psiquica(), AttackRange.MELEE,
        roll=roll, total=total, ca=ca, hit=hit, ctx=ctx, rng=ctx.rng)


def test_homing_strikes_no_se_ofrece_antes_del_nivel_9(monkeypatch):
    pj, rasgo, objetivo, ctx = _preparar(level=8)
    ctx.rng = RngExplota()
    assert _decidir(rasgo, pj, objetivo, ctx) == (False, 16)


def test_homing_strikes_solo_con_la_hoja_psiquica(monkeypatch):
    pj, rasgo, objetivo, ctx = _preparar()
    ctx.rng = RngExplota()
    daga = Attack("Daga", "1d4", ability="dex", properties={"finesse"})
    assert _decidir(rasgo, pj, objetivo, ctx, atk=daga) == (False, 16)


def test_homing_strikes_no_se_ofrece_si_ya_impacto():
    pj, rasgo, objetivo, ctx = _preparar()
    ctx.rng = RngExplota()
    assert _decidir(rasgo, pj, objetivo, ctx, hit=True) == (True, 16)


def test_homing_strikes_no_se_ofrece_con_un_1_natural():
    pj, rasgo, objetivo, ctx = _preparar()
    ctx.rng = RngExplota()
    assert _decidir(rasgo, pj, objetivo, ctx, roll=1) == (False, 16)


def test_homing_strikes_no_se_ofrece_sin_dados():
    pj, rasgo, objetivo, ctx = _preparar()
    rasgo.dados_restantes = 0
    ctx.rng = RngExplota()
    assert _decidir(rasgo, pj, objetivo, ctx) == (False, 16)


def test_homing_strikes_si_se_rechaza_no_tira_el_dado(monkeypatch):
    pj, rasgo, objetivo, ctx = _preparar()
    reserva = rasgo.dados_restantes
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "no")
    monkeypatch.setattr(
        soul_mod, "roll_dice",
        lambda *a, **k: (_ for _ in ()).throw(AssertionError("no tirar")))
    assert _decidir(rasgo, pj, objetivo, ctx) == (False, 16)
    assert rasgo.dados_restantes == reserva


def test_homing_strikes_que_impacta_gasta_un_dado(monkeypatch):
    pj, rasgo, objetivo, ctx = _preparar()
    reserva = rasgo.dados_restantes
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(soul_mod, "roll_dice", lambda *a, **k: 10)
    hit, total = _decidir(rasgo, pj, objetivo, ctx, total=16, ca=25)
    assert (hit, total) == (True, 26)
    assert rasgo.dados_restantes == reserva - 1


def test_homing_strikes_que_sigue_fallando_no_gasta_el_dado(monkeypatch):
    pj, rasgo, objetivo, ctx = _preparar()
    reserva = rasgo.dados_restantes
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(soul_mod, "roll_dice", lambda *a, **k: 2)
    hit, total = _decidir(rasgo, pj, objetivo, ctx, total=16, ca=25)
    assert (hit, total) == (False, 18)
    assert rasgo.dados_restantes == reserva


def test_homing_strikes_se_invoca_una_sola_vez_por_ataque(monkeypatch):
    pj, rasgo, objetivo, ctx = _preparar(level=9)
    monkeypatch.setattr(
        attack_mod, "roll_d20",
        lambda rng, mode=None: D20Result(
            value=10, rolls=[10], mode=mode or RollMode.NORMAL))
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "si")
    llamadas = []

    def _dado(*args, **kwargs):
        llamadas.append(args)
        return 10

    monkeypatch.setattr(soul_mod, "roll_dice", _dado)
    hp_antes = objetivo.hp
    attack_mod.attack_roll(pj, objetivo, hoja_psiquica(), ctx.rng,
                           ctx=ctx)
    assert len(llamadas) == 1
    assert objetivo.hp < hp_antes
    assert rasgo.dados_restantes == 7
