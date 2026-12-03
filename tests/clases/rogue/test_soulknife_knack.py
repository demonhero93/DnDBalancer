"""Tests de Psi-Bolstered Knack (Soulknife, nivel 3)."""
from __future__ import annotations

from dnd_sim.core.dice import RollMode
from dnd_sim.rules.checks import CheckResult
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import soulknife as soul_mod
from dnd_sim.rules.classes.rogue.subclasses.soulknife import (
    SoulknifeFeatures, apply_soulknife)

from helpers import contexto, pj_picaro


def _preparar(level=3, *, competente=True, dados=4):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    rasgo = apply_soulknife(pj, level=level)
    rasgo.dados_restantes = dados
    if competente:
        pj.skill_proficiencies.add("stealth")
        pj.skill_expertise.add("stealth")
    return pj, rasgo, contexto(pj, [pj], seed=0)


def _resultado(total=10, dc=15, skill="stealth", success=False):
    return CheckResult(
        ability="dex", dc=dc, rolls=[total], bonus=0, total=total,
        success=success, mode=RollMode.NORMAL, skill=skill)


def test_knack_exito_gasta_un_dado_y_supera_la_prueba(monkeypatch):
    pj, rasgo, ctx = _preparar()
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(soul_mod, "roll_dice", lambda expr, rng: 5)

    nuevo = rasgo.after_failed_check(
        pj, "dex", _resultado(total=10, dc=14), ctx)

    assert nuevo is not None
    assert nuevo.success
    assert nuevo.total == 15
    assert rasgo.dados_restantes == 3


def test_knack_fallo_no_gasta_el_dado(monkeypatch):
    pj, rasgo, ctx = _preparar()
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(soul_mod, "roll_dice", lambda expr, rng: 2)

    nuevo = rasgo.after_failed_check(
        pj, "dex", _resultado(total=10, dc=15), ctx)

    assert nuevo is None
    assert rasgo.dados_restantes == 4


def test_sin_competencia_en_la_habilidad_no_se_ofrece_knack():
    pj, rasgo, ctx = _preparar(competente=False)

    assert rasgo.after_failed_check(
        pj, "dex", _resultado(total=10, dc=15), ctx) is None
    assert rasgo.dados_restantes == 4


def test_sin_dados_psionicos_no_se_ofrece_knack():
    pj, rasgo, ctx = _preparar(dados=0)

    assert rasgo.after_failed_check(
        pj, "dex", _resultado(total=10, dc=15), ctx) is None


def test_knack_sin_dados_no_consume_rng(monkeypatch):
    pj, rasgo, ctx = _preparar(dados=0)

    def _explota(*args, **kwargs):
        raise AssertionError("sin dados no debe consultar el RNG")

    monkeypatch.setattr(soul_mod, "pick", _explota)
    monkeypatch.setattr(soul_mod, "roll_dice", _explota)
    assert rasgo.after_failed_check(
        pj, "dex", _resultado(total=10, dc=15), ctx) is None


def test_knack_rechazado_no_gasta_dado_ni_tira(monkeypatch):
    pj, rasgo, ctx = _preparar()
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "no")

    def _explota(*args, **kwargs):
        raise AssertionError("no debe tirar el dado psiónico")

    monkeypatch.setattr(soul_mod, "roll_dice", _explota)
    assert rasgo.after_failed_check(
        pj, "dex", _resultado(total=10, dc=15), ctx) is None
    assert rasgo.dados_restantes == 4


def test_knack_solo_para_pruebas_de_habilidad_con_competencia(monkeypatch):
    pj, rasgo, ctx = _preparar()

    def _explota(*args, **kwargs):
        raise AssertionError("sin habilidad no debe consultar el RNG")

    monkeypatch.setattr(soul_mod, "pick", _explota)
    monkeypatch.setattr(soul_mod, "roll_dice", _explota)
    assert rasgo.after_failed_check(
        pj, "dex", _resultado(skill=None), ctx) is None
    assert rasgo.dados_restantes == 4


def test_knack_no_se_ofrece_bajo_nivel_3():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    rasgo = SoulknifeFeatures(name="Soulknife", level=2)
    rasgo.owner = pj
    pj.skill_proficiencies.add("stealth")
    ctx = contexto(pj, [pj], seed=0)

    assert rasgo.after_failed_check(
        pj, "dex", _resultado(), ctx) is None


def test_knack_no_consume_rng_sin_contexto():
    pj, rasgo, _ = _preparar()
    rasgo.after_failed_check(pj, "dex", _resultado(), None)
    assert rasgo.dados_restantes == 4


def test_knack_usa_el_tamano_de_dado_del_nivel(monkeypatch):
    pj, rasgo, ctx = _preparar(level=17, dados=12)
    assert rasgo.dados_lados == 12
    vistos = []
    monkeypatch.setattr(soul_mod, "pick", lambda rng, opciones: "si")

    def _dado(expr, rng):
        vistos.append(expr)
        return 1

    monkeypatch.setattr(soul_mod, "roll_dice", _dado)
    rasgo.after_failed_check(pj, "dex", _resultado(total=10, dc=15), ctx)

    assert vistos == ["1d12"]
