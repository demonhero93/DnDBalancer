"""Tests de las tablas de nivel del Clérigo (PHB 2024).

Comprueba los 20 niveles contra la tabla oficial: CD, trucos, preparados,
espacios, Divine Spark, Divine Strike, Blessed Strikes, etc.
"""

from __future__ import annotations

import pytest
from dnd_sim.core.classes import (
    CLERIC_ASI_LEVELS,
    CLERIC_EPIC_BOON_LEVEL,
    CLERIC_FEATURES,
    CLERIC_SAVES,
    CLERIC_SKILLS,
    CLERIC_SUBCLASS_FEATURE_LEVELS,
    CLERIC_SUBCLASS_LEVEL,
    channel_divinity_uses,
    cleric_cantrips_known,
    cleric_prepared_spells,
    divine_spark_dice,
    divine_strike_dice,
    spell_attack_bonus,
    spell_save_dc,
)

# Tabla oficial PHB 2024 (nivel -> valores esperados)
TABLA_OFICIAL = {
    1: {
        "cd": 0,
        "tr": 3,
        "pr": 4,
        "esp": (2,),
        "spark": "1d8",
        "strike": "0d8",
        "divine_order": True,
        "blessed": None,
    },
    2: {"cd": 2, "tr": 3, "pr": 5, "esp": (3,), "spark": "1d8", "strike": "0d8"},
    3: {
        "cd": 2,
        "tr": 3,
        "pr": 6,
        "esp": (4, 2),
        "spark": "1d8",
        "strike": "0d8",
        "subclass": True,
    },
    4: {"cd": 2, "tr": 4, "pr": 7, "esp": (4, 3), "spark": "1d8", "strike": "0d8", "asi": True},
    5: {"cd": 2, "tr": 4, "pr": 9, "esp": (4, 3, 2), "spark": "1d8", "strike": "0d8", "sear": True},
    6: {
        "cd": 3,
        "tr": 4,
        "pr": 10,
        "esp": (4, 3, 3),
        "spark": "1d8",
        "strike": "0d8",
        "subclass_feat": True,
    },
    7: {
        "cd": 3,
        "tr": 4,
        "pr": 11,
        "esp": (4, 3, 3, 1),
        "spark": "2d8",
        "strike": "1d8",
        "blessed": True,
    },
    8: {
        "cd": 3,
        "tr": 4,
        "pr": 12,
        "esp": (4, 3, 3, 2),
        "spark": "2d8",
        "strike": "1d8",
        "asi": True,
    },
    9: {"cd": 3, "tr": 4, "pr": 14, "esp": (4, 3, 3, 3, 1), "spark": "2d8", "strike": "1d8"},
    10: {
        "cd": 3,
        "tr": 5,
        "pr": 15,
        "esp": (4, 3, 3, 3, 2),
        "spark": "2d8",
        "strike": "1d8",
        "intervention": True,
    },
    11: {"cd": 3, "tr": 5, "pr": 16, "esp": (4, 3, 3, 3, 2, 1), "spark": "2d8", "strike": "1d8"},
    12: {
        "cd": 3,
        "tr": 5,
        "pr": 16,
        "esp": (4, 3, 3, 3, 2, 1),
        "spark": "2d8",
        "strike": "1d8",
        "asi": True,
    },
    13: {"cd": 3, "tr": 5, "pr": 17, "esp": (4, 3, 3, 3, 2, 1, 1), "spark": "3d8", "strike": "1d8"},
    14: {
        "cd": 3,
        "tr": 5,
        "pr": 17,
        "esp": (4, 3, 3, 3, 2, 1, 1),
        "spark": "3d8",
        "strike": "2d8",
        "improved_blessed": True,
        "subclass_feat": True,
    },
    15: {
        "cd": 3,
        "tr": 5,
        "pr": 18,
        "esp": (4, 3, 3, 3, 2, 1, 1, 1),
        "spark": "3d8",
        "strike": "2d8",
    },
    16: {
        "cd": 3,
        "tr": 5,
        "pr": 18,
        "esp": (4, 3, 3, 3, 2, 1, 1, 1),
        "spark": "3d8",
        "strike": "2d8",
        "asi": True,
    },
    17: {
        "cd": 3,
        "tr": 5,
        "pr": 19,
        "esp": (4, 3, 3, 3, 2, 1, 1, 1, 1),
        "spark": "3d8",
        "strike": "2d8",
        "subclass_feat": True,
    },
    18: {
        "cd": 4,
        "tr": 5,
        "pr": 20,
        "esp": (4, 3, 3, 3, 3, 1, 1, 1, 1),
        "spark": "4d8",
        "strike": "2d8",
    },
    19: {
        "cd": 4,
        "tr": 5,
        "pr": 21,
        "esp": (4, 3, 3, 3, 3, 2, 1, 1, 1),
        "spark": "4d8",
        "strike": "2d8",
        "boon": True,
    },
    20: {
        "cd": 4,
        "tr": 5,
        "pr": 22,
        "esp": (4, 3, 3, 3, 3, 2, 2, 1, 1),
        "spark": "4d8",
        "strike": "2d8",
        "greater_intervention": True,
    },
}


