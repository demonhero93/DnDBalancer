"""Tests para la subclase Escuela de Evocación (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    EvocationFeatures,
    apply_evocation,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestEvocationRegistration:
    """Tests de registro y aplicación de la Escuela de Evocación."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_evocation falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_evocation(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_evocation(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, EvocationFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase y hechizos de escuela."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_evocation(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, EvocationFeatures)
        assert domain.name == "Escuela de Evocación"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, EvocationFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_evocation encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_evocation(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestEvocationSchool:
    """Tests específicos Escuela de Evocación."""

    def test_sculpt_spells_nivel_2(self, wizard_lista):
        """Sculpt Spells: 1 + nivel slot criaturas protegidas."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_evocation(pj, level=5, lista=wizard_lista)

        assert domain.sculpt_spells_count(1) == 2
        assert domain.sculpt_spells_count(3) == 4
        assert domain.sculpt_spells_count(5) == 6

    def test_potent_cantrip_nivel_6(self, wizard_lista):
        """Nivel 6+: trucos evocación save exitoso = daño mínimo (mitad)."""
        pj = make_pj(level=6)
        apply_wizard(pj, level=6, lista=wizard_lista)
        domain = apply_evocation(pj, level=6, lista=wizard_lista)

        # Save falla: daño normal
        assert domain.potent_cantrip_damage(10, False) == 10
        # Save exitoso: mitad redondeado arriba, mínimo 1
        assert domain.potent_cantrip_damage(10, True) == 5
        assert domain.potent_cantrip_damage(1, True) == 1
        assert domain.potent_cantrip_damage(3, True) == 2

    def test_empowered_evocation_nivel_10(self, wizard_lista):
        """Nivel 10+: +mod INT a daño evocación."""
        pj = make_pj(level=10)
        pj.abilities.int = 18  # +4
        apply_wizard(pj, level=10, lista=wizard_lista)
        domain = apply_evocation(pj, level=10, lista=wizard_lista)

        assert domain.empowered_evocation_bonus() == 4

    def test_overchannel_nivel_14(self, wizard_lista):
        """Nivel 14+: maximizar daño evocación 1-5 (1/LR), daño necrótico."""
        pj = make_pj(level=14)
        apply_wizard(pj, level=14, lista=wizard_lista)
        domain = apply_evocation(pj, level=14, lista=wizard_lista)

        assert domain.can_overchannel(3, None, None) is True
        assert domain.can_overchannel(6, None, None) is False  # nivel 6 no elegible
        assert domain.can_overchannel(1, None, None) is True

        # Marcar usado
        domain.overchannel_used = True
        assert domain.can_overchannel(3, None, None) is False


class TestApplyClassEvocation:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_evocation_equivalente(self, wizard_lista):
        """apply_class('wizard', 'evocation') == apply_wizard + apply_evocation."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "evocation", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_evocation(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
