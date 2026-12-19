"""Clases base unificadas para lanzadores de conjuros (Full / Half / Third Caster).

Centraliza la lógica común de progresión de conjuros, slots, trucos, preparados,
CD, ataque de conjuro y preparación. Elimina duplicación entre Bard, Cleric,
Druid, Sorcerer, Wizard (Full), Paladin, Ranger (Half), Eldritch Knight,
Arcane Trickster (Third).

Las clases concretas en `core/classes/*.py` (ej. `wizard.py`) definen SOLO
datos: característica, lista de clase, tablas específicas. La lógica vive aquí.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, ClassVar

from ..shared import (
    clamp,
    proficiency_bonus,
    spell_save_dc,
    spell_attack_bonus,
    # Full caster
    FULL_CASTER_CANTRIPS_KNOWN,
    FULL_CASTER_PREPARED_SPELLS,
    FULL_CASTER_SPELL_SLOTS,
    full_caster_cantrips_known,
    full_caster_prepared_spells,
    # Half caster
    HALF_CASTER_CANTRIPS,
    HALF_CASTER_PREPARED_SPELLS,
    HALF_CASTER_SPELL_SLOTS,
    half_caster_prepared_spells,
)
from .third_caster import (
    third_caster_cantrips_by_class,
    third_caster_prepared_by_class,
    third_caster_characteristic,
    third_caster_spell_list,
    third_caster_min_level,
    third_caster_progression,
    CasterClass,
    CasterProgression,
)
from ..spellcasting import SpellcastingDef, spell_slots_for


# =============================================================================
# Tablas de progresión por tipo (delegadas a shared.py / spellcasting.py)
# =============================================================================

_PROGRESSION_TABLES: dict[str, dict] = {
    "full": {
        "cantrips": FULL_CASTER_CANTRIPS_KNOWN,
        "prepared": FULL_CASTER_PREPARED_SPELLS,
        "slots": FULL_CASTER_SPELL_SLOTS,
        "cantrips_fn": full_caster_cantrips_known,
        "prepared_fn": full_caster_prepared_spells,
    },
    "half": {
        "cantrips": HALF_CASTER_CANTRIPS,
        "prepared": HALF_CASTER_PREPARED_SPELLS,
        "slots": HALF_CASTER_SPELL_SLOTS,
        "cantrips_fn": lambda lvl: 0,  # half casters no tienen trucos en PHB 2024
        "prepared_fn": half_caster_prepared_spells,
    },
    "third": {
        # Third caster usa selectores por clase (EK/AT/Paladin/Ranger)
        "cantrips": None,
        "prepared": None,
        "slots": None,  # THIRD_SLOTS en spellcasting.py
        "cantrips_fn": None,
        "prepared_fn": None,
    },
}


# =============================================================================
# Base abstracta
# =============================================================================

@dataclass
class CasterFeatures:
    """Mixin base para cualquier lanzador de conjuros.

    Atributos que DEBE definir la subclase concreta (WizardFeatures, ClericFeatures, etc.):
    - progression: "full" | "half" | "third"
    - characteristic: "int" | "wis" | "cha"
    - spell_list: "wizard" | "cleric" | "druid" | "bard" | "sorcerer" | "paladin" | "ranger"
    - min_level: int (1 full, 2 half, 3 third)

    Atributos opcionales para third caster:
    - caster_class: CasterClass ("eldritch_knight" | "arcane_trickster" | "paladin" | "ranger")

    Estado por combate:
    - level: int (nivel de PJ, manda en tablas)
    - owner: Combatant (referencia al dueño)
    """

    # --- Configuración (subclase concreta define estos ClassVar) ---
    progression: ClassVar[str] = "full"
    characteristic: ClassVar[str] = "int"
    spell_list: ClassVar[str] = "wizard"
    min_level: ClassVar[int] = 1
    caster_class: ClassVar[CasterClass | None] = None  # solo para third

    # --- Estado por instancia ---
    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Cache computado (se invalida en reset)
    _cached_spell_save_dc: int | None = field(default=None, repr=False)
    _cached_spell_attack_bonus: int | None = field(default=None, repr=False)
    _cached_casting_mod: int | None = field(default=None, repr=False)

    # -------------------------------------------------------------------------
    # Propiedades computadas (delegadas a shared.py / spellcasting.py)
    # -------------------------------------------------------------------------

    @property
    def casting_mod(self) -> int:
        """Modificador de la característica de lanzamiento (INT/WIS/CHA)."""
        if self._cached_casting_mod is None and self.owner is not None:
            self._cached_casting_mod = self.owner.abilities.mod(self.characteristic)
        return self._cached_casting_mod or 0

    @property
    def spell_save_dc(self) -> int:
        """CD de conjuros: 8 + mod característica + competencia."""
        if self._cached_spell_save_dc is None and self.owner is not None:
            self._cached_spell_save_dc = 8 + self.casting_mod + proficiency_bonus(self.level)
        return self._cached_spell_save_dc or 0

    @property
    def spell_attack_bonus(self) -> int:
        """Bonificador de ataque de conjuro: competencia + mod característica."""
        if self._cached_spell_attack_bonus is None and self.owner is not None:
            self._cached_spell_attack_bonus = proficiency_bonus(self.level) + self.casting_mod
        return self._cached_spell_attack_bonus or 0

    @property
    def cantrips_known(self) -> int:
        """Trucos conocidos según progresión y nivel."""
        if self.progression == "third":
            assert self.caster_class is not None, "Third caster requiere caster_class"
            return third_caster_cantrips_by_class(self.caster_class, self.level)
        table = _PROGRESSION_TABLES[self.progression]["cantrips_fn"]
        return table(self.level) if table else 0

    @property
    def prepared_spells_count(self) -> int:
        """Hechizos preparados de nivel 1+ según progresión y nivel."""
        if self.progression == "third":
            assert self.caster_class is not None, "Third caster requiere caster_class"
            return third_caster_prepared_by_class(self.caster_class, self.level)
        table = _PROGRESSION_TABLES[self.progression]["prepared_fn"]
        return table(self.level) if table else 0

    @property
    def spell_slots(self) -> tuple[int, ...]:
        """Tupla de espacios de conjuro (índice 0 = nivel 1)."""
        return spell_slots_for(self.progression, self.level)

    @property
    def has_spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros."""
        return self.level >= self.min_level

    # -------------------------------------------------------------------------
    # Ciclo de vida por combate
    # -------------------------------------------------------------------------

    def reset(self) -> None:
        """Nuevo combate: limpia caches y flags por turno."""
        self._cached_spell_save_dc = None
        self._cached_spell_attack_bonus = None
        self._cached_casting_mod = None

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno (override en subclases si necesitan flags)."""
        pass

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Limpieza al final de cualquier turno."""
        pass

    # -------------------------------------------------------------------------
    # Preparación de hechizos (común a todas las progresiones)
    # -------------------------------------------------------------------------

    def prepare_spells(
        self,
        pj: Any,
        spell_list: Any,
        rng: Any,
        *,
        cantrips: Any = None,
        spells: Any = None,
    ) -> Any:
        """Crea y configura el spellcasting_pc del PJ.

        Args:
            pj: PlayerCharacter
            spell_list: ClassSpellList (lista de hechizos de la clase desde API)
            rng: generador aleatorio
            cantrips: lista explícita de índices de trucos (opcional)
            spells: lista explícita de índices de preparados (opcional)

        Returns:
            El caster (spellcasting_pc) con trucos y preparados configurados.
        """
        from ...rules.spells import aplicar_lanzamiento

        # Construir SpellcastingDef según progresión
        def_ = self._make_spellcasting_def()

        # Aplicar lanzamiento con validaciones
        caster = aplicar_lanzamiento(
            pj, self.level, def_, spell_list or [],
            rng=rng, trucos=cantrips, hechizos=spells,
        )
        return caster

    def _make_spellcasting_def(self) -> SpellcastingDef:
        """Factory interno para SpellcastingDef según progresión."""
        if self.progression == "third":
            assert self.caster_class is not None
            from .third_caster import make_partial_caster_def
            return make_partial_caster_def(caster_class=self.caster_class)

        # Full / Half: usar tablas de shared.py
        cantrips_table = _PROGRESSION_TABLES[self.progression]["cantrips"]
        prepared_table = _PROGRESSION_TABLES[self.progression]["prepared"]

        return SpellcastingDef(
            progresion=self.progression,
            caracteristica=self.characteristic,
            lista_clase=self.spell_list,
            trucos_conocidos={
                lvl: cantrips_table.get(lvl, 0) for lvl in range(1, 21)
            } if cantrips_table else {},
            preparados={
                lvl: prepared_table.get(lvl, 0) for lvl in range(1, 21)
            } if prepared_table else {},
            escuelas=None,
            min_level=self.min_level,
        )


