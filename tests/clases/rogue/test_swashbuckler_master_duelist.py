"""Tests de Master Duelist (Swashbuckler 17)."""

from __future__ import annotations

import dnd_sim.engine.combat.attack as attack_mod
import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.swashbuckler as swash_mod
import pytest
from dnd_sim import Monster
from dnd_sim.core.dice import D20Result, RollMode
from dnd_sim.model.attack import Attack
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.swashbuckler import apply_swashbuckler
from helpers import RngExplota, RngMax, contexto, pj_picaro


def _preparar(level=17):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_swashbuckler(pj, level=level)
    enemigo = Monster(name="Enemigo", max_hp=500, ac=20)
    ctx = contexto(pj, [pj, enemigo], seed=0)
    return pj, trait, enemigo, ctx


def _atk():
    return Attack("Daga", "1d4", ability="dex", properties={"finesse"})


def _decidir(
    trait, pj, enemigo, ctx, *, hit=False, roll=5, total=15, ca=20, mode=RollMode.NORMAL, atk=None
):
    return trait.decidir_master_duelist(
        pj,
        enemigo,
        atk or _atk(),
        "melee",
        roll=roll,
        total=total,
        ca=ca,
        hit=hit,
        mode=mode,
        ctx=ctx,
        rng=RngMax(),
    )


def test_master_duelist_no_existe_antes_del_nivel_17(monkeypatch):
    pj, trait, enemigo, ctx = _preparar(level=16)
    trait.master_duelist_usos = 1
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))
    assert _decidir(trait, pj, enemigo, ctx) is None


def test_master_duelist_no_se_ofrece_si_el_ataque_ya_impacto(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))
    assert _decidir(trait, pj, enemigo, ctx, hit=True) is None


def test_master_duelist_no_se_ofrece_sin_uso(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    trait.master_duelist_usos = 0
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))
    assert _decidir(trait, pj, enemigo, ctx) is None


def test_master_duelist_pick_no_no_tira_ni_gasta(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: "no")
    monkeypatch.setattr(swash_mod, "roll_d20", lambda *a, **k: pytest.fail("RNG"))
    assert _decidir(trait, pj, enemigo, ctx) is None
    assert trait.master_duelist_usos == 1


def test_master_duelist_repite_con_ventaja_y_sustituye(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    vistos = []
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: "si")

    def _d20(rng, modo=None):
        vistos.append(modo)
        return D20Result(value=15, rolls=[15], mode=modo or RollMode.NORMAL)

    monkeypatch.setattr(swash_mod, "roll_d20", _d20)
    resultado = _decidir(trait, pj, enemigo, ctx, roll=5, total=15, ca=20)
    assert resultado == (True, 25, 15, False, False)
    assert vistos == [RollMode.ADVANTAGE]
    assert trait.master_duelist_usos == 0


def test_master_duelist_gasta_el_uso_aunque_vuelva_a_fallar(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(
        swash_mod,
        "roll_d20",
        lambda rng, modo=None: D20Result(value=2, rolls=[2], mode=modo or RollMode.NORMAL),
    )
    resultado = _decidir(trait, pj, enemigo, ctx, roll=5, total=15, ca=20)
    assert resultado[0] is False
    assert trait.master_duelist_usos == 0


def test_master_duelist_un_1_natural_sigue_fallando(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(
        swash_mod,
        "roll_d20",
        lambda rng, modo=None: D20Result(value=1, rolls=[1], mode=modo or RollMode.NORMAL),
    )
    resultado = _decidir(trait, pj, enemigo, ctx, roll=5, total=30, ca=10)
    assert resultado[0] is False
    assert resultado[4] is True


def test_master_duelist_la_ventaja_se_cancela_con_desventaja(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    vistos = []
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: "si")

    def _d20(rng, modo=None):
        vistos.append(modo)
        return D20Result(value=15, rolls=[15], mode=modo or RollMode.NORMAL)

    monkeypatch.setattr(swash_mod, "roll_d20", _d20)
    _decidir(trait, pj, enemigo, ctx, mode=RollMode.DISADVANTAGE)
    assert vistos == [RollMode.NORMAL]


def test_master_duelist_reset_restaura_el_uso():
    pj, trait, enemigo, ctx = _preparar()
    trait.master_duelist_usos = 0
    trait.reset()
    assert trait.master_duelist_usos == 1


def test_master_duelist_solo_actua_en_ataques_del_swashbuckler(monkeypatch):
    pj, trait, enemigo, ctx = _preparar()
    otro = pj_picaro(level=17)
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))
    assert (
        trait.decidir_master_duelist(
            otro,
            enemigo,
            _atk(),
            "melee",
            roll=5,
            total=15,
            ca=20,
            hit=False,
            mode=RollMode.NORMAL,
            ctx=ctx,
            rng=RngExplota(),
        )
        is None
    )


def test_master_duelist_va_antes_que_stroke_of_luck(monkeypatch):
    pj, trait, enemigo, ctx = _preparar(level=20)
    assert trait.master_duelist_usos == 1
    llamadas = []

    def _suerte(
        self, attacker, target, atk, rango, *, roll, total, ca, hit, ctx=None, rng=None, log=None
    ):
        llamadas.append((roll, total, hit))
        return None

    monkeypatch.setattr(rogue_features.RogueFeatures, "golpe_de_suerte", _suerte)
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: "si")
    monkeypatch.setattr(
        swash_mod,
        "roll_d20",
        lambda rng, modo=None: D20Result(value=2, rolls=[2], mode=modo or RollMode.NORMAL),
    )
    monkeypatch.setattr(
        attack_mod,
        "roll_d20",
        lambda rng, modo=None: D20Result(value=5, rolls=[5], mode=modo or RollMode.NORMAL),
    )
    attack_mod.attack_roll(pj, enemigo, _atk(), RngMax(), ctx=ctx)
    assert len(llamadas) == 1
    assert llamadas[0][0] == 2
    assert llamadas[0][2] is False
    assert trait.master_duelist_usos == 0
