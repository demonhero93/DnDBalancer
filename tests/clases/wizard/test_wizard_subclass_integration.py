"""Tests de equivalencia apply_class vs apply sueltos para todas las subclases de Wizard."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.wizard import (
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    apply_abjuration,
    apply_divination,
    apply_evocation,
    apply_illusion,
    apply_necromancy,
    apply_transmutation,
    apply_enchantment,
    apply_bladesinger,
    apply_scribes,
    apply_war,
)
from dnd_sim.data.class_spells import load_class_spell_list
from tests.helpers import pj as make_pj, _firmas


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


SUBCLASES_WIZARD = [
    "abjuration", "divination", "evocation", "illusion",
    "necromancy", "transmutation", "enchantment",
    "bladesinger", "scribes", "war",
]


class TestApplyClassWizardSubclases:
    """Tests de equivalencia apply_class vs apply sueltos."""

    @pytest.mark.parametrize("subclase", SUBCLASES_WIZARD)
    def test_apply_class_wizard_subclase_equivalente(self, subclase, wizard_lista):
        """apply_class('wizard', subclase) == apply_wizard + apply_<subclase>."""
        a = make_pj()
        b = make_pj()
        apply_class(a, "wizard", subclase, level=5, lista=wizard_lista,
                    skills=("arcana", "history"))
        apply_wizard(b, level=5, lista=wizard_lista,
                     skills=("arcana", "history"))

        # Importar y aplicar subclase
        from dnd_sim.rules.classes.wizard.subclasses import __dict__ as sub_dict
        apply_sub = sub_dict.get(f"apply_{subclase}")
        if apply_sub:
            apply_sub(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])