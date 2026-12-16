"""Tests para Storm Sorcery (Hechicería de la Tormenta) - XGE/SCAG."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import StormSorceryFeatures, apply_storm_sorcery
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestStormSorcery:
    """Tests del rasgo StormSorceryFeatures y apply_storm_sorcery."""

    def test_apply_storm_sorcery_requiere_nivel_3(self):
        """apply_storm_sorcery requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_storm_sorcery(pj, level=2)

    def test_wind_speaker_nivel_1(self):
        """Wind Speaker (nv 1): habla primario (auran)."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_storm_sorcery(pj, level=5)
        assert trait.wind_speaker is True
        assert trait.can_speak_auran() is True

    def test_tempestuous_magic_nivel_1(self):
        """Tempestuous Magic (nv 1): vuelo 10ft sin OA tras lanzar hechizo nivel 1+."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_storm_sorcery(pj, level=5)
        assert trait.tempestuous_magic is True

    def test_trigger_tempestuous_magic(self):
        """trigger_tempestuous_magic tras lanzar hechizo nivel 1+."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_storm_sorcery(pj, level=5)
        trait.owner = pj
        
        trait.trigger_tempestuous_magic(pj, None, spell_level=1)
        assert trait.tempestuous_magic_ready is True
        
        ok = trait.use_tempestuous_magic_movement(pj, None)
        assert ok
        assert trait.tempestuous_magic_ready is False

    def test_heart_of_the_storm_nivel_6(self):
        """Heart of the Storm (nv 6): resistencia lightning/thunder, reaction damage."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_storm_sorcery(pj, level=6)
        assert trait.heart_of_the_storm is True
        assert "lightning" in trait.heart_of_the_storm_resistances()
        assert "thunder" in trait.heart_of_the_storm_resistances()

    def test_storm_guide_nivel_14(self):
        """Storm Guide (nv 14): control weather local, stop rain/wind."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_storm_sorcery(pj, level=14)
        assert trait.storm_guide is True

    def test_storms_fury_nivel_18(self):
        """Storm's Fury (nv 18): reaction lightning/thunder a atacantes melee."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_storm_sorcery(pj, level=18)
        assert trait.storms_fury is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])