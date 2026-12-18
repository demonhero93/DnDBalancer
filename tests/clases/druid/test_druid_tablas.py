"""Tests de las tablas de nivel del Druida (PHB 2024).

Comprueba los 20 niveles contra la tabla oficial: CD, trucos, preparados,
espacios, Wild Shape (usos, CR, nado/vuelo), Circle Spells, etc.
"""

from __future__ import annotations

import pytest
from dnd_sim.core.classes import (
    ARID_LAND_SPELLS,
    DRUID_ASI_LEVELS,
    DRUID_EPIC_BOON_LEVEL,
    DRUID_FEATURES,
    DRUID_SAVES,
    DRUID_SKILLS,
    DRUID_SUBCLASS_FEATURE_LEVELS,
    DRUID_SUBCLASS_LEVEL,
    MOON_CIRCLE_FORMS_CR,
    POLAR_LAND_SPELLS,
    SEA_WRATH_DAMAGE,
    SPORES_HALO_DAMAGE,
    STARRY_FORMS,
    TEMPERATE_LAND_SPELLS,
    TROPICAL_LAND_SPELLS,
    druid_cantrips_known,
    druid_prepared_spells,
    spell_attack_bonus,
    spell_save_dc,
    wild_shape_max_cr,
    wild_shape_swim_fly,
    wild_shape_uses,
)

# Tabla oficial PHB 2024 (nivel -> valores esperados)
TABLA_OFICIAL = {
    1: {
        "ws_uses": 0,
        "ws_cr": 0.0,
        "ws_swim": False,
        "ws_fly": False,
        "tr": 2,
        "pr": 4,
        "esp": (2,),
    },
    2: {
        "ws_uses": 2,
        "ws_cr": 0.25,
        "ws_swim": False,
        "ws_fly": False,
        "tr": 2,
        "pr": 5,
        "esp": (3,),
    },
    3: {
        "ws_uses": 2,
        "ws_cr": 0.25,
        "ws_swim": False,
        "ws_fly": False,
        "tr": 2,
        "pr": 6,
        "esp": (4, 2),
        "subclass": True,
    },
    4: {
        "ws_uses": 2,
        "ws_cr": 0.5,
        "ws_swim": False,
        "ws_fly": False,
        "tr": 3,
        "pr": 7,
        "esp": (4, 3),
        "asi": True,
    },
    5: {
        "ws_uses": 2,
        "ws_cr": 1.0,
        "ws_swim": True,
        "ws_fly": False,
        "tr": 3,
        "pr": 9,
        "esp": (4, 3, 2),
    },
    6: {
        "ws_uses": 2,
        "ws_cr": 1.0,
        "ws_swim": True,
        "ws_fly": False,
        "tr": 3,
        "pr": 10,
        "esp": (4, 3, 3),
        "subclass_feat": True,
    },
    7: {
        "ws_uses": 2,
        "ws_cr": 1.0,
        "ws_swim": True,
        "ws_fly": False,
        "tr": 3,
        "pr": 11,
        "esp": (4, 3, 3, 1),
    },
    8: {
        "ws_uses": 2,
        "ws_cr": 2.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 3,
        "pr": 12,
        "esp": (4, 3, 3, 2),
        "asi": True,
    },
    9: {
        "ws_uses": 2,
        "ws_cr": 2.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 3,
        "pr": 14,
        "esp": (4, 3, 3, 3, 1),
    },
    10: {
        "ws_uses": 2,
        "ws_cr": 2.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 15,
        "esp": (4, 3, 3, 3, 2),
        "subclass_feat": True,
    },
    11: {
        "ws_uses": 2,
        "ws_cr": 3.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 16,
        "esp": (4, 3, 3, 3, 2, 1),
    },
    12: {
        "ws_uses": 2,
        "ws_cr": 3.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 16,
        "esp": (4, 3, 3, 3, 2, 1),
        "asi": True,
    },
    13: {
        "ws_uses": 2,
        "ws_cr": 3.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 17,
        "esp": (4, 3, 3, 3, 2, 1, 1),
    },
    14: {
        "ws_uses": 2,
        "ws_cr": 4.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 17,
        "esp": (4, 3, 3, 3, 2, 1, 1),
        "subclass_feat": True,
    },
    15: {
        "ws_uses": 2,
        "ws_cr": 4.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 18,
        "esp": (4, 3, 3, 3, 2, 1, 1, 1),
    },
    16: {
        "ws_uses": 2,
        "ws_cr": 4.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 18,
        "esp": (4, 3, 3, 3, 2, 1, 1, 1),
        "asi": True,
    },
    17: {
        "ws_uses": 2,
        "ws_cr": 5.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 19,
        "esp": (4, 3, 3, 3, 2, 1, 1, 1, 1),
        "subclass_feat": True,
    },
    18: {
        "ws_uses": 2,
        "ws_cr": 5.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 20,
        "esp": (4, 3, 3, 3, 3, 1, 1, 1, 1),
        "timeless": True,
        "beast_spells": True,
    },
    19: {
        "ws_uses": 2,
        "ws_cr": 5.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 21,
        "esp": (4, 3, 3, 3, 3, 2, 1, 1, 1),
        "boon": True,
    },
    20: {
        "ws_uses": 2,
        "ws_cr": 6.0,
        "ws_swim": True,
        "ws_fly": True,
        "tr": 4,
        "pr": 22,
        "esp": (4, 3, 3, 3, 3, 2, 2, 1, 1),
        "archdruid": True,
    },
}


