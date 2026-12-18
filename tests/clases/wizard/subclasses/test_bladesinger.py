"""Tests para la subclase Bladesinger (TCE)."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.classes.wizard import (
    WizardFeatures,
    apply_wizard,
)
from dnd_sim.rules.classes.wizard.subclasses import (
    BladesingerFeatures,
    apply_bladesinger,
)
from tests.helpers import _firmas
from tests.helpers import pj as make_pj


# Fixture compartida: lista de hechizos wizard
@pytest.fixture(scope="module")
def wizard_lista():
    return load_class_spell_list("wizard", cache_dir="cache/classes")


class TestBladesingerRegistration:
    """Tests de registro y aplicación de Bladesinger."""

    def test_apply_subclase_requiere_wizard_base(self):
        """apply_bladesinger falla si no hay WizardFeatures base."""
        pj = make_pj()
        with pytest.raises(ValueError, match="WizardFeatures base"):
            apply_bladesinger(pj, level=5)

    def test_apply_subclase_nivel_insuficiente_retorna_none(self, wizard_lista):
        """Nivel < 2 retorna None sin añadir trait."""
        pj = make_pj()
        apply_wizard(pj, level=1, lista=wizard_lista)
        result = apply_bladesinger(pj, level=1, lista=wizard_lista)
        assert result is None
        assert not any(isinstance(t, BladesingerFeatures) for t in pj.traits)

    def test_apply_subclase_añade_trait_y_hechizos(self, wizard_lista):
        """Nivel >= 2 añade trait de subclase."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_bladesinger(pj, level=5, lista=wizard_lista)

        assert isinstance(domain, BladesingerFeatures)
        assert domain.name == "Bladesinger"
        assert domain.level == 5
        assert domain.owner is pj
        assert any(isinstance(t, BladesingerFeatures) for t in pj.traits)

    def test_apply_subclase_encadena_hooks(self, wizard_lista):
        """apply_bladesinger encadena hooks en WizardFeatures base."""
        pj = make_pj()
        apply_wizard(pj, level=5, lista=wizard_lista)
        base = next(t for t in pj.traits if isinstance(t, WizardFeatures))

        apply_bladesinger(pj, level=5, lista=wizard_lista)

        assert (
            hasattr(base, "modify_incoming_damage")
            or hasattr(base, "grant_ability_check_bonus")
            or hasattr(base, "grant_save_advantage")
            or hasattr(base, "grant_ac_modifiers")
            or hasattr(base, "grant_save_bonus")
            or hasattr(base, "after_spell_cast")
            or hasattr(base, "after_dealing_hit")
        )


class TestBladesinger:
    """Tests específicos Bladesinger (TCE)."""

    def test_bladesong_usos_igual_pb(self, wizard_lista):
        """Bladesong usos = PB."""
        pj = make_pj(level=5)  # PB = 3
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_bladesinger(pj, level=5, lista=wizard_lista)

        assert domain.bladesong_uses_max == 3
        assert domain.bladesong_uses_current == 3

    def test_bladesong_bonus_ac_int_mod_min_1(self, wizard_lista):
        """Bladesong: +INT a AC (mín +1)."""
        pj = make_pj(level=5)
        pj.abilities.int = 16  # +3
        apply_wizard(pj, level=5, lista=wizard_lista)
        domain = apply_bladesinger(pj, level=5, lista=wizard_lista)

        domain.bladesong_active = True
        assert domain.get_bladesong_ac_bonus() == 3

        # INT 8 = -1 -> mínimo +1
        pj2 = make_pj(level=5)
        pj2.abilities.int = 8
        apply_wizard(pj2, level=5, lista=wizard_lista)
        domain2 = apply_bladesinger(pj2, level=5, lista=wizard_lista)
        domain2.bladesong_active = True
        assert domain2.get_bladesong_ac_bonus() == 1

    def test_extra_attack_nivel_6(self, wizard_lista):
        """Nivel 6+: Extra Attack (2 ataques, 1 puede ser truco)."""
        pj = make_pj(level=6)
        apply_wizard(pj, level=6, lista=wizard_lista)
        domain = apply_bladesinger(pj, level=6, lista=wizard_lista)

        assert domain.extra_attack_granted is True

    def test_song_of_defense_nivel_10(self, wizard_lista):
        """Nivel 10+: reacción, gasta slot, reduce 5×nivel slot."""
        pj = make_pj(level=10)
        apply_wizard(pj, level=10, lista=wizard_lista)
        domain = apply_bladesinger(pj, level=10, lista=wizard_lista)

        domain.bladesong_active = True
        caster = pj.spellcasting_pc
        # Poner solo 1 slot nivel 3 disponible, cero en niveles superiores
        caster.slots.actuales = [0] * len(caster.slots.actuales)
        caster.slots.actuales[2] = 1  # 1 slot nivel 3

        class MockCtx:
            rng = None

        reduced = domain.apply_song_of_defense(pj, 30, MockCtx(), None)
        # Slot nivel 3 -> reduce 15
        assert reduced == 15
        assert caster.slots.actuales[2] == 0  # slot gastado

    def test_song_of_victory_nivel_14(self, wizard_lista):
        """Nivel 14+: +INT mod (mín +1) a daño arma cuerpo a cuerpo."""
        pj = make_pj(level=14)
        pj.abilities.int = 18  # +4
        apply_wizard(pj, level=14, lista=wizard_lista)
        domain = apply_bladesinger(pj, level=14, lista=wizard_lista)

        domain.bladesong_active = True
        assert domain.get_song_of_victory_bonus() == 4


class TestApplyClassBladesinger:
    """Tests de equivalencia apply_class vs apply sueltos."""

    def test_apply_class_wizard_bladesinger_equivalente(self, wizard_lista):
        """apply_class('wizard', 'bladesinger') == apply_wizard + apply_bladesinger."""
        a = make_pj()
        b = make_pj()
        apply_class(
            a, "wizard", "bladesinger", level=5, lista=wizard_lista, skills=("arcana", "history")
        )
        apply_wizard(b, level=5, lista=wizard_lista, skills=("arcana", "history"))
        apply_bladesinger(b, level=5, lista=wizard_lista)

        assert _firmas(a) == _firmas(b)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
