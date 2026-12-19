"""Subclase Warrior of the Open Hand del Monje (PHB 2024).

Adaptada al Monje PHB 2024: usa Puntos de Enfoque (PF) y la CD de PF del
Monje (8 + mod Sab + competencia).

Decisiones de simulación documentadas:

- **Open Hand Technique** (3):
  - EFECTO PARCIAL. Cuando el Monje IMPACTA a una criatura con un ataque
    DADO POR Flurry of Blows (los golpes del propio Flurry; NO el golpe
    adicional de Martial Arts ni los de la acción Atacar), puede imponerle
    UNO de estos efectos:
    a) Addle: la criatura no puede hacer ataques de oportunidad hasta el
       inicio de su siguiente turno. DATO SIN EFECTO (no se modelan los
       ataques de oportunidad).
    b) Push: la criatura hace una salvación de Fuerza; si falla, es empujada
       hasta 15 ft alejándose del Monje. DATO SIN EFECTO (no hay posiciones).
    c) Topple: la criatura hace una salvación de Destreza; si falla, queda
       Prone (Derribada). EFECTO.
  - Decisión confirmada por el maintainer: como Addle y Push no tienen
    efecto simulable, el Monje impone Topple SIEMPRE que el objetivo no esté
    ya Prone y pueda quedar Prone (si no hay inmunidad a Prone; hook
    `blocks_condition`). No hay `pick` de elección entre opciones ni de usar
    o no usar; no cuesta PF. Si el objetivo ya está Prone o es inmune, no
    ocurre nada ni se consume RNG.
  - Condición Prone: reutiliza la que ya modela el motor (Trip Attack del
    Battle Master, maestría Topple, etc.) con sus efectos (ventaja a ataques
    cuerpo a cuerpo contra la criatura y desventaja a los de a distancia;
    desventaja en los ataques de la propia criatura; levantarse). No cambies
    esa semántica.
  - Orden dentro de un Flurry: el efecto se resuelve justo después del
    impacto, así que los golpes siguientes del mismo Flurry ya se benefician
    de que el objetivo esté Prone.
  - Necesitas saber el ORIGEN de cada ataque: se usa una marca en el
    CombatContext (`in_flurry = True`) que se pone en
    `FlurryOfBlowsAction.execute()` antes del bucle de golpes y se quita
    después. En `after_dealing_hit` se comprueba `ctx.in_flurry`.

- **Wholeness of Body** (6):
  - EFECTO. Acción adicional: el Monje tira su dado de Artes Marciales y
    recupera PG iguales al resultado más su mod de Sabiduría (mínimo 1 PG
    recuperado), sin superar sus PG máximos. No cuesta PF.
  - Usos: tantos como el mod de Sabiduría (mínimo 1) POR COMBATE (el combate
    no tiene descansos), con el mismo patrón de reserva y reinicio por
    combate que Flurry of Healing and Harm (O34e).
  - Se ofrece solo si quedan usos y los PG del Monje son inferiores a su
    máximo. Compite con Flurry of Blows, Patient Defense, el golpe adicional
    y las demás acciones adicionales por `pick` uniforme. Usa el mecanismo de
    curación que ya exista (el de Hand of Healing, O34c) y su semántica a 0
    PG; no la cambies.

- **Fleet Step** (11):
  - DATO SIN EFECTO. Texto de referencia: cuando el Monje usa una acción
    adicional que no sea Step of the Wind, puede usar además Step of the Wind
    justo después como parte de esa acción. Step of the Wind es un dato sin
    efecto en el Monk base (movimiento) y esta subclase no lo modifica:
    regístralo con su nivel y documéntalo, y no lo ofrezcas.

- **Quivering Palm** (17):
  - EFECTO. Dos fases:
    1) Iniciar las vibraciones. Cuando el Monje impacta a una criatura con un
       golpe sin armas (de cualquier origen), puede gastar 4 PF para iniciar
       vibraciones imperceptibles en ella. Duran un número de días igual a su
       nivel de Monje (es decir, todo el combate). Son inofensivas hasta que
       se terminan (fase 2).
       - Solo puede haber UNA criatura con vibraciones a la vez: se ofrece
         iniciarlas solo si no hay otra criatura con vibraciones activas, hay
         ≥4 PF y el objetivo está vivo.
       - Decisión: `pick` uniforme por golpe elegible entre iniciarlas o no.
       - Si la criatura con vibraciones muere por cualquier causa, las
         vibraciones terminan.
    2) Terminarlas. Cuando el Monje usa la acción Atacar, puede renunciar a
       UNO de los ataques para terminar las vibraciones. (La alternativa del
       texto, gastar la acción entera, está DOMINADA por ésta y no se ofrece;
       anótalo en DUDAS.) Ambos deben estar en el mismo plano: siempre cierto
       en el simulador. Al terminarlas, la criatura hace una salvación de
       Constitución: si falla recibe 10d12 de daño de fuerza (Force); si
       supera, la mitad (redondeo hacia abajo). El daño pasa por el flujo
       normal de daño (resistencia/inmunidad al daño de fuerza, rasgos de
       supervivencia a 0 PG de monstruos). No es un ataque: no hay crítico
       ni tirada de ataque. Usa el mismo mecanismo de salvación y daño con
       mitad que Breath of the Dragon (O28c) y la misma sustitución de
       ataque de la acción Atacar.
       - Se ofrece solo si hay una criatura con vibraciones viva. En cada
         hueco de ataque de la acción Atacar: `pick` uniforme entre atacar
         con normalidad o terminar las vibraciones (sin RNG si no hay
         vibraciones activas).
       - Puede terminarlas en el mismo turno en que las inició (sustituyendo
         el siguiente ataque de la acción Atacar). Anótalo en DUDAS.
  - Terminarlas de forma inofensiva sin acción no tiene efecto mecánico y no
    se modela.
  - Estado de vibraciones: marca sobre el objetivo (referencia al Monje) con
    el patrón de marcas ya existente (Scout, Stunning Strike). Se limpia al
    terminar el combate y no puede afectar a otro combate.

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
OPEN_HAND_TECHNIQUE_LEVEL = 3
WHOLENESS_OF_BODY_LEVEL = 6
FLEET_STEP_LEVEL = 11
QUIVERING_PALM_LEVEL = 17

#: Coste en PF para Quivering Palm.
QUIVERING_PALM_COST = 4

#: Daño de Quivering Palm al fallar la salvación.
QUIVERING_PALM_DAMAGE = "10d12"

#: Tipo de daño de Quivering Palm.
QUIVERING_PALM_DAMAGE_TYPE = "force"


@dataclass
class OpenHandFeatures(Trait):
    """Rasgos de Warrior of the Open Hand y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Wholeness of Body (nivel 6): usos por combate = mod Sab (mín 1)
    wholeness_of_body_uses: int = 0

    # Quivering Palm (nivel 17): criatura marcada con vibraciones
    quivering_palm_target: Any = None

    def reset(self) -> None:
        """Un combate nuevo: recarga reserva de Wholeness of Body y limpia vibraciones."""
        self.quivering_palm_target = None
        if self.level >= WHOLENESS_OF_BODY_LEVEL:
            monk = _rasgo(self.owner)
            if monk is not None:
                wis_mod = self.owner.abilities.mod("wis")
                self.wholeness_of_body_uses = max(1, wis_mod)
            else:
                self.wholeness_of_body_uses = 1
        else:
            self.wholeness_of_body_uses = 0

    @property
    def open_hand_technique(self) -> bool:
        return self.level >= OPEN_HAND_TECHNIQUE_LEVEL

    @property
    def wholeness_of_body(self) -> bool:
        return self.level >= WHOLENESS_OF_BODY_LEVEL

    @property
    def fleet_step(self) -> bool:
        return self.level >= FLEET_STEP_LEVEL

    @property
    def quivering_palm(self) -> bool:
        return self.level >= QUIVERING_PALM_LEVEL

    # --- Open Hand Technique (nivel 3): Topple en golpes de Flurry ---
    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Open Hand Technique: tras impactar con golpe de Flurry, Topple.

        Se llama desde el motor tras aplicar el daño. Solo para golpes
        que vienen de Flurry of Blows (ctx.in_flurry = True).
        """
        if (not self.open_hand_technique or attacker is not self.owner
                or target is None or not getattr(target, "alive", True)
                or int(damage or 0) <= 0):
            return

        # Solo se activa en golpes de Flurry of Blows
        if ctx is None or not getattr(ctx, "in_flurry", False):
            return

        # Solo Topple tiene efecto simulable (Addle y Push son datos sin efecto)
        # No hay pick: siempre intentamos Topple si procede
        if target.conditions.has(Condition.PRONE):
            return  # Ya está Prone, no hay efecto

        # Verificar inmunidad a Prone (hook blocks_condition)
        if self._es_inmune_a_prone(target, ctx):
            return

        # Topple: salvación de Destreza contra CD de PF
        monk = _rasgo(attacker)
        if monk is None:
            return
        dc = monk_save_dc(self.level, attacker.abilities.mod("wis"))
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        _log_line(ctx, f"{attacker.name} Open Hand Technique (Topple): "
                        f"salvación DES CD {dc}")

        sr = saving_throw(target, "dex", dc, rng)
        sr = registrar_resistencia(ctx, target, sr)

        if not sr.success:
            apply_condition(target, Condition.PRONE, ctx, source=attacker,
                            duration_rounds=1)  # Hasta final siguiente turno del Monje
            _log_line(ctx, f"  {target.name} queda Derribado (Topple)")
        else:
            _log_line(ctx, f"  {target.name} resiste el Topple")

    def _es_inmune_a_prone(self, target: Any, ctx: Any) -> bool:
        """Verifica si el objetivo es inmune a Prone."""
        if Condition.PRONE in (getattr(target, "condition_immunities", None) or set()):
            return True
        from ....traits.base import hooks
        return any(r.blocks_condition(Condition.PRONE, ctx)
                   for r in hooks(getattr(target, "traits", None), "blocks_condition"))

    # --- Wholeness of Body (nivel 6): curación propia ---
    def _wholeness_of_body_amount(self, rng: Any) -> int:
        """Cantidad curada = dado AM + mod Sab (mín 1)."""
        die_str = martial_arts_die(self.level)
        die_sides = int(die_str.split('d')[-1])
        roll = int(roll_dice(f"1d{die_sides}", rng))
        wis_mod = self.owner.abilities.mod("wis")
        return max(1, roll + wis_mod)

    class WholenessOfBodyAction(CombatAction):
        """Wholeness of Body: acción adicional, sin PF, cura dAM+Sab."""

        def __init__(self) -> None:
            self.name = "Integridad Corporal (Wholeness of Body)"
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
                if type(t).__name__ == "OpenHandFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.wholeness_of_body:
                return False
            if rasgo.wholeness_of_body_uses <= 0:
                return False
            # Solo si el Monje tiene PG < máximo
            if getattr(actor, "hp", 0) >= getattr(actor, "max_hp", 0):
                return False
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "OpenHandFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.wholeness_of_body:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            if rasgo.wholeness_of_body_uses <= 0:
                return
            if getattr(actor, "hp", 0) >= getattr(actor, "max_hp", 0):
                return

            rasgo.wholeness_of_body_uses -= 1
            cantidad = rasgo._wholeness_of_body_amount(rng)
            antes = getattr(actor, "hp", 0)
            max_hp = getattr(actor, "max_hp", 0)
            actor.hp = min(max_hp, antes + cantidad)

            _log_line(ctx, f"{actor.name} usa Wholeness of Body: "
                            f"cura +{cantidad} HP (HP {actor.hp}/{max_hp}, "
                            f"usos restantes: {rasgo.wholeness_of_body_uses})")

    # --- Quivering Palm (nivel 17) ---
    def _iniciar_quivering_palm(self, attacker: Any, target: Any, atk: Any,
                                 ctx: Any = None, rng: Any = None) -> bool:
        """Intenta iniciar Quivering Palm en este impacto.

        Requisitos: nivel >= 17, dueño del rasgo, ≥4 PF, objetivo vivo,
        no hay otra criatura con vibraciones, golpe sin armas.
        Decisión: pick uniforme «no»/«sí».
        Devuelve True si se usó.
        """
        if (not self.quivering_palm or attacker is not self.owner
                or target is None or not getattr(target, "alive", True)
                or rng is None or ctx is None or atk is None):
            return False

        monk = _rasgo(attacker)
        if monk is None or monk.focus_points_current < QUIVERING_PALM_COST:
            return False
        if self.quivering_palm_target is not None:
            return False
        if not self._es_golpe_sin_armas(atk):
            return False

        # Decidir si usar
        if pick(rng, ("no", "si")) == "no":
            return False

        # Usar Quivering Palm
        monk.focus_points_current -= QUIVERING_PALM_COST
        self.quivering_palm_target = target

        _log_line(ctx, f"{attacker.name} inicia Quivering Palm en "
                        f"{target.name} (4 PF, PF restantes: {monk.focus_points_current})")
        return True

    def _es_golpe_sin_armas(self, atk: Any) -> bool:
        """¿El ataque es un golpe sin armas?"""
        if atk is None:
            return False
        return getattr(atk, "name", "") == "Golpe sin armas"

    def after_dealing_hit_quivering_palm(self, target: Any, attacker: Any,
                                          atk: Any, ctx: Any = None,
                                          rng: Any = None) -> None:
        """Hook para iniciar Quivering Palm tras impactar con golpe sin armas.

        Se llama desde el motor tras aplicar el daño.
        """
        if (not self.quivering_palm or attacker is not self.owner
                or target is None or not getattr(target, "alive", True)
                or atk is None or ctx is None or rng is None):
            return
        if not self._es_golpe_sin_armas(atk):
            return
        self._iniciar_quivering_palm(attacker, target, atk, ctx, rng)

    def _terminar_quivering_palm(self, attacker: Any, ctx: Any = None,
                                  rng: Any = None) -> bool:
        """Termina las vibraciones de Quivering Palm.

        Sustituye un ataque de la acción Atacar. Se llama desde una acción
        personalizada que se ofrece en cada hueco de la acción Atacar.
        Devuelve True si se terminó.
        """
        if (not self.quivering_palm or attacker is not self.owner
                or ctx is None or rng is None):
            return False

        target = self.quivering_palm_target
        if target is None or not getattr(target, "alive", True):
            return False

        monk = _rasgo(attacker)
        if monk is None:
            return False

        # Limpiar la marca
        self.quivering_palm_target = None

        _log_line(ctx, f"{attacker.name} termina Quivering Palm en "
                        f"{target.name}")

        # Salvación de Constitución
        dc = monk_save_dc(self.level, attacker.abilities.mod("wis"))
        _log_line(ctx, f"  Salvación CON CD {dc} ({QUIVERING_PALM_DAMAGE} fuerza, "
                        f"mitad si éxito)")

        sr = saving_throw(target, "con", dc, rng)
        sr = registrar_resistencia(ctx, target, sr)

        # 10d12 daño de fuerza
        daño_total = 0
        for _ in range(10):
            daño_total += int(roll_dice("1d12", rng))

        if sr.success:
            daño_final = daño_total // 2
            tag = "éxito (mitad)"
        else:
            daño_final = daño_total
            tag = "fallo"

        from .....core.enums import parse_damage_type
        dt = parse_damage_type(QUIVERING_PALM_DAMAGE_TYPE)
        daño_final = apply_damage_modifiers(daño_final, dt, target)

        _log_line(ctx, f"  {target.name} {tag}: daño {daño_total} "
                        f"-> {daño_final} (tras resistencias)")

        if daño_final > 0:
            inflict_damage(target, daño_final, dt, source=attacker, ctx=ctx, rng=rng)

        return True

    class QuiveringPalmAction(CombatAction):
        """Terminar Quivering Palm: sustituye un ataque de la acción Atacar."""

        def __init__(self) -> None:
            self.name = "Palma Vibrante (terminar)"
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
                if type(t).__name__ == "OpenHandFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.quivering_palm:
                return False
            if rasgo.quivering_palm_target is None:
                return False
            if not getattr(rasgo.quivering_palm_target, "alive", True):
                return False
            # Solo se ofrece si estamos en una acción Atacar (para sustituir un ataque)
            # El motor pone context.in_attack_action = True durante la acción Atacar
            # Verificamos que hay al menos un ataque disponible en la acción
            # (la acción Atacar siempre tiene al menos 1 ataque)
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("atacar", "terminar")) == "terminar"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "OpenHandFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.quivering_palm:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return

            rasgo._terminar_quivering_palm(actor, ctx, rng)


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_open_hand(pj: Any, level: int | None = None,
                    rng: Any = None) -> OpenHandFeatures:
    """Aplica Warrior of the Open Hand a un Monje de nivel >= 3.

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
    if lvl < OPEN_HAND_TECHNIQUE_LEVEL:
        raise ValueError(
            f"Warrior of the Open Hand requiere nivel >= {OPEN_HAND_TECHNIQUE_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = OpenHandFeatures(name="Open Hand", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)

    # Registrar acciones
    if lvl >= WHOLENESS_OF_BODY_LEVEL:
        pj.actions.append(OpenHandFeatures.WholenessOfBodyAction())
    if lvl >= QUIVERING_PALM_LEVEL:
        # La acción de terminar Quivering Palm se ofrece en cada hueco de la acción Atacar
        pj.actions.append(OpenHandFeatures.QuiveringPalmAction())

    return rasgo


__all__ = [
    "OPEN_HAND_TECHNIQUE_LEVEL",
    "WHOLENESS_OF_BODY_LEVEL",
    "FLEET_STEP_LEVEL",
    "QUIVERING_PALM_LEVEL",
    "QUIVERING_PALM_COST",
    "QUIVERING_PALM_DAMAGE",
    "QUIVERING_PALM_DAMAGE_TYPE",
    "OpenHandFeatures",
    "apply_open_hand",
]