@pytest.mark.parametrize("nivel", range(1, 21))
def test_tabla_oficial_nivel(nivel):
    """Cada nivel coincide con la tabla PHB 2024."""
    esperado = TABLA_OFICIAL[nivel]

    # Wild Shape usos
    assert wild_shape_uses(nivel) == esperado["ws_uses"], f"Nivel {nivel}: WS usos"

    # Wild Shape max CR
    assert wild_shape_max_cr(nivel) == esperado["ws_cr"], f"Nivel {nivel}: WS CR"

    # Wild Shape nado/vuelo
    swim, fly = wild_shape_swim_fly(nivel)
    assert swim == esperado["ws_swim"], f"Nivel {nivel}: WS swim"
    assert fly == esperado["ws_fly"], f"Nivel {nivel}: WS fly"

    # Trucos conocidos
    assert druid_cantrips_known(nivel) == esperado["tr"], f"Nivel {nivel}: trucos"

    # Hechizos preparados
    assert druid_prepared_spells(nivel) == esperado["pr"], f"Nivel {nivel}: preparados"

    # Espacios (usando spell_slots_for con progresion="full")
    from dnd_sim.core.spellcasting import spell_slots_for

    assert spell_slots_for("full", nivel) == esperado["esp"], f"Nivel {nivel}: espacios"


def test_salvaciones_competentes():
    """Salvaciones: Inteligencia y Sabiduría."""
    assert DRUID_SAVES == ("int", "wis")


def test_habilidades_elegibles():
    """Habilidades de la clase (8 opciones, elige 2)."""
    assert DRUID_SKILLS == (
        "arcana",
        "animal-handling",
        "insight",
        "medicine",
        "nature",
        "perception",
        "religion",
        "survival",
    )


def test_niveles_asi():
    """ASI en 4, 8, 12, 16."""
    assert DRUID_ASI_LEVELS == (4, 8, 12, 16)


def test_don_epico():
    """Don épico en nivel 19."""
    assert DRUID_EPIC_BOON_LEVEL == 19


def test_nivel_subclase():
    """Subclase mínima en nivel 3, rasgos en 3, 6, 10, 14."""
    assert DRUID_SUBCLASS_LEVEL == 3
    assert DRUID_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


def test_rasgos_por_nivel():
    """DRUID_FEATURES documenta la tabla oficial."""
    assert "Spellcasting" in DRUID_FEATURES[1]
    assert "Druidic" in DRUID_FEATURES[1]
    assert "Druidcraft" in DRUID_FEATURES[1]
    assert "Wild Shape" in DRUID_FEATURES[2]
    assert "Wild Companion" in DRUID_FEATURES[2]
    assert "Druid Subclass" in DRUID_FEATURES[3]
    assert "Wild Shape Improvement" in DRUID_FEATURES[5]
    assert "Subclass Feature" in DRUID_FEATURES[6]
    assert "Wild Shape Improvement" in DRUID_FEATURES[8]
    assert "Subclass Feature" in DRUID_FEATURES[10]
    assert "Wild Shape Improvement" in DRUID_FEATURES[14]
    assert "Timeless Body" in DRUID_FEATURES[18]
    assert "Beast Spells" in DRUID_FEATURES[18]
    assert "Epic Boon" in DRUID_FEATURES[19]
    assert "Archdruid" in DRUID_FEATURES[20]


