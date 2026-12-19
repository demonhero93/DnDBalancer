"""Subclase Warrior of Shadow del Monje (PHB 2024).

Adaptada al Monje PHB 2024: usa Puntos de Enfoque (PF) y la CD de PF del
Monje (8 + mod Sab + competencia).

Decisiones de simulación documentadas:

- **LUZ (convención global)**: el Monje SIEMPRE está en Luz tenue u
  Oscuridad. La exigencia de luz ("entero en Luz tenue u Oscuridad")
  se da por CUMPLIDA. "Terminar el turno en Luz brillante" NUNCA
  ocurre. NO se añaden parámetros de luz.

- **Shadow Arts** (3): tres DATOS sin efecto.
  - Darkness: conjuro con concentración, fuera de alcance. No se
    ofrece como acción ni entra en listas de hechizos. Anotado en
    TODO.md: requiere concentración y modelo de visibilidad.
  - Darkvision: DATO.
  - Shadowy Figments: DATO.

- **Shadow Step** (6): EFECTO CONDICIONADO.
  - Acción adicional, SIN coste de PF.
  - El Monje se teletransporta (DATO: movimiento) y tiene VENTAJA en
    el siguiente ataque CUERPO A CUERPO antes del final de ese turno.
  - Implementación: usa el patrón `ventaja_pendiente` del Rogue
    (Steady Aim). Flag `shadow_step_pending` que se consume al
    siguiente ataque cuerpo a cuerpo y se limpia al final del turno.
  - Se ofrece solo si el motor resuelve la acción adicional ANTES de
    un ataque cuerpo a cuerpo. Si el motor resuelve la acción
    adicional DESPUÉS de la acción, la ventaja no puede tener efecto
    (mismo caso que Kensei's Shot O32c). En ese caso Shadow Step
    queda como DATO SIN EFECTO, se anota en DUDAS y TODO.md.
  - No cuesta PF. Compite con las demás opciones de la acción
    adicional por `pick` uniforme.

- **Improved Shadow Step** (11): EFECTO.
  - Variante de Shadow Step con 1 PF.
  - Elimina la exigencia de luz (ya cumplida por convención).
  - Como parte de la misma acción adicional, el Monje hace un golpe
    sin armas INMEDIATAMENTE tras el teletransporte.
  - Ese golpe es el "siguiente ataque cuerpo a cuerpo" y tiene
    VENTAJA (se consume en él).
  - El golpe es normal (dado AM, DEX, Stunning Strike, etc.). NO
    cuenta como golpe de Flurry ni de la acción Atacar.
  - Objetivo: `pick` uniforme entre enemigos válidos.
  - Se ofrece solo con ≥1 PF y ≥1 enemigo. Funciona aunque la
    acción adicional se resuelva después de la acción.
  - Opciones de acción adicional a partir del 11: Shadow Step (si
    procede), Improved Shadow Step (con ≥1 PF) y las demás del Monk:
    `pick` uniforme. Solo una por turno.

- **Cloak of Shadows** (17): EFECTO.
  - Magic action, 3 PF. Se ofrece solo con ≥3 PF y sin la capa ya
    activa. Dura 10 rondas o hasta Incapacitado ("terminar el turno
    en Luz brillante" nunca ocurre).
  - Efectos mientras dura:
    a) **Invisibility persistente**: reutiliza la condición
       Invisible con `break_on_attack=False` (patrón Superior
       Invisibility O27). NO se rompe al atacar, hacer daño ni
       lanzar hechizo. Las criaturas que ignoren Invisible siguen
       la lógica existente.
    b) **Partially Incorporeal**: DATO SIN EFECTO (movimiento).
    c) **Shadow Flurry**: Flurry of Blows no cuesta PF mientras la
       capa esté activa. Punto de extensión "coste de Flurry of
       Blows" (coste 0 PF con la capa activa; el Flurry sigue
       siendo acción adicional, se ofrece aunque el Monje tenga 0 PF).
  - Decisión de activar: `pick` uniforme entre acciones disponibles.

"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.classes.monk import monk_save_dc
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....conditions import Condition, apply_condition
from ....saves import registrar_resistencia, saving_throw
from ....traits.base import Trait
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
SHADOW_ARTS_LEVEL = 3
SHADOW_STEP_LEVEL = 6
IMPROVED_SHADOW_STEP_LEVEL = 11
CLOAK_OF_SHADOWS_LEVEL = 17

#: Costes en PF.
SHADOW_STEP_COST = 0
IMPROVED_SHADOW_STEP_COST = 1
CLOAK_OF_SHADOWS_COST = 3

#: Duración de Cloak of Shadows en rondas (1 minuto = 10 rondas).
CLOAK_OF_SHADOWS_DURATION = 10


@dataclass
class ShadowFeatures(Trait):
    """Rasgos de Warrior of Shadow y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Shadow Step (nivel 6): ventaja en el siguiente ataque cuerpo a cuerpo
    shadow_step_pending: bool = False

    # Cloak of Shadows (nivel 17): estado de la capa
    cloak_of_shadows_active: bool = False
    cloak_of_shadows_rounds_left: int = 0

    def reset(self) -> None:
        """Un combate nuevo: limpia flags y estado de la capa."""
        self.shadow_step_pending = False
        self.cloak_of_shadows_active = False
        self.cloak_of_shadows_rounds_left = 0

    @property
    def shadow_arts(self) -> bool:
        return self.level >= SHADOW_ARTS_LEVEL

    @property
    def shadow_step(self) -> bool:
        return self.level >= SHADOW_STEP_LEVEL

    @property
    def improved_shadow_step(self) -> bool:
        return self.level >= IMPROVED_SHADOW_STEP_LEVEL

    @property
    def cloak_of_shadows(self) -> bool:
        return self.level >= CLOAK_OF_SHADOWS_LEVEL

    # --- Hook: on_turn_start (limpia flag de Shadow Step) ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Limpia la ventaja pendiente de Shadow Step al empezar el turno propio."""
        if actor is not self.owner:
            return
        if self.shadow_step_pending:
            self.shadow_step_pending = False
            _log_line(ctx, f"{self.owner.name}: termina la ventaja de Shadow Step")

    # --- Hook: on_any_turn_start (decrementa duración de Cloak of Shadows) ---
    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Decrementa la duración de Cloak of Shadows al inicio de CUALQUIER turno."""
        if self.cloak_of_shadows_active:
            self.cloak_of_shadows_rounds_left -= 1
            if self.cloak_of_shadows_rounds_left <= 0:
                self.cloak_of_shadows_active = False
                _log_line(ctx, f"{getattr(self.owner, 'name', self.owner)}: Cloak of Shadows termina")

    # --- Shadow Step / Improved Shadow Step: flag de ventaja en siguiente ataque melee ---
    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                 rango: Any, ctx: Any = None,
                                 rng: Any = None, atk: Any = None) -> None:
        """Shadow Step / Improved Shadow Step: concede Ventaja en el siguiente ataque cuerpo a cuerpo."""
        if (attacker is not self.owner or not self.shadow_step_pending
                or atk is None):
            return
        # Solo ataques cuerpo a cuerpo
        from .....core.enums import AttackRange
        if rango is not AttackRange.MELEE:
            return
        # Consumir la ventaja
        self.shadow_step_pending = False
        mods.advantage_sources.append("Shadow Step")

    # --- Shadow Step (nivel 6): acción adicional, ventaja en siguiente ataque melee ---
    class ShadowStepAction(CombatAction):
        """Shadow Step: acción adicional, sin PF, ventaja en siguiente ataque melee."""

        def __init__(self) -> None:
            self.name = "Paso Sombrío (Shadow Step)"
            self.action_type = ActionType.BONUS_ACTION
            self.usage = None

        def can_use(self, *args: Any, **kwargs: Any) -> bool:
            if not super().can_use(*args, **kwargs):
                return False
            ctx = _contexto(args, kwargs)
            actor = getattr(ctx, "actor", None)
            if actor is None:
                return False
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "ShadowFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.shadow_step:
                return False
            if rasgo.shadow_step_pending:
                return False
            # Se ofrece solo si hay al menos un enemigo para atacar después
            # (la ventaja se usa en el siguiente ataque melee)
            # No comprobamos aquí si habrá ataque melee; `pick` decide.
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "ShadowFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.shadow_step:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return

            rasgo.shadow_step_pending = True
            _log_line(ctx, f"{actor.name} usa Shadow Step: ventaja en el "
                            f"siguiente ataque cuerpo a cuerpo")

    # --- Improved Shadow Step (nivel 11): acción adicional 1 PF, golpe inmediato con ventaja ---
    class ImprovedShadowStepAction(CombatAction):
        """Improved Shadow Step: acción adicional 1 PF, teletransporte + golpe melee inmediato con ventaja."""

        def __init__(self) -> None:
            self.name = "Paso Sombrío Mejorado (Improved Shadow Step)"
            self.action_type = ActionType.BONUS_ACTION
            self.usage = None

        def can_use(self, *args: Any, **kwargs: Any) -> bool:
            if not super().can_use(*args, **kwargs):
                return False
            ctx = _contexto(args, kwargs)
            actor = getattr(ctx, "actor", None)
            if actor is None:
                return False
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "ShadowFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.improved_shadow_step:
                return False
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < IMPROVED_SHADOW_STEP_COST:
                return False
            # Al menos un enemigo válido
            from ....core.targeting import valid_targets
            enemigos = valid_targets(actor, ctx=ctx)
            if not enemigos:
                return False
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "ShadowFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.improved_shadow_step:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < IMPROVED_SHADOW_STEP_COST:
                return

            from dnd_sim.core.targeting import valid_targets
            enemigos = valid_targets(actor, ctx=ctx)
            if not enemigos:
                return

            objetivo = pick(rng, enemigos)
            monk.focus_points_current -= IMPROVED_SHADOW_STEP_COST

            _log_line(ctx, f"{actor.name} usa Improved Shadow Step (1 PF): "
                            f"golpe inmediato contra {objetivo.name} con ventaja "
                            f"(PF restantes: {monk.focus_points_current})")

            # Golpe sin armas inmediato con ventaja (usar shadow_step_pending)
            rasgo.shadow_step_pending = True
            from dnd_sim.engine.combat import attack_roll
            from dnd_sim.model.attack import Attack
            golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                           damage_type="bludgeoning", properties={"finesse"})
            attack_roll(actor, objetivo, golpe, rng, context.log, ctx=context)

    # --- Cloak of Shadows (nivel 17): Magic action 3 PF, Invisible persistente, Shadow Flurry ---
    class CloakOfShadowsAction(CombatAction):
        """Cloak of Shadows: Magic action 3 PF, Invisible persistente + Shadow Flurry."""

        def __init__(self) -> None:
            self.name = "Capa de Sombras (Cloak of Shadows)"
            self.action_type = ActionType.ACTION
            self.usage = None

        def can_use(self, *args: Any, **kwargs: Any) -> bool:
            if not super().can_use(*args, **kwargs):
                return False
            ctx = _contexto(args, kwargs)
            actor = getattr(ctx, "actor", None)
            if actor is None:
                return False
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "ShadowFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.cloak_of_shadows:
                return False
            if rasgo.cloak_of_shadows_active:
                return False
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < CLOAK_OF_SHADOWS_COST:
                return False
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "ShadowFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.cloak_of_shadows:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < CLOAK_OF_SHADOWS_COST:
                return

            monk.focus_points_current -= CLOAK_OF_SHADOWS_COST
            rasgo.cloak_of_shadows_active = True
            rasgo.cloak_of_shadows_rounds_left = CLOAK_OF_SHADOWS_DURATION

            # Invisible persistente (break_on_attack=False)
            apply_condition(
                actor, Condition.INVISIBLE, ctx, source=actor,
                duration_rounds=CLOAK_OF_SHADOWS_DURATION,
                break_on_attack=False
            )

            _log_line(ctx, f"{actor.name} usa Cloak of Shadows (3 PF): "
                            f"Invisible persistente + Shadow Flurry "
                            f"({CLOAK_OF_SHADOWS_DURATION} rondas, "
                            f"PF restantes: {monk.focus_points_current})")

    # --- Punto de extensión: coste de Flurry of Blows (Shadow Flurry) ---
    def get_flurry_cost_modifier(self, actor: Any, ctx: Any = None) -> int:
        """Punto de extensión: modificador del coste de Flurry of Blows.

        Para Cloak of Shadows (nivel 17): si la capa está activa, coste = 0 PF.
        Devuelve el coste en PF (0 = gratis, 1 = normal, >1 = extra).
        """
        if not self.cloak_of_shadows or not self.cloak_of_shadows_active:
            return 1  # coste normal
        return 0  # Shadow Flurry: gratis


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_shadow(pj: Any, level: int | None = None,
                 rng: Any = None) -> ShadowFeatures:
    """Aplica Warrior of Shadow a un Monje de nivel >= 3.

    Exige que ``pj`` ya tenga :class:`MonkFeatures`
    (:func:`apply_monk`). Lanza ``ValueError`` si el nivel es < 3 o la
    clase no es Monje.
    """
    _ = rng
    monk = _rasgo(pj)
    if monk is None:
        raise ValueError("Primero aplica la clase monje con apply_monk(pj).")
    lvl = monk.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < SHADOW_ARTS_LEVEL:
        raise ValueError(
            f"Warrior of Shadow requiere nivel >= {SHADOW_ARTS_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = ShadowFeatures(name="Shadow", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)

    # Shadow Arts (nivel 3): tres DATOS sin efecto (Darkness, Darkvision, Shadowy Figments)
    # No hay efecto mecánico, solo se registran en la doc y en DUDAS/TODO.md.

    # Registrar acciones
    if lvl >= SHADOW_STEP_LEVEL:
        pj.actions.append(ShadowFeatures.ShadowStepAction())
    if lvl >= IMPROVED_SHADOW_STEP_LEVEL:
        pj.actions.append(ShadowFeatures.ImprovedShadowStepAction())
    if lvl >= CLOAK_OF_SHADOWS_LEVEL:
        pj.actions.append(ShadowFeatures.CloakOfShadowsAction())

    return rasgo


__all__ = [
    "SHADOW_ARTS_LEVEL",
    "SHADOW_STEP_LEVEL",
    "IMPROVED_SHADOW_STEP_LEVEL",
    "CLOAK_OF_SHADOWS_LEVEL",
    "SHADOW_STEP_COST",
    "IMPROVED_SHADOW_STEP_COST",
    "CLOAK_OF_SHADOWS_COST",
    "CLOAK_OF_SHADOWS_DURATION",
    "ShadowFeatures",
    "apply_shadow",
]