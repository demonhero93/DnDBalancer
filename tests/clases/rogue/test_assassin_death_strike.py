"""Death Strike (Assassin 17): salvación de CON y duplicado del ataque."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import Condition, Monster, apply_condition
from dnd_sim.engine.combat.attack import attack_roll
import dnd_sim.engine.combat.attack as attack_mod
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_assassin
import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.assassin as assassin_mod

from helpers import RngExplota, contexto, pj_picaro, stub_salvacion


def _preparar(level=17, **monstruo):
    pj = pj_picaro(level=level)
    rogue = apply_rogue(pj, level=level)
    trait = apply_assassin(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10, **monstruo)
    ctx = contexto(pj, [pj, objetivo], seed=0, verbose=True)
    ctx.round = 1
    rogue.sneak_aplicado = True
    return pj, rogue, trait, objetivo, ctx


def _resultado(trait, pj, objetivo, ctx, *, rng=None):
    return trait.dano_de_asesino(
        objetivo, pj.attacks[0], None, 40, ctx=ctx,
        rng=ctx.rng if rng is None else rng)


def test_death_strike_duplica_todo_el_dano_si_falla_la_salvacion(monkeypatch):
    pj, _, trait, objetivo, ctx = _preparar()
    monkeypatch.setattr(assassin_mod, "saving_throw", stub_salvacion(False))
    assert _resultado(trait, pj, objetivo, ctx) == (17, True)


def test_death_strike_no_duplica_si_supera_la_salvacion(monkeypatch):
    pj, _, trait, objetivo, ctx = _preparar()
    monkeypatch.setattr(assassin_mod, "saving_throw", stub_salvacion(True))
    assert _resultado(trait, pj, objetivo, ctx) == (17, False)


def test_death_strike_no_existe_antes_del_nivel_17():
    pj, _, trait, objetivo, ctx = _preparar(level=16)
    assert _resultado(trait, pj, objetivo, ctx, rng=RngExplota()) == (16, False)


def test_death_strike_no_se_consulta_fuera_de_la_ronda_1():
    pj, _, trait, objetivo, ctx = _preparar()
    ctx.round = 2
    assert _resultado(trait, pj, objetivo, ctx, rng=RngExplota()) is None


def test_death_strike_exige_sneak_attack_aplicado():
    pj, rogue, trait, objetivo, ctx = _preparar()
    rogue.sneak_aplicado = False
    assert _resultado(trait, pj, objetivo, ctx, rng=RngExplota()) is None


def test_death_strike_usa_cd_8_mas_destreza_mas_competencia(monkeypatch):
    pj, _, trait, objetivo, ctx = _preparar()
    vistos = {}

    def _save(target, ability, dc, rng, **kwargs):
        vistos["ability"] = ability
        vistos["dc"] = dc
        return stub_salvacion(False)(target, ability, dc, rng, **kwargs)

    monkeypatch.setattr(assassin_mod, "saving_throw", _save)
    _resultado(trait, pj, objetivo, ctx)
    assert vistos["ability"] == "con"
    assert vistos["dc"] == 8 + pj.abilities.mod("dex") + pj.proficiency


def _golpe(pj, objetivo, ctx, *, natural=15, pasa=False):
    monkeypatch = pytest.MonkeyPatch()

    def _dados(dados, *a, **k):
        return 12 if dados == "2d6" else 0

    monkeypatch.setattr(
        attack_mod, "roll_d20",
        lambda *a, **k: SimpleNamespace(value=natural, rolls=[natural, natural],
                                        mode=SimpleNamespace()))
    monkeypatch.setattr(attack_mod, "roll_dice", lambda *a, **k: 0)
    monkeypatch.setattr(rogue_features, "roll_dice", _dados)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: ("poison",))
    monkeypatch.setattr(assassin_mod, "saving_throw", stub_salvacion(pasa))
    hp_antes = objetivo.hp
    attack_roll(pj, objetivo, pj.attacks[0], random.Random(0), ctx.log,
                ctx=ctx)
    monkeypatch.undo()
    return hp_antes - objetivo.hp


def test_el_motor_duplica_el_ataque_entero_y_no_el_veneno(monkeypatch):
    pj, _, _, objetivo, ctx = _preparar()
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe(pj, objetivo, ctx)
    # (arma + Sneak + extra 17) x2; el 2d6 de Envenom se suma aparte.
    assert dano == 2 * (pj.dmg_bonus(pj.attacks[0]) + 17) + 12


def test_el_motor_no_duplica_si_la_salvacion_tiene_exito():
    pj, _, _, objetivo, ctx = _preparar()
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe(pj, objetivo, ctx, pasa=True)
    assert dano == pj.dmg_bonus(pj.attacks[0]) + 17 + 12


def test_el_duplicado_se_aplica_antes_de_la_resistencia():
    pj, _, _, objetivo, ctx = _preparar(resistances={"slashing"})
    apply_condition(pj, Condition.INVISIBLE, ctx, duration_rounds=5)
    dano = _golpe(pj, objetivo, ctx)
    # 2 x (arma + extra) se reduce a la mitad: queda el ataque sin duplicar.
    assert dano == pj.dmg_bonus(pj.attacks[0]) + 17 + 12