def test_cd_y_ataque_de_conjuro():
    """CD = 8 + competencia + mod SAB; ataque = competencia + mod SAB."""
    assert spell_save_dc(1, 3) == 13
    assert spell_attack_bonus(1, 3) == 5
    assert spell_save_dc(5, 4) == 15
    assert spell_attack_bonus(5, 4) == 7
    assert spell_save_dc(17, 5) == 19
    assert spell_attack_bonus(17, 5) == 11


def test_niveles_fuera_de_rango_se_clampan():
    """Niveles <1 o >20 se clampean a 1..20."""
    assert wild_shape_uses(0) == wild_shape_uses(1)
    assert wild_shape_uses(25) == wild_shape_uses(20)
    assert druid_cantrips_known(0) == druid_cantrips_known(1)
    assert druid_cantrips_known(25) == druid_cantrips_known(20)


# =============================================================================
# SUBCLASES - Circle Spells y features específicas
# =============================================================================


def test_circle_of_the_land_spells():
    """Circle of the Land: 4 terrenos con hechizos en niveles 3,5,7,9 (índices API druid válidos)."""  # noqa: E501
    # Arid
    assert ARID_LAND_SPELLS[3] == [
        "sleet-storm",
        "wind-wall",
        "protection-from-energy",
        "speak-with-plants",
    ]
    assert ARID_LAND_SPELLS[5] == ["blight", "locate-creature"]
    assert ARID_LAND_SPELLS[7] == ["insect-plague", "wall-of-stone"]
    assert ARID_LAND_SPELLS[9] == ["transport-via-plants", "wall-of-thorns"]

    # Polar
    assert POLAR_LAND_SPELLS[3] == ["hold-person", "spike-growth", "sleet-storm", "water-walk"]
    assert POLAR_LAND_SPELLS[5] == ["ice-storm", "stoneskin"]
    assert POLAR_LAND_SPELLS[7] == ["cone-of-cold", "conjure-elemental"]
    assert POLAR_LAND_SPELLS[9] == ["cone-of-cold", "wall-of-thorns"]

    # Temperate
    assert TEMPERATE_LAND_SPELLS[3] == [
        "wind-wall",
        "plant-growth",
        "spike-growth",
        "conjure-animals",
    ]
    assert TEMPERATE_LAND_SPELLS[5] == ["blight", "polymorph"]
    assert TEMPERATE_LAND_SPELLS[7] == ["insect-plague", "tree-stride"]
    assert TEMPERATE_LAND_SPELLS[9] == ["mass-cure-wounds", "wall-of-stone"]

    # Tropical
    assert TROPICAL_LAND_SPELLS[3] == [
        "water-breathing",
        "protection-from-poison",
        "sleet-storm",
        "speak-with-animals",
    ]
    assert TROPICAL_LAND_SPELLS[5] == ["blight", "polymorph"]
    assert TROPICAL_LAND_SPELLS[7] == ["insect-plague", "scrying"]
    assert TROPICAL_LAND_SPELLS[9] == ["mass-cure-wounds", "reincarnate"]


def test_circle_of_the_moon_forms_cr():
    """Circle of the Moon: CR escala 1/2/3/4/5/6 en niveles 3/6/9/12/15/18."""
    assert MOON_CIRCLE_FORMS_CR == {
        3: 1.0,
        6: 2.0,
        9: 3.0,
        12: 4.0,
        15: 5.0,
        18: 6.0,
    }


def test_circle_of_the_sea_wrath_damage():
    """Circle of the Sea: Wrath of the Sea damage escala 1d6/2d6/3d6/4d6."""
    assert SEA_WRATH_DAMAGE == {
        3: "1d6",
        6: "2d6",
        10: "3d6",
        14: "4d6",
    }


def test_circle_of_the_stars_forms():
    """Circle of the Stars: 3 formas Starry Form."""
    assert STARRY_FORMS == ("archer", "chalice", "dragon")


def test_circle_of_spores_halo_damage():
    """Circle of Spores: Halo of Spores damage escala 1d4/1d6/1d8/1d10."""
    assert SPORES_HALO_DAMAGE == {
        3: "1d4",
        6: "1d6",
        10: "1d8",
        14: "1d10",
    }
