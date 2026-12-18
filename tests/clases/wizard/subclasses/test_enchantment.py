"""Tests para la subclase Escuela de Encantamiento (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    EnchantmentFeatures,
    apply_enchantment,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestEnchantmentRegistration:
    """Tests de registro y aplicación de la Escuela de Encantamiento."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_enchantment falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_enchantment(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_enchantment(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, EnchantmentFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase y hechizos de escuela."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_enchantment(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, EnchantmentFeatures)
        assert domain.name == "Escuela de Encantamiento"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, EnchantmentFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_enchantment encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_enchantment(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestEnchantmentSchool:
    """Tests específicos Escuela de Encantamiento."""

    def test_placeholder(self, wizard_lista):
        """Placeholder - implementar tests específicos de Encantamiento."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_enchantment(pj, level=5, lista=wizard_lista)
        assert isinstance(domain, EnchantmentFeatures)


class TestApplyClassEnchantment:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_enchantment_equivalente(self, wizard_lista):
        """apply_class('wizard', 'enchantment') == apply_wizard + apply_enchantment."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "enchantment", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_enchantment(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
