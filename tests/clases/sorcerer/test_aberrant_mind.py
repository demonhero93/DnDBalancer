"""Tests para Aberrant Mind (Mente Aberrante) - PHB 2024 / TCE."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import AberrantMindFeatures, apply_aberrant_mind, ABERRANT_MIND_PSIONIC_SPELLS
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestAberrantMind:
    """Tests del rasgo AberrantMindFeatures y apply_aberrant_mind."""

    def test_apply_aberrant_mind_requiere_nivel_3(self):
        """apply_aberrant_mind requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_aberrant_mind(pj, level=2)

    def test_telepathic_speech_nivel_1(self):
        """Telepathic Speech (nv 1): telepatía 30ft × nivel."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=5)
        assert trait.telepathic_speech is True
        assert trait.telepathy_range == 30 * 5

    def test_psionic_sorcery_nivel_1(self):
        """Psionic Sorcery (nv 1): hechizos psiónicos usan sorcery points."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=5)
        assert trait.psionic_sorcery is True

    def test_psionic_spell_cost(self):
        """Coste en pts = nivel del hechizo."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=5)
        
        assert trait.psionic_spell_cost(1) == 1
        assert trait.psionic_spell_cost(3) == 3
        assert trait.psionic_spell_cost(5) == 5

    def test_can_cast_psionic_without_slot(self):
        """can_cast_psionic_without_slot verifica lista psiónica."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=5)
        
        assert trait.can_cast_psionic_without_slot("detect-thoughts") is True
        assert trait.can_cast_psionic_without_slot("calm-emotions") is True
        assert trait.can_cast_psionic_without_slot("fireball") is False

    def test_psychic_defenses_nivel_6(self):
        """Psychic Defenses (nv 6): resistencia psychic, ventaja vs charmed/frightened."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=6)
        assert trait.psychic_defenses is True
        assert trait.has_psychic_resistance() is True
        assert trait.has_advantage_vs_charm_frighten() is True

    def test_revelation_in_flesh_nivel_14(self):
        """Revelation in Flesh (nv 14): gasta 1-5 pts → efecto 10 min."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=14)
        assert trait.revelation_in_flesh is True

    def test_activate_revelation_see_invisible(self):
        """Revelation: see_invisible cuesta 1 pt."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=14)
        trait.owner = pj
        
        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        base.sorcery_points_current = 5
        
        import random
        rng = random.Random(42)
        ok = trait.activate_revelation(pj, None, rng, "see_invisible")
        assert ok
        assert trait.has_revelation("see_invisible") is True
        assert base.sorcery_points_current == 4

    def test_warping_implosion_nivel_18(self):
        """Warping Implosion (nv 18): teleport 30ft + 3d6 force, gasta 3 pts."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_aberrant_mind(pj, level=18)
        assert trait.warping_implosion is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])