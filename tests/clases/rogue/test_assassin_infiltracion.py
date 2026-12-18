"""Infiltration Expertise: datos sin efecto de la subclase Assassin."""

from __future__ import annotations

from dnd_sim.rules.classes.rogue import apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_assassin
from dnd_sim.rules.classes.rogue.subclasses.assassin import AssassinFeatures
from helpers import RngExplota, pj_picaro


def test_infiltration_expertise_solo_desde_nivel_9():
    pj = pj_picaro(level=8)
    apply_rogue(pj, level=8)
    trait8 = apply_assassin(pj, level=8)
    assert trait8.masterful_mimicry is False
    assert trait8.roving_aim is False

    pj9 = pj_picaro(level=9)
    apply_rogue(pj9, level=9)
    trait9 = apply_assassin(pj9, level=9)
    assert trait9.masterful_mimicry is True
    assert trait9.roving_aim is True


def test_infiltration_expertise_no_consume_rng():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    trait = apply_assassin(pj, level=9, rng=RngExplota())
    assert trait.masterful_mimicry is True


def test_infiltration_expertise_no_anade_hooks_ni_estado_al_pj():
    pj = pj_picaro(level=9)
    apply_rogue(pj, level=9)
    apply_assassin(pj, level=9)
    assert "modify_check_modifiers" not in AssassinFeatures.__dict__
    # speed ahora es dict por defecto; verificar que está vacío
    assert getattr(pj, "speed", {}) == {}
    assert not hasattr(pj, "disguise")
