"""Assassinate (iniciativa): ventaja del Assassin en la tirada."""
from __future__ import annotations

import random

from dnd_sim.core.dice import d20
from dnd_sim.engine.combat.encounter import roll_initiative
from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_assassin

from helpers import aliado_monstruo, pj_picaro


def _con_assassin(level=3):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_assassin(pj, level=level)
    return pj, trait


def test_assassinate_da_ventaja_en_iniciativa():
    pj, trait = _con_assassin(level=3)
    assert trait.ventaja_iniciativa() is True

    rng = random.Random(7)
    referencia = random.Random(7)
    esperado = max(d20(referencia), d20(referencia))
    orden = roll_initiative([pj], rng)
    assert orden == [pj]
    assert pj.initiative == esperado + pj.abilities.mod("dex")


def test_sin_assassin_la_iniciativa_sigue_siendo_un_d20():
    pj = pj_picaro(level=3)
    apply_rogue(pj, level=3)
    rng = random.Random(7)
    esperado = d20(random.Random(7))
    roll_initiative([pj], rng)
    assert pj.initiative == esperado + pj.abilities.mod("dex")


def test_la_ventaja_solo_la_pide_el_assassin():
    pj, _ = _con_assassin(level=3)
    monstruo = aliado_monstruo()
    assert not any(getattr(rasgo, "ventaja_iniciativa", None)
                   for rasgo in monstruo.traits)
    orden = roll_initiative([pj, monstruo], random.Random(3))
    assert len(orden) == 2
    assert any(c is pj for c in orden) and any(c is monstruo for c in orden)
