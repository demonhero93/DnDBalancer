"""Sneak Attack del Pícaro: condiciones, dados, crítico y una vez por turno."""
from __future__ import annotations

import random
from types import SimpleNamespace

from dnd_sim import AttackRange, Condition, Monster, apply_condition
from dnd_sim.engine.combat.attack import attack_roll
from dnd_sim.rules.classes.rogue import apply_rogue
import dnd_sim.rules.classes.rogue.features as rogue_features

from helpers import (RngExplota, RngMax, aliado, aliado_monstruo,
                     contexto, pj, pj_picaro)


def _ctx(pj_actor, objetivos, *, ventaja=False, desventaja=False,
         seed=0):
    ctx = contexto(pj_actor, objetivos, seed=seed, simple=True)
    ctx.ataque_con_ventaja = ventaja
    ctx.ataque_con_desventaja = desventaja
    return ctx


def _golpe(trait, actor, objetivo, ctx, *, crit=False, atk=None,
           rango=AttackRange.MELEE, rng=None):
    return trait.extra_attack_damage(
        actor, objetivo, rango, crit=crit, ctx=ctx,
        rng=rng if rng is not None else random.Random(0),
        atk=atk if atk is not None else actor.attacks[0])


def test_sneak_attack_anade_dados_con_ventaja():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    dano = _golpe(trait, pj_picaro_, objetivo, ctx)
    assert dano >= 3  # 3d6 en nivel 5
    assert trait.sneak_used_this_turn is True


def test_sneak_attack_no_aplica_sin_ventaja_ni_aliados():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo])
    assert _golpe(trait, pj_picaro_, objetivo, ctx,
                  rng=RngExplota()) == 0
    assert trait.sneak_used_this_turn is False


def test_sneak_attack_aplica_con_aliado_capaz(monkeypatch):
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo, aliado()])
    monkeypatch.setattr(rogue_features, "_condicion_posicional",
                        lambda *a: True)
    assert _golpe(trait, pj_picaro_, objetivo, ctx) >= 3


def test_sneak_attack_no_aplica_con_desventaja():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo, aliado()],
               desventaja=True)
    assert _golpe(trait, pj_picaro_, objetivo, ctx,
                  rng=RngExplota()) == 0


def test_sneak_attack_solo_una_vez_por_turno():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    assert _golpe(trait, pj_picaro_, objetivo, ctx) >= 3
    assert _golpe(trait, pj_picaro_, objetivo, ctx,
                  rng=RngExplota()) == 0


def test_sneak_attack_se_reinicia_al_empezar_cualquier_turno():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    _golpe(trait, pj_picaro_, objetivo, ctx)
    trait.on_any_turn_start(objetivo, ctx)
    assert _golpe(trait, pj_picaro_, objetivo, ctx) >= 3


def test_sneak_attack_duplica_dados_en_critico():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = Monster(name="Enorme", max_hp=500, ac=10, size="huge")
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    normal = _golpe(trait, pj_picaro_, objetivo, ctx, rng=RngMax())
    trait.sneak_used_this_turn = False
    critico = _golpe(trait, pj_picaro_, objetivo, ctx, crit=True,
                     rng=RngMax())
    assert normal == 18 and critico == 36


def test_sneak_attack_requiere_arma_finesse_o_a_distancia():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    arma_fuerza = pj("thor").attacks[0]  # Hacha, sin finesse
    assert _golpe(trait, pj_picaro_, objetivo, ctx, atk=arma_fuerza,
                  rng=RngExplota()) == 0

    trait.sneak_used_this_turn = False
    arco = pj("legolas").attacks[0]
    assert _golpe(trait, pj_picaro_, objetivo, ctx, atk=arco,
                  rango=AttackRange.RANGED) >= 3


def test_sneak_attack_no_aplica_a_hechizos():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    hechizo = SimpleNamespace(name="Rayo", properties=set(),
                              spell_attack=True)
    assert _golpe(trait, pj_picaro_, objetivo, ctx, atk=hechizo,
                  rng=RngExplota()) == 0


def test_sneak_attack_se_integra_en_el_ataque_real():
    pj_picaro_ = pj_picaro(level=5)
    apply_rogue(pj_picaro_)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj_picaro_, [pj_picaro_, objetivo], seed=1,
                   verbose=True)
    apply_condition(pj_picaro_, Condition.INVISIBLE, ctx,
                    duration_rounds=5)
    rng = random.Random(1)
    attack_roll(pj_picaro_, objetivo, pj_picaro_.attacks[0], rng,
                ctx.log, ctx=ctx)
    assert any("Pícaro" in linea and "daño extra" in linea
               for linea in ctx.log)


def test_sneak_attack_usa_el_modo_neto_de_la_tirada():
    pj_picaro_ = pj_picaro(level=5)
    trait = apply_rogue(pj_picaro_)
    objetivo = aliado_monstruo()
    ctx = _ctx(pj_picaro_, [pj_picaro_, objetivo], ventaja=True)
    # Ambos modos se cancelan: ataque normal, sin Ventaja neta.
    ctx.ataque_con_desventaja = True
    assert _golpe(trait, pj_picaro_, objetivo, ctx,
                  rng=RngExplota()) == 0
