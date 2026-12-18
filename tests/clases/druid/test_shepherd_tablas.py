"""Tests de tablas puras para Circle of the Shepherd (XGE, adaptado PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim.core.classes import (
    DRUID_SUBCLASS_FEATURE_LEVELS,
    DRUID_SUBCLASS_LEVEL,
    SHEPHERD_FAITHFUL_SUMMONS_COUNT,
    SHEPHERD_FAITHFUL_SUMMONS_DURATION_ROUNDS,
    SHEPHERD_FAITHFUL_SUMMONS_MAX_CR,
    SHEPHERD_FAITHFUL_SUMMONS_RANGE,
    SHEPHERD_FAITHFUL_SUMMONS_SLOT_LEVEL,
    SHEPHERD_MIGHTY_SUMMONER_HP_PER_HD,
    SHEPHERD_SPIRIT_TYPES,
    SHEPHERD_TOTEM_DURATION_ROUNDS,
    SHEPHERD_TOTEM_RADIUS,
    SHEPHERD_TOTEM_RANGE,
    guardian_spirit_heal,
)


class TestShepherdTablas:
    """Tests de las constantes y funciones puras de Circle of the Shepherd."""

    def test_spirit_types(self):
        assert SHEPHERD_SPIRIT_TYPES == ("bear", "hawk", "unicorn")

    def test_totem_constants(self):
        assert SHEPHERD_TOTEM_RADIUS == 30
        assert SHEPHERD_TOTEM_DURATION_ROUNDS == 10  # 1 minuto
        assert SHEPHERD_TOTEM_RANGE == 60

    def test_mighty_summoner_hp_per_hd(self):
        assert SHEPHERD_MIGHTY_SUMMONER_HP_PER_HD == 2

    @pytest.mark.parametrize(
        "level,expected",
        [
            (1, 1),
            (2, 1),
            (3, 1),
            (4, 2),
            (5, 2),
            (6, 3),
            (7, 3),
            (8, 4),
            (9, 4),
            (10, 5),
            (11, 5),
            (12, 6),
            (13, 6),
            (14, 7),
            (15, 7),
            (16, 8),
            (17, 8),
            (18, 9),
            (19, 9),
            (20, 10),
        ],
    )
    def test_guardian_spirit_heal(self, level, expected):
        """Guardian Spirit cura level // 2 (mín 1)."""
        assert guardian_spirit_heal(level) == expected

    def test_faithful_summons_constants(self):
        assert SHEPHERD_FAITHFUL_SUMMONS_SLOT_LEVEL == 9
        assert SHEPHERD_FAITHFUL_SUMMONS_MAX_CR == 2
        assert SHEPHERD_FAITHFUL_SUMMONS_COUNT == 4
        assert SHEPHERD_FAITHFUL_SUMMONS_DURATION_ROUNDS == 600  # 1 hora
        assert SHEPHERD_FAITHFUL_SUMMONS_RANGE == 20

    def test_druid_subclass_levels_incluyen_shepherd(self):
        """PHB 2024: subclase en 3, features en 3, 6, 10, 14."""
        assert DRUID_SUBCLASS_LEVEL == 3
        assert DRUID_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
