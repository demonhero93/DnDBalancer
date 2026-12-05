"""Tests de Supreme Sneak (Thief 9): opción Stealth Attack."""
from __future__ import annotations

import pytest

from dnd_sim import Condition, Monster
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import swashbuckler
from dnd_sim.rules.classes.rogue.subclasses.thief import (ThiefFeatures,
                                                           apply_thief)
from dnd_sim.rules.conditions import apply_condition
import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.thief as thief_mod

from helpers import RngExplota, RngMax, contexto, pj_picaro, stub_salvacion


def _preparar(level=9, *, escondido=True, origen="hide"):
    pj = pj_picaro(level=level)
    rogue = apply_rogue(pj, level=level)
    thief = apply_thief(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    ctx.ataque_con_ventaja = True
    instancia = None
    if escondido:
        instancia = apply_condition(
            pj, Condition.INVISIBLE, ctx, source=pj, break_on_attack=False)
        if origen is not None:
            instancia.origen = origen
    return pj, rogue, thief, objetivo, ctx, instancia


def _capturar(monkeypatch):
    vistas = []

    def _pick(rng, opciones):
        vistas.append(tuple(opciones))
        return ()

    monkeypatch.setattr(rogue_features, "pick", _pick)
    return vistas


def _opciones(vistas):
    return [opcion for entrada in vistas for opcion in entrada]


def _contiene(vistas, nombre):
    return any(nombre in opcion for opcion in _opciones(vistas))


def test_sin_picaro_de_nivel_5_no_hay_cunning_strike():
    pj = pj_picaro(level=4)
    rogue = apply_rogue(pj, level=4)
    apply_thief(pj, level=4)
    objetivo = Monster(name="Enemigo", max_hp=50, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    assert rogue._elegir_cunning_strike(objetivo, RngExplota(), ctx) == ()


def test_stealth_no_se_ofrece_sin_esconderse(monkeypatch):
    _, rogue, _, objetivo, ctx, _ = _preparar(escondido=False)
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _opciones(vistas) and not _contiene(vistas, "stealth")


def test_stealth_no_se_ofrece_antes_del_nivel_9(monkeypatch):
    _, rogue, _, objetivo, ctx, _ = _preparar(level=8)
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _opciones(vistas) and not _contiene(vistas, "stealth")


def test_stealth_no_se_ofrece_si_la_invisibilidad_no_viene_de_esconderse(
        monkeypatch):
    _, rogue, _, objetivo, ctx, _ = _preparar(origen=None)
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _opciones(vistas) and not _contiene(vistas, "stealth")


def test_stealth_se_ofrece_escondido_y_con_supreme_sneak(monkeypatch):
    _, rogue, _, objetivo, ctx, _ = _preparar()
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _contiene(vistas, "stealth")


def test_stealth_cuesta_un_dado_de_sneak_attack(monkeypatch):
    pj, rogue, _, objetivo, ctx, _ = _preparar()
    monkeypatch.setattr(
        rogue_features, "pick", lambda rng, opciones: ("stealth",))
    dano = rogue.extra_attack_damage(
        pj, objetivo, None, crit=False, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0])
    # Nivel 9: 5d6 menos 1d6 pagado por Stealth Attack = 4d6.
    assert dano == 24
    assert rogue._cunning_pendiente == ("stealth",)


def test_stealth_se_combina_con_otro_efecto_al_nivel_11(monkeypatch):
    _, rogue, _, objetivo, ctx, _ = _preparar(level=11)
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert any(len(opcion) == 2 and "stealth" in opcion
               for opcion in _opciones(vistas))


def test_con_cobertura_conserva_la_misma_instancia(monkeypatch):
    pj, rogue, _, objetivo, ctx, instancia = _preparar()
    monkeypatch.setattr(
        thief_mod, "pick", lambda rng, opciones: "con cobertura")
    rogue._cunning_pendiente = ("stealth",)
    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert instancia in pj.conditions.instances
    assert instancia.remaining_rounds is None


def test_sin_cobertura_retira_la_invisibilidad(monkeypatch):
    pj, rogue, _, objetivo, ctx, instancia = _preparar()
    monkeypatch.setattr(
        thief_mod, "pick", lambda rng, opciones: "sin cobertura")
    rogue._cunning_pendiente = ("stealth",)
    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert instancia not in pj.conditions.instances


def test_stealth_se_resuelve_aunque_el_objetivo_muera(monkeypatch):
    pj, rogue, _, objetivo, ctx, instancia = _preparar()
    objetivo.hp = 0
    objetivo.dead = True
    monkeypatch.setattr(
        thief_mod, "pick", lambda rng, opciones: "sin cobertura")
    rogue._cunning_pendiente = ("stealth",)
    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert instancia not in pj.conditions.instances


def test_cobertura_solo_se_tira_si_se_eligio_stealth(monkeypatch):
    pj, rogue, _, objetivo, ctx, _ = _preparar()
    rogue._cunning_pendiente = ("poison",)
    monkeypatch.setattr(
        thief_mod, "pick", lambda *a: pytest.fail("no debe tirar cobertura"))
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(True))
    rogue.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)


def test_la_invisibilidad_de_psychic_veil_no_cuenta_como_esconderse(
        monkeypatch):
    pj, rogue, _, objetivo, ctx, instancia = _preparar(origen="psychic_veil")
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _opciones(vistas) and not _contiene(vistas, "stealth")
    assert instancia in pj.conditions.instances


def test_picaro_base_no_ve_la_opcion_stealth(monkeypatch):
    pj = pj_picaro(level=9)
    rogue = apply_rogue(pj, level=9)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    instancia = apply_condition(
        pj, Condition.INVISIBLE, ctx, source=pj, break_on_attack=False)
    instancia.origen = "hide"
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _opciones(vistas) and not _contiene(vistas, "stealth")


def test_otra_subclase_no_ve_la_opcion_stealth(monkeypatch):
    pj = pj_picaro(level=9)
    rogue = apply_rogue(pj, level=9)
    swashbuckler.apply_swashbuckler(pj, level=9)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    instancia = apply_condition(
        pj, Condition.INVISIBLE, ctx, source=pj, break_on_attack=False)
    instancia.origen = "hide"
    vistas = _capturar(monkeypatch)
    rogue._elegir_cunning_strike(objetivo, RngMax(), ctx)
    assert _opciones(vistas) and not _contiene(vistas, "stealth")
