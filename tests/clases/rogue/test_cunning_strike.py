"""Cunning Strike e Improved Cunning Strike: Poison y Trip."""
from __future__ import annotations

from dnd_sim import Condition, Monster
from dnd_sim.rules.classes.rogue import apply_rogue
import dnd_sim.rules.classes.rogue.features as rogue_features
from dnd_sim.core.classes import ROGUE_CUNNING_STRIKES

from helpers import RngExplota, RngMax, contexto, pj_picaro, stub_salvacion


def _preparar(level=5, *, kit=False, size="medium"):
    pj = pj_picaro(level=level)
    trait = apply_rogue(pj, poisoner_kit=kit)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10, size=size)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    ctx.ataque_con_ventaja = True
    return pj, trait, objetivo, ctx


def _elegir(monkeypatch, eleccion):
    monkeypatch.setattr(rogue_features, "pick", lambda *a: eleccion)


def test_cunning_strike_no_existe_antes_del_nivel_5():
    pj, trait, objetivo, _ = _preparar(level=4, kit=True)
    assert trait._elegir_cunning_strike(objetivo, RngExplota()) == ()


def test_poison_solo_se_ofrece_con_kit_de_envenenador(monkeypatch):
    pj, trait, objetivo, _ = _preparar(level=5, kit=False)
    vistos = []

    def _pick(rng, opciones):
        vistos.append(opciones)
        return opciones[0]

    monkeypatch.setattr(rogue_features, "pick", _pick)
    trait._elegir_cunning_strike(objetivo, object())
    assert all("poison" not in opcion for opcion in vistos[0])
    pj2, trait2, objetivo2, _ = _preparar(level=5, kit=True)
    monkeypatch.setattr(rogue_features, "pick",
                        lambda rng, opciones: opciones[-1])
    assert trait2._elegir_cunning_strike(objetivo2, object()) == ("trip",)


def test_trip_no_se_ofrece_contra_objetivos_mayores_que_large():
    pj, trait, _, _ = _preparar(level=5)
    enorme = Monster(name="Enorme", max_hp=500, ac=10, size="huge")
    assert trait._elegir_cunning_strike(enorme, RngExplota()) == ()


def test_los_dados_pagados_se_restan_antes_de_tirar(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=5, kit=True)
    _elegir(monkeypatch, ("poison",))
    dano = trait.extra_attack_damage(
        pj, objetivo, None, crit=False, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0])
    # Nivel 5 = 3d6; Poison cuesta 1d6 -> quedan 2d6 = 12 con RngMax.
    assert dano == 12
    assert trait._cunning_pendiente == ("poison",)


def test_improved_cunning_strike_permite_dos_efectos(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=11, kit=True)
    _elegir(monkeypatch, ("poison", "trip"))
    dano = trait.extra_attack_damage(
        pj, objetivo, None, crit=False, ctx=ctx, rng=RngMax(),
        atk=pj.attacks[0])
    # Nivel 11 = 6d6; Poison + Trip cuestan 2d6 -> 4d6 = 24.
    assert dano == 24
    assert trait._cunning_pendiente == ("poison", "trip")


def test_improved_cunning_strike_no_ofrece_dos_antes_del_nivel_11(
        monkeypatch):
    pj, trait, objetivo, _ = _preparar(level=5, kit=True)
    vistos = []

    def _pick(rng, opciones):
        vistos.append(opciones)
        return opciones[-1]

    monkeypatch.setattr(rogue_features, "pick", _pick)
    trait._elegir_cunning_strike(objetivo, object())
    assert all(len(opcion) <= 1 for opcion in vistos[0])


def test_poison_aplica_envenenado_si_falla_la_salvacion(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=5, kit=True)
    trait._cunning_pendiente = ("poison",)
    monkeypatch.setattr(rogue_features, "saving_throw",
                        stub_salvacion(False))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert objetivo.conditions.has(Condition.POISONED)
    instancia = next(i for i in objetivo.conditions.instances
                     if i.condition is Condition.POISONED)
    assert instancia.remaining_rounds == 10
    assert instancia.repeat_save is not None
    assert instancia.repeat_save.ability == "con"


def test_poison_no_aplica_si_supera_la_salvacion(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=5, kit=True)
    trait._cunning_pendiente = ("poison",)
    monkeypatch.setattr(rogue_features, "saving_throw",
                        stub_salvacion(True))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert not objetivo.conditions.has(Condition.POISONED)


def test_trip_derriba_si_falla_la_salvacion_de_destreza(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=5)
    trait._cunning_pendiente = ("trip",)
    llamadas = []
    monkeypatch.setattr(
        rogue_features, "saving_throw",
        lambda target, ability, dc, rng, **k: (
            llamadas.append(ability) or stub_salvacion(False)(
                target, ability, dc, rng, **k)))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert llamadas == ["dex"]
    assert objetivo.conditions.has(Condition.PRONE)


def test_cunning_strike_no_se_aplica_sin_dano_o_con_objetivo_caido(
        monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=5, kit=True)
    trait._cunning_pendiente = ("poison",)
    monkeypatch.setattr(rogue_features, "saving_throw",
                        stub_salvacion(False))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=0)
    assert not objetivo.conditions.has(Condition.POISONED)

    trait._cunning_pendiente = ("poison",)
    objetivo.hp = 0
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert not objetivo.conditions.has(Condition.POISONED)


def test_cunning_strike_sin_efecto_no_aplica_nada(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=5, kit=True)
    trait._cunning_pendiente = ()
    monkeypatch.setattr(rogue_features, "saving_throw",
                        stub_salvacion(False))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert not objetivo.conditions.has(Condition.POISONED)
    assert not objetivo.conditions.has(Condition.PRONE)


def test_coste_de_los_efectos_de_cunning_strike():
    assert ROGUE_CUNNING_STRIKES["poison"] == 1
    assert ROGUE_CUNNING_STRIKES["trip"] == 1