# =============================================================================
# Full Caster (Bard, Cleric, Druid, Sorcerer, Wizard)
# =============================================================================

class FullCaster(CasterFeatures):
    """Lanzador completo: progresión "full", nivel mínimo 1."""

    progression: ClassVar[str] = "full"
    min_level: ClassVar[int] = 1
    # characteristic y spell_list los define la subclase concreta


# =============================================================================
# Half Caster (Paladin, Ranger)
# =============================================================================

class HalfCaster(CasterFeatures):
    """Semilanzador: progresión "half", nivel mínimo 2, sin trucos (PHB 2024)."""

    progression: ClassVar[str] = "half"
    min_level: ClassVar[int] = 2
    # characteristic y spell_list los define la subclase concreta


# =============================================================================
# Third Caster (Eldritch Knight, Arcane Trickster)
# =============================================================================

class ThirdCaster(CasterFeatures):
    """Lanzador de tercio: progresión "third", nivel mínimo 3.

    Requiere definir caster_class para seleccionar tablas correctas:
    - "eldritch_knight" (INT, wizard, tabla guerrero)
    - "arcane_trickster" (INT, wizard, tabla pícaro)
    - "paladin" (CHA, paladin, half caster)
    - "ranger" (WIS, ranger, half caster)

    Incluye hooks para features específicas de subclase:
    - War Magic / Improved War Magic (EK 7/18)
    - Eldritch Strike (EK 10)
    - Magical Ambush (AT 9)
    - Versatile Trickster (AT 13)
    - Spell Thief (AT 17)
    """

    progression: ClassVar[str] = "third"
    min_level: ClassVar[int] = 3
    caster_class: ClassVar[CasterClass] = "eldritch_knight"

    # --- Hooks para features de subclase (override en rules/) ---

    def war_magic_options(self, attacker: Any, ctx: Any, rng: Any) -> list[tuple[str, Any, int]]:
        """War Magic (nv 7) / Improved War Magic (nv 18): opciones de sustituir ataque por hechizo.

        Retorna lista de tuplas (tipo, accion, coste) donde tipo in ("truco", "hechizo").
        Lista vacía si no es elegible.
        """
        return []

    def eldritch_strike_mark(self, target: Any, ctx: Any, rng: Any) -> None:
        """Eldritch Strike (EK nv 10): marca objetivo tras impacto con arma."""
        pass

    def eldritch_strike_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Desventaja en salvación si objetivo está marcado por Eldritch Strike.
        Retorna (consumir_marca, desventaja, bonus).
        """
        return False, False, 0

    def magical_ambush_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Magical Ambush (AT nv 9): desventaja en salvación si caster es Invisible.
        Retorna (consumir_ambush, desventaja, bonus).
        """
        return False, False, 0

    def versatile_trickster_extra_target(self, primary: Any, ctx: Any, rng: Any) -> list[Any]:
        """Versatile Trickster (AT nv 13): objetivo adicional para Trip (Cunning Strike)."""
        return []

    def spell_thief_intercept(self, source: Any, effect: Any, ctx: Any, rng: Any = None) -> bool:
        """Spell Thief (AT nv 17): intercepta hechizo enemigo, roba hechizo.
        Retorna True si interceptado (efecto anulado contra AT).
        """
        return False


