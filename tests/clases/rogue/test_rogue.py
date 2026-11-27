"""Clase Rogue (Pícaro): registro, apply y tablas de nivel."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.core.classes import (
    ROGUE_ASI_LEVELS,
    ROGUE_EPIC_BOON_LEVEL,
    ROGUE_FEATURES,
    ROGUE_SKILLS,
    ROGUE_SUBCLASS_FEATURE_LEVELS,
    ROGUE_SUBCLASS_LEVEL,
    cunning_strike_max_effects,
    expertise_count,
    rogue_weapon_mastery_count,
    sneak_attack_dice,
    stroke_of_luck_uses,
)
from dnd_sim.rules.classes import CLASSES, apply_rogue
from dnd_sim.rules.classes.rogue import ROGUE_CLASS, RogueFeatures

from helpers import _firmas, pj_picaro


def test_clase_rogue_esta_registrada_sin_subclases():
    assert "rogue" in CLASSES
    assert CLASSES["rogue"] is ROGUE_CLASS
    assert CLASSES["rogue"].subclasses == {}


def test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue():
    a = pj_picaro()
    b = pj_picaro()
    apply_class(a, "rogue")
    apply_rogue(b)
    assert _firmas(a) == _firmas(b)


def test_apply_rogue_anade_el_rasgo_picaro():
    pj = pj_picaro(level=7)
    trait = apply_rogue(pj)
    assert isinstance(trait, RogueFeatures)
    assert trait.level == 7
    assert trait in pj.traits


def test_apply_rogue_asigna_salvaciones_de_destreza_e_inteligencia():
    pj = pj_picaro()
    apply_rogue(pj)
    assert pj.save_proficiencies == {"dex", "int"}


def test_apply_rogue_anade_herramientas_de_ladron():
    pj = pj_picaro()
    apply_rogue(pj)
    assert "thieves-tools" in pj.tool_proficiencies


def test_apply_rogue_acepta_las_habilidades_de_la_lista():
    pj = pj_picaro()
    apply_rogue(pj, skills=("Stealth", "sleight of hand", "perception"))
    assert {"stealth", "sleight-of-hand", "perception"} <= pj.skill_proficiencies


def test_apply_rogue_rechaza_habilidades_fuera_de_la_lista():
    with pytest.raises(ValueError, match="no es una habilidad"):
        apply_rogue(pj_picaro(), skills=("arcana",))


def test_apply_rogue_sin_subclase_es_valido_a_cualquier_nivel():
    for level in (1, 3, 11, 20):
        assert apply_rogue(pj_picaro(level=level)).level == level


def test_subclase_de_rogue_inexistente_da_value_error():
    with pytest.raises(ValueError, match="no es una subclase"):
        apply_class(pj_picaro(), "rogue", "assassin")


def test_sneak_attack_dados_por_nivel():
    assert [sneak_attack_dice(n) for n in (1, 2, 3, 4, 5, 20)] == [
        1, 1, 2, 2, 3, 10]


def test_expertise_cuenta_por_nivel():
    assert expertise_count(1) == 2
    assert expertise_count(5) == 2
    assert expertise_count(6) == 4


def test_maestria_de_armas_siempre_dos():
    assert [rogue_weapon_mastery_count(n) for n in (1, 10, 20)] == [2, 2, 2]


def test_cunning_strike_maximo_de_efectos_por_nivel():
    assert cunning_strike_max_effects(10) == 1
    assert cunning_strike_max_effects(11) == 2


def test_stroke_of_luck_solo_en_nivel_20():
    assert stroke_of_luck_uses(19) == 0
    assert stroke_of_luck_uses(20) == 1


def test_tablas_de_nivel_del_rogue():
    assert set(ROGUE_FEATURES) == set(range(1, 21))
    assert ROGUE_ASI_LEVELS == (4, 8, 10, 12, 16)
    assert ROGUE_EPIC_BOON_LEVEL == 19
    assert ROGUE_SUBCLASS_LEVEL == 3
    assert ROGUE_SUBCLASS_FEATURE_LEVELS == (3, 9, 13, 17)
    assert "stealth" in ROGUE_SKILLS and "sleight-of-hand" in ROGUE_SKILLS
    assert len(ROGUE_SKILLS) == 10
