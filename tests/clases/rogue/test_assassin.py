"""Alta y datos de la subclase Assassin (O19a)."""

from __future__ import annotations

import pytest
from dnd_sim import AssassinFeatures, apply_assassin, apply_class
from dnd_sim.core.backgrounds import normalize_tool
from dnd_sim.rules.classes.common import _de
from dnd_sim.rules.classes.rogue import RogueFeatures, apply_rogue
from helpers import pj_picaro


def _assassin(pj):
    return _de(pj, AssassinFeatures)


def test_apply_assassin_sin_clase_picaro_da_value_error():
    with pytest.raises(ValueError, match="Primero aplica la clase pícaro"):
        apply_assassin(pj_picaro(level=3))


def test_apply_assassin_por_debajo_del_nivel_3_da_value_error():
    pj = pj_picaro(level=3)
    apply_rogue(pj, level=3)
    with pytest.raises(ValueError, match="Assassin requiere nivel >= 3"):
        apply_assassin(pj, level=2)


def test_apply_assassin_activa_el_kit_de_envenenador():
    pj = pj_picaro(level=3)
    rogue = apply_rogue(pj, level=3)
    assert rogue.poisoner_kit is False
    trait = apply_assassin(pj, level=3)
    assert trait.level == 3
    assert rogue.poisoner_kit is True
    assert _assassin(pj) is trait


def test_apply_assassin_anade_las_herramientas_con_competencia():
    pj = pj_picaro(level=3)
    apply_rogue(pj, level=3)
    apply_assassin(pj, level=3)
    assert normalize_tool("Disguise Kit") in pj.tool_proficiencies
    assert normalize_tool("Poisoner's Kit") in pj.tool_proficiencies
    assert normalize_tool("Thieves' Tools") in pj.tool_proficiencies


def test_apply_assassin_equivale_a_apply_class():
    directo = pj_picaro(level=9)
    apply_rogue(directo, level=9)
    apply_assassin(directo, level=9)

    por_clase = pj_picaro(level=9)
    apply_class(por_clase, "rogue", "assassin", level=9)

    assert _assassin(directo).level == _assassin(por_clase).level == 9
    assert (
        _de(directo, RogueFeatures).poisoner_kit
        is _de(por_clase, RogueFeatures).poisoner_kit
        is True
    )
    assert directo.tool_proficiencies == por_clase.tool_proficiencies


def test_apply_class_rechaza_assassin_por_debajo_del_nivel_3():
    with pytest.raises(ValueError, match="requiere nivel >= 3"):
        apply_class(pj_picaro(level=2), "rogue", "assassin")


def test_el_rogue_sin_subclase_no_activa_el_kit():
    pj = pj_picaro(level=9)
    rogue = apply_rogue(pj, level=9)
    assert rogue.poisoner_kit is False
    assert _assassin(pj) is None