# =============================================================================
# Factories unificadas para SpellcastingDef (capa core, datos puros)
# =============================================================================

def make_full_caster_def(
    *,
    characteristic: str,
    spell_list: str,
    cantrips_table: dict[int, int] | None = None,
    prepared_table: dict[int, int] | None = None,
    escuelas: tuple[str, ...] | None = None,
    min_level: int = 1,
) -> SpellcastingDef:
    """Factory para lanzador completo (Bard, Cleric, Druid, Sorcerer, Wizard).

    Args:
        characteristic: "int" | "wis" | "cha"
        spell_list: "wizard" | "cleric" | "druid" | "bard" | "sorcerer"
        cantrips_table: tabla custom de trucos (opcional, default PHB 2024 full)
        prepared_table: tabla custom de preparados (opcional, default PHB 2024 full)
        escuelas: restricción de escuelas (opcional, ej. ("evocation",) para Evoker)
        min_level: nivel mínimo (default 1)
    """
    if cantrips_table is None:
        cantrips_table = FULL_CASTER_CANTRIPS_KNOWN
    if prepared_table is None:
        prepared_table = FULL_CASTER_PREPARED_SPELLS

    return SpellcastingDef(
        progresion="full",
        caracteristica=characteristic,
        lista_clase=spell_list,
        trucos_conocidos={lvl: cantrips_table.get(lvl, 0) for lvl in range(1, 21)},
        preparados={lvl: prepared_table.get(lvl, 0) for lvl in range(1, 21)},
        escuelas=escuelas,
        min_level=max(1, min_level),
    )


