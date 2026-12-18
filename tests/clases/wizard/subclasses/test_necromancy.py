"""Tests para la subclase Escuela de Nigromancia (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    NecromancyFeatures,
    apply_necromancy,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestNecromancyRegistration:
    """Tests de registro y aplicación de la Escuela de Nigromancia."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_necromancy falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_necromancy(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_necromancy(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, NecromancyFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase y hechizos de escuela."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_necromancy(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, NecromancyFeatures)
        assert domain.name == "Escuela de Nigromancia"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, NecromancyFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_necromancy encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_necromancy(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestNecromancySchool:
    """Tests específicos Escuela de Nigromancia."""

    def test_placeholder(self, wizard_lista):
        """Placeholder - implementar tests específicos de Nigromancia."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_necromancy(pj, level=5, lista=wizard_lista)
        assert isinstance(domain, NecromancyFeatures)


class TestApplyClassNecromancy:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_necromancy_equivalente(self, wizard_lista):
        """apply_class('wizard', 'necromancy') == apply_wizard + apply_necromancy."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "necromancy", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_necromancy(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
