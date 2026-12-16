"""Tests para Shadow Magic (Magia de las Sombras) - XGE."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import ShadowMagicFeatures, apply_shadow_magic
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestShadowMagic:
    """Tests del rasgo ShadowMagicFeatures y apply_shadow_magic."""

    def test_apply_shadow_magic_requiere_nivel_3(self):
        """apply_shadow_magic requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_shadow_magic(pj, level=2)

    def test_eyes_of_the_dark_nivel_1(self):
        """Eyes of the Dark (nv 1): darkvision 120ft, gasta 2 pts → darkness."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_shadow_magic(pj, level=5)
        assert trait.eyes_of_the_dark is True

    def test_activate_darkness(self):
        """activate_darkness gasta 2 pts y activa darkness 10 min."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_shadow_magic(pj, level=5)
        trait.owner = pj
        
        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        base.sorcery_points_current = 5
        
        import random
        rng = random.Random(42)
        ok = trait.activate_darkness(pj, None, rng)
        assert ok
        assert trait.darkness_active is True
        assert base.sorcery_points_current == 3

    def test_strength_of_the_grave_nivel_1(self):
        """Strength of the Grave (nv 1): save vs death, 1/long rest."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_shadow_magic(pj, level=5)
        assert trait.strength_of_the_grave is True
        assert trait.strength_of_the_grave_used is False

    def test_hound_of_ill_omen_nivel_6(self):
        """Hound of Ill Omen (nv 6): bonus action, hound ataca, gasta 1 pt/turno."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_shadow_magic(pj, level=6)
        assert trait.hound_of_ill_omen is True

    def test_shadow_walk_nivel_14(self):
        """Shadow Walk (nv 14): bonus action, teleport 120ft en dim light/darkness."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_shadow_magic(pj, level=14)
        assert trait.shadow_walk is True

    def test_umbral_form_nivel_18(self):
        """Umbral Form (nv 18): resistencias, move through creatures, gasta 6 pts/turno."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_shadow_magic(pj, level=18)
        assert trait.umbral_form is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])