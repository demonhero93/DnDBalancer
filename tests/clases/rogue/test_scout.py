"""Alta y datos de la subclase Scout (XGE)."""
from __future__ import annotations

import pytest

from dnd_sim import apply_rogue
from dnd_sim.core.classes.rogue import superior_mobility_bonus
from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue.subclasses import ScoutFeatures, apply_scout

from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def test_scout_exige_la_clase_picaro():
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_scout(pj_picaro(level=3))


def test_scout_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Scout requiere nivel >= 3"):
        apply_scout(pj, level=2)


def test_scout_activa_los_rasgos_por_nivel():
    pj3 = pj_picaro(level=3)
    apply_rogue(pj3, level=3)
    trait3 = apply_scout(pj3, level=3)
    assert isinstance(trait3, ScoutFeatures)
    assert trait3.skirmisher and trait3.survivalist
    assert not trait3.superior_mobility
    assert not trait3.ambush_master
    assert not trait3.sudden_strike

    pj9 = pj_picaro(level=9)
    apply_rogue(pj9, level=9)
    assert apply_scout(pj9, level=9).superior_mobility

    pj13 = pj_picaro(level=13)
    apply_rogue(pj13, level=13)
    assert apply_scout(pj13, level=13).ambush_master

    pj17 = pj_picaro(level=17)
    apply_rogue(pj17, level=17)
    assert apply_scout(pj17, level=17).sudden_strike


def test_scout_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_scout(pj, level=5, rng=RngExplota())
    assert any(isinstance(t, ScoutFeatures) for t in pj.traits)


def test_apply_class_equivale_a_apply_scout():
    pj = pj_picaro(level=5)
    apply_class(pj, "rogue", "scout", level=5)
    rasgos = [t for t in pj.traits if isinstance(t, ScoutFeatures)]
    assert len(rasgos) == 1
    assert rasgos[0].level == 5


def test_scout_no_cambia_las_acciones_del_picaro_base_a_nivel_5():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)
    antes = _nombres_acciones(base)

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_scout(pj, level=5)
    assert _nombres_acciones(pj) == antes


def test_survivalist_da_competencia_y_expertise_en_naturaleza_y_supervivencia():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    base_naturaleza = pj.skill_bonus("nature")
    base_supervivencia = pj.skill_bonus("survival")
    apply_scout(pj, level=5)
    assert pj.skill_bonus("nature") == base_naturaleza + 6
    assert pj.skill_bonus("survival") == base_supervivencia + 6


def test_survivalist_no_duplica_una_expertise_previa():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    pj.skill_proficiencies.add("nature")
    pj.skill_expertise.add("nature")
    antes = pj.skill_bonus("nature")
    apply_scout(pj, level=5)
    assert pj.skill_bonus("nature") == antes


def test_survivalist_actualiza_una_competencia_previa_a_expertise():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    pj.skill_proficiencies.add("survival")
    antes = pj.skill_bonus("survival")
    apply_scout(pj, level=5)
    assert pj.skill_bonus("survival") == antes + 3


def test_sin_scout_no_hay_bonos_de_supervivencia_ni_naturaleza():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    assert "nature" not in pj.skill_proficiencies
    assert "nature" not in pj.skill_expertise
    assert "survival" not in pj.skill_proficiencies
    assert "survival" not in pj.skill_expertise


def test_skirmisher_es_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    trait = apply_scout(pj, level=5)
    assert trait.skirmisher
    assert not hasattr(trait, "movimiento_reactivo")
    assert not hasattr(trait, "ataque_de_oportunidad")


def test_superior_mobility_es_dato_sin_efecto_y_conserva_la_tabla():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    trait = apply_scout(pj, level=9)
    assert trait.superior_mobility
    assert not hasattr(trait, "velocidad")
    assert not hasattr(trait, "velocidad_caminando")
    assert superior_mobility_bonus(8) == 0
    assert superior_mobility_bonus(9) == 10
    assert superior_mobility_bonus(20) == 10
