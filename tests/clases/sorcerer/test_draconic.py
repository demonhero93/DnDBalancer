"""Tests para Draconic Bloodline (Linaje Draconiano) - PHB 2024."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import (
    DRAGON_ANCESTORS,
    DraconicFeatures,
    apply_draconic,
)
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestDraconicBloodline:
    """Tests del rasgo DraconicFeatures y apply_draconic."""

    def test_apply_draconic_requiere_nivel_3(self):
        """apply_draconic requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_draconic(pj, level=2)

    def test_dragon_ancestor_tipos_validos(self):
        """Todos los tipos de dragón PHB 2024 son válidos."""
        for dtype in [
            "black",
            "blue",
            "brass",
            "bronze",
            "copper",
            "gold",
            "green",
            "red",
            "silver",
            "white",
        ]:
            pj = _pj_sorcerer_nivel_5()
            apply_draconic(pj, level=5, dragon_type=dtype)
            trait = next(t for t in pj.traits if isinstance(t, DraconicFeatures))
            assert trait.dragon_type == dtype
            assert trait.get_damage_type() == DRAGON_ANCESTORS[dtype]["damage"]
            assert trait.get_language() == DRAGON_ANCESTORS[dtype]["language"]

    def test_dragon_ancestor_invalido_da_error(self):
        """Tipo de dragón inválido da ValueError."""
        pj = _pj_sorcerer_nivel_5()
        with pytest.raises(ValueError, match="Tipo de dragón inválido"):
            apply_draconic(pj, level=5, dragon_type="fake")

    def test_draconic_resilience_hp_max(self):
        """Draconic Resilience: HP max +1/nivel."""
        pj = _pj_sorcerer_nivel_5()
        hp_antes = pj.max_hp
        apply_draconic(pj, level=5, dragon_type="red")
        assert pj.max_hp == hp_antes + 5
        assert pj.hp == pj.max_hp  # HP actual también sube

    def test_draconic_resistencia_ac_base(self):
        """Draconic Resilience: CA = 13 + DEX (sin armadura)."""
        pj = _pj_sorcerer_nivel_5()
        apply_draconic(pj, level=5, dragon_type="red")
        assert getattr(pj, "draconic_ac", False) is True

    def test_elemental_affinity_nivel_6(self):
        """Elemental Affinity (nv 6): +mod CHA a daño del tipo dragón."""
        pj = make_pj(level=6)
        apply_class(pj, "sorcerer", level=6)
        apply_draconic(pj, level=6, dragon_type="red")
        trait = next(t for t in pj.traits if isinstance(t, DraconicFeatures))
        assert trait.elemental_affinity is True
        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        bonus = trait.elemental_affinity_damage_bonus("fire")
        assert bonus == base.casting_mod

    def test_elemental_affinity_activar_resistencia(self):
        """Gasta 1 pt → resistencia al tipo de daño 1h."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_draconic(pj, level=6, dragon_type="red")
        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        base.sorcery_points_current = 5

        import random

        rng = random.Random(42)
        ok = trait.activate_elemental_affinity(pj, None, rng)
        assert ok
        assert trait.elemental_affinity_active is True
        assert base.sorcery_points_current == 4

    def test_dragon_wings_nivel_14(self):
        """Dragon Wings (nv 14): vuelo 30ft, gasta 1 pt, 1 ronda."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_draconic(pj, level=14, dragon_type="red")
        assert trait.dragon_wings is True

        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        base.sorcery_points_current = 5

        import random

        rng = random.Random(42)
        ok = trait.activate_dragon_wings(pj, None, rng)
        assert ok
        assert trait.dragon_wings_active is not False
        assert base.sorcery_points_current == 4

    def test_draconic_presence_nivel_18(self):
        """Draconic Presence (nv 18): aura 60ft frightened/charmed, gasta 5 pts, 1 min."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_draconic(pj, level=18, dragon_type="red")
        assert trait.draconic_presence is True

        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        base.sorcery_points_current = 10

        import random

        rng = random.Random(42)
        ok = trait.activate_draconic_presence(pj, None, rng, "frightened")
        assert ok
        assert trait.draconic_presence_active is True
        assert base.sorcery_points_current == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
