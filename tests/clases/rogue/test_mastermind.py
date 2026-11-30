"""Alta y datos sin efecto de la subclase Mastermind (XGE)."""
from __future__ import annotations

import pytest

from dnd_sim import apply_rogue
from dnd_sim.core.backgrounds import normalize_tool
from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue.subclasses import (
    MASTERMIND_TOOLS,
    MastermindFeatures,
    apply_assassin,
    apply_inquisitive,
    apply_mastermind,
)

from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def test_mastermind_exige_la_clase_picaro():
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_mastermind(pj_picaro(level=3))


def test_mastermind_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Mastermind requiere nivel >= 3"):
        apply_mastermind(pj, level=2)


def test_mastermind_activa_los_rasgos_por_nivel():
    pj3 = pj_picaro(level=3)
    apply_rogue(pj3, level=3)
    trait3 = apply_mastermind(pj3, level=3)
    assert isinstance(trait3, MastermindFeatures)
    assert trait3.master_of_intrigue and trait3.master_of_tactics
    assert not trait3.insightful_manipulator
    assert not trait3.misdirection
    assert not trait3.soul_of_deceit

    pj9 = pj_picaro(level=9)
    apply_rogue(pj9, level=9)
    assert apply_mastermind(pj9, level=9).insightful_manipulator

    pj13 = pj_picaro(level=13)
    apply_rogue(pj13, level=13)
    assert apply_mastermind(pj13, level=13).misdirection

    pj17 = pj_picaro(level=17)
    apply_rogue(pj17, level=17)
    assert apply_mastermind(pj17, level=17).soul_of_deceit


def test_mastermind_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_mastermind(pj, level=5, rng=RngExplota())
    assert any(isinstance(t, MastermindFeatures) for t in pj.traits)


def test_apply_class_equivale_a_apply_mastermind():
    pj = pj_picaro(level=5)
    apply_class(pj, "rogue", "mastermind", level=5)
    rasgos = [t for t in pj.traits if isinstance(t, MastermindFeatures)]
    assert len(rasgos) == 1
    assert rasgos[0].level == 5


def test_mastermind_anade_las_herramientas_de_master_of_intrigue():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_mastermind(pj, level=5)
    assert len(MASTERMIND_TOOLS) == 2
    for nombre in MASTERMIND_TOOLS:
        assert normalize_tool(nombre) in pj.tool_proficiencies


def test_mastermind_no_impone_competencias_de_habilidad():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    antes = set(pj.skill_proficiencies)
    apply_mastermind(pj, level=5)
    assert set(pj.skill_proficiencies) == antes


def test_mastermind_no_cambia_las_acciones_del_picaro_base():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)
    antes = _nombres_acciones(base)

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_mastermind(pj, level=5)
    nombres = _nombres_acciones(pj)
    assert "MasterOfTacticsAction" in nombres
    assert [n for n in nombres if n != "MasterOfTacticsAction"] == antes


def test_mastermind_no_cambia_las_acciones_del_assassin():
    assassin = pj_picaro(level=5)
    apply_rogue(assassin, level=5)
    apply_assassin(assassin, level=5)
    antes = _nombres_acciones(assassin)

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_mastermind(pj, level=5)
    nombres = _nombres_acciones(pj)
    assert [n for n in nombres if n != "MasterOfTacticsAction"] == antes


def test_mastermind_no_cambia_las_acciones_del_inquisitive():
    inquisitive = pj_picaro(level=5)
    apply_rogue(inquisitive, level=5)
    apply_inquisitive(inquisitive, level=5)
    antes = [n for n in _nombres_acciones(inquisitive)
             if n != "InsightfulFightingAction"]

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_mastermind(pj, level=5)
    nombres = _nombres_acciones(pj)
    assert [n for n in nombres if n != "MasterOfTacticsAction"] == antes


def test_master_of_intrigue_es_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    trait = apply_mastermind(pj, level=5)
    assert trait.master_of_intrigue
    assert not hasattr(trait, "idiomas")
    assert not hasattr(trait, "juego")
    assert not hasattr(trait, "imitacion")


def test_insightful_manipulator_es_dato_sin_efecto():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    trait = apply_mastermind(pj, level=9)
    assert trait.insightful_manipulator
    assert not hasattr(trait, "manipular")
    assert not hasattr(trait, "comparar_caracteristicas")


def test_soul_of_deceit_es_dato_sin_efecto():
    pj = pj_picaro(level=17)
    apply_rogue(pj, level=17)
    trait = apply_mastermind(pj, level=17)
    assert trait.soul_of_deceit
    assert not hasattr(trait, "leer_pensamientos")
    assert not hasattr(trait, "pensamientos_falsos")
