"""Contrato de subclases del Pícaro (registro y subclase falsa)."""
from __future__ import annotations

import pytest

from dnd_sim.rules.classes import apply_class
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.rogue import ROGUE_CLASS

from helpers import pj_picaro


def _registrar_subclase_falsa():
    def _apply(pj, level=None, **kwargs):
        pj.subclase_falsa = "ok"

    ROGUE_CLASS.subclasses["falsa"] = SubclassDef(
        name="Falsa", class_name="rogue", min_level=3, apply=_apply)
    return ROGUE_CLASS.subclasses


def test_subclase_falsa_se_aplica_desde_nivel_3():
    registro = _registrar_subclase_falsa()
    try:
        pj = pj_picaro(level=3)
        apply_class(pj, "rogue", "falsa")
        assert pj.subclase_falsa == "ok"
    finally:
        registro.pop("falsa", None)


def test_subclase_falsa_se_rechaza_por_debajo_de_nivel_3():
    registro = _registrar_subclase_falsa()
    try:
        with pytest.raises(ValueError, match="requiere nivel >= 3"):
            apply_class(pj_picaro(level=2), "rogue", "falsa")
    finally:
        registro.pop("falsa", None)


def test_subclase_desconocida_se_rechaza_con_la_lista():
    with pytest.raises(ValueError, match="no es una subclase"):
        apply_class(pj_picaro(level=3), "rogue", "arcane_trickster")


def test_el_registro_de_subclases_incluye_assassin():
    assert "assassin" in ROGUE_CLASS.subclasses
