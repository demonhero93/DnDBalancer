"""Tests del alta y los datos del Thief (Pícaro, PHB 2024)."""
from __future__ import annotations

import pytest

from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.thief import (
    ThiefFeatures, apply_thief)

from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def _rasgo(pj):
    return next(t for t in pj.traits if isinstance(t, ThiefFeatures))


def test_thief_sin_picaro_falla():
    pj = pj_picaro()
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_thief(pj)


def test_thief_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Thief requiere nivel >= 3"):
        apply_thief(pj, level=2)


def test_thief_activa_rasgos_por_nivel():
    pj = pj_picaro(level=17)
    apply_rogue(pj, level=17)
    rasgo = apply_thief(pj, level=17)
    assert rasgo.fast_hands
    assert rasgo.second_story_work
    assert rasgo.supreme_sneak
    assert rasgo.use_magic_device
    assert rasgo.thiefs_reflexes

    bajo = pj_picaro(level=3)
    apply_rogue(bajo, level=3)
    rasgo_bajo = apply_thief(bajo, level=3)
    assert rasgo_bajo.fast_hands
    assert rasgo_bajo.second_story_work
    assert not rasgo_bajo.supreme_sneak
    assert not rasgo_bajo.use_magic_device
    assert not rasgo_bajo.thiefs_reflexes


def test_thief_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5, rng=RngExplota())
    apply_thief(pj, level=5, rng=RngExplota())
    assert _rasgo(pj).level == 5


def test_apply_class_thief_equivale_a_apply_thief():
    directo = pj_picaro(level=9)
    apply_rogue(directo, level=9)
    apply_thief(directo, level=9)

    por_registro = pj_picaro(level=9)
    apply_rogue(por_registro, level=9)
    apply_class(por_registro, "rogue", "thief", level=9)

    assert _rasgo(directo).level == _rasgo(por_registro).level == 9


def test_thief_no_impone_competencias_de_habilidad():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    antes = set(pj.skill_proficiencies)
    apply_thief(pj, level=5)
    assert pj.skill_proficiencies == antes


def test_thief_no_cambia_las_acciones_del_picaro_base():
    base = pj_picaro(level=17)
    apply_rogue(base, level=17)

    thief = pj_picaro(level=17)
    apply_rogue(thief, level=17)
    apply_thief(thief, level=17)

    assert _nombres_acciones(thief) == _nombres_acciones(base)


def test_fast_hands_es_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    rasgo = apply_thief(pj, level=5)
    assert not hasattr(rasgo, "fast_hands_action")
    assert not hasattr(rasgo, "abrir_cerradura")


def test_second_story_work_es_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    rasgo = apply_thief(pj, level=5)
    assert not hasattr(rasgo, "escalar")
    assert not hasattr(rasgo, "salto")


def test_use_magic_device_es_dato_sin_efecto():
    pj = pj_picaro(level=13)
    apply_rogue(pj, level=13)
    rasgo = apply_thief(pj, level=13)
    assert not hasattr(rasgo, "usar_objeto_magico")
    assert not hasattr(rasgo, "attunement_limit")
