"""Lanzamiento de hechizo de un PJ: estadísticas, espacios y acción Magia.

El componente :class:`PCSpellcasting` guarda la característica, los
datos de lanzamiento (CD = 8 + PB + mod; ataque = PB + mod), los
trucos conocidos, los hechizos preparados y los :class:`SpellSlots`.
La acción :class:`PJSpellAction` es la que se mete en ``pj.actions``
con ``ActionType.ACTION`` (la acción Magia): al ejecutarse elige el
espacio con ``pick`` (sobrecarga uniforme, sin RNG con una sola
opción), lo gasta y construye la acción interna con
:func:`spell_action` pasando **el** ``Spellcasting`` del PJ, de modo que
CD y bonificador son los suyos sin tocar el camino de los monstruos.

Los monstruos con ``Spellcasting`` de ficha no pasan por aquí: sus
acciones siguen construyéndose en ``data/spell_parser.py`` con sus
datos fijos (suite idéntica).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...core.randomness import pick
from ...core.spellcasting import SpellSlots, SpellcastingDef
from ...model.actions import ActionType, CombatAction, TurnResources
from ..usage import ActionUsage
from .casting import Spell, Spellcasting, spell_action
from .preparation import preparar_hechizos


@dataclass
class PCSpellcasting:
    """Componente de lanzamiento de un PJ (no es ``Trait``: sin hooks).

    - ``ability``: característica de lanzamiento (``"int"``...).
    - ``level``: nivel del personaje (escala los trucos al parsear la
      lista con este nivel).
    - ``sc``: :class:`Spellcasting` con la CD y el bonificador del PJ
      (lo que pasa a ``spell_action``).
    - ``slots``: espacios (el mismo objeto que ``Combatant.spell_slots``,
      que ``reset()`` restaura).
    - ``trucos`` / ``preparados``: listas fijas al crear el PJ.
    """

    ability: str
    level: int
    sc: Spellcasting
    slots: SpellSlots
    # Fuera del repr: listas completas de Spell (desc incluida); el repr
    # corto queda en ability/level/sc/slots.
    trucos: list[Spell] = field(default_factory=list, repr=False)
    preparados: list[Spell] = field(default_factory=list, repr=False)


def estadisticas_lanzador(pj: Any, caracteristica: str,
                          nivel: int) -> Spellcasting:
    """CD y bonificador del PJ: ``8 + PB + mod`` y ``PB + mod``.

    Usa la competencia y las características del propio personaje; los
    monstruos no pasan por aquí (siguen con los de su ficha).
    """
    mod = int(pj.abilities.mod(caracteristica))
    pb = int(getattr(pj, "proficiency", 0) or 0)
    return Spellcasting(
        ability=str(caracteristica),
        save_dc=8 + pb + mod,
        attack_bonus=pb + mod,
        level=int(nivel),
        ability_mod=mod,
    )


@dataclass
class PJSpellAction(CombatAction):
    """Acción Magia de un PJ (``ActionType.ACTION``).

    ``es_accion_magia`` la marca para que la Oleada de Acción no pueda
    elegirla en su acción extra (A7). Sin espacio disponible no es
    elegible (``can_use`` sin RNG) y al ejecutarse gasta el espacio que
    ``pick`` elija entre los de nivel >= que el del hechizo.
    """

    spell: Any = None
    # Fuera del repr: es el PCSpellcasting completo del PJ y repetirlo en
    # cada acción imprime trucos/preparados (con Spell enteros) decenas
    # de veces en el repr del personaje.
    caster: Any = field(repr=False, default=None)   # PCSpellcasting
    action_type: ActionType = ActionType.ACTION
    name: str = "Hechizo"
    usage: ActionUsage | None = None
    es_accion_magia: bool = True

    def __post_init__(self) -> None:
        if self.spell is not None:
            self.name = str(getattr(self.spell, "name", "") or self.name)

    def construir(self, slot_level: int | None = None) -> Any:
        """Acción interna con la CD/bonificador del PJ (sin RNG)."""
        return spell_action(self.spell, self.caster.sc,
                            slot_level=slot_level)

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        # Recursos de turno, combatiente vivo y uso (heredado).
        if not super().can_use(*args, **kwargs):
            return False
        if self.spell is None or self.caster is None:
            return False
        # Espacio >= que el del hechizo (truco: siempre; sin RNG).
        nivel = int(getattr(self.spell, "level", 0) or 0)
        if not self.caster.slots.can_cast(nivel):
            return False
        # R5: regla de acción adicional (bonus action spell rule).
        # Si se lanzó hechizo de acción adicional, solo se permite truco de acción.
        # Si se lanzó hechizo de acción no truco, no se permite acción adicional de hechizo.
        resources = None
        for arg in args:
            if isinstance(arg, TurnResources):
                resources = arg
        context = kwargs.get("context") or kwargs.get("ctx")
        if resources is None and context is not None:
            resources = getattr(context, "resources", None)
        if resources is not None:
            es_truco = nivel == 0
            es_accion_bonus = self.action_type == ActionType.BONUS_ACTION
            es_accion = self.action_type == ActionType.ACTION
            if es_accion_bonus and resources.action_noncantrip_spell_cast:
                return False
            if es_accion and not es_truco and resources.bonus_action_spell_cast:
                return False
        # Restricciones del efecto (aliado herido, objetivos...).
        interno = self.construir()
        return bool(interno is not None and interno.can_use(*args, **kwargs))

    def execute(self, context: Any) -> None:
        nivel = int(getattr(self.spell, "level", 0) or 0)
        slot: int | None = None
        if nivel >= 1:
            disponibles = self.caster.slots.niveles_disponibles(nivel)
            if not disponibles:
                return              # sin espacios: no gasta nada
            slot = pick(context.rng, disponibles)  # 1 opción = sin RNG
            self.caster.slots.spend(slot)
        interno = self.construir(slot)
        print(f"DEBUG PJSpellAction.execute: interno={type(interno).__name__ if interno else None}", flush=True)
        if interno is None:
            return
        print(f"DEBUG PJSpellAction.execute: calling interno.execute", flush=True)
        interno.execute(context)
        # R5: marcar hechizos lanzados para la regla de acción adicional.
        resources = getattr(context, "resources", None)
        if resources is not None:
            es_truco = nivel == 0
            es_accion_bonus = self.action_type == ActionType.BONUS_ACTION
            es_accion = self.action_type == ActionType.ACTION
            if es_accion_bonus:
                resources.bonus_action_spell_cast = True
            if es_accion and not es_truco:
                resources.action_noncantrip_spell_cast = True
        # Hook tras lanzar hechizo con espacio (Disciple of Life, etc.)
        if slot is not None:
            from ..traits import hooks
            caster_obj = getattr(self.caster, "caster", None)
            actor = caster_obj or getattr(context, "actor", None)
            if actor is not None:
                for rasgo in hooks(getattr(actor, "traits", None), "after_spell_cast"):
                    try:
                        rasgo.after_spell_cast(actor, self.spell, slot, context)
                    except Exception:
                        pass


def construir_acciones(caster: PCSpellcasting) -> list[PJSpellAction]:
    """Una acción Magia por truco conocido y hechizo preparado."""
    return [PJSpellAction(spell=s, caster=caster)
            for s in [*caster.trucos, *caster.preparados]]


def aplicar_lanzamiento(
    pj: Any,
    nivel: int,
    def_: SpellcastingDef,
    lista_clase: Any,
    *,
    rng: Any = None,
    trucos: Any = None,
    hechizos: Any = None,
) -> PCSpellcasting:
    """Crea el lanzamiento de un PJ: espacios, preparación y acciones.

    Rutina común de todas las clases lanzadoras (la llama su
    ``apply_class``): CD y bonificador del propio PJ (``8 + PB + mod``,
    ``PB + mod``), ``SpellSlots`` en ``pj.spell_slots`` (``reset()`` los
    restaura), trucos y hechizos preparados fijos con
    :func:`preparar_hechizos` y una :class:`PJSpellAction`
    (``ActionType.ACTION``, marca ``es_accion_magia``) por cada uno,
    añadida a ``pj.actions``. Devuelve el componente
    :class:`PCSpellcasting` (también en ``pj.spellcasting_pc``).
    """
    sc = estadisticas_lanzador(pj, def_.caracteristica, nivel)
    slots = SpellSlots.from_def(def_, nivel)
    sel_trucos, sel_hechizos = preparar_hechizos(
        lista_clase, nivel, def_, trucos=trucos, hechizos=hechizos,
        rng=rng)
    caster = PCSpellcasting(
        ability=str(def_.caracteristica),
        level=int(nivel),
        sc=sc,
        slots=slots,
        trucos=list(sel_trucos),
        preparados=list(sel_hechizos),
    )
    pj.spell_slots = slots
    pj.spellcasting_pc = caster
    acciones = construir_acciones(caster)
    pj.actions.extend(acciones)
    pj.attacks.extend(acciones)
    return caster


__all__ = ["PCSpellcasting", "PJSpellAction", "construir_acciones",
           "estadisticas_lanzador", "aplicar_lanzamiento"]