@pytest.mark.parametrize("nivel", range(1, 21))
def test_tabla_oficial_nivel(nivel):
    """Cada nivel coincide con la tabla PHB 2024."""
    esperado = TABLA_OFICIAL[nivel]

    # Canalizar Divinidad
    assert channel_divinity_uses(nivel) == esperado["cd"], f"Nivel {nivel}: CD usos"

    # Trucos conocidos
    assert cleric_cantrips_known(nivel) == esperado["tr"], f"Nivel {nivel}: trucos"

    # Hechizos preparados
    assert cleric_prepared_spells(nivel) == esperado["pr"], f"Nivel {nivel}: preparados"

    # Espacios (usando spell_slots_for con progresion="full")
    from dnd_sim.core.spellcasting import spell_slots_for

    assert spell_slots_for("full", nivel) == esperado["esp"], f"Nivel {nivel}: espacios"

    # Divine Spark
    assert divine_spark_dice(nivel) == esperado["spark"], f"Nivel {nivel}: Spark dados"

    # Divine Strike
    assert divine_strike_dice(nivel) == esperado["strike"], f"Nivel {nivel}: Strike dados"


def test_salvaciones_competentes():
    """Salvaciones: Sabiduría y Carisma."""
    assert CLERIC_SAVES == ("wis", "cha")


def test_habilidades_elegibles():
    """Habilidades de la clase (5 opciones, elige 2)."""
    assert CLERIC_SKILLS == ("history", "insight", "medicine", "persuasion", "religion")


def test_niveles_asi():
    """ASI en 4, 8, 12, 16."""
    assert CLERIC_ASI_LEVELS == (4, 8, 12, 16)


def test_don_epico():
    """Don épico en nivel 19."""
    assert CLERIC_EPIC_BOON_LEVEL == 19


def test_nivel_subclase():
    """Subclase mínima en nivel 3, rasgos en 3, 6, 10, 14."""
    assert CLERIC_SUBCLASS_LEVEL == 3
    assert CLERIC_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


def test_rasgos_por_nivel():
    """CLERIC_FEATURES documenta la tabla oficial."""
    # Nivel 1: Spellcasting + Divine Order
    assert "Spellcasting" in CLERIC_FEATURES[1]
    assert "Divine Order" in CLERIC_FEATURES[1]
    # Nivel 2: Channel Divinity
    assert "Channel Divinity" in CLERIC_FEATURES[2]
    # Nivel 3: Subclase
    assert "Cleric Subclass" in CLERIC_FEATURES[3]
    # Nivel 5: Sear Undead
    assert "Sear Undead" in CLERIC_FEATURES[5]
    # Nivel 7: Blessed Strikes
    assert "Blessed Strikes" in CLERIC_FEATURES[7]
    # Nivel 10: Divine Intervention
    assert "Divine Intervention" in CLERIC_FEATURES[10]
    # Nivel 14: Improved Blessed Strikes
    assert "Improved Blessed Strikes" in CLERIC_FEATURES[14]
    # Nivel 20: Greater Divine Intervention
    assert "Greater Divine Intervention" in CLERIC_FEATURES[20]


def test_cd_y_ataque_de_conjuro():
    """CD = 8 + competencia + mod SAB; ataque = competencia + mod SAB."""
    # Nivel 1 (PB=2), SAB=16 (mod +3) -> CD 13, ataque +5
    assert spell_save_dc(1, 3) == 13
    assert spell_attack_bonus(1, 3) == 5
    # Nivel 5 (PB=3), SAB=18 (mod +4) -> CD 15, ataque +7
    assert spell_save_dc(5, 4) == 15
    assert spell_attack_bonus(5, 4) == 7
    # Nivel 17 (PB=6), SAB=20 (mod +5) -> CD 19, ataque +11
    assert spell_save_dc(17, 5) == 19
    assert spell_attack_bonus(17, 5) == 11


def test_niveles_fuera_de_rango_se_clampan():
    """Niveles <1 o >20 se clampean a 1..20."""
    assert channel_divinity_uses(0) == channel_divinity_uses(1)
    assert channel_divinity_uses(25) == channel_divinity_uses(20)
    assert cleric_cantrips_known(0) == cleric_cantrips_known(1)
    assert cleric_cantrips_known(25) == cleric_cantrips_known(20)
    assert divine_spark_dice(0) == divine_spark_dice(1)
    assert divine_spark_dice(25) == divine_spark_dice(20)
