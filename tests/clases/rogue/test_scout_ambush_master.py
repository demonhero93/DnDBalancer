"""Ambush Master (Scout 13): iniciativa y marca de Ventaja."""
from __future__ import annotations

from dnd_sim import Monster, apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_scout
from dnd_sim.rules.roll_modifiers import attack_modifiers

from helpers import aliado, contexto, pj_picaro


def _preparar(level=13, enemigos=2):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_scout(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=12)
               for i in range(enemigos)]
    companero = aliado("Compañero")
    ctx = contexto(pj, [pj, companero, *rivales], seed=7)
    return pj, trait, rivales, companero, ctx


def _golpear(trait, pj, objetivo, ctx, *, dano=5):
    trait.after_dealing_hit(objetivo, pj, pj.attacks[0], ctx=ctx,
                            atk=pj.attacks[0], damage=dano)


def test_ambush_master_da_ventaja_en_iniciativa_desde_nivel_13():
    _, trait, _, _, _ = _preparar(level=13)
    assert trait.ventaja_iniciativa() is True


def test_ambush_master_no_da_ventaja_en_iniciativa_antes_del_nivel_13():
    _, trait, _, _, _ = _preparar(level=12)
    assert trait.ventaja_iniciativa() is False


def test_ambush_master_marca_al_primer_objetivo_impactado_en_ronda_1():
    pj, trait, rivales, _, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    assert rivales[0].state.ambush_master is pj


def test_ambush_master_da_ventaja_a_cualquier_atacante_contra_la_marca():
    pj, trait, rivales, companero, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    mods = attack_modifiers(companero, rivales[0], companero.attacks[0],
                            ctx=ctx)
    assert "Ambush Master" in mods.advantage_sources


def test_ambush_master_no_reemplaza_la_marca_con_un_segundo_impacto():
    pj, trait, rivales, _, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    _golpear(trait, pj, rivales[1], ctx)
    assert rivales[0].state.ambush_master is pj
    assert rivales[1].state.ambush_master is None


def test_ambush_master_no_marca_fuera_de_la_ronda_1():
    pj, trait, rivales, _, ctx = _preparar()
    ctx.round = 2
    _golpear(trait, pj, rivales[0], ctx)
    assert rivales[0].state.ambush_master is None


def test_ambush_master_marca_aunque_el_golpe_no_cause_dano():
    pj, trait, rivales, _, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx, dano=0)
    assert rivales[0].state.ambush_master is pj


def test_ambush_master_expira_al_inicio_del_siguiente_turno_del_scout():
    pj, trait, rivales, companero, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    trait.on_turn_start(pj, ctx)
    assert rivales[0].state.ambush_master is None
    mods = attack_modifiers(companero, rivales[0], companero.attacks[0],
                            ctx=ctx)
    assert "Ambush Master" not in mods.advantage_sources


def test_ambush_master_no_se_reutiliza_tras_expirar():
    pj, trait, rivales, _, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    trait.on_turn_start(pj, ctx)
    _golpear(trait, pj, rivales[1], ctx)
    assert rivales[1].state.ambush_master is None


def test_ambush_master_no_da_ventaja_si_el_scout_ha_muerto():
    pj, trait, rivales, companero, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    pj.dead = True
    mods = attack_modifiers(companero, rivales[0], companero.attacks[0],
                            ctx=ctx)
    assert "Ambush Master" not in mods.advantage_sources


def test_ambush_master_reset_borra_la_marca():
    pj, trait, rivales, _, ctx = _preparar()
    _golpear(trait, pj, rivales[0], ctx)
    trait.reset()
    assert rivales[0].state.ambush_master is None
    assert trait._ambush_objetivo is None
    assert trait._ambush_usado is False


def test_ambush_master_no_marca_antes_del_nivel_13():
    pj, trait, rivales, _, ctx = _preparar(level=12)
    _golpear(trait, pj, rivales[0], ctx)
    assert rivales[0].state.ambush_master is None
