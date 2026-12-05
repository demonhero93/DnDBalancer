"""Tests de contrato para el registro de subclases del Monje.

Verifica que apply_class(pj, "monk") sin subclase funciona,
que una subclase desconocida da error, que exige nivel >= 3
y que no deja rastro al registrar/retirar una subclase falsa.
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, MonkFeatures
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk import MONK_CLASS
from tests.helpers import pj_monje


def test_apply_monk_sin_subclase() -> None:
    """apply_class(pj, "monk") equivale a apply_monk(pj)."""
    pj = pj_monje(level=5)
    trait = apply_class(pj, "monk", level=5)
    assert isinstance(trait, MonkFeatures)
    assert trait.level == 5


def test_apply_monk_subclase_desconocida() -> None:
    """Subclase no registrada lanza ValueError con opciones válidas."""
    pj = pj_monje(level=5)
    try:
        apply_class(pj, "monk", "no_existe", level=5)
    except ValueError as e:
        assert "no_existe" in str(e)
        assert "monk" in str(e)
    else:
        assert False, "Debió lanzar ValueError"


def test_apply_monk_subclase_nivel_insuficiente() -> None:
    """Subclase válida pero nivel < 3 lanza ValueError."""
    # Registrar una subclase falsa temporalmente
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Monk", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake"] = fake_sub
    try:
        pj = pj_monje(level=2)
        apply_class(pj, "monk", "fake", level=2)
    except ValueError as e:
        assert "Fake Monk requiere nivel >= 3" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake"]


def test_apply_monk_subclase_clase_incorrecta() -> None:
    """Subclase de Monje aplicada a clase distinta lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)  # Es un Pícaro, no Monje

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Monk", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake", level=3)
    except ValueError as e:
        assert "fake" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake"]


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    from dnd_sim import apply_monk

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Monk", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake"] = fake_sub

    # Verificar que se registró
    assert "fake" in MONK_CLASS.subclasses

    # Aplicar y verificar
    pj = pj_monje(level=3)
    apply_class(pj, "monk", "fake", level=3)

    # Retirar
    del MONK_CLASS.subclasses["fake"]

    # Verificar que no queda rastro
    assert "fake" not in MONK_CLASS.subclasses
    # Clase base sin subclase sigue funcionando
    pj2 = pj_monje(level=5)
    trait = apply_monk(pj2, level=5)
    assert isinstance(trait, MonkFeatures)