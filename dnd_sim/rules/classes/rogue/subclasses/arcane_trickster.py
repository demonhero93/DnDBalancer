"""Subclase Arcane Trickster (Pícaro, PHB 2024).

Es el primer lanzador del Pícaro: reutiliza el lanzamiento de PJ de
Eldritch Knight (tabla de lanzador de un tercio, espacios, preparación
y acciones Magia) con Inteligencia y la lista del mago. Este módulo
añade el esqueleto, los rasgos de nivel y los datos sin efecto; las
mecánicas de Magical Ambush, Versatile Trickster y Spell Thief se
añaden en pasos posteriores.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    MAX_LEVEL, MIN_LEVEL, ROGUE_SUBCLASS_LEVEL, make_third_caster_def,
    at_third_caster_cantrips, at_third_caster_prepared, AT_THIRD_CASTER_PREPARED,
    AT_THIRD_CASTER_CANTRIPS, ThirdCasterFeatures)
from .....core.randomness import sample, pick
from .....core.spellcasting import SpellcastingDef
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ....spells.casting import Spell
from ...common import _de
from ..features import RogueFeatures, _orden_tamano
from ....traits.base import Trait
from ....conditions import Condition

#: Niveles de activación de los rasgos.
MAGICAL_AMBUSH_LEVEL = 9
VERSATILE_TRICKSTER_LEVEL = 13
SPELL_THIEF_LEVEL = 17

#: Mage Hand es obligatorio pero no tiene efecto de combate: el cargador
#: de listas descarta los hechizos sin efecto, así que se registra como
#: dato conocido (sin acción Magia) desde aquí.
MAGE_HAND = Spell(
    name="Mage Hand", index="mage-hand", level=0, school="conjuration",
    ignored="utilidad sin efecto en combate",
)

#: Lanzamiento del Arcane Trickster: tercio, INT y lista del mago.
#: Usa el helper genérico ``make_third_caster_def`` (tablas en
#: ``core/classes/third_caster.py``: una sola fuente).
ARCANE_TRICKSTER_SPELLS = make_third_caster_def(
    min_level=ROGUE_SUBCLASS_LEVEL,
    preparados_table=AT_THIRD_CASTER_PREPARED,
    cantrips_table=AT_THIRD_CASTER_CANTRIPS,
)


def _trucos_iniciales(lista: Any, nivel: int, rng: Any) -> tuple[Any, list]:
    """Mage Hand (dato sin efecto) y los demás trucos soportados.

    Mage Hand no tiene efecto de combate y el parser la marca ``ignored``:
    no entra en el pool lanzable, pero la subclase la exige como truco
    conocido. Se devuelve aparte para registrarla solo como dato.
    """
    pool = [
        hechizo for hechizo in (lista or [])
        if int(getattr(hechizo, "level", 0) or 0) == 0
    ]
    if not pool:
        return MAGE_HAND, []
    mano = next(
        (h for h in pool if getattr(h, "index", "") == "mage-hand"), MAGE_HAND)
    lanzables = [h for h in pool if h is not mano and hechizo_soportado(h)]
    cuenta = min(at_third_caster_cantrips(nivel) - 1, len(lanzables))
    generador = rng if rng is not None else random.Random(0)
    return mano, sample(generador, lanzables, max(0, cuenta))


def _validar_trucos(cantrips: Any, nivel: int) -> list:
    """Valida el número y la presencia obligatoria de Mage Hand."""
    elegidos = list(cantrips)
    esperado = at_third_caster_cantrips(nivel)
    if len(elegidos) != esperado:
        raise ValueError(
            f"trucos conocidos: {len(elegidos)} hechizos, el conteo de la "
            f"tabla para nivel {nivel} es {esperado}.")
    if not any(getattr(h, "index", "") == "mage-hand" for h in elegidos):
        raise ValueError(
            "Arcane Trickster: Mage Hand es obligatorio entre los trucos."
        )
    return elegidos


def _validar_hechizos(hechizos: Any, nivel: int) -> list:
    """Valida que el número de preparados coincida con la tabla."""
    elegidos = list(hechizos)
    esperado = at_third_caster_prepared(nivel)
    if len(elegidos) != esperado:
        raise ValueError(
            f"hechizos preparados: {len(elegidos)} hechizos, el conteo de "
            f"la tabla para nivel {nivel} es {esperado}.")
    return elegidos


@dataclass
class ArcaneTricksterFeatures(Trait, ThirdCasterFeatures):
    """Rasgos del Arcane Trickster y estado por combate."""

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    #: La mano espectral se asume lanzada antes del combate (decisión del
    #: mantenedor): siempre activa desde el nivel 3.
    hand_active: bool = True

    caster_class: str = "arcane_trickster"

    @property
    def spellcasting(self) -> bool:
        """Spellcasting (3): lanzamiento con Inteligencia y lista del mago."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def mage_hand_legerdemain(self) -> bool:
        """Mage Hand Legerdemain (3): dato sin efecto en el simulador."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def arcane_focus(self) -> bool:
        """Foco arcano (3): dato sin efecto (sin componentes)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def cantrip_replacement(self) -> bool:
        """Reemplazo de truco al subir de nivel: dato sin efecto."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def spell_replacement(self) -> bool:
        """Reemplazo de hechizo al subir de nivel: dato sin efecto."""
        return self.level >= ROGUE_SUBCLASS_LEVEL

    @property
    def magical_ambush(self) -> bool:
        """Magical Ambush (9): desventaja en salvación hechizo si Invisible."""
        return self.level >= MAGICAL_AMBUSH_LEVEL

    @property
    def versatile_trickster(self) -> bool:
        """Versatile Trickster (13)."""
        return self.level >= VERSATILE_TRICKSTER_LEVEL

    @property
    def spell_thief(self) -> bool:
        """Spell Thief (17)."""
        return self.level >= SPELL_THIEF_LEVEL

    def reset(self) -> None:
        """Un combate nuevo: la mano vuelve a estar activa."""
        self.hand_active = True

        # --- Magical Ambush (9) ---
    def magical_ambush_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Desventaja en salvación si caster es Invisible."""
        if ctx is None or target is None:
            return False, False, 0
        if getattr(ctx, "actor", None) is not self.owner:
            return False, False, 0
        if not self.magical_ambush:
            return False, False, 0
        if not self.owner.conditions.has(Condition.INVISIBLE):
            return False, False, 0
        return False, True, 0

    def modificar_salvacion(self, habilidad: Any, sujeto: Any,
                            ctx: Any = None) -> tuple[bool, bool, int]:
        """Magical Ambush (9): desventaja en salvación si el lanzador es Invisible.

        Delega al hook estándar magical_ambush_save.
        """
        return self.magical_ambush_save(sujeto, ctx, getattr(ctx, "rng", None))

    # --- Versatile Trickster (13) ---
    def versatile_trickster_extra_target(self, primary: Any, ctx: Any, rng: Any) -> list[Any]:
        """Objetivo adicional para Trip (Cunning Strike)."""
        if not self.versatile_trickster:
            return []
        if ctx is None or not hasattr(ctx, "combatants"):
            return []
        owner = self.owner
        candidatos = []
        for c in ctx.combatants:
            if c is owner or c is primary:
                continue
            if not getattr(c, "alive", True):
                continue
            if not getattr(c, "hostile", True):
                continue
            if _orden_tamano(c) > _orden_tamano("large"):
                continue
            candidatos.append(c)
        if not candidatos:
            return []
        if rng is None:
            return []
        elegido = pick(rng, candidatos)
        return [elegido]

    def trip_objetivos_adicionales(self, target: Any,
                                    ctx: Any = None) -> list:
        """Versatile Trickster (13): segundo objetivo para Trip.

        Delega al hook estándar versatile_trickster_extra_target.
        """
        return self.versatile_trickster_extra_target(target, ctx, getattr(ctx, "rng", None))

    # Spell Thief (17)
    def spell_thief_intercept(self, source: Any, effect: Any,
                              ctx: Any, rng: Any = None) -> bool:
        """Spell Thief (17): reacción para negar y robar un hechizo.

        Se evalúa cuando el Arcane Trickster es el objetivo de un hechizo
        mágico lanzado por otra criatura. Si el AT tiene la reacción disponible,
        no está Incapacitado, y el hechizo es de nivel >= 1 y <= el mayor
        espacio del AT, puede usar su reacción para forzar al lanzador a una
        salvación contra la CD de hechizos del AT.

        Si el lanzador falla:
        - El efecto contra el AT se anula (el llamante lo maneja).
        - El AT "roba" el hechizo: lo añade a sus hechizos conocidos por el
          resto del combate (usa sus espacios, no cuenta contra preparados).
        - El lanzador no puede volver a lanzar ese hechizo en el combate.

        Devuelve ``True`` si el efecto fue interceptado (para negar el daño/
        condición contra el AT).
        """
        if ctx is None or source is None:
            return False
        owner = self.owner
        if owner is None:
            return False
        # Solo nivel 17+
        if not self.spell_thief:
            return False
        # No es el propio turno del AT (reacción a hechizo ajeno).
        if getattr(ctx, "actor", None) is owner:
            return False
        # AT debe estar vivo y tener reacción.
        if not getattr(owner, "alive", True):
            return False
        estado = getattr(owner, "state", None)
        if estado is not None and getattr(estado, "reaction_used", False):
            return False
        if getattr(owner, "can_react", True) is False:
            return False
        if _condicion_incapacitado(owner):
            return False
        # Hechizo debe ser mágico.
        if not getattr(effect, "magical", False):
            return False
        spell_level = getattr(effect, "spell_level", 0) or 0
        # Verificar que el AT puede lanzar ese nivel (tiene espacios).
        max_slot = _max_slot_level(owner)
        puede_lanzar = spell_level >= 1 and spell_level <= max_slot
        # Decidir si usar la reacción (pick uniforme).
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        if pick(rng, ("no", "si")) != "si":
            return False
        # Gastar la reacción.
        if estado is not None:
            estado.reaction_used = True
        # Forzar salvación al lanzador contra la CD de hechizos del AT.
        from ....saves import saving_throw
        dc = owner.spellcasting_pc.sc.save_dc if hasattr(owner, "spellcasting_pc") else 0
        if dc == 0:
            # Fallback: 8 + competencia + mod Int
            dc = 8 + int(getattr(owner, "proficiency", 2) or 0) + int(owner.abilities.mod("int"))
        sr = saving_throw(source, "int", dc, rng, ctx=ctx, magical=True)
        if sr.success:
            # El lanzador supera la salvación: el hechizo se resuelve normalmente
            # pero la reacción se consume.
            _log_line(ctx, f"{owner.name} intenta Spell Thief contra {source.name}: "
                           f"éxito en la salvación (INT {sr.total} vs CD {dc})")
            return False
        # Lanzador falla: negar efecto contra AT.
        _log_line(ctx, f"{owner.name} usa Spell Thief contra {source.name}: "
                       f"fallo en la salvación (INT {sr.total} vs CD {dc})")
        # Robar y bloquear solo si el AT puede lanzar el hechizo (nivel >= 1 y <= max_slot).
        if puede_lanzar:
            _robar_hechizo(owner, source, effect, ctx)
            _bloquear_hechizo_lanzador(source, effect, ctx)
        return True


