"""Insightful Fighting (Inquisitive 3): marca y Sneak Attack sin Ventaja."""
from __future__ import annotations

from types import SimpleNamespace

from dnd_sim import (
    Condition,
    Monster,
    apply_condition,
    apply_rogue,
)
from dnd_sim.rules.classes.rogue.subclasses import (
    InsightfulFightingAction,
    apply_inquisitive,
)
import dnd_sim.rules.classes.rogue.subclasses.inquisitive as inq_mod
import dnd_sim.rules.classes.rogue.features as rogue_features

from helpers import RngExplota, RngMax, contexto, pj_picaro


def _preparar(level=3, *, enemigos=1):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level, skills=("insight",))
    trait = apply_inquisitive(pj, level=level)
    objetivos = [Monster(name=f"Enemigo{i}", max_hp=500, ac=10)
                 for i in range(enemigos)]
    ctx = contexto(pj, [pj, *objetivos], seed=0)
    accion = next(a for a in pj.actions
                  if isinstance(a, InsightfulFightingAction))
    return pj, trait, objetivos, ctx, accion


def _dano(pj, objetivo, ctx, rng=None):
    rogue = next(t for t in pj.traits if hasattr(t, "extra_attack_damage"))
    return rogue.extra_attack_damage(
        pj, objetivo, pj.attacks[0], crit=False, ctx=ctx,
        rng=rng or ctx.rng, atk=pj.attacks[0])


# --- Acción adicional ------------------------------------------------------

def test_la_accion_solo_es_elegible_con_un_enemigo_valido(monkeypatch):
    pj, _, _, ctx, accion = _preparar()
    monkeypatch.setattr(inq_mod, "pick", lambda rng, opciones: "si")
    assert accion.can_use(ctx) is True

    solo = pj_picaro(level=3)
    apply_rogue(solo, level=3)
    apply_inquisitive(solo, level=3)
    ctx_solo = contexto(solo, [solo], seed=0, rng=RngExplota())
    accion_solo = next(a for a in solo.actions
                       if isinstance(a, InsightfulFightingAction))
    assert accion_solo.can_use(ctx_solo) is False


def test_no_son_elegibles_incapacitado_invisible_ni_ya_marcado():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    assert trait._objetivos_elegibles(ctx) == [objetivo]

    apply_condition(objetivo, Condition.INCAPACITATED, ctx, source=pj)
    assert trait._objetivos_elegibles(ctx) == []
    objetivo.conditions.clear()

    apply_condition(objetivo, Condition.INVISIBLE, ctx, source=pj)
    assert trait._objetivos_elegibles(ctx) == []
    objetivo.conditions.clear()

    trait.marcar(objetivo, ctx)
    assert trait._objetivos_elegibles(ctx) == []


def test_el_picaro_ciego_no_tiene_objetivos():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    apply_condition(pj, Condition.BLINDED, ctx, source=objetivo)
    assert trait._objetivos_elegibles(ctx) == []


def test_la_accion_marca_al_ganar_la_prueba_enfrentada(monkeypatch):
    pj, trait, (objetivo,), ctx, accion = _preparar()

    def _skill(target, skill, dc, rng, **kwargs):
        total = 15 if target is pj else 10
        return SimpleNamespace(total=total, success=target is pj)

    monkeypatch.setattr(inq_mod, "skill_check", _skill)
    monkeypatch.setattr(inq_mod, "pick", lambda rng, opciones: opciones[0])
    accion.execute(ctx)
    assert trait.marca is objetivo
    assert trait.marca_activa(ctx, objetivo) is True


def test_un_empate_falla_y_no_marca(monkeypatch):
    pj, trait, (objetivo,), ctx, _ = _preparar()

    def _skill(target, skill, dc, rng, **kwargs):
        return SimpleNamespace(total=10, success=False)

    monkeypatch.setattr(inq_mod, "skill_check", _skill)
    assert trait.resolver_insightful_fighting(objetivo, ctx, ctx.rng) is False
    assert trait.marca is None


def test_un_fallo_contra_otro_no_quita_la_marca(monkeypatch):
    pj, trait, (primero, segundo), ctx, _ = _preparar(enemigos=2)
    trait.marcar(primero, ctx)

    monkeypatch.setattr(
        inq_mod, "skill_check",
        lambda *a, **k: SimpleNamespace(total=1, success=False))
    assert trait.resolver_insightful_fighting(segundo, ctx, ctx.rng) is False
    assert trait.marca is primero


def test_un_exito_contra_otro_sustituye_la_marca(monkeypatch):
    pj, trait, (primero, segundo), ctx, _ = _preparar(enemigos=2)
    trait.marcar(primero, ctx)

    def _skill(target, skill, dc, rng, **kwargs):
        return SimpleNamespace(total=20, success=True)

    monkeypatch.setattr(inq_mod, "skill_check", _skill)
    assert trait.resolver_insightful_fighting(segundo, ctx, ctx.rng) is True
    assert trait.marca is segundo


# --- Marca y Sneak Attack --------------------------------------------------

def test_la_marca_habilita_sneak_attack_sin_ventaja():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    assert _dano(pj, objetivo, ctx, RngMax()) == 0
    trait.marcar(objetivo, ctx)
    assert _dano(pj, objetivo, ctx, RngMax()) == 12


def test_la_marca_no_anula_la_desventaja():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    trait.marcar(objetivo, ctx)
    ctx.ataque_con_desventaja = True
    assert _dano(pj, objetivo, ctx, RngMax()) == 0


def test_la_marca_solo_vale_para_el_objetivo_marcado():
    pj, trait, (primero, segundo), ctx, _ = _preparar(enemigos=2)
    trait.marcar(primero, ctx)
    assert _dano(pj, segundo, ctx, RngMax()) == 0


def test_la_marca_sigue_una_vez_por_turno():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    trait.marcar(objetivo, ctx)
    assert _dano(pj, objetivo, ctx, RngMax()) == 12
    assert _dano(pj, objetivo, ctx, RngMax()) == 0


def test_la_marca_expira_a_las_diez_rondas():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    trait.marcar(objetivo, ctx)
    ctx.round = 10
    assert trait.marca_activa(ctx, objetivo) is True
    ctx.round = 11
    assert trait.marca_activa(ctx, objetivo) is False
    assert _dano(pj, objetivo, ctx, RngMax()) == 0


def test_la_marca_termina_si_el_objetivo_muere():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    trait.marcar(objetivo, ctx)
    objetivo.hp = 0
    assert trait.marca_activa(ctx, objetivo) is False
    assert trait.marca is None


def test_reset_limpia_la_marca():
    pj, trait, (objetivo,), ctx, _ = _preparar()
    trait.marcar(objetivo, ctx)
    trait.reset()
    assert trait.marca is None


def test_sin_marca_el_sneak_del_picaro_base_no_consume_rng():
    pj = pj_picaro(level=3)
    rogue = apply_rogue(pj, level=3)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0, rng=RngExplota())
    assert rogue.extra_attack_damage(
        pj, objetivo, pj.attacks[0], crit=False, ctx=ctx,
        rng=ctx.rng, atk=pj.attacks[0]) == 0
