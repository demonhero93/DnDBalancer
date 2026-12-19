"""Tests para Wild Magic (Magia Salvaje) - PHB 2024."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import WildMagicFeatures, apply_wild_magic
from dnd_sim.rules.classes.sorcerer import WILD_MAGIC_SURGE_TABLE, WILD_MAGIC_SURGE_D100
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestWildMagic:
    """Tests del rasgo WildMagicFeatures y apply_wild_magic."""

    def test_apply_wild_magic_requiere_nivel_3(self):
        """apply_wild_magic requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_wild_magic(pj, level=2)

    def test_wild_magic_surge_tabla_50_entradas(self):
        """Tabla Wild Magic Surge tiene 50 entradas."""
        assert len(WILD_MAGIC_SURGE_TABLE) == 50
        assert len(WILD_MAGIC_SURGE_D100) == 50
        for i in range(1, 51):
            assert i in WILD_MAGIC_SURGE_D100

    def test_check_wild_magic_surge_en_1(self):
        """Roll de 1 en d20 → surge (forzado con rng mock)."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=5)
        trait.owner = pj
        
        # rng que devuelve 1 para d20 y 1 para d100
        class MockRNG:
            def randint(self, a, b):
                return 1
        
        surge_result = trait.check_wild_magic_surge(pj, None, MockRNG())
        assert surge_result is not None
        assert "effect" in surge_result
        assert "roll" in surge_result

    def test_check_wild_magic_surge_no_en_2(self):
        """Roll de 2+ → no surge (forzado con rng mock)."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=5)
        trait.owner = pj
        
        # rng que devuelve 2 para d20 y 50 para d100
        class MockRNG:
            def randint(self, a, b):
                if b == 20:
                    return 2
                return 50
        
        surge_result = trait.check_wild_magic_surge(pj, None, MockRNG())
        assert surge_result is None

    def test_tides_of_chaos_usar_y_recargar(self):
        """Tides of Chaos: ventaja en tirada, recarga long rest o surge."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=5)
        trait.owner = pj
        
        assert trait.tides_of_chaos_available is True
        assert trait.use_tides_of_chaos(pj, None, None) is True

        assert trait.tides_of_chaos_available is False
        assert trait.tides_of_chaos_used is True

        # Recarga en long rest
        trait.on_long_rest(pj, None)
        assert trait.tides_of_chaos_available is True
        assert trait.tides_of_chaos_used is False

    def test_bend_luck_nivel_6(self):
        """Bend Luck (nv 6): gasta 1 pt → 1d4 bonus/penalty."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=6)
        trait.owner = pj
        
        base = next(t for t in pj.traits if hasattr(t, "sorcery_points_current"))
        base.sorcery_points_current = 5
        
        import random
        rng = random.Random(42)
        bonus = trait.use_bend_luck(pj, pj, None, rng, "attack")
        assert bonus is not None
        assert base.sorcery_points_current == 4

    def test_controlled_chaos_nivel_14(self):
        """Controlled Chaos (nv 14): roll 2d20 en surge, elige."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=14)
        assert trait.controlled_chaos is True

    def test_spell_bombardment_nivel_18(self):
        """Spell Bombardment (nv 18): re-roll max damage die."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=18)
        assert trait.spell_bombardment is True

    def test_reset_limpiar_tides_of_chaos(self):
        """reset() pone Tides of Chaos como disponible."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_wild_magic(pj, level=5)
        trait.owner = pj
        trait.use_tides_of_chaos(pj, None, None)
        assert trait.tides_of_chaos_available is False
        
        trait.reset()
        assert trait.tides_of_chaos_available is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])