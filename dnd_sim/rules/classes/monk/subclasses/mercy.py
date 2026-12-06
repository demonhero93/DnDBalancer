"""Subclase Warrior of Mercy del Monje (PHB 2024).

Adaptada al Monje PHB 2024: usa Puntos de Enfoque (PF) y la CD de PF del
Monje (8 + mod Sab + competencia).

Decisiones de simulación documentadas:

- **Implements of Mercy** (3): competencia en Insight, Medicine y Herbalism Kit.
  Registra las dos habilidades si el modelo lo permite; el kit es dato sin
  efecto.

- **Hand of Harm** (3): EFECTO. Una vez por turno, cuando el Monje impacta a
  una criatura con un golpe sin armas y le hace daño, puede gastar 1 PF para
  hacerle daño necrótico extra = "dado de Artes Marciales + Sab".
  - Cuenta cualquier golpe sin armas (Atacar, golpe adicional, Flurry).
  - No cuenta ataques con arma.
  - Límite "una vez por turno" se reinicia al inicio de cada turno propio.
  - Decisión: `pick` uniforme por golpe elegible (≥1 PF, no usado ya este
    turno).
  - Daño extra pasa por flujo normal (resistencia/inmunidad a necrótico).
  - Dado AM se duplica en crítico; mod Sab no. Tipo de daño del golpe no
    cambia.

- **Hand of Healing** (3): EFECTO. Magic action (acción normal, NO conjuro) de
  1 PF: el Monje toca a una criatura y le devuelve PG = "dado AM + Sab", sin
  superar PG máximos.
  - Objetivo: `pick` uniforme entre elegibles: el Monje o un aliado vivo con
    PG < máximo (desde nivel 6 también los que tengan condición terminable).
  - Se ofrece solo con ≥1 PF y ≥1 objetivo elegible.
  - Usa el mecanismo de curación del motor; semántica a 0 PG no se cambia.
  - Variante dentro de Flurry: al usar Flurry of Blows (1 PF), puede
    SUSTITUIR UNO de los golpes sin armas por Hand of Healing SIN gastar el PF
    de la curación. Se reutiliza y amplía el punto de extensión
    "variantes de Flurry of Blows" de O30e con concepto genérico: SUSTITUIR
    un golpe por otra acción.
  - Mecánica: un Flurry tiene N golpes (2, o 3 desde Heightened Focus, nivel
    10). Para cada hueco, `pick` uniforme entre: (a) golpe sin armas normal;
    (b) Hand of Healing gratis, solo si hay objetivo elegible y se permite
    otra sustitución. Sin RNG si solo hay una opción.
  - Niveles 3-10: máximo UN golpe del Flurry puede sustituirse.
  - Nivel 11+: ver Flurry of Healing and Harm.
  - El Flurry sigue costando 1 PF aunque todos sus golpes se sustituyan.

- **Physician's Touch** (6):
  - Hand of Harm: al usar Hand of Harm, la criatura queda Poisoned hasta el
    final del siguiente turno del Monje, sin salvación. Se aplica siempre que
    se use Hand of Harm. Respeta inmunidad a Poisoned (hook
    `blocks_condition`). Patrón de duración: Frightened de O33c.
  - Hand of Healing: al curar, también termina UNA de estas condiciones:
    Blinded, Paralyzed, Poisoned, Stunned (Deafened no se modela en el
    motor). Si tiene varias, `pick` uniforme; si no tiene ninguna, sin efecto
    extra. Desde este nivel un objetivo con una de esas condiciones es
    elegible aunque tenga PG al máximo (la curación es 0, pero termina la
    condición). Alcanza a las dos variantes (Magic action y sustitución en
    Flurry).

- **Flurry of Healing and Harm** (11): EFECTO. Reserva de usos = mod Sab del
  Monje (mínimo 1) POR COMBATE (reinicio en reset, igual que PF). Al empezar
  un Flurry, si quedan usos, `pick` uniforme (usar o no en este Flurry); si
  lo usa, gasta 1 uso y, SOLO en ese Flurry:
  a) Puede sustituir CADA golpe por Hand of Healing sin gastar PF para la
     curación (cada hueco: `pick` entre golpe y curación según reglas arriba;
     sin el tope de uno).
  b) Cuando hace un golpe sin armas del Flurry y le hace daño, puede usar
     Hand of Harm con ese golpe SIN gastar el PF de Hand of Harm (sigue
     valiendo una sola vez por turno).
  - Si no lo usa (o no quedan usos), rige la regla del nivel 3: un solo
    golpe sustituible y Hand of Harm cuesta 1 PF.

- **Hand of Ultimate Mercy** (17): DATO SIN EFECTO. El simulador no revive
  combatientes. Texto de referencia: Magic action; gasta 5 PF, toca cadáver
  de criatura muerta en últimas 24 horas; vuelve a la vida con 4d10 + mod
  Sab PG y sin Blinded, Deafened, Paralyzed, Poisoned, Stunned; una vez por
  descanso largo. Regístralo con su nivel, documéntalo y no lo ofrezcas.
  Anota en TODO.md: "revivir combatientes (Hand of Ultimate Mercy; también
  útil para futuros rasgos de resurrección): requiere que el motor conserve
  a los muertos del combate y reinicie su estado".
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.classes.monk import monk_save_dc, martial_arts_die
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....conditions import Condition, apply_condition, remove_condition
from ....saves import registrar_resistencia, saving_throw
from ....traits.base import Trait
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
IMPLEMENTS_OF_MERCY_LEVEL = 3
HAND_OF_HARM_LEVEL = 3
HAND_OF_HEALING_LEVEL = 3
PHYSICIANS_TOUCH_LEVEL = 6
FLURRY_OF_HEALING_AND_HARM_LEVEL = 11
HAND_OF_ULTIMATE_MERCY_LEVEL = 17

#: Coste en PF para Hand of Harm y Hand of Healing.
HAND_OF_HARM_COST = 1
HAND_OF_HEALING_COST = 1

#: Coste en PF para Hand of Ultimate Mercy (dato sin efecto).
HAND_OF_ULTIMATE_MERCY_COST = 5

#: Condiciones que Hand of Healing (Physician's Touch) puede terminar.
#: Deafened no se modela en el motor (EXCLUDED_CONDITIONS).
TERMINABLE_CONDITIONS = (
    Condition.BLINDED,
    Condition.PARALYZED,
    Condition.POISONED,
    Condition.STUNNED,
)


@dataclass
class MercyFeatures(Trait):
    """Rasgos de Warrior of Mercy y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Hand of Harm (nivel 3): una vez por turno
    hand_of_harm_used_this_turn: bool = False

    # Flurry of Healing and Harm (nivel 11): usos por combate = mod Sab (mín 1)
    flurry_healing_harm_uses: int = 0
    flurry_healing_harm_used_this_flurry: bool = False

    def reset(self) -> None:
        """Un combate nuevo: recarga reserva de Flurry of Healing and Harm."""
        self.hand_of_harm_used_this_turn = False
        self.flurry_healing_harm_used_this_flurry = False
        # Usos = mod Sab (mín 1)
        if self.level >= FLURRY_OF_HEALING_AND_HARM_LEVEL:
            monk = _rasgo(self.owner)
            if monk is not None:
                wis_mod = self.owner.abilities.mod("wis")
                self.flurry_healing_harm_uses = max(1, wis_mod)
            else:
                self.flurry_healing_harm_uses = 1
        else:
            self.flurry_healing_harm_uses = 0

    @property
    def implements_of_mercy(self) -> bool:
        return self.level >= IMPLEMENTS_OF_MERCY_LEVEL

    @property
    def hand_of_harm(self) -> bool:
        return self.level >= HAND_OF_HARM_LEVEL

    @property
    def hand_of_healing(self) -> bool:
        return self.level >= HAND_OF_HEALING_LEVEL

    @property
    def physicians_touch(self) -> bool:
        return self.level >= PHYSICIANS_TOUCH_LEVEL

    @property
    def flurry_of_healing_and_harm(self) -> bool:
        return self.level >= FLURRY_OF_HEALING_AND_HARM_LEVEL

    @property
    def hand_of_ultimate_mercy(self) -> bool:
        return self.level >= HAND_OF_ULTIMATE_MERCY_LEVEL

    # --- Hook: on_turn_start (reinicia "una vez por turno") ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicia flags de 'una vez por turno' al empezar el turno propio."""
        if actor is not self.owner:
            return
        self.hand_of_harm_used_this_turn = False
        self.flurry_healing_harm_used_this_flurry = False

    # --- Hook: after_dealing_hit (Hand of Harm) ---
    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Hand of Harm (nivel 3): tras impactar con golpe sin armas.

        Se llama desde el motor tras aplicar el daño. Solo una vez por turno.
        """
        if (not self.hand_of_harm or attacker is not self.owner
                or self.hand_of_harm_used_this_turn
                or ctx is None or atk is None):
            return
        monk = _rasgo(attacker)
        if monk is None or monk.focus_points_current < HAND_OF_HARM_COST:
            return
        if not self._es_golpe_sin_armas(atk):
            return
        if int(damage or 0) <= 0:
            return
        if not getattr(target, "alive", True):
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        self.try_hand_of_harm(attacker, target, atk, int(damage), ctx, rng)

    # --- Hand of Harm (nivel 3) ---
    def try_hand_of_harm(self, attacker: Any, target: Any, atk: Any,
                          damage: int, ctx: Any = None, rng: Any = None) -> bool:
        """Ejecuta Hand of Harm (los requisitos ya se verificaron en after_dealing_hit).

        Devuelve True si se usó.
        """
        # Decidir si usar
        if pick(rng, ("no", "si")) == "no":
            return False

        # Usar Hand of Harm
        self.hand_of_harm_used_this_turn = True
        monk = _rasgo(attacker)
        monk.focus_points_current -= HAND_OF_HARM_COST

        # Daño extra = dado AM + mod Sab (mín 0)
        die_str = martial_arts_die(self.level)  # p.ej. "1d8"
        die_sides = int(die_str.split('d')[-1])
        roll = int(roll_dice(f"1d{die_sides}", rng))
        wis_mod = self.owner.abilities.mod("wis")
        extra_damage = max(0, roll + wis_mod)

        _log_line(ctx, f"{self.owner.name} usa Hand of Harm (1 PF): +{extra_damage} "
                        f"necrótico (PF restantes: {monk.focus_points_current})")

        # Aplicar daño necrótico (pasa por resistencias/inmunidades)
        from .....core.enums import parse_damage_type
        dt = parse_damage_type("necrotic")
        final_damage = apply_damage_modifiers(extra_damage, dt, target)
        if final_damage > 0:
            inflict_damage(target, final_damage, dt, source=self.owner, ctx=ctx, rng=rng)
            _log_line(ctx, f"  {target.name} recibe {final_damage} necrótico")

        # Physician's Touch (nivel 6): Poisoned hasta final siguiente turno del Monje
        if self.physicians_touch:
            self._apply_poisoned(target, ctx)

        return True

    def _es_golpe_sin_armas(self, atk: Any) -> bool:
        """¿El ataque es un golpe sin armas?"""
        if atk is None:
            return False
        return getattr(atk, "name", "") == "Golpe sin armas"

    def _apply_poisoned(self, target: Any, ctx: Any) -> None:
        """Aplica Poisoned hasta final del siguiente turno del Monje (1 ronda)."""
        if target is None or ctx is None:
            return
        from ....conditions import apply_condition
        # duration_rounds=1 = hasta el final del siguiente turno del dueño
        apply_condition(
            target, Condition.POISONED, ctx, source=self.owner,
            duration_rounds=1
        )
        _log_line(ctx, f"  {target.name} queda Envenenado (Physician's Touch)")

    # --- Hand of Healing (nivel 3) ---
    def _objetivos_elegibles_curacion(self, actor: Any, ctx: Any) -> list:
        """Devuelve lista de objetivos elegibles para Hand of Healing.

        Incluye: el Monje y aliados vivos (misma facción) con PG < máximo.
        Desde nivel 6 (Physician's Touch): también aliados con PG máximos
        que tengan una condición terminable (Blinded, Paralyzed, Poisoned, Stunned).
        """
        if ctx is None:
            return []

        elegibles = []
        owner = self.owner
        if owner is None:
            return []

        # El propio Monje
        if getattr(owner, "alive", True) and getattr(owner, "hp", 0) < getattr(owner, "max_hp", 0):
            elegibles.append(owner)

        # Aliados (misma facción = no hostiles)
        from dnd_sim.core.targeting import valid_targets
        enemigos = valid_targets(owner, ctx=ctx)
        for c in getattr(ctx, "combatants", None) or []:
            if c is owner:
                continue
            if not getattr(c, "alive", True):
                continue
            if c in enemigos:
                continue
            # Es aliado
            hp = getattr(c, "hp", 0)
            max_hp = getattr(c, "max_hp", 0)
            if hp < max_hp:
                elegibles.append(c)
            elif self.physicians_touch:
                # Nivel 6+: elegible si tiene condición terminable
                tracker = getattr(c, "conditions", None)
                if tracker is not None:
                    for cond in TERMINABLE_CONDITIONS:
                        if tracker.has(cond):
                            elegibles.append(c)
                            break
        return elegibles

    def hand_of_healing_amount(self, rng: Any) -> int:
        """Cantidad curada = dado AM + mod Sab (mín 1)."""
        die_str = martial_arts_die(self.level)
        die_sides = int(die_str.split('d')[-1])
        roll = int(roll_dice(f"1d{die_sides}", rng))
        wis_mod = self.owner.abilities.mod("wis")
        return max(1, roll + wis_mod)

    # Punto de extensión para Flurry of Blows: variante "Hand of Healing gratis"
    def get_flurry_variant(self, actor: Any, ctx: Any = None,
                           rng: Any = None) -> dict | None:
        """Punto de extensión: variante de Flurry para Hand of Healing.

        Devuelve dict con:
        - "allow_healing_substitution": True si permite sustituir golpes por curación
        - "max_healing_substitutions": máx golpes sustituibles (1 en 3-10, N en 11+)
        - "healing_costs_pf": False (la sustitución NO gasta PF extra)
        - "uses_flurry_healing_harm": True si se está usando Flurry of Healing and Harm

        La decisión entre Flurry normal y variante la hace FlurryOfBlowsAction
        llamando a este método. Si devuelve None, no hay variante.
        """
        if not self.hand_of_healing:
            return None
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current <= 0:
            return None
        # Verificar si hay objetivos elegibles
        if ctx is None or rng is None:
            return None
        elegibles = self._objetivos_elegibles_curacion(actor, ctx)
        if not elegibles:
            return None

        # Verificar si se usa Flurry of Healing and Harm (nivel 11+)
        use_flurry_hh = False
        if self.flurry_of_healing_and_harm and self.flurry_healing_harm_uses > 0:
            # Decidir si usar la reserva en este Flurry
            if pick(rng, ("no", "si")) == "si":
                use_flurry_hh = True
                self.flurry_healing_harm_uses -= 1
                self.flurry_healing_harm_used_this_flurry = True

        max_subs = 1  # nivel 3-10: máximo 1 sustitución
        if use_flurry_hh:
            max_subs = 3 if monk.heightened_focus else 2  # todas las golpes

        return {
            "allow_healing_substitution": True,
            "max_healing_substitutions": max_subs,
            "healing_costs_pf": False,
            "uses_flurry_healing_harm": use_flurry_hh,
        }

    def execute_hand_of_healing_in_flurry(self, actor: Any, ctx: Any,
                                           rng: Any, substitutions_made: int,
                                           max_subs: int) -> int:
        """Ejecuta Hand of Healing como sustitución dentro de Flurry.

        Devuelve el nuevo contador de sustituciones hechas.
        """
        if substitutions_made >= max_subs:
            return substitutions_made

        elegibles = self._objetivos_elegibles_curacion(actor, ctx)
        if not elegibles:
            return substitutions_made

        objetivo = pick(rng, elegibles)
        cantidad = self.hand_of_healing_amount(rng)

        # Curar (sin gastar PF)
        antes = getattr(objetivo, "hp", 0)
        max_hp = getattr(objetivo, "max_hp", 0)
        objetivo.hp = min(max_hp, antes + cantidad)

        _log_line(ctx, f"{actor.name} usa Hand of Healing en Flurry (gratis): "
                        f"cura a {objetivo.name} +{cantidad} HP "
                        f"(HP {objetivo.hp}/{max_hp})")

        # Physician's Touch (nivel 6): terminar una condición terminable
        if self.physicians_touch:
            self._terminar_condicion_terminable(objetivo, ctx, rng)

        return substitutions_made + 1

    def _terminar_condicion_terminable(self, target: Any, ctx: Any, rng: Any) -> None:
        """Termina una condición terminable del objetivo (pick uniforme)."""
        tracker = getattr(target, "conditions", None)
        if tracker is None:
            return
        presentes = [c for c in TERMINABLE_CONDITIONS if tracker.has(c)]
        if not presentes:
            return
        cond = pick(rng, presentes) if len(presentes) > 1 else presentes[0]
        remove_condition(target, cond, ctx)
        _log_line(ctx, f"  {target.name} termina {cond.value} (Physician's Touch)")

    # --- Hand of Healing: Magic Action (acción normal, no bonus) ---
    class HandOfHealingAction(CombatAction):
        """Hand of Healing: Magic action (acción), 1 PF, cura a aliado/uno mismo."""

        def __init__(self) -> None:
            self.name = "Mano Curativa (Hand of Healing)"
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
                if type(t).__name__ == "MercyFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.hand_of_healing:
                return False
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < HAND_OF_HEALING_COST:
                return False
            # Al menos un objetivo elegible
            if ctx is None:
                return False
            elegibles = rasgo._objetivos_elegibles_curacion(actor, ctx)
            if not elegibles:
                return False
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "MercyFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.hand_of_healing:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < HAND_OF_HEALING_COST:
                return

            elegibles = rasgo._objetivos_elegibles_curacion(actor, ctx)
            if not elegibles:
                return

            objetivo = pick(rng, elegibles)
            cantidad = rasgo.hand_of_healing_amount(rng)

            monk.focus_points_current -= HAND_OF_HEALING_COST

            antes = getattr(objetivo, "hp", 0)
            max_hp = getattr(objetivo, "max_hp", 0)
            objetivo.hp = min(max_hp, antes + cantidad)

            _log_line(ctx, f"{actor.name} usa Hand of Healing (1 PF): "
                            f"cura a {objetivo.name} +{cantidad} HP "
                            f"(HP {objetivo.hp}/{max_hp}) (PF restantes: {monk.focus_points_current})")

            # Physician's Touch (nivel 6): terminar una condición terminable
            if rasgo.physicians_touch:
                rasgo._terminar_condicion_terminable(objetivo, ctx, rng)

    # --- Hand of Ultimate Mercy (nivel 17): dato sin efecto ---
    # No se ofrece como acción; solo se registra el rasgo.


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_mercy(pj: Any, level: int | None = None,
                rng: Any = None) -> MercyFeatures:
    """Aplica Warrior of Mercy a un Monje de nivel >= 3.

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
    if lvl < IMPLEMENTS_OF_MERCY_LEVEL:
        raise ValueError(
            f"Warrior of Mercy requiere nivel >= {IMPLEMENTS_OF_MERCY_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = MercyFeatures(name="Mercy", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)

    # Implements of Mercy (nivel 3): competencia en Insight y Medicine
    # (el kit de herbolario es dato sin efecto)
    if lvl >= IMPLEMENTS_OF_MERCY_LEVEL:
        from dnd_sim.core.skills import normalize_skill
        for habilidad in ("insight", "medicine"):
            pj.skill_proficiencies = (
                set(pj.skill_proficiencies or set()) | {normalize_skill(habilidad)}
            )

    # Registrar acciones
    if lvl >= HAND_OF_HEALING_LEVEL:
        pj.actions.append(MercyFeatures.HandOfHealingAction())

    return rasgo


__all__ = [
    "IMPLEMENTS_OF_MERCY_LEVEL",
    "HAND_OF_HARM_LEVEL",
    "HAND_OF_HEALING_LEVEL",
    "PHYSICIANS_TOUCH_LEVEL",
    "FLURRY_OF_HEALING_AND_HARM_LEVEL",
    "HAND_OF_ULTIMATE_MERCY_LEVEL",
    "HAND_OF_HARM_COST",
    "HAND_OF_HEALING_COST",
    "HAND_OF_ULTIMATE_MERCY_COST",
    "TERMINABLE_CONDITIONS",
    "MercyFeatures",
    "apply_mercy",
]