"""Tests para la subclase Order of Scribes (TCE)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    ScribesFeatures,
    apply_scribes,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestScribesRegistration:
    """Tests de registro y aplicación de Order of Scribes."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_scribes falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_scribes(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_scribes(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, ScribesFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_scribes(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, ScribesFeatures)
        assert domain.name == "Order of Scribes"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, ScribesFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_scribes encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_scribes(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestScribes:
    """Tests específicos Order of Scribes (TCE)."""

    def test_wizardly_quill_nivel_2(self, wizard_lista):
        """Nivel 2: Wizardly Quill (dato sin efecto)."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_scribes(pj, level=5, lista=wizard_lista)

        assert domain.has_quill is True

    def test_awakened_spellbook_cambio_tipo_dano(self, wizard_lista):
        """Awakened Spellbook: cambio tipo daño mismo nivel en spellbook."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_scribes(pj, level=5, lista=wizard_lista)

        assert domain.spellbook_awakened is True
        assert domain.can_swap_damage_type is not None

    def test_manifest_mind_nivel_6(self, wizard_lista):
        """Nivel 6: Manifest Mind (PB uses/LR, castea desde mente)."""
        pj = make_pj(level=6)
        apply_wizard(pj, level=6, lista=wizard_lista)
        domain = apply_scribes(pj, level=6, lista=wizard_lista)

        assert domain.manifest_mind_uses_max == 1
        assert domain.manifest_mind_cast_uses_max == 3  # PB nivel 6

    def test_one_with_word_nivel_14(self, wizard_lista):
        """Nivel 14: One with the Word - previene TODO daño, pierde spells."""
        pj = make_pj(level=14)
        apply_wizard(pj, level=14, lista=wizard_lista)
        domain = apply_scribes(pj, level=14, lista=wizard_lista)

        domain.manifest_mind_active = True
        # Verificar que puede activarse
        assert domain.can_one_with_word(pj, None, None) is True


class TestApplyClassScribes:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_scribes_equivalente(self, wizard_lista):
        """apply_class('wizard', 'scribes') == apply_wizard + apply_scribes."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "scribes", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_scribes(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
