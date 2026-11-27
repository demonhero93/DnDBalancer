"""Cunning Action (Hide) y Steady Aim del Pícaro."""
from __future__ import annotations

from types import SimpleNamespace

from dnd_sim import Condition, apply_condition
from dnd_sim.rules.classes.rogue import (
    CunningHideAction,
    SteadyAimAction,
    apply_rogue,
)
import dnd_sim.rules.classes.rogue.actions as rogue_actions
from dnd_sim.rules.roll_modifiers import AttackModifiers

from helpers import contexto, pj_picaro


def _accion(pj, clase):
    return next(a for a in pj.actions if isinstance(a, clase))


def test_cunning_action_hide_aparece_desde_nivel_2():
    pj1 = pj_picaro(level=1)
    apply_rogue(pj1)
    assert not any(isinstance(a, CunningHideAction) for a in pj1.actions)
    pj2 = pj_picaro(level=2)
    apply_rogue(pj2)
    assert any(isinstance(a, CunningHideAction) for a in pj2.actions)


def test_steady_aim_aparece_desde_nivel_3():
    pj = pj_picaro(level=3)
    apply_rogue(pj)
    assert any(isinstance(a, SteadyAimAction) for a in pj.actions)


def test_hide_solo_se_ofrece_si_el_picaro_no_esta_invisible(monkeypatch):
    pj = pj_picaro(level=2)
    apply_rogue(pj)
    accion = _accion(pj, CunningHideAction)
    ctx = contexto(pj, [pj], seed=0)
    monkeypatch.setattr(rogue_actions, "pick", lambda *a: "si")
    assert accion.can_use(ctx) is True
    apply_condition(pj, Condition.INVISIBLE, ctx, source=pj,
                    break_on_attack=False)
    assert accion.can_use(ctx) is False


def test_hide_aplica_invisible_si_la_prueba_de_sigilo_tiene_exito(
        monkeypatch):
    pj = pj_picaro(level=2)
    apply_rogue(pj)
    accion = _accion(pj, CunningHideAction)
    ctx = contexto(pj, [pj], seed=0)
    monkeypatch.setattr(rogue_actions, "skill_check",
                        lambda *a, **k: SimpleNamespace(success=True,
                                                        total=20))
    accion.execute(ctx)
    assert pj.conditions.has(Condition.INVISIBLE)


def test_hide_no_aplica_invisible_si_falla_la_prueba(monkeypatch):
    pj = pj_picaro(level=2)
    apply_rogue(pj)
    accion = _accion(pj, CunningHideAction)
    ctx = contexto(pj, [pj], seed=0)
    monkeypatch.setattr(rogue_actions, "skill_check",
                        lambda *a, **k: SimpleNamespace(success=False,
                                                        total=5))
    accion.execute(ctx)
    assert not pj.conditions.has(Condition.INVISIBLE)


def test_steady_aim_encola_ventaja_y_la_consume_en_el_ataque(monkeypatch):
    pj = pj_picaro(level=3)
    trait = apply_rogue(pj)
    accion = _accion(pj, SteadyAimAction)
    ctx = contexto(pj, [pj], seed=0)
    monkeypatch.setattr(rogue_actions, "pick", lambda *a: "si")
    assert accion.can_use(ctx) is True
    accion.execute(ctx)
    assert trait.ventaja_pendiente is True

    mods = AttackModifiers()
    trait.modify_attack_modifiers(mods, pj, pj, None, ctx=ctx)
    assert "Puntería Firme" in mods.advantage_sources
    assert trait.ventaja_pendiente is False


def test_steady_aim_caduca_al_empezar_el_turno_propio():
    pj = pj_picaro(level=3)
    trait = apply_rogue(pj)
    trait.ventaja_pendiente = True
    trait.on_turn_start(pj)
    assert trait.ventaja_pendiente is False


def test_steady_aim_no_se_ofrece_si_ya_hay_ventaja_encolada(
        monkeypatch):
    pj = pj_picaro(level=3)
    trait = apply_rogue(pj)
    accion = _accion(pj, SteadyAimAction)
    trait.ventaja_pendiente = True
    ctx = contexto(pj, [pj], seed=0)
    monkeypatch.setattr(rogue_actions, "pick", lambda *a: "si")
    assert accion.can_use(ctx) is False