def _condicion_incapacitado(combatant: Any) -> bool:
    """Comprueba si el combatiente está Incapacitado."""
    from ....conditions import Condition
    tracker = getattr(combatant, "conditions", None)
    if tracker is None:
        return False
    return tracker.has(Condition.INCAPACITATED)


def _max_slot_level(combatant: Any) -> int:
    """Devuelve el nivel de espacio máximo que tiene el combatiente."""
    slots = getattr(combatant, "spell_slots", None)
    if slots is None:
        return 0
    maximos = getattr(slots, "maximos", None)
    if not maximos:
        return 0
    return len(maximos)


def _robar_hechizo(at: Any, source: Any, effect: Any, ctx: Any) -> None:
    """Añade el hechizo robado a los hechizos conocidos del AT por el combate."""
    spell_index = getattr(effect, "spell_index", None)
    spell_name = getattr(effect, "spell_name", None)
    spell_level = getattr(effect, "spell_level", 0) or 0
    if not spell_index or not hasattr(at, "spellcasting_pc"):
        return
    caster = at.spellcasting_pc
    # Añadir a la lista de hechizos preparados (si no está ya).
    # Usamos un conjunto especial para hechizos robados.
    robados = getattr(caster, "hechizos_robados", None)
    if robados is None:
        robados = set()
        caster.hechizos_robados = robados
    if spell_index not in robados:
        robados.add(spell_index)
        _log_line(ctx, f"{at.name} roba el hechizo {spell_name} (nivel {spell_level}) "
                       f"de {source.name}")


