"""Tests del núcleo puro de escala del Primal Companion (PHB 2024).

Cubre la tabla 4.4 del prompt y todos los niveles 3–20.
"""

from __future__ import annotations

import pytest
from dnd_sim.core.classes.ranger import (
    PRIMAL_COMPANION_ABILITIES,
    PRIMAL_COMPANION_DAMAGE_TYPES,
    PRIMAL_COMPANION_KINDS,
    PRIMAL_COMPANION_SENSES,
    PRIMAL_COMPANION_SIZE,
    PRIMAL_COMPANION_SPEEDS,
    primal_companion_abilities,
    primal_companion_ac,
    primal_companion_attack_bonus,
    primal_companion_beasts_strike_damage,
    primal_companion_charge_extra_damage,
    primal_companion_max_hp,
    primal_companion_senses,
    primal_companion_size,
    primal_companion_speed,
    primal_companion_spell_save_dc,
    proficiency_bonus,
)


class TestPrimalCompanionConstants:
    """Constantes del Primal Companion."""

    def test_tres_kinds_disponibles(self) -> None:
        assert PRIMAL_COMPANION_KINDS == ("land", "sea", "sky")

    def test_tipos_danio_por_kind(self) -> None:
        assert PRIMAL_COMPANION_DAMAGE_TYPES["land"] == (
            "bludgeoning",
            "piercing",
            "slashing",
        )
        assert PRIMAL_COMPANION_DAMAGE_TYPES["sea"] == ("bludgeoning", "piercing")
        assert PRIMAL_COMPANION_DAMAGE_TYPES["sky"] == ("slashing",)

    def test_tamano_por_kind(self) -> None:
        assert PRIMAL_COMPANION_SIZE["land"] == "medium"
        assert PRIMAL_COMPANION_SIZE["sea"] == "medium"
        assert PRIMAL_COMPANION_SIZE["sky"] == "small"

    def test_velocidades_por_kind(self) -> None:
        assert PRIMAL_COMPANION_SPEEDS["land"] == {"walk": 40, "climb": 40}
        assert PRIMAL_COMPANION_SPEEDS["sea"] == {"walk": 5, "swim": 60}
        assert PRIMAL_COMPANION_SPEEDS["sky"] == {"walk": 10, "fly": 60}

    def test_habilidades_base_por_kind(self) -> None:
        # STR, DEX, CON, INT, WIS, CHA
        assert PRIMAL_COMPANION_ABILITIES["land"] == (14, 14, 15, 8, 14, 11)
        assert PRIMAL_COMPANION_ABILITIES["sea"] == (14, 14, 15, 8, 14, 11)
        assert PRIMAL_COMPANION_ABILITIES["sky"] == (6, 16, 13, 8, 14, 11)

    def test_sentidos_por_kind(self) -> None:
        assert PRIMAL_COMPANION_SENSES["land"] == ("darkvision", 60)
        assert PRIMAL_COMPANION_SENSES["sea"] == ("darkvision", 90)
        assert PRIMAL_COMPANION_SENSES["sky"] == ("darkvision", 60)


class TestProficiencyBonus:
    """Proficiency bonus por nivel."""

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
    def test_pb_por_nivel(self, level: int, expected_pb: int) -> None:
        assert proficiency_bonus(level) == expected_pb


class TestPrimalCompanionMaxHP:
    """PG máximos según tabla 4.4."""

    @pytest.mark.parametrize(
        "kind,level,expected_hp",
        [
            # Land/Sea: 5 + 5*nivel
            ("land", 3, 20),
            ("land", 5, 30),
            ("land", 11, 60),
            ("land", 20, 105),
            ("sea", 3, 20),
            ("sea", 5, 30),
            ("sea", 11, 60),
            ("sea", 20, 105),
            # Sky: 4 + 4*nivel
            ("sky", 3, 16),
            ("sky", 5, 24),
            ("sky", 11, 48),
            ("sky", 20, 84),
        ],
    )
    def test_max_hp_tabla_4_4(self, kind: str, level: int, expected_hp: int) -> None:
        assert primal_companion_max_hp(kind, level) == expected_hp


class TestPrimalCompanionAC:
    """CA = 13 + mod SAB del Ranger."""

    @pytest.mark.parametrize(
        "wis_mod,expected_ac",
        [
            (3, 16),  # nivel 3, SAB 16
            (3, 16),  # nivel 5, SAB 16
            (4, 17),  # nivel 11, SAB 18
            (5, 18),  # nivel 20, SAB 20
        ],
    )
    def test_ac_es_13_mas_mod_sab(self, wis_mod: int, expected_ac: int) -> None:
        assert primal_companion_ac(wis_mod) == expected_ac


