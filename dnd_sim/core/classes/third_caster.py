"""Helper genérico para lanzadores de un tercio (Eldritch Knight, Arcane Trickster)
y medio (Paladín, Ranger). Progresión "third": 1/3 nivel; "half": 1/2 nivel.

INT/CHA/SAB como característica, lista wizard/paladin/ranger.
Tablas de trucos y preparados por nivel y por clase.

NOTA: EK y AT tienen tablas de preparados DIFERENTES (PHB 2024).
- EK: progresión de guerrero (3->13 preparados en nivel 20)
- AT: progresión de pícaro (3->8 preparados en nivel 20)
- Paladin/Ranger: progresión "half" (1/2), nivel 2+, característica CHA/SAB.

Clase base mixin: ThirdCasterFeatures para lógica común.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, Literal

from ..spellcasting import SpellcastingDef
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ...rules.traits.base import Trait

# Import perezoso para evitar importaciones circulares
_SpellcastingDef = None

def _get_SpellcastingDef():
    global _SpellcastingDef
    if _SpellcastingDef is None:
        from dnd_sim.core.spellcasting import SpellcastingDef
        _SpellcastingDef = SpellcastingDef
    return _SpellcastingDef


_RNG_CREACION = random.Random(0)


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


# ---------------------------------------------------------------------------
# Tablas de progresión por clase y tipo de caster
# ---------------------------------------------------------------------------

# --- Third Caster (1/3) ---
# EK (Fighter 3+)
EK_THIRD_CASTER_CANTRIPS: dict[int, int] = {
    1: 0, 2: 0,
    3: 2, 4: 2, 5: 2, 6: 2,
    7: 2, 8: 2, 9: 2, 10: 3,
    11: 3, 12: 3, 13: 3, 14: 3,
    15: 3, 16: 3, 17: 3, 18: 3,
    19: 3, 20: 3,
}

# AT (Rogue 3+)
AT_THIRD_CASTER_CANTRIPS: dict[int, int] = {
    1: 0, 2: 0,
    3: 3, 4: 3, 5: 3, 6: 3,
    7: 3, 8: 3, 9: 3, 10: 4,
    11: 4, 12: 4, 13: 4, 14: 4,
    15: 4, 16: 4, 17: 4, 18: 4,
    19: 4, 20: 4,
}

EK_THIRD_CASTER_PREPARED: dict[int, int] = {
    1: 0, 2: 0,
    3: 3, 4: 4, 5: 4, 6: 4,
    7: 5, 8: 6, 9: 6, 10: 7,
    11: 8, 12: 8, 13: 9, 14: 10,
    15: 10, 16: 11, 17: 11, 18: 11,
    19: 12, 20: 13,
}

AT_THIRD_CASTER_PREPARED: dict[int, int] = {
    1: 0, 2: 0,
    3: 3, 4: 4, 5: 4, 6: 4,
    7: 5, 8: 6, 9: 6, 10: 7,
    11: 8, 12: 8, 13: 9, 14: 10,
    15: 10, 16: 11, 17: 11, 18: 11,
    19: 12, 20: 13,
}

# --- Half Caster (1/2) ---
# Paladin (Paladin 2+)
PALADIN_HALF_CASTER_CANTRIPS: dict[int, int] = {i: 0 for i in range(1, 21)}  # Paladins no tienen trucos en PHB 2024

PALADIN_HALF_CASTER_PREPARED: dict[int, int] = {
    1: 0, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4,
    7: 5, 8: 5, 9: 6, 10: 6,
    11: 7, 12: 7, 13: 8, 14: 8,
    15: 9, 16: 9, 17: 10, 18: 10,
    19: 11, 20: 11,
}

# Ranger (Ranger 2+)
RANGER_HALF_CASTER_CANTRIPS: dict[int, int] = {i: 0 for i in range(1, 21)}  # Rangers no tienen trucos en PHB 2024

RANGER_HALF_CASTER_PREPARED: dict[int, int] = {
    1: 0, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4,
    7: 5, 8: 5, 9: 6, 10: 6,
    11: 7, 12: 7, 13: 8, 14: 8,
    15: 9, 16: 9, 17: 10, 18: 10,
    19: 11, 20: 11,
}


# ---------------------------------------------------------------------------
# Selectores por clase y progresión
# ---------------------------------------------------------------------------

CasterProgression = Literal["third", "half"]
CasterClass = Literal["eldritch_knight", "arcane_trickster", "paladin", "ranger"]

_CASTER_CANTRIPS: dict[CasterProgression, dict[CasterClass, dict[int, int]]] = {
    "third": {
        "eldritch_knight": EK_THIRD_CASTER_CANTRIPS,
        "arcane_trickster": AT_THIRD_CASTER_CANTRIPS,
    },
    "half": {
        "paladin": PALADIN_HALF_CASTER_CANTRIPS,
        "ranger": RANGER_HALF_CASTER_CANTRIPS,
    },
}

_CASTER_PREPARED: dict[CasterProgression, dict[CasterClass, dict[int, int]]] = {
    "third": {
        "eldritch_knight": EK_THIRD_CASTER_PREPARED,
        "arcane_trickster": AT_THIRD_CASTER_PREPARED,
    },
    "half": {
        "paladin": PALADIN_HALF_CASTER_PREPARED,
        "ranger": RANGER_HALF_CASTER_PREPARED,
    },
}

_CASTER_CHARACTERISTIC: dict[CasterClass, str] = {
    "eldritch_knight": "int",
    "arcane_trickster": "int",
    "paladin": "cha",
    "ranger": "wis",
}

_CASTER_SPELL_LIST: dict[CasterClass, str] = {
    "eldritch_knight": "wizard",
    "arcane_trickster": "wizard",
    "paladin": "paladin",
    "ranger": "ranger",
}

_CASTER_MIN_LEVEL: dict[CasterClass, int] = {
    "eldritch_knight": 3,
    "arcane_trickster": 3,
    "paladin": 2,
    "ranger": 2,
}

_CASTER_PROGRESSION: dict[CasterClass, CasterProgression] = {
    "eldritch_knight": "third",
    "arcane_trickster": "third",
    "paladin": "half",
    "ranger": "half",
}


def third_caster_cantrips_by_class(class_name: CasterClass, level: int) -> int:
    """Trucos conocidos para una clase y nivel dados."""
    prog = _CASTER_PROGRESSION[class_name]
    table = _CASTER_CANTRIPS[prog][class_name]
    return table.get(level, 0)


def third_caster_prepared_by_class(class_name: CasterClass, level: int) -> int:
    """Hechizos preparados para una clase y nivel dados."""
    prog = _CASTER_PROGRESSION[class_name]
    table = _CASTER_PREPARED[prog][class_name]
    return table.get(level, 0)


def third_caster_characteristic(class_name: CasterClass) -> str:
    """Característica de lanzamiento para una clase."""
    return _CASTER_CHARACTERISTIC[class_name]


def third_caster_spell_list(class_name: CasterClass) -> str:
    """Lista de clase para una clase."""
    return _CASTER_SPELL_LIST[class_name]


def third_caster_min_level(class_name: CasterClass) -> int:
    """Nivel mínimo para la subclase/lanzador."""
    return _CASTER_MIN_LEVEL[class_name]


def third_caster_progression(class_name: CasterClass) -> CasterProgression:
    """Progresión de lanzador para una clase."""
    return _CASTER_PROGRESSION[class_name]


# ---------------------------------------------------------------------------
# Trait mixin base para terceros/medios lanzadores
# ---------------------------------------------------------------------------

@dataclass
class ThirdCasterFeatures:
    """Mixin base para lanzadores de progresión parcial (third/half).

    NOTA: No hereda de Trait para evitar import de core -> rules.
    Las subclases en rules/ deben heredar de Trait y mezclar esta clase.
    """
    """Mixin base para lanzadores de progresión parcial (third/half).

    Proporciona:
    - reset(): limpia estado por combate
    - spellcasting property: True si level >= min_level
    - level check, owner, rng_creacion
    - prepare_spells(): lógica común de preparación
    """

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Subclase puede sobrescribir estos atributos de clase
    caster_class: CasterClass = "eldritch_knight"
    _rng_creacion: random.Random = field(default_factory=lambda: random.Random(0), repr=False)

    def __post_init__(self):
        # Asegurar que el owner se propague
        if self.owner is not None:
            self.owner = self.owner

    @property
    def spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros."""
        return self.level >= third_caster_min_level(self.caster_class)

    @property
    def progression(self) -> CasterProgression:
        return third_caster_progression(self.caster_class)

    @property
    def characteristic(self) -> str:
        return third_caster_characteristic(self.caster_class)

    @property
    def spell_list(self) -> str:
        return third_caster_spell_list(self.caster_class)

    @property
    def min_level(self) -> int:
        return third_caster_min_level(self.caster_class)

    @property
    def cantrips_known(self) -> int:
        return third_caster_cantrips_by_class(self.caster_class, self.level)

    @property
    def prepared_spells_count(self) -> int:
        return third_caster_prepared_by_class(self.caster_class, self.level)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass  # Subclases pueden sobrescribir

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno (no hay flags por turno en base)."""
        pass

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Limpieza al final de cualquier turno."""
        pass

    # --- Hooks estándar para terceros/medios lanzadores ---
    # War Magic / Improved War Magic (EK 7/18)
    def war_magic_options(self, attacker: Any, ctx: Any, rng: Any) -> list[tuple[str, Any, int]]:
        """War Magic (7) / Improved War Magic (18): opciones de sustituir ataque por hechizo.

        Devuelve lista de tuplas (tipo, accion, coste) donde tipo in ("truco", "hechizo").
        Retorna lista vacía si no es elegible (sin RNG).
        """
        return []  # Subclases implementan

    # Eldritch Strike (EK 10)
    def eldritch_strike_mark(self, target: Any, ctx: Any, rng: Any) -> None:
        """Marca objetivo tras impacto con arma (no hechizo)."""
        pass  # Subclases implementan

    def eldritch_strike_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Desventaja en salvación si objetivo está marcado por Eldritch Strike.
        Retorna (consumir_marca, desventaja, bonus).
        """
        return False, False, 0

    # Magical Ambush (AT 9)
    def magical_ambush_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Desventaja en salvación si caster es Invisible.
        Retorna (consumir_ambush, desventaja, bonus).
        """
        return False, False, 0

    # Versatile Trickster (AT 13)
    def versatile_trickster_extra_target(self, primary: Any, ctx: Any, rng: Any) -> list[Any]:
        """Objetivo adicional para Trip (Cunning Strike)."""
        return []

    # Spell Thief (AT 17)
    def spell_thief_intercept(self, source: Any, effect: Any, ctx: Any, rng: Any = None) -> bool:
        """Intercepta hechizo enemigo, fuerze salvación al lanzador, roba hechizo.
        Retorna True si interceptado (efecto anulado contra AT).
        """
        return False

    def prepare_spells(
        self,
        pj: Any,
        lista: Any,
        rng: Any,
        *,
        cantrips: Any = None,
        spells: Any = None,
    ) -> Any:
        """Lógica común de preparación de hechizos para terceros/medios lanzadores.

        Args:
            pj: el personaje (PlayerCharacter)
            lista: lista de hechizos de la clase (ClassSpellList)
            rng: generador aleatorio
            cantrips: lista explícita de trucos (opcional)
            spells: lista explícita de preparados (opcional)

        Returns:
            El caster (spellcasting_pc) con trucos y preparados configurados.
        """
        from ....spells import aplicar_lanzamiento

        caster_class = self.caster_class
        level = self.level
        progression = self.progression
        characteristic = self.characteristic
        spell_list = self.spell_list

        # Crear SpellcastingDef específico para esta clase
        cantrips_table = _CASTER_CANTRIPS[self.progression][caster_class]
        preparados_table = _CASTER_PREPARED[self.progression][caster_class]

        SpellcastingDef = _get_SpellcastingDef()
        def_ = SpellcastingDef(
            progresion=progression,
            caracteristica=characteristic,
            lista_clase=spell_list,
            trucos_conocidos={
                lvl: cantrips_table.get(lvl, 0) for lvl in range(1, 21)
            },
            preparados={
                lvl: preparados_table.get(lvl, 0) for lvl in range(1, 21)
            },
            escuelas=None,
            min_level=self.min_level,
        )

        # Aplicar lanzamiento con validaciones específicas por subclase
        caster = aplicar_lanzamiento(
            pj, level, def_, lista or [],
            rng=rng, trucos=cantrips, hechizos=spells,
        )
        return caster


