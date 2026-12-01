"""Misdirection (13): redirigir el ataque a quien da cobertura."""
from __future__ import annotations

import random

import pytest

from dnd_sim import Attack, D20Result, Monster, RollMode, apply_rogue
from dnd_sim.engine.combat.attack import attack_roll
from dnd_sim.rules.classes.rogue.subclasses import (
    MastermindFeatures,
    apply_assassin,
    apply_inquisitive,
    apply_mastermind,
)
from dnd_sim.rules.saves import saving_throw

import dnd_sim.rules.classes.rogue.subclasses.mastermind as mm_mod
import dnd_sim.rules.saves as saves_mod

from helpers import RngExplota, abilities, aliado, contexto, pj_picaro


def _explota(*args, **kwargs):
    raise AssertionError("Misdirection no debería consumir RNG")


def _d20_fijo(monkeypatch, valor=15):
    monkeypatch.setattr(
        "dnd_sim.engine.combat.attack.roll_d20",
        lambda rng, mode=None: D20Result(
            value=valor, rolls=[valor], mode=mode or RollMode.NORMAL),
    )


def _monstruo(nombre="Atacante", bonus=0):
    return Monster(
        name=nombre, max_hp=100, ac=10, abilities=abilities("fisico"),
        attacks=[Attack("Espada", "1d8", ability="str",
                        attack_bonus=bonus, damage_bonus=0)],
    )


def _preparar(level=13, *, candidatos=1):
    maestro = pj_picaro(level=level)
    apply_rogue(maestro, level=level)
    trait = apply_mastermind(maestro, level=level)
    atacante = _monstruo()
    escudos = [aliado(f"Escudo{i}", ac=18) for i in range(candidatos)]
    ctx = contexto(actor=maestro,
                   combatants=[maestro, atacante, *escudos], seed=7)
    return maestro, trait, atacante, escudos, ctx


def test_sin_candidatos_no_hay_rng_ni_redireccion(monkeypatch):
    maestro, _trait, atacante, _escudos, ctx = _preparar(candidatos=0)
    monkeypatch.setattr(mm_mod, "pick", _explota)
    _d20_fijo(monkeypatch)

    attack_roll(atacante, maestro, atacante.attacks[0], ctx.rng, ctx=ctx)

    assert maestro.state.reaction_used is False


def test_con_candidatos_el_pick_incluye_sin_cobertura(monkeypatch):
    maestro, _trait, atacante, escudos, ctx = _preparar(candidatos=2)
    vistos = []

    def _pick(rng, opciones):
        vistos.append(list(opciones))
        return "sin cobertura"

    monkeypatch.setattr(mm_mod, "pick", _pick)
    _d20_fijo(monkeypatch)

    attack_roll(atacante, maestro, atacante.attacks[0], ctx.rng, ctx=ctx)

    assert vistos == [["sin cobertura", *escudos]]
    assert maestro.state.reaction_used is False


def test_redirigir_cambia_el_objetivo_y_recalcula_la_ca(monkeypatch):
    maestro, trait, atacante, escudos, ctx = _preparar(candidatos=1)
    escudo = escudos[0]
    maestro.ac = 20   # el ataque original fallaría
    escudo.ac = 10    # el redirigido impacta al escudo
    _d20_fijo(monkeypatch, valor=15)
    opciones = iter([escudo, "si"])
    monkeypatch.setattr(mm_mod, "pick", lambda rng, seq: next(opciones))

    vida_maestro = maestro.hp
    attack_roll(atacante, maestro, atacante.attacks[0], ctx.rng, ctx=ctx)

    assert maestro.hp == vida_maestro
    assert escudo.hp < escudo.max_hp
    assert maestro.state.reaction_used is True
    assert trait.misdirection
    assert any("Misdirection" in linea for linea in ctx.log)


def test_sin_reaccion_no_se_ofrece(monkeypatch):
    maestro, _trait, atacante, _escudos, ctx = _preparar(candidatos=2)
    maestro.state.reaction_used = True
    monkeypatch.setattr(mm_mod, "pick", _explota)
    _d20_fijo(monkeypatch)

    attack_roll(atacante, maestro, atacante.attacks[0], ctx.rng, ctx=ctx)


def test_un_ataque_no_se_encadena_aunque_el_nuevo_objetivo_sea_mastermind(
        monkeypatch):
    maestro, _trait, atacante, escudos, ctx = _preparar(candidatos=1)
    escudo = escudos[0]
    apply_rogue(escudo, level=13)
    rasgo_escudo = apply_mastermind(escudo, level=13)
    maestro.ac = 20
    escudo.ac = 10
    _d20_fijo(monkeypatch, valor=15)
    opciones = iter([escudo, "si"])

    def _pick(rng, seq):
        try:
            return next(opciones)
        except StopIteration:
            raise AssertionError("el ataque se redirigió dos veces")

    monkeypatch.setattr(mm_mod, "pick", _pick)

    attack_roll(atacante, maestro, atacante.attacks[0], ctx.rng, ctx=ctx)

    assert escudo.hp < escudo.max_hp
    assert rasgo_escudo.owner.state.reaction_used is False


def test_misdirection_no_se_aplica_a_salvaciones(monkeypatch):
    maestro, _trait, _atacante, _escudos, ctx = _preparar(candidatos=2)
    monkeypatch.setattr(mm_mod, "pick", _explota)
    monkeypatch.setattr(
        saves_mod, "roll_d20",
        lambda rng, mode=None: D20Result(
            value=15, rolls=[15], mode=mode or RollMode.NORMAL),
    )

    resultado = saving_throw(maestro, "dex", 10, random.Random(1), ctx=ctx)

    assert resultado.success
    assert maestro.state.reaction_used is False


@pytest.mark.parametrize("subclase", [None, "assassin", "inquisitive"])
def test_picaro_base_y_subclases_ya_hechas_no_redirigen(monkeypatch, subclase):
    objetivo = pj_picaro(level=5)
    apply_rogue(objetivo, level=5)
    if subclase == "assassin":
        apply_assassin(objetivo, level=5)
    elif subclase == "inquisitive":
        apply_inquisitive(objetivo, level=5)
    atacante = _monstruo()
    escudo = aliado("Escudo", ac=10)
    ctx = contexto(actor=objetivo,
                   combatants=[objetivo, atacante, escudo], seed=7)
    monkeypatch.setattr(mm_mod, "pick", _explota)
    _d20_fijo(monkeypatch, valor=1)

    attack_roll(atacante, objetivo, atacante.attacks[0], ctx.rng, ctx=ctx)

    assert not any(isinstance(t, MastermindFeatures) for t in objetivo.traits)
    assert objetivo.state.reaction_used is False
