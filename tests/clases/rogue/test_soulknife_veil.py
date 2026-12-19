"""Tests de Psychic Veil (Soulknife 13)."""
from __future__ import annotations

from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.soulknife import (
    PSYCHIC_VEIL_ROUNDS, PsychicVeilAction, SoulknifeFeatures,
    apply_soulknife)
from dnd_sim.rules.conditions import Condition, apply_condition

from helpers import Monster, RngExplota, contexto, pj_picaro


def _preparar(level=13):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level, rng=RngExplota())
    trait = apply_soulknife(pj, level=level)
    rival = Monster(name="Rival", max_hp=50, ac=12)
    ctx = contexto(pj, [pj, rival], seed=1)
    return pj, trait, rival, ctx


def _accion(pj):
    return next(a for a in pj.actions if isinstance(a, PsychicVeilAction))


def test_velo_psiquico_no_existe_antes_del_nivel_13():
    pj, _trait, _rival, _ctx = _preparar(level=12)
    assert not any(isinstance(a, PsychicVeilAction) for a in pj.actions)


def test_velo_psiquico_es_accion_principal_al_nivel_13():
    pj, _trait, _rival, _ctx = _preparar()
    accion = _accion(pj)
    assert accion.action_type.name == "ACTION"


def test_velo_psiquico_no_se_ofrece_si_ya_esta_invisible():
    pj, _trait, _rival, ctx = _preparar()
    apply_condition(pj, Condition.INVISIBLE, ctx, source=pj,
                    duration_rounds=10, break_on_attack=False)
    assert not _accion(pj).can_use(ctx)


def test_velo_psiquico_usa_primero_el_uso_gratuito():
    pj, trait, _rival, ctx = _preparar()
    assert trait.veil_usos == 1
    _accion(pj).execute(ctx)
    assert trait.veil_usos == 0
    assert trait.dados_restantes == 10
    assert pj.conditions.has(Condition.INVISIBLE)
    assert trait._veil_activa


def test_velo_psiquico_sin_uso_gratuito_gasta_un_dado():
    pj, trait, _rival, ctx = _preparar()
    trait.veil_usos = 0
    _accion(pj).execute(ctx)
    assert trait.dados_restantes == 9
    assert pj.conditions.has(Condition.INVISIBLE)


def test_velo_psiquico_sin_uso_ni_dados_no_se_ofrece():
    pj, trait, _rival, ctx = _preparar()
    trait.veil_usos = 0
    trait.dados_restantes = 0
    assert not _accion(pj).can_use(ctx)


def test_velo_psiquico_dura_600_rondas_y_es_dato_sin_efecto_en_combate():
    pj, _trait, _rival, ctx = _preparar()
    _accion(pj).execute(ctx)
    instancia = next(i for i in pj.conditions.instances
                     if i.condition is Condition.INVISIBLE)
    assert instancia.remaining_rounds == PSYCHIC_VEIL_ROUNDS == 600


def test_velo_psiquico_termina_al_infligir_dano():
    pj, trait, rival, ctx = _preparar()
    _accion(pj).execute(ctx)
    trait.after_dealing_hit(rival, pj, pj.attacks[0], ctx=ctx, damage=5)
    assert not pj.conditions.has(Condition.INVISIBLE)
    assert not trait._veil_activa


def test_velo_psiquico_no_quita_la_invisibilidad_de_esconderse():
    pj, trait, rival, ctx = _preparar()
    apply_condition(pj, Condition.INVISIBLE, ctx, source=pj,
                    duration_rounds=None, break_on_attack=False)
    trait.after_dealing_hit(rival, pj, pj.attacks[0], ctx=ctx, damage=5)
    assert pj.conditions.has(Condition.INVISIBLE)


def test_velo_psiquico_reset_restaura_uso_y_estado():
    pj, trait, _rival, ctx = _preparar()
    _accion(pj).execute(ctx)
    trait.reset()
    assert trait.veil_usos == 1
    assert not trait._veil_activa


def test_apply_class_soulknife_anade_velo_psiquico():
    pj = pj_picaro(level=13)
    apply_rogue(pj, level=13, rng=RngExplota())
    apply_class(pj, "rogue", "soulknife", level=13)
    assert any(isinstance(a, PsychicVeilAction) for a in pj.actions)
    assert any(isinstance(t, SoulknifeFeatures) for t in pj.traits)