def _bloquear_hechizo_lanzador(source: Any, effect: Any, ctx: Any) -> None:
    """Impide que el lanzador vuelva a lanzar el hechizo robado."""
    spell_index = getattr(effect, "spell_index", None)
    if not spell_index:
        return
    # Añadir a un conjunto de hechizos bloqueados en el lanzador.
    bloqueados = getattr(source, "hechizos_bloqueados_spell_thief", None)
    if bloqueados is None:
        bloqueados = set()
        source.hechizos_bloqueados_spell_thief = bloqueados
    bloqueados.add(spell_index)


def apply_arcane_trickster(
    pj: Any,
    level: int | None = None,
    *,
    lista: Any = None,
    rng: Any = None,
    cantrips: Any = None,
    spells: Any = None,
) -> ArcaneTricksterFeatures:
    """Aplica la subclase Arcane Trickster a ``pj`` (pícaro, nivel >= 3).

    ``lista`` es la ``ClassSpellList`` que aporta el cargador de datos
    (``rules`` no importa ``data``); sin ella solo se crean los espacios.
    ``cantrips``/``spells`` son los kwargs explícitos de preparación y se
    validan (número de la tabla, Mage Hand obligatorio, pool legal).
    ``rng`` por defecto con semilla 0 (creación reproducible).
    """
    if _de(pj, RogueFeatures) is None:
        raise ValueError(
            "Primero aplica la clase pícaro con apply_rogue(pj)."
        )
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = MIN_LEVEL if lvl is None else max(
        MIN_LEVEL, min(MAX_LEVEL, int(lvl)))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Arcane Trickster requiere nivel >= 3: llegó {lvl}."
        )
    if cantrips is not None:
        validos = _validar_trucos(cantrips, lvl)
        mano = next(
            h for h in validos if getattr(h, "index", "") == "mage-hand")
        trucos = [h for h in validos if h is not mano]
    else:
        mano, trucos = _trucos_iniciales(lista, lvl, rng)
    if spells is not None:
        preparados = _validar_hechizos(spells, lvl)
    else:
        preparados = None
    caster = aplicar_lanzamiento(
        pj, lvl, ARCANE_TRICKSTER_SPELLS,
        [] if lista is None else lista,
        rng=rng, trucos=trucos, hechizos=preparados,
    )
    if mano is not None and all(
            getattr(h, "index", "") != "mage-hand" for h in caster.trucos):
        caster.trucos.append(mano)
    trait = ArcaneTricksterFeatures(name="Arcane Trickster", level=lvl)
    trait.owner = pj
    pj.traits.append(trait)
    return trait


__all__ = ["ARCANE_TRICKSTER_SPELLS", "ArcaneTricksterFeatures",
           "apply_arcane_trickster"]
