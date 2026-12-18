"""Tests para la subclase Escuela de Abjuración (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    AbjurationFeatures,
    apply_abjuration,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestAbjurationRegistration:
    """Tests de registro y aplicación de la Escuela de Abjuración."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_abjuration falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_abjuration(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_abjuration(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, AbjurationFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase y hechizos de escuela."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_abjuration(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, AbjurationFeatures)
        assert domain.name == "Escuela de Abjuración"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, AbjurationFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_abjuration encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_abjuration(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestAbjurationSchool:
    """Tests específicos Escuela de Abjuración."""

    def test_arcane_ward_calculo(self, wizard_lista):
        """Arcane Ward: PG temporales = 2 × nivel + mod INT."""
        pj = make_pj(level=5)
        pj.abilities.int = 16  # +3
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_abjuration(pj, level=5, lista=wizard_lista)

        assert domain.arcane_ward_max == 2 * 5 + 3  # 13
        assert domain.arcane_ward_current == 13

    def test_arcane_ward_recarga_al_lanzar_abjuracion(self, wizard_lista):
        """Lanzar abjuración nivel 1+ recarga ward +2 × nivel slot."""
        pj = make_pj(level=5)
        pj.abilities.int = 16
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_abjuration(pj, level=5, lista=wizard_lista)

        # Gastar ward
        domain.arcane_ward_current = 5
        # Lanzar shield (nivel 1)
        domain.recharge_ward(1)
        assert domain.arcane_ward_current == 7  # 5 + 2*1

        # No excede máximo
        domain.recharge_ward(5)
        assert domain.arcane_ward_current == 13  # max

    def test_projected_ward_nivel_6_aliados(self, wizard_lista):
        """Nivel 6+: Projected Ward absorbe daño a aliados (ward > 0)."""
        pj = make_pj(level=6)
        pj.abilities.int = 16
        apply_wizard(pj, level=6, lista=wizard_lista)
        domain = apply_abjuration(pj, level=6, lista=wizard_lista)

        domain.arcane_ward_current = 10
        # Simular daño a aliado - hook modify_incoming_damage
        # Usar PlayerCharacter en lugar de Combatant (que no tiene 'level')
        aliado = make_pj(level=5, max_hp=20, ac=14)
        # En simulación sin posiciones, _es_aliado_vivo retorna True para aliados
        result = domain.modify_incoming_damage(aliado, 15, None, pj, None)
        # Ward absorbe 10, quedan 5
        assert result == 5
        assert domain.arcane_ward_current == 0

    def test_improved_abjuration_nivel_10_counterspell(self, wizard_lista):
        """Nivel 10+: +competencia a tiradas de característica (counterspell/dispel)."""
        pj = make_pj(level=10)
        apply_wizard(pj, level=10, lista=wizard_lista)
        domain = apply_abjuration(pj, level=10, lista=wizard_lista)

        class MockCtx:
            action_name = "counterspell"

        bonus = domain.grant_ability_check_bonus(pj, "int", MockCtx())
        assert bonus == 4  # proficiency bonus nivel 10

    def test_spell_resistance_nivel_14(self, wizard_lista):
        """Nivel 14+: ventaja en saves vs hechizos, resistencia a daño de hechizos."""
        pj = make_pj(level=14)
        apply_wizard(pj, level=14, lista=wizard_lista)
        domain = apply_abjuration(pj, level=14, lista=wizard_lista)

        class MockSource:
            spellcasting_pc = True

        class MockCtx:
            source = MockSource()

        # Ventaja en saves
        assert domain.grant_save_advantage(pj, "dex", MockCtx()) is True
        assert domain.grant_save_advantage(pj, "con", MockCtx()) is True


class TestApplyClassAbjuration:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_abjuration_equivalente(self, wizard_lista):
        """apply_class('wizard', 'abjuration') == apply_wizard + apply_abjuration."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "abjuration", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_abjuration(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
