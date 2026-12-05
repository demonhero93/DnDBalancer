"""Tests de las tablas puras del Monje (PHB 2024)."""
from __future__ import annotations

import pytest

from dnd_sim.core.classes.monk import (
    MIN_LEVEL,
    MAX_LEVEL,
    MONK_ASI_LEVELS,
    MONK_EPIC_BOON_LEVEL,
    MONK_FEATURES,
    MONK_SAVES,
    MONK_SKILLS,
    MONK_SUBCLASS_FEATURE_LEVELS,
    MONK_SUBCLASS_LEVEL,
    deflect_redirect_damage,
    deflect_reduce_damage,
    extra_attacks_for,
    focus_points,
    martial_arts_die,
    monk_save_dc,
    stunning_strike_dc,
    unarmored_movement_bonus,
)


class TestMonkTablasBasicas:
    """Niveles válidos y clamping."""

    def test_nivel_minimo_y_maximo(self) -> None:
        assert MIN_LEVEL == 1
        assert MAX_LEVEL == 20

    def test_clamping_fuera_de_rango(self) -> None:
        from dnd_sim.core.classes.monk import _clamp

        assert _clamp(0) == 1
        assert _clamp(21) == 20
        assert _clamp(-5) == 1
        assert _clamp("3") == 3


class TestMonkDadosArtesMarciales:
    """Dado de Artes Marciales por nivel (parametrizado)."""

    @pytest.mark.parametrize(
        "nivel,esperado",
        [
            (1, "1d6"),
            (2, "1d6"),
            (3, "1d6"),
            (4, "1d6"),
            (5, "1d8"),
            (6, "1d8"),
            (10, "1d8"),
            (11, "1d10"),
            (12, "1d10"),
            (16, "1d10"),
            (17, "1d12"),
            (18, "1d12"),
            (20, "1d12"),
        ],
    )
    def test_dado_artes_marciales_por_nivel(
        self, nivel: int, esperado: str
    ) -> None:
        assert martial_arts_die(nivel) == esperado


class TestMonkPuntosEnfoque:
    """Puntos de Enfoque por nivel."""

    @pytest.mark.parametrize(
        "nivel,esperado",
        [
            (1, 0),
            (2, 2),
            (3, 3),
            (5, 5),
            (10, 10),
            (17, 17),
            (20, 20),
        ],
    )
    def test_puntos_enfoque_por_nivel(self, nivel: int, esperado: int) -> None:
        assert focus_points(nivel) == esperado


class TestMonkMovimientoSinArmadura:
    """Bonificador de movimiento sin armadura (dato sin efecto)."""

    @pytest.mark.parametrize(
        "nivel,esperado",
        [
            (1, 0),
            (2, 10),
            (3, 10),
            (5, 10),
            (6, 15),
            (9, 15),
            (10, 20),
            (13, 20),
            (14, 25),
            (17, 25),
            (18, 30),
            (20, 30),
        ],
    )
    def test_movimiento_sin_armadura_por_nivel(
        self, nivel: int, esperado: int
    ) -> None:
        assert unarmored_movement_bonus(nivel) == esperado


class TestMonkAtaquesPorAccion:
    """Ataques por acción Atacar."""

    @pytest.mark.parametrize(
        "nivel,esperado",
        [
            (1, 1),
            (2, 1),
            (3, 1),
            (4, 1),
            (5, 2),
            (10, 2),
            (11, 2),
            (20, 2),
        ],
    )
    def test_ataques_por_accion_atacar(self, nivel: int, esperado: int) -> None:
        assert extra_attacks_for(nivel) == esperado


class TestMonkNivelesSubclase:
    """Niveles de rasgo de subclase."""

    def test_nivel_minimo_subclase(self) -> None:
        assert MONK_SUBCLASS_LEVEL == 3

    def test_niveles_rasgo_subclase(self) -> None:
        assert MONK_SUBCLASS_FEATURE_LEVELS == (3, 6, 11, 17)


class TestMonkASIYDonEpico:
    """Niveles ASI y Don Épico."""

    def test_asi_levels(self) -> None:
        assert MONK_ASI_LEVELS == (4, 8, 12, 16)

    def test_epic_boon_level(self) -> None:
        assert MONK_EPIC_BOON_LEVEL == 19


class TestMonkSalvacionesYHabilidades:
    """Salvaciones competentes y habilidades elegibles."""

    def test_salvaciones_competentes(self) -> None:
        assert MONK_SAVES == ("str", "dex")

    def test_habilidades_elegibles(self) -> None:
        assert MONK_SKILLS == (
            "acrobatics",
            "athletics",
            "history",
            "insight",
            "religion",
            "stealth",
        )


class TestMonkTablaRasgos:
    """Tabla de rasgos por nivel (documentación)."""

    def test_rasgos_nivel_1(self) -> None:
        assert MONK_FEATURES[1] == ("Martial Arts", "Unarmored Defense")

    def test_rasgos_nivel_2(self) -> None:
        assert MONK_FEATURES[2] == (
            "Monk's Focus",
            "Flurry of Blows",
            "Patient Defense",
            "Step of the Wind",
            "Unarmored Movement",
            "Uncanny Metabolism",
        )

    def test_rasgos_nivel_5(self) -> None:
        assert MONK_FEATURES[5] == ("Extra Attack", "Stunning Strike")

    def test_rasgos_nivel_20(self) -> None:
        assert MONK_FEATURES[20] == ("Body and Mind",)


class TestMonkDeflectAttacks:
    """Cálculos de Deflect Attacks (fórmulas puras)."""

    def test_reduccion_daño_deflect(self) -> None:
        # nivel 3, DES +2 -> 1d10+5
        assert deflect_reduce_damage(3, 2) == "1d10+5"
        # nivel 10, DES +3 -> 1d10+13
        assert deflect_reduce_damage(10, 3) == "1d10+13"
        # nivel 3, DES -1 -> 1d10+2
        assert deflect_reduce_damage(3, -1) == "1d10+2"

    def test_redireccion_daño_deflect(self) -> None:
        # nivel 3 -> 2d6 (dado AM = 1d6)
        assert deflect_redirect_damage(3) == "2d6"
        # nivel 10 -> 2d8 (dado AM = 1d8)
        assert deflect_redirect_damage(10) == "2d8"
        # nivel 17 -> 2d12 (dado AM = 1d12)
        assert deflect_redirect_damage(17) == "2d12"


class TestMonkCDs:
    """CD de salvaciones de PF y Stunning Strike."""

    def test_monk_save_dc(self) -> None:
        # nivel 5, SAB +3, PB +3 -> 8+3+3=14
        assert monk_save_dc(5, 3) == 14
        # nivel 1, SAB +2, PB +2 -> 8+2+2=12
        assert monk_save_dc(1, 2) == 12

    def test_stunning_strike_dc(self) -> None:
        assert stunning_strike_dc(5, 3) == 14
        assert stunning_strike_dc(1, 2) == 12