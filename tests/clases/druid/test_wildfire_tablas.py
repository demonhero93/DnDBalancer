"""Tests de tablas puras para Circle of the Wildfire (TCE, adaptado PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim.core.classes import (
    BLAZING_REVIVAL_RANGE,
    CAUTERIZING_FLAME_DAMAGE,
    CAUTERIZING_FLAME_RANGE,
    DRUID_SUBCLASS_FEATURE_LEVELS,
    DRUID_SUBCLASS_LEVEL,
    ENHANCED_BOND_DIE,
    WILDFIRE_CIRCLE_SPELLS,
    WILDFIRE_SPIRIT_AC,
    WILDFIRE_SPIRIT_BLAST_DAMAGE,
    WILDFIRE_SPIRIT_BLAST_RADIUS,
    WILDFIRE_SPIRIT_DURATION_ROUNDS,
    WILDFIRE_SPIRIT_HP_BASE,
    WILDFIRE_SPIRIT_HP_PER_LEVEL,
    WILDFIRE_SPIRIT_SUMMON_RANGE,
    wildfire_spirit_attack_bonus,
    wildfire_spirit_max_hp,
)


class TestWildfireTablas:
    """Tests de las constantes y funciones puras de Circle of the Wildfire."""

    def test_circle_spells_tabla(self):
        """TCE p39: niveles de druida 2, 3, 5, 7, 9."""
        assert WILDFIRE_CIRCLE_SPELLS == {
            2: ["burning-hands", "cure-wounds"],
            3: ["flaming-sphere", "scorching-ray"],
            5: ["plant-growth", "revivify"],
            7: ["aura-of-life", "fire-shield"],
            9: ["flame-strike", "mass-cure-wounds"],
        }

    @pytest.mark.parametrize(
        "level,expected",
        [
            (1, 10),
            (3, 20),
            (6, 35),
            (10, 55),
            (14, 75),
            (20, 105),
        ],
    )
    def test_spirit_max_hp(self, level, expected):
        """TCE p40: 5 + 5 × nivel de druida."""
        assert wildfire_spirit_max_hp(level) == expected

    def test_spirit_constants(self):
        assert WILDFIRE_SPIRIT_HP_BASE == 5
        assert WILDFIRE_SPIRIT_HP_PER_LEVEL == 5
        assert WILDFIRE_SPIRIT_AC == 13
        assert WILDFIRE_SPIRIT_DURATION_ROUNDS == 600  # 1 hora
        assert WILDFIRE_SPIRIT_SUMMON_RANGE == 30
        assert WILDFIRE_SPIRIT_BLAST_RADIUS == 10
        assert WILDFIRE_SPIRIT_BLAST_DAMAGE == "2d6"

    def test_enhanced_bond_die(self):
        assert ENHANCED_BOND_DIE == "1d8"

    def test_cauterizing_constants(self):
        assert CAUTERIZING_FLAME_DAMAGE == "2d10"
        assert CAUTERIZING_FLAME_RANGE == 30
        assert BLAZING_REVIVAL_RANGE == 120

    def test_spirit_attack_bonus(self):
        """Flame Seed: tirada de ataque de conjuro = PB + mod SAB."""
        # PB(3) = 2, mod SAB 3 -> +5
        assert wildfire_spirit_attack_bonus(3, 3) == 5
        # PB(9) = 4, mod SAB 3 -> +7
        assert wildfire_spirit_attack_bonus(9, 3) == 7

    def test_druid_subclass_levels_incluyen_wildfire(self):
        """PHB 2024: subclase en 3, features en 3, 6, 10, 14."""
        assert DRUID_SUBCLASS_LEVEL == 3
        assert DRUID_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
