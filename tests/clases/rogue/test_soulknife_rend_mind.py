"""Tests de Rend Mind (Soulknife 17)."""
from __future__ import annotations

import pytest

from dnd_sim import Condition, Monster
from dnd_sim.model.attack import Attack
from dnd_sim.rules.classes.rogue import apply_rogue
import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.soulknife as soul_mod
from dnd_sim.rules.classes.rogue.subclasses.soulknife import (
    apply_soulknife, hoja_psiquica)

from helpers import RngExplota, contexto, pj_picaro, stub_salvacion


def _preparar(level=17):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_soulknife(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    ctx.sneak_en_este_ataque = True
    return pj, trait, objetivo, ctx


def _golpe(trait, pj, objetivo, ctx, *, atk=None, damage=10):
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx,
                            atk=atk or hoja_psiquica(), damage=damage)


def _instancia(objetivo):
    return next(i for i in objetivo.conditions.instances
                if i.condition is Condition.STUNNED)


def _opciones(monkeypatch, elegida):
    vistas = []

    def _pick(rng, opciones):
        vistas.append(tuple(opciones))
        return elegida

    monkeypatch.setattr(soul_mod, "pick", _pick)
    return vistas


def test_rend_mind_gasta_el_uso_gratuito_y_aturde(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    trait.dados_restantes = 0
    vistas = _opciones(monkeypatch, "gratis")
    monkeypatch.setattr(soul_mod, "saving_throw", stub_salvacion(False))

    _golpe(trait, pj, objetivo, ctx)

    assert vistas == [("no", "gratis")]
    assert trait.rend_usos == 0
    assert objetivo.conditions.has(Condition.STUNNED)
    inst = _instancia(objetivo)
    assert inst.remaining_rounds == 10
    assert inst.repeat_save is not None
    assert inst.repeat_save.ability == "wis"
    assert inst.repeat_save.dc == 16


def test_rend_mind_gasta_tres_dados_si_no_queda_uso(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    trait.rend_usos = 0
    trait.dados_restantes = 6
    vistas = _opciones(monkeypatch, "dados")
    monkeypatch.setattr(soul_mod, "saving_throw", stub_salvacion(False))

    _golpe(trait, pj, objetivo, ctx)

    assert vistas == [("no", "dados")]
    assert trait.dados_restantes == 3
    assert objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_ofrece_las_tres_opciones_con_ambos_recursos(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    trait.dados_restantes = 6
    vistas = _opciones(monkeypatch, "no")
    monkeypatch.setattr(soul_mod, "saving_throw", stub_salvacion(False))

    _golpe(trait, pj, objetivo, ctx)

    assert vistas == [("no", "gratis", "dados")]
    assert trait.rend_usos == 1
    assert trait.dados_restantes == 6
    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_no_se_ofrece_sin_recursos(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    trait.rend_usos = 0
    trait.dados_restantes = 2
    monkeypatch.setattr(soul_mod, "pick", lambda *a: pytest.fail("RNG"))
    monkeypatch.setattr(soul_mod, "saving_throw", stub_salvacion(False))

    _golpe(trait, pj, objetivo, ctx)

    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_solo_con_la_hoja_psiquica(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    daga = Attack("Daga", "1d4", ability="dex")
    monkeypatch.setattr(soul_mod, "pick", lambda *a: pytest.fail("RNG"))

    _golpe(trait, pj, objetivo, ctx, atk=daga)

    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_solo_si_este_ataque_aplico_sneak(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    ctx.sneak_en_este_ataque = False
    monkeypatch.setattr(soul_mod, "pick", lambda *a: pytest.fail("RNG"))

    _golpe(trait, pj, objetivo, ctx)

    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_no_actua_antes_del_nivel_17(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=16)
    trait.rend_usos = 1
    trait.dados_restantes = 10
    monkeypatch.setattr(soul_mod, "pick", lambda *a: pytest.fail("RNG"))

    _golpe(trait, pj, objetivo, ctx)

    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_no_actua_si_el_objetivo_ha_caido(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    objetivo.dead = True
    monkeypatch.setattr(soul_mod, "pick", lambda *a: pytest.fail("RNG"))

    _golpe(trait, pj, objetivo, ctx)

    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_gasta_el_recurso_aunque_la_salvacion_lo_evite(
        monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    _opciones(monkeypatch, "gratis")
    monkeypatch.setattr(soul_mod, "saving_throw", stub_salvacion(True))

    _golpe(trait, pj, objetivo, ctx)

    assert trait.rend_usos == 0
    assert not objetivo.conditions.has(Condition.STUNNED)


def test_rend_mind_respeta_la_salvacion_de_sabiduria_y_su_cd(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    llamadas = []
    _opciones(monkeypatch, "gratis")
    monkeypatch.setattr(soul_mod, "saving_throw",
                        stub_salvacion(False, llamadas))

    _golpe(trait, pj, objetivo, ctx)

    assert llamadas == [("wis", 8 + pj.abilities.mod("dex")
                         + pj.proficiency)]


def test_rend_mind_se_resuelve_despues_de_cunning_strike(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    rogue = next(t for t in pj.traits
                 if isinstance(t, rogue_features.RogueFeatures))
    rogue._cunning_pendiente = ("trip",)
    ctx.ataque_con_ventaja = True
    monkeypatch.setattr(rogue_features, "pick", lambda rng, opciones: "trip")
    monkeypatch.setattr(rogue_features, "saving_throw",
                        stub_salvacion(False))
    _opciones(monkeypatch, "gratis")
    monkeypatch.setattr(soul_mod, "saving_throw", stub_salvacion(False))

    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    _golpe(trait, pj, objetivo, ctx)

    assert objetivo.conditions.has(Condition.PRONE)
    assert objetivo.conditions.has(Condition.STUNNED)
    textos = list(ctx.log)
    idx_trip = next(i for i, t in enumerate(textos) if "Derribado" in t)
    idx_rend = next(i for i, t in enumerate(textos) if "Rend Mind" in t)
    assert idx_trip < idx_rend


def test_rend_mind_sin_rng_no_consume(monkeypatch):
    pj, trait, objetivo, ctx = _preparar()
    ctx.rng = None
    monkeypatch.setattr(soul_mod, "pick", lambda *a: pytest.fail("RNG"))

    _golpe(trait, pj, objetivo, ctx)

    assert not objetivo.conditions.has(Condition.STUNNED)


def test_los_hooks_ordenan_cunning_strike_antes_que_rend_mind():
    pj, _, _, _ = _preparar()
    from dnd_sim.rules.traits import hooks

    orden = [type(t).__name__
             for t in hooks(pj.traits, "after_dealing_hit")]
    assert orden == ["RogueFeatures", "SoulknifeFeatures"]
