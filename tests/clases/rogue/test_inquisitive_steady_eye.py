"""Steady Eye (Inquisitive 9): Ventaja en Percepción e Investigación."""
from __future__ import annotations

from dnd_sim import apply_rogue
from dnd_sim.core.dice import RollMode
from dnd_sim.rules.classes.rogue.subclasses import apply_inquisitive
from dnd_sim.rules.roll_modifiers import check_modifiers

from helpers import pj_picaro


def _pj(level=9):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    apply_inquisitive(pj, level=level)
    return pj


def test_steady_eye_da_ventaja_en_percepcion_e_investigacion():
    pj = _pj()
    assert check_modifiers(pj, "wis", "perception").mode is RollMode.ADVANTAGE
    assert check_modifiers(pj, "int", "investigation").mode is RollMode.ADVANTAGE


def test_steady_eye_solo_desde_nivel_9():
    pj = _pj(8)
    assert check_modifiers(pj, "wis", "perception").mode is RollMode.NORMAL
    assert check_modifiers(pj, "int", "investigation").mode is RollMode.NORMAL


def test_steady_eye_no_afecta_a_otras_habilidades():
    pj = _pj()
    assert check_modifiers(pj, "dex", "stealth").mode is RollMode.NORMAL
    assert check_modifiers(pj, "wis", "survival").mode is RollMode.NORMAL
    assert check_modifiers(pj, "wis").mode is RollMode.NORMAL


def test_steady_eye_no_afecta_a_otros_combatientes():
    from dnd_sim import Monster

    pj = _pj()
    otro = Monster(name="Otro", max_hp=10, ac=10)
    check_modifiers(pj, "wis", "perception")
    assert check_modifiers(otro, "wis", "perception").mode is RollMode.NORMAL
