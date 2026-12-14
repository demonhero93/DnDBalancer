"""College of Creation (Colegio de la Creación) - TCE 2021.

Rasgos:
- Nivel 3: Mote of Potential (modifica usos de Inspiración Barda),
  Performance of Creation (crear objeto no mágico, dato sin efecto)
- Nivel 6: Animating Performance (animar objeto Tiny como criatura,
  usa inspiración, patrón tipo Drakewarden)
- Nivel 14: Creative Crescendo (Performance of Creation mejorada:
  múltiples objetos, permanentes, mayor valor)
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....model.actions import ActionType
from .....model.attack import Attack, DamageType, AttackRange
from .....rules.traits.base import Trait
from .....model.combatant import Combatant
from ...common import _de, _es_aliado_vivo
from .....rules.spells import aplicar_lanzamiento
from .....core.classes.bard import (
    bardic_inspiration_die,
    performance_of_creation_gp_value,
    animating_performance_statblock,
    creative_crescendo_max_items,
    _proficiency_bonus,
)
from ..utils import get_bardic_inspiration_die, chain_hook
from ..features import BardFeatures


@dataclass
class AnimatedObject(Combatant):
    """Objeto animado (Tiny construct) para Animating Performance."""

    name: str = "Objeto Animado"
    combatant_type: str = "NPC"
    max_hp: int = 1
    ac: int = 13
    abilities: Any = None
    attacks: tuple = field(default_factory=tuple)
    size: str = "tiny"
    creature_type: str = "construct"

    def __post_init__(self):
        # Crear ataque por defecto
        atk = Attack(
            name="Golpe de Fuerza",
            damage="1d6",
            damage_type=DamageType.FORCE,
            attack_bonus=0,  # se setea en apply_creation
            range_type=AttackRange.MELEE,
        )
        self.attacks = (atk,)
        super().__post_init__()


@dataclass
class CreationFeatures(Trait):
    """Rasgos del College of Creation."""

    level: int = 3
    # Performance of Creation (nivel 3): 1/descanso largo
    performance_of_creation_used: bool = False
    # Animating Performance (nivel 6): objeto animado activo
    animated_object: AnimatedObject | None = None
    animating_performance_active: bool = False
    # Creative Crescendo (nivel 14): mejora Performance of Creation
    creative_crescendo: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal.
        
        Performance of Creation es 1/descanso LARGO, no se recarga en reset.
        """
        # self.performance_of_creation_used = False  # No recargar: es long rest
        self._despawn_animated_object()

    def on_combat_end(self, actor: Any, ctx: Any = None) -> None:
        """Al terminar el combate, despawn el objeto animado."""
        if actor is self.owner:
            self._despawn_animated_object()

    def _despawn_animated_object(self) -> None:
        """Elimina el objeto animado si existe."""
        if self.animated_object is not None:
            self.animated_object = None
            self.animating_performance_active = False

    # --- Mote of Potential (nivel 3) ---
    # Se implementa extendiendo BardicInspirationAction en apply_creation

    # --- Performance of Creation (nivel 3) ---
    def can_performance_of_creation(self) -> bool:
        """¿Puede usar Performance of Creation? (1/descanso largo)."""
        return (self.level >= 3
                and not self.performance_of_creation_used)

    def use_performance_of_creation(self) -> None:
        """Marca Performance of Creation como usada."""
        self.performance_of_creation_used = True

    # --- Animating Performance (nivel 6) ---
    def can_animating_performance(self, rasgo_bard: Any) -> bool:
        """¿Puede animar objeto? (nivel 6+, gasta 1 inspiración)."""
        return (self.level >= 6
                and self.animating_performance_active is False
                and rasgo_bard is not None
                and rasgo_bard.bardic_inspiration_current > 0)

    def spawn_animated_object(self, rasgo_bard: Any, ctx: Any, rng: Any) -> AnimatedObject:
        """Crea y spawnea el objeto animado."""
        statblock = animating_performance_statblock(self.level)
        pb = _proficiency_bonus(self.level)
        spell_mod = rasgo_bard.owner.abilities.mod("cha") if rasgo_bard.owner else 0

        hp = statblock["hp"]
        ac = statblock["ac"]
        attack_bonus = spell_mod + pb
        damage_bonus = spell_mod

        obj = AnimatedObject(
            name=f"Objeto Animado de {rasgo_bard.owner.name}",
            max_hp=hp,
            ac=ac,
            abilities=None,
        )
        obj.current_hp = hp
        # Configurar ataque
        atk = obj.attacks[0]
        atk.attack_bonus = attack_bonus
        atk.damage = f"1d6{'+' + str(damage_bonus) if damage_bonus > 0 else ''}"
        obj.attacks = (atk,)

        self.animated_object = obj
        self.animating_performance_active = True

        _log_line(ctx, f"{rasgo_bard.owner.name} anima un objeto: "
                       f"{hp} PG, CA {ac}, atq +{attack_bonus}, {atk.damage} fuerza")
        return obj

    def end_animating_performance(self) -> None:
        """Termina la animación (objeto destruido o dismiss)."""
        self._despawn_animated_object()

    # --- Creative Crescendo (nivel 14) ---
    # Mejora Performance of Creation: más items, permanentes, mayor valor
    # Se resuelve en apply_creation modificando los límites