class TestPrimalCompanionAttackBonus:
    """Bono de ataque = PB + mod SAB (ataque con hechizo)."""

    @pytest.mark.parametrize(
        "level,wis_mod,expected_bonus",
        [
            (3, 3, 5),  # PB +2, SAB 16 (+3) = +5
            (5, 3, 6),  # PB +3, SAB 16 (+3) = +6
            (11, 4, 8),  # PB +4, SAB 18 (+4) = +8
            (20, 5, 11),  # PB +6, SAB 20 (+5) = +11
        ],
    )
    def test_attack_bonus_pb_mas_sab(self, level: int, wis_mod: int, expected_bonus: int) -> None:
        pb = proficiency_bonus(level)
        assert primal_companion_attack_bonus(pb, wis_mod) == expected_bonus


class TestPrimalCompanionSpellSaveDC:
    """CD de conjuros = 8 + PB + mod SAB."""

    @pytest.mark.parametrize(
        "level,wis_mod,expected_dc",
        [
            (3, 3, 13),  # 8 + 2 + 3 = 13
            (5, 3, 14),  # 8 + 3 + 3 = 14
            (11, 4, 16),  # 8 + 4 + 4 = 16
            (20, 5, 19),  # 8 + 6 + 5 = 19
        ],
    )
    def test_spell_save_dc(self, level: int, wis_mod: int, expected_dc: int) -> None:
        pb = proficiency_bonus(level)
        assert primal_companion_spell_save_dc(pb, wis_mod) == expected_dc


class TestPrimalCompanionBeastsStrikeDamage:
    """Daño de Beast's Strike según tabla 4.4."""

    @pytest.mark.parametrize(
        "kind,level,wis_mod,expected_damage",
        [
            # Land: 1d8 + 2 + mod SAB
            ("land", 3, 3, "1d8 + 5"),
            ("land", 5, 3, "1d8 + 5"),
            ("land", 11, 4, "1d8 + 6"),
            ("land", 20, 5, "1d8 + 7"),
            # Sea: 1d6 + 2 + mod SAB
            ("sea", 3, 3, "1d6 + 5"),
            ("sea", 5, 3, "1d6 + 5"),
            ("sea", 11, 4, "1d6 + 6"),
            ("sea", 20, 5, "1d6 + 7"),
            # Sky: 1d4 + 3 + mod SAB
            ("sky", 3, 3, "1d4 + 6"),
            ("sky", 5, 3, "1d4 + 6"),
            ("sky", 11, 4, "1d4 + 7"),
            ("sky", 20, 5, "1d4 + 8"),
        ],
    )
    def test_beasts_strike_damage_tabla_4_4(
        self, kind: str, level: int, wis_mod: int, expected_damage: str
    ) -> None:
        assert primal_companion_beasts_strike_damage(kind, wis_mod, "slashing") == expected_damage


class TestPrimalCompanionAbilities:
    """Habilidades base (mods, sin PB)."""

    def test_abilities_land(self) -> None:
        assert primal_companion_abilities("land") == (14, 14, 15, 8, 14, 11)

    def test_abilities_sea(self) -> None:
        assert primal_companion_abilities("sea") == (14, 14, 15, 8, 14, 11)

    def test_abilities_sky(self) -> None:
        assert primal_companion_abilities("sky") == (6, 16, 13, 8, 14, 11)


class TestPrimalCompanionSpeed:
    """Velocidades por modo."""

    def test_land_walk_climb(self) -> None:
        assert primal_companion_speed("land", "walk") == 40
        assert primal_companion_speed("land", "climb") == 40

    def test_sea_walk_swim(self) -> None:
        assert primal_companion_speed("sea", "walk") == 5
        assert primal_companion_speed("sea", "swim") == 60

    def test_sky_walk_fly(self) -> None:
        assert primal_companion_speed("sky", "walk") == 10
        assert primal_companion_speed("sky", "fly") == 60


class TestPrimalCompanionSize:
    """Tamaño por bestia."""

    def test_size_land_medium(self) -> None:
        assert primal_companion_size("land") == "medium"

    def test_size_sea_medium(self) -> None:
        assert primal_companion_size("sea") == "medium"

    def test_size_sky_small(self) -> None:
        assert primal_companion_size("sky") == "small"


class TestPrimalCompanionSenses:
    """Sentidos por bestia."""

    def test_senses_land(self) -> None:
        assert primal_companion_senses("land") == ("darkvision", 60)

    def test_senses_sea(self) -> None:
        assert primal_companion_senses("sea") == ("darkvision", 90)

    def test_senses_sky(self) -> None:
        assert primal_companion_senses("sky") == ("darkvision", 60)


class TestPrimalCompanionChargeExtraDamage:
    """Daño extra de Charge (Land)."""

    def test_charge_extra_damage_es_1d6(self) -> None:
        assert primal_companion_charge_extra_damage() == "1d6"
