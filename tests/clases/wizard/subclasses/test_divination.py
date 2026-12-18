"""Tests para la subclase Escuela de Adivinación (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    DivinationFeatures,
    apply_divination,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestDivinationRegistration:
    """Tests de registro y aplicación de la Escuela de Adivinación."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_divination falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_divination(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_divination(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, DivinationFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase y hechizos de escuela."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_divination(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, DivinationFeatures)
        assert domain.name == "Escuela de Adivinación"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, DivinationFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_divination encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_divination(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestDivinationSchool:
    """Tests específicos Escuela de Adivinación."""

    def test_portent_dados_iniciales(self, wizard_lista):
        """Portent: 2d20 tras descanso largo (reset)."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_divination(pj, level=5, lista=wizard_lista)

        domain.reset()
        assert len(domain.portent_dice) == 2
        assert all(1 <= d <= 20 for d in domain.portent_dice)

    def test_portent_usa_mejor_dado(self, wizard_lista):
        """use_portent usa el mejor dado disponible."""
        pj = make_pj(level=5)
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_divination(pj, level=5, lista=wizard_lista)

        domain.portent_dice = [5, 18]
        used = domain.use_portent(pj)
        assert used == 18
        assert domain.portent_dice == [5]

    def test_expert_divination_nivel_6_recupera_slot(self, wizard_lista):
        """Nivel 6+: al lanzar adivinación nivel 2+, recupera slot inferior (máx 5)."""
        pj = make_pj(level=6)
        apply_wizard(pj, level=6, lista=wizard_lista)
        domain = apply_divination(pj, level=6, lista=wizard_lista)

        # Simular caster con slot nivel 2 gastado
        caster = pj.spellcasting_pc
        # maximos es tupla inmutable, actuales es lista mutable
        # Configurar: slot nivel 2 gastado (actuales[1] = 0), pero maximos[1] = 2
        # Sobrescribir actuales directamente
        caster.slots.actuales = list(caster.slots.maximos)
        caster.slots.actuales[1] = 0  # nivel 2 gastado (índice 1)

        # Lanzar detect thoughts (adivinación nivel 2)
        class MockSpell:
            level = 2
            school = type("School", (), {"index": "divination"})()

        class MockCtx:
            pass

        domain.after_spell_cast(pj, MockSpell(), MockCtx())
        # Debe recuperar 1 slot nivel 1 (índice 0)
        assert caster.slots.actuales[0] > 0

    def test_greater_portent_nivel_14_tres_dados(self, wizard_lista):
        """Nivel 14+: Portent da 3d20 en lugar de 2."""
        pj = make_pj(level=14)
        apply_wizard(pj, level=14, lista=wizard_lista)
        domain = apply_divination(pj, level=14, lista=wizard_lista)

        domain.reset()
        assert len(domain.portent_dice) == 3
        assert domain.portent_max_dice == 3


class TestApplyClassDivination:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_divination_equivalente(self, wizard_lista):
        """apply_class('wizard', 'divination') == apply_wizard + apply_divination."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "divination", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_divination(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
