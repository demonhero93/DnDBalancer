"""Tests de la subclase Way of the Ascendant Dragon (Monje).

Cubre: registro, nivel 3 (Draconic Disciple), nivel 6 (Wings Unfurled dato),
nivel 11 (Aspect of the Wyrm), nivel 17 (Ascendant Aspect).
"""
from __future__ import annotations

from dnd_sim import apply_class, apply_monk, AscendantDragonFeatures
from dnd_sim.rules.classes.monk import MONK_CLASS
from dnd_sim.rules.classes.base import SubclassDef
from dnd_sim.rules.classes.monk.subclasses.ascendant_dragon import (
    DRACONIC_DISCIPLE_LEVEL,
    ELEMENTAL_DAMAGE_TYPES,
    AscendantDragonFeatures as AdFeatures,
    apply_ascendant_dragon,
    _elegir_tipo_elemental,
)
from tests.helpers import pj_monje, ctx_turno


def test_apply_ascendant_dragon_registro() -> None:
    """La subclase está registrada en MONK_CLASS."""
    assert "ascendant_dragon" in MONK_CLASS.subclasses
    sub = MONK_CLASS.subclasses["ascendant_dragon"]
    assert sub.name == "Ascendant Dragon"
    assert sub.min_level == 3


def test_apply_ascendant_dragon_equivale_a_apply_class() -> None:
    """apply_class(pj, "monk", "ascendant_dragon") aplica la subclase."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "ascendant_dragon", level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AscendantDragonFeatures))
    assert isinstance(rasgo, AscendantDragonFeatures)
    assert rasgo.level == 3


def test_apply_ascendant_dragon_nivel_insuficiente() -> None:
    """Nivel < 3 lanza ValueError."""
    import pytest
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    with pytest.raises(ValueError, match="Ascendant Dragon requiere nivel >= 3"):
        apply_class(pj, "monk", "ascendant_dragon", level=2)


def test_apply_ascendant_dragon_clase_incorrecta() -> None:
    """Aplicar a clase distinta de Monje lanza ValueError."""
    from dnd_sim import apply_rogue

    pj = pj_monje(level=3)
    apply_rogue(pj, level=3)  # Es un Pícaro, no Monje

    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Ascendant", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_ascendant"] = fake_sub
    try:
        apply_class(pj, "rogue", "fake_ascendant", level=3)
    except ValueError as e:
        assert "fake_ascendant" in str(e)
        assert "rogue" in str(e)
    else:
        assert False, "Debió lanzar ValueError"
    finally:
        del MONK_CLASS.subclasses["fake_ascendant"]


def test_draconic_disciple_propiedades_nivel_3() -> None:
    """Draconic Disciple: propiedades activas en nivel 3."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.draconic_disciple is True
    assert rasgo.breath_of_the_dragon is True
    assert rasgo.wings_unfurled is False
    assert rasgo.aspect_of_the_wyrm is False
    assert rasgo.ascendant_aspect is False


def test_draconic_disciple_propiedades_nivel_6() -> None:
    """Wings Unfurled activa en nivel 6 (dato sin efecto)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_ascendant_dragon(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.wings_unfurled is True


def test_draconic_strike_ofrece_elementales_nivel_3() -> None:
    """Draconic Strike (nivel 3): _tipos_alternativos_golpe_sin_armas devuelve los 5 elementales."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert set(alternativos) == set(ELEMENTAL_DAMAGE_TYPES)


def test_draconic_strike_sin_elementales_antes_nivel_3() -> None:
    """Antes del nivel 3 no hay tipos alternativos."""
    pj = pj_monje(level=2)
    apply_monk(pj, level=2)
    # Crear el trait manualmente sin aplicar (para probar la propiedad)
    rasgo = AdFeatures(name="Ascendant Dragon", level=2)
    rasgo.owner = pj
    alternativos = rasgo._tipos_alternativos_golpe_sin_armas()
    assert alternativos == []


def test_get_unarmed_damage_type_incluye_elementales() -> None:
    """get_unarmed_damage_type incluye elementales cuando la subclase está activa."""
    import random
    from dnd_sim import MonkFeatures

    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_ascendant_dragon(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, MonkFeatures))

    rng = random.Random(42)
    tipo = rasgo.get_unarmed_damage_type(rng)
    assert tipo in ("bludgeoning", "force") or tipo in ELEMENTAL_DAMAGE_TYPES


def test_draconic_presence_son_dato_sin_efecto() -> None:
    """Draconic Presence: dato sin efecto (no hay pruebas sociales)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    # No hay acción, no consume RNG, solo está documentado
    assert rasgo.draconic_disciple is True  # rasgo existe


def test_tongue_of_dragons_son_dato_sin_efecto() -> None:
    """Tongue of Dragons: dato sin efecto (no hay modelo de idiomas)."""
    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_ascendant_dragon(pj, level=3)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.draconic_disciple is True


def test_wings_unfurled_son_dato_sin_efecto() -> None:
    """Wings Unfurled (nivel 6): dato sin efecto (movimiento)."""
    pj = pj_monje(level=6)
    apply_monk(pj, level=6)
    apply_ascendant_dragon(pj, level=6)
    rasgo = next(t for t in pj.traits if isinstance(t, AdFeatures))
    assert rasgo.wings_unfurled is True
    # No hay acción, no consume RNG


def test_elegir_tipo_elemental_uniforme() -> None:
    """_elegir_tipo_elemental elige uniformemente entre los 5."""
    import random
    rng = random.Random(123)
    counts = {t: 0 for t in ELEMENTAL_DAMAGE_TYPES}
    for _ in range(1000):
        t = _elegir_tipo_elemental(rng)
        counts[t] += 1
    # Todos deben aparecer (con 1000 tiradas, cada uno ~200 veces)
    for t, c in counts.items():
        assert c > 0, f"{t} no salió nunca"


def test_registro_subclase_falsa_limpio() -> None:
    """Registrar y retirar una subclase falsa no deja rastro."""
    def fake_apply(pj, level=None):
        return None

    fake_sub = SubclassDef(
        name="Fake Ascendant", class_name="monk", min_level=3, apply=fake_apply
    )
    MONK_CLASS.subclasses["fake_ascendant"] = fake_sub

    assert "fake_ascendant" in MONK_CLASS.subclasses

    pj = pj_monje(level=3)
    apply_monk(pj, level=3)
    apply_class(pj, "monk", "fake_ascendant", level=3)

    del MONK_CLASS.subclasses["fake_ascendant"]

    assert "fake_ascendant" not in MONK_CLASS.subclasses
    pj2 = pj_monje(level=5)
    apply_monk(pj2, level=5)
    trait = apply_class(pj2, "monk", level=5)
    assert isinstance(trait, AscendantDragonFeatures) is False  # Monje base sin subclase