# ---------------------------------------------------------------------------
# Factory para SpellcastingDef (progresión third o half)
# ---------------------------------------------------------------------------

def make_partial_caster_def(
    *,
    caster_class: CasterClass,
    preparados_table: dict[int, int] | None = None,
    cantrips_table: dict[int, int] | None = None,
) -> SpellcastingDef:
    """Factory para un lanzador de progresión parcial (third/half).

    Args:
        caster_class: "eldritch_knight", "arcane_trickster", "paladin", "ranger"
        preparados_table: tabla custom de preparados (opcional)
        cantrips_table: tabla custom de trucos (opcional)

    Usa las tablas por defecto de la clase si no se pasan.
    """
    prog = third_caster_progression(caster_class)

    if preparados_table is None:
        preparados_table = _CASTER_PREPARED[prog][caster_class]
    if cantrips_table is None:
        cantrips_table = _CASTER_CANTRIPS[prog][caster_class]

    SpellcastingDef = _get_SpellcastingDef()
    return SpellcastingDef(
        progresion=prog,
        caracteristica=third_caster_characteristic(caster_class),
        lista_clase=third_caster_spell_list(caster_class),
        trucos_conocidos={
            lvl: cantrips_table.get(lvl, 0) for lvl in range(1, 21)
        },
        preparados={
            lvl: preparados_table.get(lvl, 0) for lvl in range(1, 21)
        },
        escuelas=None,
        min_level=third_caster_min_level(caster_class),
    )


