"""Subclase Eldritch Knight (Caballero Sobrenatural, PHB 2024).

Rasgos por nivel (Fighter 3 / 7 / 10 / 15 / 18):

- **Spellcasting** (3): característica INTELIGENCIA, lista de clase
  ``wizard``, progresión **tercio** con las tablas del helper
  ``third_caster``. **Sin restricción de escuelas**
  (decisión del maintainer): si se confirma evocación/abjuración,
  reactivar el parámetro ``escuelas`` de ``ELDRITCH_KNIGHT_SPELLS``
  aquí. Trucos y hechizos se eligen al crear el PJ con la mecánica
  común (``aplicar_lanzamiento`` → ``preparar_hechizos``), solo del
  pool soportado por el motor.
- **War Bond** (3): **dato sin efecto** (el sim no modela desarme ni
  invocación del arma vinculada; congelado con test).
- **War Magic** (7) — **versión PHB 2024 (decisión del maintainer)**:
  al tomar la acción Atacar, cada ataque puede sustituirse por el
  lanzamiento de un truco de tiempo de lanzamiento una acción (punto
  de consulta ``sustituir_ataque_por_hechizo``, ver A4); consume ese
  ataque y no gasta espacio. La acción sigue siendo una sola, así que
  no toca la restricción de Oleada.
- **Eldritch Strike** (10): +1 truco conocido (tabla de
  ``core/classes.py``) y marca de desventaja en la siguiente salvación
  del objetivo contra un hechizo del dueño (A6).
- **Arcane Charge** (15): **dato sin efecto** (sin movimiento; el
  teletransporte de Oleada no se modela; congelado con test).
- **Improved War Magic** (18) — **versión PHB 2024**: sustituir DOS
  ataques por un hechizo de nivel 1-2 (A5).

Registro: clave ``"eldritch_knight"`` en ``fighter/__init__.py``
(``SubclassDef`` con ``spellcasting=ELDRITCH_KNIGHT_SPELLS``). Ver
``TODO.md`` (plan «Eldritch Knight») y las entradas de
``PASOS-ANTERIORES.txt``.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    MAX_LEVEL,
    MIN_LEVEL,
    make_third_caster_def,
    EK_THIRD_CASTER_PREPARED,
    EK_THIRD_CASTER_CANTRIPS,
    ThirdCasterFeatures,
)
from .....core.randomness import pick
from .....core.spellcasting import SpellcastingDef
from ....spells import aplicar_lanzamiento
from ....spells.caster import PJSpellAction
from ....traits.base import Trait
from .._util import _de
from ..features import FighterFeatures

#: Definición de lanzamiento del Eldritch Knight (PHB 2024): tercio,
#: INT, lista ``wizard``, nivel mínimo 3 y **sin restricción de
#: escuelas** (decisión del maintainer: aquí se reactivaría
#: ``escuelas=("evocation", "abjuration")`` si la regla se confirma).
#: Usa el helper genérico ``make_third_caster_def`` (tablas en
#: ``core/classes/third_caster.py``: una sola fuente).
ELDRITCH_KNIGHT_SPELLS = make_third_caster_def(
    min_level=3,
    preparados_table=EK_THIRD_CASTER_PREPARED,
    cantrips_table=EK_THIRD_CASTER_CANTRIPS,
)


@dataclass
class EldritchKnightFeatures(Trait, ThirdCasterFeatures):
    """Rasgos de la subclase Eldritch Knight.

    ``strike_marks`` es la marca de Eldritch Strike por objetivo con
    caducidad (A6, patrón Vex). ``war_bond`` y ``arcane_charge`` son
    **datos sin efecto** congelados con test: el motor no modela
    desarme, invocación de armas ni movimiento/teletransporte.
    """

    level: int = MIN_LEVEL
    strike_marks: dict[str, int] = field(default_factory=dict)
    war_bond: bool = True
    arcane_charge: bool = True

    caster_class: str = "eldritch_knight"

    # --- War Magic / Improved War Magic (7/18) ---
    def war_magic_options(self, attacker: Any, ctx: Any, rng: Any) -> list[tuple[str, Any, int]]:
        """War Magic (7) / Improved War Magic (18): opciones de sustituir ataque por hechizo."""
        if getattr(ctx, "is_reaction", False):
            return []
        if not getattr(ctx, "in_attack_action", False):
            return []
        if self.level < 7:
            return []
        owner = self.owner
        if owner is None:
            return []
        from ....spells.caster import PJSpellAction
        acciones = getattr(owner, "actions", None) or []
        trucos = [a for a in acciones
                  if isinstance(a, PJSpellAction)
                  and int(getattr(a.spell, "level", 0) or 0) == 0
                  and a.can_use(ctx)]
        grupos: list[tuple[str, list, int]] = []
        if trucos:
            grupos.append(("truco", trucos, 1))
        if self.level >= 18 and getattr(ctx, "restantes", 0) >= 2:
            hechizos = [a for a in acciones
                        if isinstance(a, PJSpellAction)
                        and 1 <= int(getattr(a.spell, "level", 0) or 0) <= 2
                        and a.can_use(ctx)]
            if hechizos:
                grupos.append(("hechizo", hechizos, 2))
        if not grupos:
            return []
        # Formato: (tipo, accion, coste)
        return [(g[0], pick(rng, g[1]), g[2]) for g in grupos]

    # --- Eldritch Strike (10) ---
    def eldritch_strike_mark(self, target: Any, ctx: Any, rng: Any) -> None:
        """Marca objetivo tras impacto con arma (no hechizo)."""
        if target is None:
            return
        ronda = getattr(ctx, "round", None) if ctx is not None else None
        nombre = getattr(target, "name", None)
        if ronda is None or not nombre:
            return
        self.strike_marks[nombre] = int(ronda) + 2
        log = getattr(ctx, "log", None)
        if log is not None:
            log.append(f"  {self.owner.name} marca a {nombre} (Eldritch Strike)")

    def eldritch_strike_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Desventaja en salvación si objetivo está marcado por Eldritch Strike."""
        if ctx is None or target is None:
            return False, False, 0
        if getattr(ctx, "actor", None) is not self.owner:
            return False, False, 0
        nombre = getattr(target, "name", None)
        if not nombre or nombre not in self.strike_marks:
            return False, False, 0
        caduca = self.strike_marks[nombre]
        if caduca <= int(getattr(ctx, "round", 0) or 0):
            self.strike_marks.pop(nombre, None)
            return False, False, 0
        self.strike_marks.pop(nombre, None)
        return False, True, 0

    def after_attack_roll(self, attacker: Any, target: Any, atk: Any,
                          hit: bool, ctx: Any = None,
                          rng: Any = None) -> None:
        """Eldritch Strike (10): marca al objetivo con un arma."""
        if not hit or target is None or attacker is not self.owner:
            return
        if self.level < 10:
            return
        if getattr(atk, "spell_attack", False):
            return
        self.eldritch_strike_mark(target, ctx, rng)

    # Hook para MultiattackAction: War Magic / Improved War Magic
    def modify_multiattack_options(self, actor: Any, chosen: list,
                                   ctx: Any, rng: Any) -> list | None:
        """War Magic (7) / Improved War Magic (18): modifica opciones de multiataque.

        Si el EK está en una acción de ataque y tiene nivel >= 7, puede sustituir
        uno o dos ataques por un truco o hechizo (nivel 1-2).
        Retorna la lista modificada de opciones o None si no aplica.
        """
        if self.level < 7:
            return None
        # Verificar que hay al menos un ataque en chosen
        tiene_ataques = any(not getattr(e, "is_action", False) for e in chosen)
        if not tiene_ataques:
            return None

        owner = self.owner
        if owner is None:
            return None
        from ....spells.caster import PJSpellAction
        acciones = getattr(owner, "actions", None) or []
        trucos = [a for a in acciones
                  if isinstance(a, PJSpellAction)
                  and int(getattr(a.spell, "level", 0) or 0) == 0
                  and a.can_use(ctx)]
        # Improved War Magic: hechizos nivel 1-2 si nivel >= 18 y hay 2+ ataques
        num_ataques = sum(1 for e in chosen if not getattr(e, "is_action", False))
        hechizos = []
        if self.level >= 18 and num_ataques >= 2:
            hechizos = [a for a in acciones
                        if isinstance(a, PJSpellAction)
                        and 1 <= int(getattr(a.spell, "level", 0) or 0) <= 2
                        and a.can_use(ctx)]

        # Para cada entrada en chosen que sea un ataque, ofrecer sustitución
        nuevas_entradas = []
        i = 0
        while i < len(chosen):
            entry = chosen[i]
            if getattr(entry, "is_action", False):
                # No es un ataque, mantener
                nuevas_entradas.append(entry)
                i += 1
                continue
            # Es un ataque: ofrecer opciones
            grupos: list[tuple[str, list, int]] = []
            if trucos:
                grupos.append(("truco", trucos, 1))
            # Improved War Magic: solo ofrecer si quedan 2+ ataques (incluyendo este)
            ataques_restantes = sum(1 for e in chosen[i:] if not getattr(e, "is_action", False))
            if hechizos and ataques_restantes >= 2:
                grupos.append(("hechizo", hechizos, 2))
            if not grupos:
                nuevas_entradas.append(entry)
                i += 1
                continue
            eleccion = pick(rng, ["no", *[g[0] for g in grupos]])
            if eleccion == "no":
                nuevas_entradas.append(entry)
                i += 1
                continue
            _, candidatos, coste = next(g for g in grupos if g[0] == eleccion)
            accion = pick(rng, candidatos)
            # Crear entrada de sustitución
            from dnd_sim.model.actions import AttackEntry
            nuevas_entradas.append(AttackEntry(attack_name=accion.spell.name,
                                                count=1))
            # Consumir entradas adicionales según coste
            i += coste
        return nuevas_entradas

    # Alias para compatibilidad con tests existentes
    def sustituir_ataque_por_hechizo(self, restantes: int, ctx: Any) -> Any:
        """Alias legacy para war_magic_options (compatibilidad con tests).

        Los tests esperan: (accion, coste) o None.
        Legacy: hace pick "no" vs grupos, pero SOLO devuelve Improved War Magic
        (hechizos nivel 1-2, coste 2) cuando restantes >= 2.
        """
        rng = getattr(ctx, "rng", None)
        if rng is None:
            import random
            rng = random.Random(0)
        # war_magic_options usa ctx.restantes; setearlo temporalmente
        old_restantes = getattr(ctx, "restantes", None)
        ctx.restantes = restantes
        try:
            # war_magic_options devuelve [(tipo, accion, coste), ...]
            opciones = self.war_magic_options(self.owner, ctx, rng)
        finally:
            if old_restantes is None:
                delattr(ctx, "restantes")
            else:
                ctx.restantes = old_restantes
        if not opciones:
            return None
        # Reconstruir grupos para el pick "no" vs opciones
        grupos = [(o[0], o[1], o[2]) for o in opciones]
        # Pick: "no" + cada tipo de grupo
        eleccion = pick(rng, ["no", *[g[0] for g in grupos]])
        if eleccion == "no":
            return None
        # Buscar la opción elegida
        for tipo, accion, coste in grupos:
            if tipo == eleccion:
                # Legacy: Improved War Magic (coste 2) solo con restantes >= 2
                # War Magic (coste 1) se devuelve si no hay hechizos disponibles
                if coste == 2:
                    if restantes >= 2:
                        return (accion, coste)
                    return None
                # coste == 1 (truco): devolver si no hay grupo "hechizo" disponible
                tiene_hechizos = any(g[0] == "hechizo" for g in grupos)
                if not tiene_hechizos:
                    return (accion, coste)
                return None
        return None

    def modificar_salvacion(self, habilidad: Any, sujeto: Any,
                            ctx: Any = None) -> tuple[bool, bool, int]:
        """Alias legacy para eldritch_strike_save."""
        rng = getattr(ctx, "rng", None)
        if rng is None:
            import random
            rng = random.Random(0)
        return self.eldritch_strike_save(sujeto, ctx, rng)

    def reset(self) -> None:
        """Un combate nuevo: la marca de Eldritch Strike se borra."""
        self.strike_marks.clear()