def _rasgo(actor: Any) -> CreationFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, CreationFeatures):
            return trait
    return None


def apply_creation(pj, level=None, rng=None) -> CreationFeatures:
    """Aplica College of Creation al PJ (requiere nivel >= 3)."""
    from . import CreationFeatures as _CreationFeatures  # noqa: F401
    from ..features import BardFeatures
    from ..actions import BardicInspirationAction

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_bard = _de(pj, BardFeatures)
    if rasgo_bard is None:
        raise ValueError("College of Creation requiere BardFeatures base.")

    trait = CreationFeatures(name="Colegio de la Creación", level=lvl)
    trait.owner = pj
    trait.performance_of_creation_used = False
    trait.creative_crescendo = lvl >= 14

    # --- Mote of Potential (nivel 3): extender BardicInspirationAction ---
    original_bi_execute = None
    for action in pj.actions:
        if isinstance(action, BardicInspirationAction):
            original_bi_execute = action.execute
            break

    if original_bi_execute is not None:
        def mote_execute(actor: Any, target: Any, ctx: Any = None) -> None:
            # Ejecutar inspiración normal primero
            original_bi_execute(actor, target, ctx)

            # Luego aplicar Mote of Potential si corresponde
            rasgo_creation = _de(actor, CreationFeatures)
            rasgo_bard = _de(actor, BardFeatures)
            if (rasgo_creation is None or rasgo_bard is None
                    or rasgo_creation.level < 3
                    or rasgo_bard.bardic_inspiration_current < 0
                    or ctx is None
                    or target is None
                    or target is actor):
                return

            rng = getattr(ctx, "rng", None)
            if rng is None:
                return

            # Mote of Potential: el bardo elige el tipo de beneficio al USAR la inspiración
            # Aquí simplificamos: si el objetivo va a hacer una prueba/habilidad/ataque/salvación
            # en su próximo turno, se aplica el beneficio correspondiente.
            # Como no tenemos colas de efectos futuros, documentamos la decisión.
            # La implementación completa requeriría hooks en el motor.
            # Por ahora: log y marcar que el objetivo tiene Mote of Potential activo.
            if not hasattr(target, "mote_of_potential"):
                target.mote_of_potential = None
            target.mote_of_potential = {
                "source": actor,
                "die": get_bardic_inspiration_die(rasgo_bard),
                "used": False,
            }
            _log_line(ctx, f"{actor.name} otorga Mote of Potential a {target.name} "
                           f"({get_bardic_inspiration_die(rasgo_bard)})")

        action.execute = mote_execute

    # --- Performance of Creation (nivel 3) ---
    from .actions import PerformanceOfCreationAction
    if lvl >= 3:
        pj.actions = list(pj.actions) + [PerformanceOfCreationAction()]

    # --- Animating Performance (nivel 6) ---
    from .actions import AnimateObjectAction
    if lvl >= 6:
        pj.actions = list(pj.actions) + [AnimateObjectAction()]

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["CreationFeatures", "apply_creation", "AnimatedObject"]