# Alias para compatibilidad hacia atrás
def make_third_caster_def(
    *,
    caracteristica: str = "int",
    lista_clase: str = "wizard",
    min_level: int = 3,
    preparados_table: dict[int, int] | None = None,
    cantrips_table: dict[int, int] | None = None,
) -> SpellcastingDef:
    """Factory legacy para third caster (EK/AT). Usa make_partial_caster_def internamente."""
    # Detectar clase por parámetros legacy
    if min_level == 3 and caracteristica == "int" and lista_clase == "wizard":
        if preparados_table == EK_THIRD_CASTER_PREPARED:
            caster_class = "eldritch_knight"
        elif preparados_table == AT_THIRD_CASTER_PREPARED:
            caster_class = "arcane_trickster"
        else:
            caster_class = "eldritch_knight"  # default
    else:
        # Fallback a EK
        caster_class = "eldritch_knight"
    return make_partial_caster_def(
        caster_class=caster_class,
        preparados_table=preparados_table,
        cantrips_table=cantrips_table,
    )


# ---------------------------------------------------------------------------
# Funciones legacy (compatibilidad)
# ---------------------------------------------------------------------------

def ek_third_caster_cantrips(level: int) -> int:
    return EK_THIRD_CASTER_CANTRIPS.get(level, 0)

