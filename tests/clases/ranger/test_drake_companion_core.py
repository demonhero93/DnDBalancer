"""Tests del núcleo puro del Drake Companion (Fizban's Treasury of Dragons).

Tabla 4.4 del prompt — casos de prueba por nivel del Ranger:
Nivel  PB  CA  PG  Bono mord  Daño base  Dados esencia  Tamaño  Aliento
3      +2  16  20  +5         1d6+2      0              Small   no
5      +3  17  30  +6         1d6+3      0              Small   no
7      +3  17  40  +6         1d6+3      1d6            Medium  no
11     +4  18  60  +7         1d6+4      1d6            Medium  8d6
15     +5  19  80  +8         1d6+5      2d6            Large   10d6
20     +6  20  105 +9         1d6+6      2d6            Large   10d6
"""

import pytest
from dnd_sim.core.classes.ranger import (
    DRAKE_ESSENCE_TYPES,
    drake_companion_ac,
    drake_companion_bite_base_damage,
    drake_companion_bite_bonus,
    drake_companion_breath_dc,
    drake_companion_breath_dice,
    drake_companion_essence_dice,
    drake_companion_max_hp,
    drake_companion_size,
    proficiency_bonus,
)


class TestProficiencyBonus:
    """PB por nivel: 1-4:+2, 5-8:+3, 9-12:+4, 13-16:+5, 17-20:+6."""

    @pytest.mark.parametrize(
        "level,expected_pb",
        [
            (1, 2),
            (2, 2),
            (3, 2),
            (4, 2),
            (5, 3),
            (6, 3),
            (7, 3),
            (8, 3),
            (9, 4),
            (10, 4),
            (11, 4),
            (12, 4),
            (13, 5),
            (14, 5),
            (15, 5),
            (16, 5),
            (17, 6),
            (18, 6),
            (19, 6),
            (20, 6),
        ],
    )
    def test_pb_por_nivel(self, level, expected_pb):
        assert proficiency_bonus(level) == expected_pb


class TestDrakeCompanionMaxHP:
    """PG máximos: 5 + 5 × nivel Ranger."""

    @pytest.mark.parametrize(
        "level,expected_hp",
        [
            (3, 20),
            (5, 30),
            (7, 40),
            (11, 60),
            (15, 80),
            (20, 105),
        ],
    )
    def test_hp_tabla_4_4(self, level, expected_hp):
        assert drake_companion_max_hp(level) == expected_hp

    @pytest.mark.parametrize("level", range(3, 21))
    def test_hp_todos_niveles(self, level):
        expected = 5 + 5 * level
        assert drake_companion_max_hp(level) == expected


class TestDrakeCompanionAC:
    """CA = 14 + PB."""

    @pytest.mark.parametrize(
        "level,expected_ca",
        [
            (3, 16),
            (5, 17),
            (7, 17),
            (11, 18),
            (15, 19),
            (20, 20),
        ],
    )
    def test_ca_tabla_4_4(self, level, expected_ca):
        pb = proficiency_bonus(level)
        assert drake_companion_ac(pb) == expected_ca

    @pytest.mark.parametrize("level", range(3, 21))
    def test_ca_todos_niveles(self, level):
        pb = proficiency_bonus(level)
        expected = 14 + pb
        assert drake_companion_ac(pb) == expected


class TestDrakeCompanionBiteBonus:
    """Bono de mordisco = +3 + PB (NO usa ataque con hechizo)."""

    @pytest.mark.parametrize(
        "level,expected_bonus",
        [
            (3, 5),
            (5, 6),
            (7, 6),
            (11, 7),
            (15, 8),
            (20, 9),
        ],
    )
    def test_bono_mordisco_tabla_4_4(self, level, expected_bonus):
        pb = proficiency_bonus(level)
        assert drake_companion_bite_bonus(pb) == expected_bonus

    @pytest.mark.parametrize("level", range(3, 21))
    def test_bono_mordisco_todos_niveles(self, level):
        pb = proficiency_bonus(level)
        expected = 3 + pb
        assert drake_companion_bite_bonus(pb) == expected


