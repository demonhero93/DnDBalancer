"""Tests de tablas puras para Circle of the Dreams (XGE, adaptado PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim.core.classes import (
    DRUID_SUBCLASS_FEATURE_LEVELS,
    DRUID_SUBCLASS_LEVEL,
    balm_dice_pool,
    balm_max_dice_spent,
    hidden_paths_uses,
)


class TestDreamsTablas:
    """Tests de las funciones puras de Circle of the Dreams."""

    # balm_max_dice_spent: level // 2, mínimo 1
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
    def test_balm_max_dice_spent(self, level, expected):
        assert balm_max_dice_spent(level) == expected

    # balm_dice_pool: igual al nivel (clamp 1-20)
    @pytest.mark.parametrize(
        "level,expected",
        [
            (1, 1),
            (3, 3),
            (5, 5),
            (10, 10),
            (15, 15),
            (20, 20),
            (0, 1),
            (-5, 1),
            (25, 20),
        ],
    )
    def test_balm_dice_pool(self, level, expected):
        assert balm_dice_pool(level) == expected

    # hidden_paths_uses: max(1, wis_mod)
    @pytest.mark.parametrize(
        "wis_mod,expected",
        [
            (-2, 1),
            (-1, 1),
            (0, 1),
            (1, 1),
            (2, 2),
            (3, 3),
            (4, 4),
            (5, 5),
        ],
    )
    def test_hidden_paths_uses(self, wis_mod, expected):
        assert hidden_paths_uses(wis_mod) == expected

    def test_druid_subclass_levels_incluyen_dreams(self):
        """PHB 2024: subclase en 3, features en 3, 6, 10, 14."""
        assert DRUID_SUBCLASS_LEVEL == 3
        assert DRUID_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
