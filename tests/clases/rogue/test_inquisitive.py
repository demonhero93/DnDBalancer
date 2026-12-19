"""Alta y datos sin efecto de la subclase Inquisitive (XGE)."""
from __future__ import annotations

import pytest

from dnd_sim import apply_rogue
from dnd_sim.core.classes import eye_for_weakness_dice, unerring_eye_uses
from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue.subclasses import (
    InquisitiveFeatures,
    apply_assassin,
    apply_inquisitive,
)

from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def test_inquisitive_exige_la_clase_picaro():
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_inquisitive(pj_picaro(level=3))


def test_inquisitive_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Inquisitive requiere nivel >= 3"):
        apply_inquisitive(pj, level=2)


def test_inquisitive_activa_los_rasgos_por_nivel():
    pj3 = pj_picaro(level=3)
    apply_rogue(pj3, level=3)
    trait3 = apply_inquisitive(pj3, level=3)
    assert isinstance(trait3, InquisitiveFeatures)
    assert trait3.ear_for_deceit and trait3.eye_for_detail
    assert not trait3.steady_eye and not trait3.unerring_eye
    assert not trait3.eye_for_weakness

    pj9 = pj_picaro(level=9)
    apply_rogue(pj9, level=9)
    assert apply_inquisitive(pj9, level=9).steady_eye

    pj13 = pj_picaro(level=13)
    apply_rogue(pj13, level=13)
    assert apply_inquisitive(pj13, level=13).unerring_eye

    pj17 = pj_picaro(level=17)
    apply_rogue(pj17, level=17)
    assert apply_inquisitive(pj17, level=17).eye_for_weakness


def test_inquisitive_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_inquisitive(pj, level=5, rng=RngExplota())
    assert any(isinstance(t, InquisitiveFeatures) for t in pj.traits)


def test_apply_class_equivale_a_apply_inquisitive():
    pj = pj_picaro(level=5)
    apply_class(pj, "rogue", "inquisitive", level=5)
    rasgos = [t for t in pj.traits if isinstance(t, InquisitiveFeatures)]
    assert len(rasgos) == 1
    assert rasgos[0].level == 5


def test_inquisitive_no_cambia_las_acciones_del_picaro_base():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)
    antes = _nombres_acciones(base)

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_inquisitive(pj, level=5)
    nombres = _nombres_acciones(pj)
    assert "InsightfulFightingAction" in nombres
    assert [n for n in nombres if n != "InsightfulFightingAction"] == antes


def test_inquisitive_no_cambia_las_acciones_del_assassin():
    assassin = pj_picaro(level=5)
    apply_rogue(assassin, level=5)
    apply_assassin(assassin, level=5)
    antes = _nombres_acciones(assassin)

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_inquisitive(pj, level=5)
    nombres = _nombres_acciones(pj)
    assert [n for n in nombres if n != "InsightfulFightingAction"] == antes


def test_ear_for_deceit_y_eye_for_detail_son_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    trait = apply_inquisitive(pj, level=5)
    assert trait.ear_for_deceit and trait.eye_for_detail
    assert not hasattr(trait, "insightful_fighting")


def test_unerring_eye_usa_minimo_uno():
    assert unerring_eye_uses(-2) == 1
    assert unerring_eye_uses(0) == 1
    assert unerring_eye_uses(4) == 4


def test_eye_for_weakness_solo_desde_nivel_17():
    assert eye_for_weakness_dice(16) == 0
    assert eye_for_weakness_dice(17) == 3
    assert eye_for_weakness_dice(20) == 3
