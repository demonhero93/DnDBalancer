"""Alta y datos sin efecto de la subclase Phantom (TCE)."""
from __future__ import annotations

import pytest

from dnd_sim import apply_rogue
from dnd_sim.core.classes.rogue import (
    tokens_of_the_departed_max,
    wails_from_the_grave_dice,
    wails_from_the_grave_uses,
)
from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.rogue.subclasses import (
    PhantomFeatures,
    apply_phantom,
)

from helpers import RngExplota, pj_picaro


def _nombres_acciones(pj):
    return [type(accion).__name__ for accion in pj.actions]


def test_phantom_exige_la_clase_picaro():
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_phantom(pj_picaro(level=3))


def test_phantom_exige_nivel_3():
    pj = pj_picaro(level=2)
    apply_rogue(pj, level=2)
    with pytest.raises(ValueError, match="Phantom requiere nivel >= 3"):
        apply_phantom(pj, level=2)


def test_phantom_activa_los_rasgos_por_nivel():
    pj3 = pj_picaro(level=3)
    apply_rogue(pj3, level=3)
    trait3 = apply_phantom(pj3, level=3)
    assert isinstance(trait3, PhantomFeatures)
    assert trait3.whispers_of_the_dead and trait3.wails_from_the_grave
    assert not trait3.tokens_of_the_departed
    assert not trait3.ghost_walk
    assert not trait3.deaths_friend

    pj9 = pj_picaro(level=9)
    apply_rogue(pj9, level=9)
    assert apply_phantom(pj9, level=9).tokens_of_the_departed

    pj13 = pj_picaro(level=13)
    apply_rogue(pj13, level=13)
    assert apply_phantom(pj13, level=13).ghost_walk

    pj17 = pj_picaro(level=17)
    apply_rogue(pj17, level=17)
    assert apply_phantom(pj17, level=17).deaths_friend


def test_phantom_no_consume_rng_al_crearse():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_phantom(pj, level=5, rng=RngExplota())
    assert any(isinstance(t, PhantomFeatures) for t in pj.traits)


def test_apply_class_equivale_a_apply_phantom():
    pj = pj_picaro(level=5)
    apply_class(pj, "rogue", "phantom", level=5)
    rasgos = [t for t in pj.traits if isinstance(t, PhantomFeatures)]
    assert len(rasgos) == 1
    assert rasgos[0].level == 5


def test_phantom_no_impone_competencias_de_habilidad():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    antes = set(pj.skill_proficiencies)
    apply_phantom(pj, level=5)
    assert set(pj.skill_proficiencies) == antes


def test_phantom_no_cambia_las_acciones_del_picaro_base():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)
    antes = _nombres_acciones(base)

    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    apply_phantom(pj, level=5)
    assert _nombres_acciones(pj) == antes


def test_whispers_of_the_dead_es_dato_sin_efecto():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    trait = apply_phantom(pj, level=5)
    assert trait.whispers_of_the_dead
    assert not hasattr(trait, "competencias_temporales")
    assert not hasattr(trait, "descanso")


def test_la_pregunta_al_espiritu_es_dato_sin_efecto():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    trait = apply_phantom(pj, level=9)
    assert not hasattr(trait, "preguntar_espiritu")


def test_wails_usa_la_mitad_de_los_dados_de_sneak_redondeando_arriba():
    assert wails_from_the_grave_dice(3) == 1
    assert wails_from_the_grave_dice(5) == 2
    assert wails_from_the_grave_dice(9) == 3
    assert wails_from_the_grave_dice(13) == 4
    assert wails_from_the_grave_dice(17) == 5
    assert wails_from_the_grave_dice(20) == 5


def test_los_usos_de_wails_y_el_maximo_de_trinkets_son_el_bono_de_competencia():
    for nivel in (3, 4, 5, 9, 13, 17, 20):
        esperado = 2 + (nivel - 1) // 4
        assert wails_from_the_grave_uses(nivel) == esperado
        assert tokens_of_the_departed_max(nivel) == esperado