def apply_eldritch_knight(
    pj: Any,
    level: int | None = None,
    *,
    lista: Any = None,
    rng: Any = None,
    cantrips: Any = None,
    spells: Any = None,
) -> EldritchKnightFeatures:
    """Aplica la subclase Eldritch Knight a ``pj`` (guerrero, nivel >= 3).

    ``lista`` es la ``ClassSpellList`` que aporta el cargador de datos
    (``rules`` no importa ``data``); sin ella solo se crean los
    espacios (cero hechizos preparados). ``cantrips``/``spells`` son
    los kwargs explícitos de ``preparar_hechizos`` y se validan allí
    (``ValueError`` si repiten, exceden el conteo o no están en el pool
    legal). ``rng`` por defecto con semilla 0 (creación reproducible).
    """
    if _de(pj, FighterFeatures) is None:
        raise ValueError(
            "Primero aplica la clase guerrero con apply_fighter(pj)."
        )
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = MIN_LEVEL if lvl is None else max(MIN_LEVEL, min(MAX_LEVEL, int(lvl)))
    if lvl < 3:
        raise ValueError(
            f"Eldritch Knight requiere nivel >= 3: llegó {lvl}."
        )
    aplicar_lanzamiento(
        pj, lvl, ELDRITCH_KNIGHT_SPELLS,
        [] if lista is None else lista,
        rng=rng, trucos=cantrips, hechizos=spells,
    )
    trait = EldritchKnightFeatures(name="Eldritch Knight", level=lvl)
    trait.owner = pj
    pj.traits.append(trait)
    return trait


__all__ = ["ELDRITCH_KNIGHT_SPELLS", "EldritchKnightFeatures",
           "apply_eldritch_knight"]
