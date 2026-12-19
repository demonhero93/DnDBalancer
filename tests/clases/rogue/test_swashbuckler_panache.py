"""Tests de Panache (Swashbuckler 9)."""
from __future__ import annotations

from types import SimpleNamespace

import pytest

from dnd_sim import Condition, Monster
from dnd_sim.model.attack import Attack
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.swashbuckler import (
    PanacheAction, apply_swashbuckler)
from dnd_sim.rules.conditions import apply_condition
from dnd_sim.rules.damage import inflict_damage
from dnd_sim.rules.roll_modifiers import (attack_modifiers, romper_panache,
                                           save_modifiers)
import dnd_sim.rules.classes.rogue.subclasses.swashbuckler as swash_mod

from helpers import RngMax, aliado, contexto, pj_picaro


def _preparar(level=9, enemigos=2):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_swashbuckler(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=500, ac=10)
               for i in range(enemigos)]
    companero = aliado("Compañero")
    ctx = contexto(pj, [pj, companero, *rivales], seed=0)
    return pj, trait, rivales, companero, ctx


def _stub_check(exito: bool, total=10):
    def _check(target, skill, dc, rng, mode=None, ctx=None):
        return SimpleNamespace(total=total, success=exito)
    return _check


def _marcar(trait, objetivo, ctx):
    trait.marcar_panache(objetivo, ctx)


def test_panache_no_existe_antes_del_nivel_9():
    pj, _, _, _, _ = _preparar(level=8)
    assert "PanacheAction" not in [type(a).__name__ for a in pj.actions]


def test_panache_es_una_accion_principal_al_nivel_9():
    pj, _, _, _, _ = _preparar(level=9)
    accion = next(a for a in pj.actions if isinstance(a, PanacheAction))
    assert accion.action_type.name == "ACTION"


def test_panache_no_se_ofrece_sin_objetivo_valido():
    pj, trait, rivales, _, ctx = _preparar()
    for rival in rivales:
        apply_condition(rival, Condition.INCAPACITATED, ctx, source=pj)
    accion = PanacheAction()
    assert not accion.can_use(resources=ctx.resources, ctx=ctx)


def test_panache_no_se_ofrece_sobre_uno_ya_marcado():
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    _marcar(trait, rivales[0], ctx)
    ass = PanacheAction()
    assert not ass.can_use(resources=ctx.resources, ctx=ctx)


def test_panache_exito_marca_al_objetivo(monkeypatch):
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    monkeypatch.setattr(swash_mod, "skill_check", _stub_check(True))
    assert trait.resolver_panache(rivales[0], ctx, RngMax())
    assert trait.panache_activo(rivales[0], ctx)


def test_panache_fallo_no_marca(monkeypatch):
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    monkeypatch.setattr(swash_mod, "skill_check", _stub_check(False))
    assert not trait.resolver_panache(rivales[0], ctx, RngMax())
    assert not trait.panache_activo(rivales[0], ctx)


def test_panache_empate_falla_por_la_cd_del_otro_mas_uno(monkeypatch):
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    vistos = []

    def _check(target, skill, dc, rng, mode=None, ctx=None):
        vistos.append((target, skill, dc))
        return SimpleNamespace(total=10, success=dc <= 10)

    monkeypatch.setattr(swash_mod, "skill_check", _check)
    assert not trait.resolver_panache(rivales[0], ctx, RngMax())
    assert vistos[-1][0] is pj
    assert vistos[-1][1] == "persuasion"
    assert vistos[-1][2] == 11


def test_panache_da_desventaja_contra_otros_pero_no_contra_el_swashbuckler():
    pj, trait, rivales, companero, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    atk = Attack("Garra", "1d4", ability="str")
    mods = attack_modifiers(objetivo, companero, atk, ctx=ctx)
    assert "Panache" in mods.disadvantage_sources
    mods_swash = attack_modifiers(objetivo, pj, atk, ctx=ctx)
    assert "Panache" not in mods_swash.disadvantage_sources


def test_panache_no_afecta_a_las_salvaciones():
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    mods = save_modifiers(objetivo, "dex", ctx=ctx)
    assert "Panache" not in mods.disadvantage_sources


def test_panache_termina_con_el_ataque_de_un_companero():
    pj, trait, rivales, companero, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    romper_panache(objetivo, companero)
    assert not trait.panache_activo(objetivo, ctx)


def test_panache_no_termina_con_el_ataque_del_propio_swashbuckler():
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    romper_panache(objetivo, pj)
    assert trait.panache_activo(objetivo, ctx)


def test_panache_termina_con_el_dano_de_un_companero():
    pj, trait, rivales, companero, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    inflict_damage(objetivo, 1, "slashing", source=companero, ctx=ctx,
                   rng=RngMax())
    assert not trait.panache_activo(objetivo, ctx)


def test_panache_expira_a_las_diez_rondas():
    pj, trait, rivales, companero, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    trait.marcar_panache(objetivo, ctx)
    ctx.round = 10
    assert trait.panache_activo(objetivo, ctx)
    ctx.round = 11
    assert not trait.panache_activo(objetivo, ctx)


def test_panache_termina_si_el_swashbuckler_muere():
    pj, trait, rivales, companero, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    pj.dead = True
    mods = attack_modifiers(objetivo, companero,
                            Attack("Garra", "1d4", ability="str"), ctx=ctx)
    assert "Panache" not in mods.disadvantage_sources


def test_panache_permite_marcar_a_varios_objetivos():
    pj, trait, rivales, _, ctx = _preparar(enemigos=2)
    _marcar(trait, rivales[0], ctx)
    _marcar(trait, rivales[1], ctx)
    assert trait.panache_activo(rivales[0], ctx)
    assert trait.panache_activo(rivales[1], ctx)


def test_reset_borra_las_marcas_de_panache():
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    objetivo = rivales[0]
    _marcar(trait, objetivo, ctx)
    pj.reset()
    assert not trait.panache_activo(objetivo, ctx)


def test_panache_no_cambia_las_acciones_del_picaro_base_al_nivel_9():
    base = pj_picaro(level=9)
    apply_rogue(base, level=9)
    pj, _, _, _, _ = _preparar(level=9)
    assert "PanacheAction" not in [type(a).__name__ for a in base.actions]
    assert "PanacheAction" in [type(a).__name__ for a in pj.actions]


def test_panache_no_consume_rng_con_un_solo_objetivo(monkeypatch):
    pj, trait, rivales, _, ctx = _preparar(enemigos=1)
    monkeypatch.setattr(swash_mod, "skill_check", _stub_check(True))
    accion = PanacheAction()
    assert accion.can_use(resources=ctx.resources, ctx=ctx)
    accion.execute(ctx)
    assert trait.panache_activo(rivales[0], ctx)
