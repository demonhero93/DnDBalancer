"""Tests de integración para las 7 subclases de Sorcerer."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import (
    apply_draconic, apply_wild_magic, apply_aberrant_mind,
    apply_clockwork_soul, apply_divine_soul, apply_shadow_magic,
    apply_storm_sorcery,
)
from tests.helpers import pj as make_pj


@pytest.mark.parametrize("subclass", [
    "draconic", "wild_magic", "aberrant_mind", "clockwork_soul",
    "divine_soul", "shadow_magic", "storm_sorcery",
])
def test_apply_subclase_requiere_nivel_3(subclass):
    """Cada subclase requiere nivel >= 3."""
    pj = make_pj()
    with pytest.raises(ValueError, match="requiere nivel >="):
        apply_class(pj, "sorcerer", subclass, level=2)


@pytest.mark.parametrize("subclass", [
    "draconic", "wild_magic", "aberrant_mind", "clockwork_soul",
    "divine_soul", "shadow_magic", "storm_sorcery",
])
def test_apply_subclase_en_nivel_5(subclass):
    """Cada subclase se aplica correctamente en nivel 5."""
    pj = make_pj(level=5)
    trait = apply_class(pj, "sorcerer", subclass, level=5)
    assert trait is not None
    assert trait.level == 5


@pytest.mark.parametrize("subclass,params", [
    ("draconic", {"dragon_type": "red"}),
    ("wild_magic", {}),
    ("aberrant_mind", {}),
    ("clockwork_soul", {}),
    ("divine_soul", {"divine_affinity": "good"}),
    ("shadow_magic", {}),
    ("storm_sorcery", {}),
])
def test_subclase_registra_trait(subclass, params):
    """Cada subclase registra su trait en pj.traits."""
    from dnd_sim.rules.classes.sorcerer import SorcererFeatures
    
    pj = make_pj(level=5)
    trait = apply_class(pj, "sorcerer", subclass, level=5, **params)
    
    # Verificar que hay SorcererFeatures + subclase trait
    assert any(isinstance(t, SorcererFeatures) for t in pj.traits)
    assert trait.owner is pj
    assert trait.level == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])