def make_half_caster_def(
    *,
    characteristic: str,
    spell_list: str,
    cantrips_table: dict[int, int] | None = None,
    prepared_table: dict[int, int] | None = None,
    escuelas: tuple[str, ...] | None = None,
    min_level: int = 2,
) -> SpellcastingDef:
    """Factory para semilanzador (Paladin, Ranger).

    Args:
        characteristic: "cha" | "wis"
        spell_list: "paladin" | "ranger"
        cantrips_table: tabla custom (default 0 en PHB 2024)
        prepared_table: tabla custom (default PHB 2024 half)
        escuelas: restricción de escuelas (opcional)
        min_level: nivel mínimo (default 2)
    """
    if cantrips_table is None:
        cantrips_table = HALF_CASTER_CANTRIPS
    if prepared_table is None:
        prepared_table = HALF_CASTER_PREPARED_SPELLS

    return SpellcastingDef(
        progresion="half",
        caracteristica=characteristic,
        lista_clase=spell_list,
        trucos_conocidos={lvl: cantrips_table.get(lvl, 0) for lvl in range(1, 21)},
        preparados={lvl: prepared_table.get(lvl, 0) for lvl in range(1, 21)},
        escuelas=escuelas,
        min_level=max(1, min_level),
    )


# Third caster factory: mantener compatibilidad con firma legacy
# (caracteristica, lista_clase, min_level, preparados_table, cantrips_table)
from .third_caster import make_third_caster_def as _make_third_caster_def_legacy
from .third_caster import make_partial_caster_def as make_third_caster_def_new

# Alias legacy para código existente (eldritch_knight.py, arcane_trickster.py)
make_third_caster_def = _make_third_caster_def_legacy


__all__ = [
    # Base
    "CasterFeatures",
    # Progresiones
    "FullCaster",
    "HalfCaster",
    "ThirdCaster",
    # Factories
    "make_full_caster_def",
    "make_half_caster_def",
    "make_third_caster_def",
    # Utilidades re-exportadas
    "CasterClass",
    "CasterProgression",
]