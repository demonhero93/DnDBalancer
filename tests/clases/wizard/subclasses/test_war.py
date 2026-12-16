"""Tests para la subclase War Magic (XGE)."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    WarMagicFeatures, apply_war,
)
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.conditions import Condition, ConditionInstance
from tests.helpers import pj as make_pj, _firmas


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestWarMagicRegistration:
    """Tests de registro y aplicación de War Magic."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_war falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_war(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_war(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, WarMagicFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_war(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, WarMagicFeatures)
        assert domain.name == "War Magic"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, WarMagicFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_war encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_war(pj, level=5, lista=wizard_lista)

        assert hasattr(base, "modify_incoming_damage") or \
               hasattr(base, "grant_ability_check_bonus") or \
               hasattr(base, "grant_save_advantage") or \
               hasattr(base, "grant_ac_modifiers") or \
               hasattr(base, "grant_save_bonus") or \
               hasattr(base, "after_spell_cast") or \
               hasattr(base, "after_dealing_hit")


class TestWarMagic:
    """Tests específicos War Magic (XGE)."""

    def test_tactical_wit_bonus_iniciativa(self, wizard_lista):
        """Tactical Wit: bonus a initiative = INT mod."""
        pj = make_pj(level=5)
        pj.abilities.int = 16  # +3
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_war(pj, level=5, lista=wizard_lista)

        assert domain.tactical_wit_bonus == 3
        assert domain.get_initiative_bonus() == 3

    def test_arcane_deflection_nivel_2(self, wizard_lista):
        """Arcane Deflection: reacción +2 AC o +4 save, penalty solo cantrips."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_war(pj, level=5, lista=wizard_lista)

        assert domain.can_arcane_deflection(pj, None, None) is True

    def test_power_surge_nivel_6(self, wizard_lista):
        """Nivel 6: Power Surge pool = INT mod (mín 1), +force damage = half level."""
        pj = make_pj(level=6)
        pj.abilities.int = 16  # +3
        apply_wizard(pj, level=6, lista=wizard_lista)
        domain = apply_war(pj, level=6, lista=wizard_lista)

        assert domain.power_surges_max == 3
        assert domain.power_surges_current == 1  # long rest reset

        # Gastar surge
        class MockCtx:
            rng = None

        extra = domain.spend_power_surge(pj, MockCtx(), None)
        assert extra == 3  # half level 6 = 3
        assert domain.power_surges_current == 0

    def test_durable_magic_nivel_10(self, wizard_lista):
        """Nivel 10: concentrando -> +2 AC y +2 a todos los saves."""
        from dnd_sim.rules.conditions import Condition, ConditionInstance
        pj = make_pj(level=10)
        apply_wizard(pj, level=10, lista=wizard_lista)
        domain = apply_war(pj, level=10, lista=wizard_lista)

        # Sin concentración
        assert domain.get_durable_magic_ac_bonus() == 0
        assert domain.get_durable_magic_save_bonus() == 0

        # Con concentración - aplicar condición CONCENTRATION
        pj.conditions.add(ConditionInstance(condition=Condition.CONCENTRATION, source=pj, remaining_rounds=10))
        assert domain.get_durable_magic_ac_bonus() == 2
        assert domain.get_durable_magic_save_bonus() == 2

    def test_deflecting_shroud_nivel_14(self, wizard_lista):
        """Nivel 14: al usar Arcane Deflection, force damage a 3 criaturas 60 ft."""
        pj = make_pj(level=14)
        apply_wizard(pj, level=14, lista=wizard_lista)
        domain = apply_war(pj, level=14, lista=wizard_lista)

        # Simular uso de Arcane Deflection
        class MockCtx:
            rng = None
            deflecting_shroud_targets = []  # necesario para que apply_deflecting_shroud configure damage

        ctx = MockCtx()
        domain.use_arcane_deflection(pj, "ac", ctx, None)
        # Verificar que se configuró deflecting shroud en ctx
        assert hasattr(ctx, "deflecting_shroud_damage")
        assert ctx.deflecting_shroud_damage == 7  # half level 14


class TestApplyClassWarMagic:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_war_equivalente(self, wizard_lista):
        """apply_class('wizard', 'war') == apply_wizard + apply_war."""
        a = make_pj()
        b = make_pj()
        apply_class(a, "wizard", "war", level=5, lista=wizard_lista,
                    skills=("arcana", "history"))
        apply_wizard(b, level=5, lista=wizard_lista,
                     skills=("arcana", "history"))
        apply_war(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])