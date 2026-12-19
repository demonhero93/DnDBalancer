"""Tests del alta y los recursos del Soulknife (Pícaro, PHB 2024)."""
from __future__ import annotations

import pytest

from dnd_sim.core.classes.fighter import (psionic_dice_count,
                                          psionic_die_sides)
from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses.soulknife import (
    SoulknifeFeatures, apply_soulknife)

from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def _rasgo(pj):
    return next(t for t in pj.traits if isinstance(t, SoulknifeFeatures))


def test_soulknife_sin_picaro_falla():
    pj = pj_picaro()
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_soulknife(pj)


def test_soulknife_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Soulknife requiere nivel >= 3"):
        apply_soulknife(pj, level=2)


def test_soulknife_activa_rasgos_por_nivel():
    pj = pj_picaro(level=17)
    apply_rogue(pj, level=17)
    rasgo = apply_soulknife(pj, level=17)
    assert rasgo.psionic_power
    assert rasgo.psychic_blades
    assert rasgo.psi_bolstered_knack
    assert rasgo.psychic_whispers
    assert rasgo.soul_blades
    assert rasgo.psychic_veil
    assert rasgo.rend_mind

    bajo = pj_picaro(level=3)
    apply_rogue(bajo, level=3)
    rasgo_bajo = apply_soulknife(bajo, level=3)
    assert rasgo_bajo.psychic_blades
    assert not rasgo_bajo.soul_blades
    assert not rasgo_bajo.psychic_veil
    assert not rasgo_bajo.rend_mind


def test_soulknife_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5, rng=RngExplota())
    apply_soulknife(pj, level=5, rng=RngExplota())
    assert _rasgo(pj).dados_restantes == 6


def test_apply_class_soulknife_equivale_a_apply_soulknife():
    directo = pj_picaro(level=5)
    apply_rogue(directo, level=5)
    apply_soulknife(directo, level=5)

    por_registro = pj_picaro(level=5)
    apply_rogue(por_registro, level=5)
    apply_class(por_registro, "rogue", "soulknife", level=5)

    assert _rasgo(directo).level == _rasgo(por_registro).level == 5
    assert (_rasgo(directo).dados_restantes
            == _rasgo(por_registro).dados_restantes)


def test_soulknife_no_impone_competencias_de_habilidad():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    antes = set(pj.skill_proficiencies)
    apply_soulknife(pj, level=5)
    assert pj.skill_proficiencies == antes


def test_soulknife_no_cambia_las_acciones_del_picaro_base_a_nivel_5():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)

    soul = pj_picaro(level=5)
    apply_rogue(soul, level=5)
    apply_soulknife(soul, level=5)

    extra = [nombre for nombre in _nombres_acciones(soul)
             if nombre not in _nombres_acciones(base)]
    assert extra == ["PsychicBladeBonusAction"]


def test_dados_psionicos_siguen_la_tabla_del_psi_warrior():
    assert psionic_dice_count(3) == 4
    assert psionic_dice_count(5) == 6
    assert psionic_dice_count(9) == 8
    assert psionic_dice_count(13) == 10
    assert psionic_dice_count(17) == 12
    assert psionic_die_sides(3) == 6
    assert psionic_die_sides(5) == 8
    assert psionic_die_sides(11) == 10
    assert psionic_die_sides(17) == 12


def test_soulknife_empieza_con_los_dados_llenos_y_reset_los_restaura():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    rasgo = apply_soulknife(pj, level=9)
    assert rasgo.dados_restantes == 8
    assert rasgo.dados_lados == 8
    rasgo.dados_restantes = 2
    rasgo.reset()
    assert rasgo.dados_restantes == 8


def test_psionic_power_es_dato_sin_efecto_fuera_de_los_dados():
    pj = pj_picaro(level=3)
    apply_rogue(pj, level=3)
    rasgo = apply_soulknife(pj, level=3)
    assert not hasattr(rasgo, "telepatia")
    assert not hasattr(rasgo, "mano_libre")
    assert not hasattr(rasgo, "descanso_corto")