def at_third_caster_cantrips(level: int) -> int:
    return AT_THIRD_CASTER_CANTRIPS.get(level, 0)

def third_caster_cantrips(level: int) -> int:
    return EK_THIRD_CASTER_CANTRIPS.get(level, 0)

def ek_third_caster_prepared(level: int) -> int:
    return EK_THIRD_CASTER_PREPARED.get(level, 0)

def at_third_caster_prepared(level: int) -> int:
    return AT_THIRD_CASTER_PREPARED.get(level, 0)

def third_caster_prepared(level: int) -> int:
    return AT_THIRD_CASTER_PREPARED.get(level, 0)


# ---------------------------------------------------------------------------
# ConcentrationTrait mixin: limpieza automática al perder concentración
# ---------------------------------------------------------------------------

class ConcentrationTrait:
    """Mixin para casters que necesitan limpiar efectos en objetivos
    cuando pierden la concentración.

    Uso: heredar en el rasgo del caster (ej. ThirdCasterFeatures, ClericFeatures, etc.)
    y llamar a `on_lose_concentration(ctx)` cuando se pierda la concentración.
    """
    # Lista de efectos activos en objetivos que dependen de la concentración.
    # Cada entrada es una tupla (target, cleanup_callable) donde cleanup_callable(target, ctx)
    # remueve el efecto específico.
    _concentration_effects: list[tuple[Any, Any]] = field(default_factory=list, repr=False)

    def add_concentration_effect(self, target: Any, cleanup_fn: Any) -> None:
        """Registra un efecto que depende de la concentración del caster.

        Args:
            target: el objetivo del efecto (aliado, enemigo, etc.)
            cleanup_fn: función callable(target, ctx) que limpia el efecto en el objetivo.
        """
        self._concentration_effects.append((target, cleanup_fn))

    def on_lose_concentration(self, ctx: Any = None) -> None:
        """Limpia todos los efectos registrados cuando se pierde la concentración.

        Debe llamarse desde chequeo_concentracion_al_danio u otro punto
        cuando se confirma que la concentración se rompe.
        """
        for target, cleanup_fn in self._concentration_effects:
            try:
                cleanup_fn(target, ctx)
            except Exception:
                pass
        self._concentration_effects.clear()


__all__ = [
    # Tablas third
    "EK_THIRD_CASTER_CANTRIPS",
    "AT_THIRD_CASTER_CANTRIPS",
    "EK_THIRD_CASTER_PREPARED",
    "AT_THIRD_CASTER_PREPARED",
    "third_caster_cantrips",
    "third_caster_prepared",
    "ek_third_caster_cantrips",
    "at_third_caster_cantrips",
    "ek_third_caster_prepared",
    "at_third_caster_prepared",
    # Tablas half
    "PALADIN_HALF_CASTER_CANTRIPS",
    "PALADIN_HALF_CASTER_PREPARED",
    "RANGER_HALF_CASTER_CANTRIPS",
    "RANGER_HALF_CASTER_PREPARED",
    # Selectores por clase
    "third_caster_cantrips_by_class",
    "third_caster_prepared_by_class",
    "third_caster_characteristic",
    "third_caster_spell_list",
    "third_caster_min_level",
    "third_caster_progression",
    # Trait base
    "ThirdCasterFeatures",
    "ConcentrationTrait",
    # Factories
    "make_partial_caster_def",
    "make_third_caster_def",
]