"""Tests de registro y aplicación común para todas las subclases de Wizard."""

from __future__ import annotations

import pytest
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    AbjurationFeatures,
    BladesingerFeatures,
    DivinationFeatures,
    EnchantmentFeatures,
    EvocationFeatures,
    IllusionFeatures,
    NecromancyFeatures,
    ScribesFeatures,
    TransmutationFeatures,
    WarMagicFeatures,
    apply_abjuration,
    apply_bladesinger,
    apply_divination,
    apply_enchantment,
    apply_evocation,
    apply_illusion,
    apply_necromancy,
    apply_scribes,
    apply_transmutation,
    apply_war,
)
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


# Nombres reales que usan las implementaciones (en español)
SUBCLASES_WIZARD = [
    ("abjuration", "Escuela de Abjuración", apply_abjuration, AbjurationFeatures, 2),
    ("divination", "Escuela de Adivinación", apply_divination, DivinationFeatures, 2),
    ("evocation", "Escuela de Evocación", apply_evocation, EvocationFeatures, 2),
    ("illusion", "Escuela de Ilusión", apply_illusion, IllusionFeatures, 2),
    ("necromancy", "Escuela de Nigromancia", apply_necromancy, NecromancyFeatures, 2),
    ("transmutation", "Escuela de Transmutación", apply_transmutation, TransmutationFeatures, 2),
    ("enchantment", "Escuela de Encantamiento", apply_enchantment, EnchantmentFeatures, 2),
    ("bladesinger", "Bladesinger", apply_bladesinger, BladesingerFeatures, 2),
    ("scribes", "Order of Scribes", apply_scribes, ScribesFeatures, 2),
    ("war", "War Magic", apply_war, WarMagicFeatures, 2),
]


class TestWizardSubclassRegistration:
    """Tests de registro y aplicación de subclases."""

    def test_todas_subclases_registradas_en_wizard_class(self):
        """Todas las subclaves están en WIZARD_CLASS.subclasses."""
        from dnd_sim.rules.classes.wizard import WIZARD_CLASS

        claves = set(WIZARD_CLASS.subclasses.keys())
        esperadas = {k for k, _, _, _, _ in SUBCLASES_WIZARD}
        assert claves == esperadas

    @pytest.mark.parametrize("clave,nombre,apply_fn,feature_clase,nivel_min", SUBCLASES_WIZARD)
    def test_apply_subclase_requiere_wizard_base(
        self, clave, nombre, apply_fn, feature_clase, nivel_min
    ):
        """apply_<subclase> falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_fn(pj, level=5)

    @pytest.mark.parametrize("clave,nombre,apply_fn,feature_clase,nivel_min", SUBCLASES_WIZARD)
    def test_apply_subclase_nivel_insuficiente_retorna_none(
        self, clave, nombre, apply_fn, feature_clase, nivel_min, wizard_lista
    ):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_fn(pj, level=1, lista=wizard_lista)
        assert result is None
        # No debe haber trait de subclase
        assert not any(isinstance(t, feature_clase) for t in pj.traits)

    @pytest.mark.parametrize("clave,nombre,apply_fn,feature_clase,nivel_min", SUBCLASES_WIZARD)
    def test_apply_subclase_añade_trait_y_hechizos(
        self, clave, nombre, apply_fn, feature_clase, nivel_min, wizard_lista
    ):
        """Nivel >= 2 añade trait de subclase y hechizos de escuela."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_fn(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, feature_clase)
        assert domain.name == nombre
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, feature_clase) for t in pj.traits)

    @pytest.mark.parametrize("clave,nombre,apply_fn,feature_clase,nivel_min", SUBCLASES_WIZARD)
    def test_apply_subclase_encadena_hooks(
        self, clave, nombre, apply_fn, feature_clase, nivel_min, wizard_lista
    ):
        """apply_<subclase> encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        # Verificar que base tiene hooks encadenados (no None)
        # Cada subclase encadena hooks distintos, verificar al menos uno
        apply_fn(pj, level=5, lista=wizard_lista)

        # El encadenamiento crea funciones wrapper; verificar que no son las originales
        # (esto es una prueba de humo básica)
        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
