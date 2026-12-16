"""Tests para Divine Soul (Alma Divina) - XGE."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import DivineSoulFeatures, apply_divine_soul, DIVINE_SOUL_AFFINITY_SPELLS
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestDivineSoul:
    """Tests del rasgo DivineSoulFeatures y apply_divine_soul."""

    def test_apply_divine_soul_requiere_nivel_3(self):
        """apply_divine_soul requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_divine_soul(pj, level=2)

    def test_divine_affinity_opciones(self):
        """Afinidades válidas: good, evil, law, chaos, neutrality."""
        for affinity, spell in DIVINE_SOUL_AFFINITY_SPELLS.items():
            pj = _pj_sorcerer_nivel_5()
            trait = apply_divine_soul(pj, level=5, divine_affinity=affinity)
            assert trait.divine_affinity == affinity
            assert trait.get_affinity_spell() == spell

    def test_divine_affinity_invalida_da_error(self):
        """Afinidad inválida da ValueError."""
        pj = _pj_sorcerer_nivel_5()
        with pytest.raises(ValueError, match="Afinidad divina inválida"):
            apply_divine_soul(pj, level=5, divine_affinity="fake")

    def test_favored_by_the_gods_nivel_1(self):
        """Favored by the Gods (nv 1): +2d4 a save/attack fallido, 1/short rest."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_divine_soul(pj, level=5)
        assert trait.favored_by_the_gods is True
        assert trait.favored_by_the_gods_used is False

    def test_use_favored_by_the_gods(self):
        """use_favored_by_the_gods consume el uso."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_divine_soul(pj, level=5)
        
        import random
        rng = random.Random(42)
        bonus = trait.use_favored_by_the_gods(pj, None, rng)
        assert bonus > 0
        assert trait.favored_by_the_gods_used is True

    def test_favored_by_the_gods_una_vez_por_descanso_corto(self):
        """Favored by the Gods se recarga en short rest."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_divine_soul(pj, level=5)
        import random
        trait.use_favored_by_the_gods(pj, None, random.Random(42))
        assert trait.favored_by_the_gods_used is True
        
        trait.on_short_rest(pj, None)
        assert trait.favored_by_the_gods_used is False

    def test_empowered_healing_nivel_6(self):
        """Empowered Healing (nv 6): re-roll healing dice, 1 sorcery pt."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_divine_soul(pj, level=6)
        assert trait.empowered_healing is True

    def test_otherworldly_wings_nivel_14(self):
        """Otherworldly Wings (nv 14): vuelo 30ft, bonus action, gasta 1 pt."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_divine_soul(pj, level=14)
        assert trait.otherworldly_wings is True

    def test_unearthly_recovery_nivel_18(self):
        """Unearthly Recovery (nv 18): cura al final del turno si < half HP."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_divine_soul(pj, level=18)
        assert trait.unearthly_recovery is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])