"""Tests para Clockwork Soul (Alma Maquinaria) - TCE."""
from __future__ import annotations

import pytest

from dnd_sim import apply_class
from dnd_sim.rules.classes.sorcerer.subclasses import ClockworkSoulFeatures, apply_clockwork_soul
from tests.helpers import pj as make_pj


def _pj_sorcerer_nivel_5():
    """Crea un PJ nivel 5 con SorcererFeatures base aplicada."""
    pj = make_pj(level=5)
    apply_class(pj, "sorcerer", level=5)
    return pj


class TestClockworkSoul:
    """Tests del rasgo ClockworkSoulFeatures y apply_clockwork_soul."""

    def test_apply_clockwork_soul_requiere_nivel_3(self):
        """apply_clockwork_soul requiere nivel >= 3."""
        pj = make_pj()
        with pytest.raises(ValueError, match="requiere SorcererFeatures base"):
            apply_clockwork_soul(pj, level=2)

    def test_restore_balance_nivel_1(self):
        """Restore Balance (nv 1): anula advantage/disadvantage, PB usos/long rest."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=5)
        assert trait.restore_balance is True
        assert trait.restore_balance_uses > 0
        assert trait.restore_balance_uses == trait.restore_balance_max

    def test_use_restore_balance(self):
        """use_restore_balance consume un uso."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=5)
        usos_antes = trait.restore_balance_uses
        
        ok = trait.use_restore_balance(pj, None)
        assert ok
        assert trait.restore_balance_uses == usos_antes - 1

    def test_use_restore_balance_sin_usos(self):
        """use_restore_balance falla si no hay usos."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=5)
        trait.restore_balance_uses = 0
        
        ok = trait.use_restore_balance(pj, None)
        assert not ok

    def test_trance_of_order_nivel_1(self):
        """Trance of Order (nv 1): tiradas = 10 si <=10, 1 min, 1/long rest."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=5)
        assert trait.trance_of_order is True
        assert trait.trance_of_order_used is False

    def test_activate_trance_of_order(self):
        """activate_trance_of_order marca como usada y activa."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=5)
        
        ok = trait.activate_trance_of_order(pj, None)
        assert ok
        assert trait.trance_of_order_active is True
        assert trait.trance_of_order_used is True

    def test_trance_of_order_modify_roll(self):
        """trance_of_order_modify_roll: roll <=10 se convierte en 10."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=5)
        trait.trance_of_order_active = True
        
        assert trait.trance_of_order_modify_roll(5) == 10
        assert trait.trance_of_order_modify_roll(15) == 15
        assert trait.trance_of_order_modify_roll(10) == 10

    def test_bastion_of_law_nivel_6(self):
        """Bastion of Law (nv 6): ward 1d8 + level temp HP, PB usos."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=6)
        assert trait.bastion_of_law is True

    def test_create_bastion_ward(self):
        """create_bastion_ward aplica temp HP al target."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=6)
        target = make_pj()
        
        import random
        rng = random.Random(42)
        ward = trait.create_bastion_ward(pj, target, None, rng)
        assert ward > 0
        assert trait.bastion_of_law_uses < trait.bastion_of_law_max

    def test_clockwork_cavalcade_nivel_14(self):
        """Clockwork Cavalcade (nv 14): espíritus 30ft, cura/fix/end conditions."""
        pj = _pj_sorcerer_nivel_5()
        trait = apply_clockwork_soul(pj, level=14)
        assert trait.clockwork_cavalcade is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])