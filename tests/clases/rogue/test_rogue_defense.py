"""Defensas del Pícaro: Uncanny Dodge, Evasion y Elusive."""
from __future__ import annotations

from dnd_sim import Condition, Monster, SaveDamage, apply_condition, apply_save_damage
from dnd_sim.rules.classes.rogue import apply_rogue
import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.saves as saves_mod
from dnd_sim.rules.roll_modifiers import attack_modifiers

from helpers import contexto, parchear_salvacion, pj_picaro


def _enemigo() -> Monster:
    return Monster(name="Enemigo", max_hp=500, ac=10)


# --- Uncanny Dodge ---------------------------------------------------------

def test_uncanny_dodge_reduce_el_dano_a_la_mitad(monkeypatch):
    pj = pj_picaro(level=5)
    trait = apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=0)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    assert trait.reducir_dano_recibido(enemigo, None, 21, ctx=ctx,
                                       rng=ctx.rng) == 10
    assert pj.state.reaction_used is True


def test_uncanny_dodge_puede_decir_no_y_no_gasta_reaccion(monkeypatch):
    pj = pj_picaro(level=5)
    trait = apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=0)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "no")
    assert trait.reducir_dano_recibido(enemigo, None, 21, ctx=ctx,
                                       rng=ctx.rng) == 21
    assert pj.state.reaction_used is False


def test_uncanny_dodge_no_aplica_sin_reaccion_ni_antes_del_nivel_5():
    pj = pj_picaro(level=5)
    trait = apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=0)
    pj.state.reaction_used = True
    assert trait.reducir_dano_recibido(enemigo, None, 21, ctx=ctx,
                                       rng=ctx.rng) == 21

    pj4 = pj_picaro(level=4)
    trait4 = apply_rogue(pj4)
    assert trait4.reducir_dano_recibido(enemigo, None, 21, ctx=ctx,
                                        rng=ctx.rng) == 21


def test_uncanny_dodge_no_aplica_si_no_ve_al_atacante(monkeypatch):
    pj = pj_picaro(level=5)
    trait = apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(pj, [pj, enemigo], seed=0)
    apply_condition(enemigo, Condition.INVISIBLE, ctx, source=enemigo)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    assert trait.reducir_dano_recibido(enemigo, None, 21, ctx=ctx,
                                       rng=ctx.rng) == 21


# --- Evasion ---------------------------------------------------------------

def _efecto(ability="dex", on_success="half") -> SaveDamage:
    return SaveDamage(ability=ability, dc=15, damage="4d6",
                      damage_type="fire", on_success=on_success)


def test_evasion_exito_anula_el_dano(monkeypatch):
    pj = pj_picaro(level=7)
    apply_rogue(pj)
    ctx = contexto(pj, [pj], seed=0)
    parchear_salvacion(monkeypatch, saves_mod, pasa=True)
    resultado = apply_save_damage(_enemigo(), pj, _efecto(), 20, ctx)
    assert resultado.final_damage == 0


def test_evasion_fallo_deja_la_mitad_del_dano(monkeypatch):
    pj = pj_picaro(level=7)
    apply_rogue(pj)
    ctx = contexto(pj, [pj], seed=0)
    parchear_salvacion(monkeypatch, saves_mod, pasa=False)
    resultado = apply_save_damage(_enemigo(), pj, _efecto(), 21, ctx)
    assert resultado.final_damage == 10


def test_evasion_no_aplica_sin_el_rasgo(monkeypatch):
    objetivo = pj_picaro(level=7)  # sin apply_rogue
    ctx = contexto(objetivo, [objetivo], seed=0)
    parchear_salvacion(monkeypatch, saves_mod, pasa=False)
    resultado = apply_save_damage(_enemigo(), objetivo, _efecto(), 20, ctx)
    assert resultado.final_damage == 20


def test_evasion_no_aplica_incapacitado(monkeypatch):
    pj = pj_picaro(level=7)
    apply_rogue(pj)
    ctx = contexto(pj, [pj], seed=0)
    apply_condition(pj, Condition.INCAPACITATED, ctx, source=_enemigo())
    parchear_salvacion(monkeypatch, saves_mod, pasa=True)
    resultado = apply_save_damage(_enemigo(), pj, _efecto(), 20, ctx)
    assert resultado.final_damage == 10


def test_evasion_solo_para_destreza_y_mitad(monkeypatch):
    pj = pj_picaro(level=7)
    apply_rogue(pj)
    ctx = contexto(pj, [pj], seed=0)
    parchear_salvacion(monkeypatch, saves_mod, pasa=True)
    resultado = apply_save_damage(
        _enemigo(), pj, _efecto(ability="con"), 20, ctx)
    assert resultado.final_damage == 10


# --- Elusive ---------------------------------------------------------------

def test_elusive_descarta_la_ventaja_contra_el_picaro():
    pj = pj_picaro(level=18)
    apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(enemigo, [enemigo, pj], seed=0)
    apply_condition(enemigo, Condition.INVISIBLE, ctx, source=enemigo)
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert mods.advantage_sources == []


def test_elusive_no_aplica_antes_del_nivel_18():
    pj = pj_picaro(level=17)
    apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(enemigo, [enemigo, pj], seed=0)
    apply_condition(enemigo, Condition.INVISIBLE, ctx, source=enemigo)
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert mods.advantage_sources


def test_elusive_no_aplica_incapacitado():
    pj = pj_picaro(level=18)
    apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(enemigo, [enemigo, pj], seed=0)
    apply_condition(enemigo, Condition.INVISIBLE, ctx, source=enemigo)
    apply_condition(pj, Condition.INCAPACITATED, ctx, source=enemigo)
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert mods.advantage_sources


def test_elusive_mantiene_la_desventaja():
    pj = pj_picaro(level=18)
    apply_rogue(pj)
    enemigo = _enemigo()
    ctx = contexto(enemigo, [enemigo, pj], seed=0)
    apply_condition(enemigo, Condition.POISONED, ctx, source=pj)
    apply_condition(pj, Condition.INVISIBLE, ctx, source=pj)
    mods = attack_modifiers(enemigo, pj, pj.attacks[0], ctx=ctx,
                            rng=ctx.rng)
    assert mods.advantage_sources == []
    assert mods.disadvantage_sources
    assert mods.mode.name == "DISADVANTAGE"
