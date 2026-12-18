"""Tests del alta y los datos del Swashbuckler (Pícaro, XGE)."""

from __future__ import annotations

import pytest
from dnd_sim.core.classes.rogue import swashbuckler_initiative_bonus
from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.swashbuckler import (
    SwashbucklerFeatures,
    apply_swashbuckler,
)
from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def _rasgo(pj):
    return next(t for t in pj.traits if isinstance(t, SwashbucklerFeatures))


def test_swashbuckler_sin_picaro_falla():
    pj = pj_picaro()
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_swashbuckler(pj)


def test_swashbuckler_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Swashbuckler requiere nivel >= 3"):
        apply_swashbuckler(pj, level=2)


def test_swashbuckler_activa_rasgos_por_nivel():
    pj = pj_picaro(level=17)
    apply_rogue(pj, level=17)
    rasgo = apply_swashbuckler(pj, level=17)
    assert rasgo.fancy_footwork
    assert rasgo.rakish_audacity
    assert rasgo.panache
    assert rasgo.elegant_maneuver
    assert rasgo.master_duelist

    bajo = pj_picaro(level=3)
    apply_rogue(bajo, level=3)
    rasgo_bajo = apply_swashbuckler(bajo, level=3)
    assert rasgo_bajo.rakish_audacity
    assert not rasgo_bajo.panache
    assert not rasgo_bajo.elegant_maneuver
    assert not rasgo_bajo.master_duelist


def test_swashbuckler_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5, rng=RngExplota())
    apply_swashbuckler(pj, level=5, rng=RngExplota())
    assert _rasgo(pj).level == 5


def test_apply_class_swashbuckler_equivale_a_apply_swashbuckler():
    directo = pj_picaro(level=9)
    apply_rogue(directo, level=9)
    apply_swashbuckler(directo, level=9)

    por_registro = pj_picaro(level=9)
    apply_rogue(por_registro, level=9)
    apply_class(por_registro, "rogue", "swashbuckler", level=9)

    assert _rasgo(directo).level == _rasgo(por_registro).level == 9


def test_swashbuckler_no_impone_competencias_de_habilidad():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    antes = set(pj.skill_proficiencies)
    apply_swashbuckler(pj, level=5)
    assert pj.skill_proficiencies == antes


def test_swashbuckler_no_cambia_las_acciones_del_picaro_base_a_nivel_5():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)

    swash = pj_picaro(level=5)
    apply_rogue(swash, level=5)
    apply_swashbuckler(swash, level=5)

    assert _nombres_acciones(swash) == _nombres_acciones(base)


def test_fancy_footwork_es_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    rasgo = apply_swashbuckler(pj, level=5)
    assert not hasattr(rasgo, "ataque_de_oportunidad")
    assert not hasattr(rasgo, "movimiento_reactivo")


def test_elegant_maneuver_es_dato_sin_efecto():
    pj = pj_picaro(level=13)
    apply_rogue(pj, level=13)
    apply_swashbuckler(pj, level=13)
    assert "ElegantManeuverAction" not in _nombres_acciones(pj)


def test_panache_no_hostil_es_dato_sin_efecto():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    rasgo = apply_swashbuckler(pj, level=9)
    assert not hasattr(rasgo, "hechizar_no_hostil")
    assert not hasattr(rasgo, "panache_hechizo")


def test_bono_de_iniciativa_rakish_audacity():
    assert swashbuckler_initiative_bonus(3, 4) == 4
    assert swashbuckler_initiative_bonus(9, 2) == 2
    assert swashbuckler_initiative_bonus(3, -1) == 0
    assert swashbuckler_initiative_bonus(2, 4) == 0
