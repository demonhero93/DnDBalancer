"""Envenom Weapons (Assassin 13): 2d6 de veneno al fallar la salvación."""
from __future__ import annotations

from dnd_sim import Condition, Monster
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_assassin
import dnd_sim.rules.classes.rogue.features as rogue_features
from dnd_sim.rules.conditions import end_turn
import dnd_sim.rules.saves as saves_mod

from helpers import RngExplota, RngMax, contexto, pj_picaro, stub_salvacion


def _preparar(level=13, **monstruo):
    pj = pj_picaro(level=level)
    rogue = apply_rogue(pj, level=level)
    apply_assassin(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10, **monstruo)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    ctx.rng = RngMax()
    return pj, rogue, objetivo, ctx


def _envenenar(monkeypatch, pj, rogue, objetivo, ctx, *, pasa=False):
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(pasa))
    rogue._cunning_pendiente = ("poison",)
    hp_antes = objetivo.hp
    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    return hp_antes - objetivo.hp


def test_envenom_weapons_solo_desde_nivel_13():
    _, rogue12, _, _ = _preparar(level=12)
    assert rogue12.envenom_weapons is False
    _, rogue13, _, _ = _preparar(level=13)
    assert rogue13.envenom_weapons is True


def test_envenom_anade_2d6_si_falla_la_salvacion_inicial(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar()
    assert _envenenar(monkeypatch, pj, rogue, objetivo, ctx) == 12
    assert objetivo.conditions.has(Condition.POISONED)


def test_envenom_no_anade_nada_si_supera_la_salvacion(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar()
    assert _envenenar(monkeypatch, pj, rogue, objetivo, ctx, pasa=True) == 0
    assert not objetivo.conditions.has(Condition.POISONED)


def test_envenom_ignora_la_resistencia_al_veneno(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar(resistances={"poison"})
    assert _envenenar(monkeypatch, pj, rogue, objetivo, ctx) == 12


def test_envenom_no_ignora_la_inmunidad_al_veneno(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar(immunities={"poison"})
    assert _envenenar(monkeypatch, pj, rogue, objetivo, ctx) == 0
    assert objetivo.conditions.has(Condition.POISONED)


def test_envenom_se_repite_en_cada_fallo_de_la_salvacion(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar()
    assert _envenenar(monkeypatch, pj, rogue, objetivo, ctx) == 12

    monkeypatch.setattr(saves_mod, "saving_throw", stub_salvacion(False))
    hp_antes = objetivo.hp
    end_turn(objetivo, ctx)
    assert hp_antes - objetivo.hp == 12
    assert objetivo.conditions.has(Condition.POISONED)


def test_envenom_no_dana_si_la_repeticion_tiene_exito(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar()
    assert _envenenar(monkeypatch, pj, rogue, objetivo, ctx) == 12

    monkeypatch.setattr(saves_mod, "saving_throw", stub_salvacion(True))
    hp_antes = objetivo.hp
    end_turn(objetivo, ctx)
    assert hp_antes == objetivo.hp
    assert not objetivo.conditions.has(Condition.POISONED)


def test_sin_envenom_weapons_no_se_tira_el_dano_extra(monkeypatch):
    pj, rogue, objetivo, ctx = _preparar(level=12)
    ctx.rng = RngExplota()
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(False))
    rogue._cunning_pendiente = ("poison",)
    hp_antes = objetivo.hp
    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert hp_antes == objetivo.hp
    assert objetivo.conditions.has(Condition.POISONED)