class TestDrakeCompanionBiteBaseDamage:
    """Daño base del Bite: 1d6 + PB."""

    @pytest.mark.parametrize(
        "level,expected_dmg",
        [
            (3, "1d6 + 2"),
            (5, "1d6 + 3"),
            (7, "1d6 + 3"),
            (11, "1d6 + 4"),
            (15, "1d6 + 5"),
            (20, "1d6 + 6"),
        ],
    )
    def test_dano_base_tabla_4_4(self, level, expected_dmg):
        pb = proficiency_bonus(level)
        assert drake_companion_bite_base_damage(pb) == expected_dmg

    @pytest.mark.parametrize("level", range(3, 21))
    def test_dano_base_todos_niveles(self, level):
        pb = proficiency_bonus(level)
        expected = f"1d6 + {pb}"
        assert drake_companion_bite_base_damage(pb) == expected


class TestDrakeCompanionEssenceDice:
    """Dados extra de esencia por nivel:
    3-6: 0, 7-14: 1d6, 15+: 2d6"""

    @pytest.mark.parametrize(
        "level,expected_dice",
        [
            (3, "0"),
            (5, "0"),
            (6, "0"),
            (7, "1d6"),
            (11, "1d6"),
            (14, "1d6"),
            (15, "2d6"),
            (17, "2d6"),
            (20, "2d6"),
        ],
    )
    def test_dados_esencia_tabla_4_4(self, level, expected_dice):
        assert drake_companion_essence_dice(level) == expected_dice

    @pytest.mark.parametrize("level", range(3, 21))
    def test_dados_esencia_todos_niveles(self, level):
        result = drake_companion_essence_dice(level)
        if level >= 15:
            assert result == "2d6"
        elif level >= 7:
            assert result == "1d6"
        else:
            assert result == "0"


class TestDrakeCompanionSize:
    """Tamaño por nivel: 3-6 Small, 7-14 Medium, 15+ Large."""

    @pytest.mark.parametrize(
        "level,expected_size",
        [
            (3, "small"),
            (5, "small"),
            (6, "small"),
            (7, "medium"),
            (11, "medium"),
            (14, "medium"),
            (15, "large"),
            (17, "large"),
            (20, "large"),
        ],
    )
    def test_tamano_tabla_4_4(self, level, expected_size):
        assert drake_companion_size(level) == expected_size

    @pytest.mark.parametrize("level", range(3, 21))
    def test_tamano_todos_niveles(self, level):
        result = drake_companion_size(level)
        if level >= 15:
            assert result == "large"
        elif level >= 7:
            assert result == "medium"
        else:
            assert result == "small"


class TestDrakeCompanionBreathDice:
    """Dados de aliento (nivel 11+): 11-14 = 8d6, 15+ = 10d6."""

    @pytest.mark.parametrize(
        "level,expected_dice",
        [
            (3, "0"),
            (5, "0"),
            (7, "0"),
            (10, "0"),
            (11, "8d6"),
            (14, "8d6"),
            (15, "10d6"),
            (20, "10d6"),
        ],
    )
    def test_dados_aliento_tabla_4_4(self, level, expected_dice):
        assert drake_companion_breath_dice(level) == expected_dice

    @pytest.mark.parametrize("level", range(3, 21))
    def test_dados_aliento_todos_niveles(self, level):
        result = drake_companion_breath_dice(level)
        if level >= 15:
            assert result == "10d6"
        elif level >= 11:
            assert result == "8d6"
        else:
            assert result == "0"


class TestDrakeCompanionBreathDC:
    """CD del aliento = 8 + PB + mod SAB del Ranger.
    Ejemplo: nivel 11 con SAB 18 (mod +4) → CD 16.
    Ejemplo: nivel 15 con SAB 20 (mod +5) → CD 18."""

    def test_cd_nivel_11_sab_18(self):
        # nivel 11 → PB +4, SAB 18 → mod +4
        assert drake_companion_breath_dc(4, 4) == 16

    def test_cd_nivel_15_sab_20(self):
        # nivel 15 → PB +5, SAB 20 → mod +5
        assert drake_companion_breath_dc(5, 5) == 18


class TestDrakeEssenceTypes:
    """Tipos de esencia dracónica disponibles."""

    def test_cinco_tipos(self):
        assert DRAKE_ESSENCE_TYPES == ("acid", "cold", "fire", "lightning", "poison")

    def test_tipos_inmutables(self):
        assert isinstance(DRAKE_ESSENCE_TYPES, tuple)
