"""Helper genérico para lanzadores de un tercio (Eldritch Knight, Arcane Trickster).

Progresión "third": 1/3 del nivel de clase (redondeo arriba).
INT como característica, lista "wizard", sin restricción de escuelas.
Tablas de trucos y preparados por nivel en este módulo.

NOTA: EK y AT tienen tablas de preparados DIFERENTES (PHB 2024).
- EK: progresión de guerrero (3->13 preparados en nivel 20)
- AT: progresión de pícaro (3->8 preparados en nivel 20)
Los trucos son iguales para ambos.
"""
from __future__ import annotations

# Import perezoso para evitar importaciones circulares
_SpellcastingDef = None

def _get_SpellcastingDef():
    global _SpellcastingDef
    if _SpellcastingDef is None:
        from dnd_sim.core.spellcasting import SpellcastingDef
        _SpellcastingDef = SpellcastingDef
    return _SpellcastingDef


# ---------------------------------------------------------------------------
# Tablas de progresión tercio (PHB 2024)
# ---------------------------------------------------------------------------

# Trucos conocidos por nivel: EK (progresión guerrero)
EK_THIRD_CASTER_CANTRIPS: dict[int, int] = {
    1: 0, 2: 0,
    3: 2, 4: 2, 5: 2, 6: 2,
    7: 2, 8: 2, 9: 2, 10: 3,
    11: 3, 12: 3, 13: 3, 14: 3,
    15: 3, 16: 3, 17: 3, 18: 3,
    19: 3, 20: 3,
}

# Trucos conocidos por nivel: AT (progresión pícaro)
AT_THIRD_CASTER_CANTRIPS: dict[int, int] = {
    1: 0, 2: 0,
    3: 3, 4: 3, 5: 3, 6: 3,
    7: 3, 8: 3, 9: 3, 10: 4,
    11: 4, 12: 4, 13: 4, 14: 4,
    15: 4, 16: 4, 17: 4, 18: 4,
    19: 4, 20: 4,
}

# Alias genérico: usa la tabla EK (para compatibilidad hacia atrás)
THIRD_CASTER_CANTRIPS = EK_THIRD_CASTER_CANTRIPS

# Hechizos preparados: EK (progresión guerrero)
EK_THIRD_CASTER_PREPARED: dict[int, int] = {
    1: 0, 2: 0,
    3: 3, 4: 4, 5: 4, 6: 4,
    7: 5, 8: 6, 9: 6, 10: 7,
    11: 8, 12: 8, 13: 9, 14: 10,
    15: 10, 16: 11, 17: 11, 18: 11,
    19: 12, 20: 13,
}

# Hechizos preparados: AT (progresión pícaro)
AT_THIRD_CASTER_PREPARED: dict[int, int] = {
    1: 0, 2: 0,
    3: 3, 4: 4, 5: 4, 6: 4,
    7: 5, 8: 6, 9: 6, 10: 7,
    11: 8, 12: 8, 13: 9, 14: 10,
    15: 10, 16: 11, 17: 11, 18: 11,
    19: 12, 20: 13,
}

# Alias genérico: usa la tabla AT (para compatibilidad hacia atrás)
THIRD_CASTER_PREPARED = AT_THIRD_CASTER_PREPARED


def ek_third_caster_cantrips(level: int) -> int:
    """Trucos conocidos para Eldritch Knight (progresión guerrero)."""
    return EK_THIRD_CASTER_CANTRIPS.get(level, 0)


def at_third_caster_cantrips(level: int) -> int:
    """Trucos conocidos para Arcane Trickster (progresión pícaro)."""
    return AT_THIRD_CASTER_CANTRIPS.get(level, 0)


# Alias genérico: usa la tabla EK (para compatibilidad hacia atrás)
def third_caster_cantrips(level: int) -> int:
    """Trucos conocidos para un lanzador de tercio genérico (tabla EK)."""
    return THIRD_CASTER_CANTRIPS.get(level, 0)


def ek_third_caster_prepared(level: int) -> int:
    """Hechizos preparados para Eldritch Knight (progresión guerrero)."""
    return EK_THIRD_CASTER_PREPARED.get(level, 0)


def at_third_caster_prepared(level: int) -> int:
    """Hechizos preparados para Arcane Trickster (progresión pícaro)."""
    return AT_THIRD_CASTER_PREPARED.get(level, 0)


# Alias genérico: usa la tabla AT (para compatibilidad hacia atrás)
def third_caster_prepared(level: int) -> int:
    """Hechizos preparados para un lanzador de tercio genérico (tabla AT)."""
    return AT_THIRD_CASTER_PREPARED.get(level, 0)


def make_third_caster_def(
    *,
    caracteristica: str = "int",
    lista_clase: str = "wizard",
    min_level: int = 3,
    preparados_table: dict[int, int] | None = None,
    cantrips_table: dict[int, int] | None = None,
) -> "SpellcastingDef":
    """Factory para un lanzador de un tercio (EK, AT, etc.).

    Progresión "third", característica INT, lista wizard, sin escuelas.
    Las tablas de trucos/preparados usan las funciones de este módulo.
    """
    if preparados_table is None:
        preparados_table = AT_THIRD_CASTER_PREPARED
    if cantrips_table is None:
        cantrips_table = THIRD_CASTER_CANTRIPS
    SpellcastingDef = _get_SpellcastingDef()
    return SpellcastingDef(
        progresion="third",
        caracteristica=caracteristica,
        lista_clase=lista_clase,
        trucos_conocidos={
            lvl: cantrips_table.get(lvl, 0)
            for lvl in range(1, 21)
        },
        preparados={
            lvl: preparados_table.get(lvl, 0)
            for lvl in range(1, 21)
        },
        escuelas=None,
        min_level=min_level,
    )


__all__ = [
    "THIRD_CASTER_CANTRIPS",
    "THIRD_CASTER_PREPARED",
    "EK_THIRD_CASTER_PREPARED",
    "AT_THIRD_CASTER_PREPARED",
    "EK_THIRD_CASTER_CANTRIPS",
    "AT_THIRD_CASTER_CANTRIPS",
    "third_caster_cantrips",
    "third_caster_prepared",
    "ek_third_caster_cantrips",
    "at_third_caster_cantrips",
    "ek_third_caster_prepared",
    "at_third_caster_prepared",
    "make_third_caster_def",
]