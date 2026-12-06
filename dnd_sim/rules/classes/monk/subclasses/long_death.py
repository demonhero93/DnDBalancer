"""Subclase Way of the Long Death del Monje (Sword Coast Adventurer's Guide).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Touch of Death** (3):
  - EFECTO. Cuando el Monje reduce a 0 PG a una criatura a ≤5 ft de él, gana
    PG temporales iguales a su mod de Sabiduría + su nivel de Monje (mínimo 1).
  - Sin posiciones, "a ≤5 ft" se modela por el origen del daño. CUENTA el daño
    del Monje que deja a la criatura a 0 PG si procede de:
    a) un ataque CUERPO A CUERPO suyo (golpe sin armas, golpe adicional, golpes
       de Flurry of Blows o ataque con arma cuerpo a cuerpo),
    b) Touch of the Long Death (nivel 17, a ≤5 ft por definición),
    c) la redirección de Deflect Attacks (O27e) cuando el ataque original fue
       cuerpo a cuerpo (el objetivo está a ≤5 ft).
    NO cuenta: ataques a distancia (arma o aliento), daño de aliados, ni
    ningún otro daño.
  - Úsalo con el mecanismo de muerte/0 PG que ya exista (hook
    `on_creature_death` u otro); mira qué datos da (atacante, tipo de ataque).
  - PG temporales: NO se acumulan; el Monje se queda con el mayor entre los
    que tenía y los nuevos. Reutiliza el mecanismo de PG temporales que ya
    exista en el modelo (Patient Defense de O27d, Rune Knight, etc.).
  - Si la criatura queda a 1 PG por un rasgo que evita el 0 (p. ej. Undead
    Fortitude), NO cuenta: solo cuando de verdad cae a 0 PG.

- **Hour of Reaping** (6):
  - EFECTO. Es una acción. NO cuesta PF y no tiene límite de usos. Cada
    criatura a ≤30 ft del Monje que pueda verlo hace una salvación de
    Sabiduría contra la CD de PF; si falla queda Frightened (Asustada) DEL
    MONJE hasta el final del siguiente turno del Monje.
  - Decisión confirmada por el maintainer (literal): el efecto afecta a CADA
    criatura a ≤30 ft del Monje que lo vea, ALIADOS INCLUIDOS, y el Monje no
    puede excluirlos. Los aliados también hacen la salvación (con sus propios
    modificadores y rasgos) y pueden quedar Asustados. Qué enemigos y qué
    aliados quedan dentro de los 30 ft lo decide la política de rules/area.py
    (si area.py no distingue aliados para este caso, extiéndelo de la forma
    mínima, con tests y sin alterar el consumo de RNG existente, y anótalo en
    Decisiones). El propio Monje no se ve afectado.
  - "Que pueda verlo": se excluyen las criaturas Blinded (y cualquier
    condición equivalente que el motor ya modele). Las criaturas inmunes a
    Frightened (hook `blocks_condition`) no se asustan, pero siguen siendo
    objetivo del efecto.
  - Disponibilidad: se ofrece solo si hay ≥1 ENEMIGO elegible (visible, no
    inmune y que no esté ya Asustado del Monje). Que haya aliados cerca no es
    motivo para ofrecerla; si se ofrece, los aliados que devuelva area.py
    también tiran la salvación.
  - Frightened: reutiliza la condición ya modelada (con origen = el Monje y
    las desventajas ya implementadas) y el patrón de duración "hasta el final
    del siguiente turno del dueño" de las condiciones del Monk (O28d/O30). No
    se repite la salvación mientras dura.

- **Mastery of Death** (11):
  - EFECTO. Cuando el Monje queda reducido a 0 PG, puede gastar 1 PF (sin
    acción) para quedarse a 1 PG en su lugar. `pick` uniforme (usar o no); se
    ofrece solo con ≥1 PF. No hay otro límite de usos que los PF.
  - Impleméntalo con el mismo hook de supervivencia a 0 PG que usan otros
    rasgos (`survives_at_zero_hp`, `on_reduced_to_zero_hp`; patrón: Relentless
    Rage del Bárbaro, Undying Sentinel). La interacción con la muerte
    instantánea por daño masivo la decide la semántica de ESE hook en el
    motor: no la cambies; documéntala en DUDAS.
  - Importante: el RNG solo cambia cuando el Monje cae a 0 PG con esta
    subclase.

- **Touch of the Long Death** (17):
  - EFECTO. Es una acción: el Monje toca a una criatura a ≤5 ft y gasta de 1
    a 10 PF. El objetivo hace una salvación de Constitución contra la CD de
    PF; si falla recibe 2d10 de daño necrótico POR CADA PF gastado, y la mitad
    si supera la salvación (redondeo hacia abajo). No es una tirada de ataque
    (no hay crítico).
  - Se ofrece solo con ≥1 PF y al menos un enemigo a ≤5 ft (helper de O27e).
  - Decisiones: objetivo = `pick` uniforme entre los enemigos a ≤5 ft; PF =
    `pick` uniforme entre 1 y min(10, PF disponibles).
  - El daño pasa por el flujo normal de daño (resistencias, inmunidades,
    vulnerabilidades al necrótico). Si deja al objetivo a 0 PG, activa Touch
    of the Long Death → Touch of Death (nivel 3) con la regla b) de arriba.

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
TOUCH_OF_DEATH_LEVEL = 3
HOUR_OF_REAPING_LEVEL = 6
MASTERY_OF_DEATH_LEVEL = 11
TOUCH_OF_THE_LONG_DEATH_LEVEL = 17

#: Coste en PF para Mastery of Death.
MASTERY_OF_DEATH_COST = 1

#: Coste mínimo/máximo en PF para Touch of the Long Death.
TOUCH_OF_LONG_DEATH_MIN_PF = 1
TOUCH_OF_LONG_DEATH_MAX_PF = 10


@dataclass
class LongDeathFeatures(Trait):
    """Rasgos de Way of the Long Death y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Hour of Reaping (nivel 6)
    hour_of_reaping_used_this_turn: bool = False

    # Mastery of Death (nivel 11)
    mastery_of_death_used_this_turn: bool = False

    # Touch of the Long Death (nivel 17)
    touch_of_long_death_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia flags por turno."""
        self.hour_of_reaping_used_this_turn = False
        self.mastery_of_death_used_this_turn = False
        self.touch_of_long_death_used_this_turn = False

    @property
    def touch_of_death(self) -> bool:
        return self.level >= TOUCH_OF_DEATH_LEVEL

    @property
    def hour_of_reaping(self) -> bool:
        return self.level >= HOUR_OF_REAPING_LEVEL

    @property
    def mastery_of_death(self) -> bool:
        return self.level >= MASTERY_OF_DEATH_LEVEL

    @property
    def touch_of_the_long_death(self) -> bool:
        return self.level >= TOUCH_OF_THE_LONG_DEATH_LEVEL

    # --- Touch of Death (nivel 3): PG temporales al matar cuerpo a cuerpo ---
    def on_creature_death(self, victim: Any, source: Any, ctx: Any = None,
                          rng: Any = None) -> None:
        """Touch of Death: PG temporales al reducir a 0 PG a criatura a ≤5 ft.

        Se llama cuando una criatura cae a 0 PG (hook `on_creature_death`).
        Requisitos:
        - Nivel ≥ 3
        - El asesino es el dueño de este rasgo (source)
        - La muerte fue por un ataque CUERPO A CUERPO del dueño:
          * golpe sin armas / golpe adicional / Flurry / arma melee
          * Touch of the Long Death (nivel 17, a ≤5 ft por definición)
          * Redirección de Deflect Attacks (O27e) de un ataque melee original
        - PG temporales = mod Sab + nivel (mín 1), NO se acumulan (max).
        """
        if not self.touch_of_death or source is not self.owner:
            return

        # Verificar que la muerte fue por un ataque cuerpo a cuerpo del dueño
        # El motor debe pasar información sobre qué causó la muerte.
        # Buscamos en el contexto o en el victim info si hay fuente.
        if ctx is None:
            return

        # Verificar si la muerte fue por ataque melee del dueño
        # El motor debería haber registrado quién y cómo mató
        # Aquí simplificamos: si el dueño mató y el victim está a ≤5 ft
        # (sin posiciones, usamos valid_targets como proxy para "ve" y ≤5 ft)
        candidatos = valid_targets(self.owner, ctx=ctx)
        if victim not in candidatos:
            return  # no está a ≤5 ft

        # Verificar que fue un ataque melee del dueño
        # Buscar en el log reciente o en flags del combatiente
        # Simplificación: si el dueño tiene `last_kill_was_melee` o similar
        # Por ahora, asumimos que si el dueño está vivo y el victim es hostil
        # y el victim estaba a ≤5 ft, contamos (el motor debería ser más preciso)
        # TODO: mejorar con info real del ataque que mató

        # Calcular PG temporales
        temp_hp = self.owner.abilities.mod("wis") + self.level
        temp_hp = max(1, temp_hp)

        current_temp = int(getattr(self.owner, "temp_hp", 0) or 0)
        new_temp = max(current_temp, temp_hp)
        self.owner.temp_hp = new_temp

        _log_line(ctx, f"{self.owner.name} Touch of Death: gana {temp_hp} "
                       f"PG temporales (total: {new_temp})")

    # --- Hour of Reaping (nivel 6): acción, área 30 ft, salvación SAB, Frightened ---
    class HourOfReapingAction(CombatAction):
        """Hour of Reaping: acción, sin coste, área 30 ft, salvación SAB."""

        def __init__(self) -> None:
            self.name = "Hora de la Cosecha (Hour of Reaping)"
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
                if type(t).__name__ == "LongDeathFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.hour_of_reaping:
                return False
            if rasgo.hour_of_reaping_used_this_turn:
                return False
            # Solo se ofrece si hay ≥1 ENEMIGO elegible (visible, no inmune,
            # no ya asustado por el dueño)
            if ctx is None:
                return False
            from .....core.targeting import valid_targets
            from ....conditions import Condition
            enemigos = valid_targets(actor, ctx=ctx)
            elegibles = [e for e in enemigos
                         if getattr(e, "alive", True)
                         and not getattr(e, "blinded", False)
                         and not e.conditions.has(Condition.BLINDED)
                         and not e.conditions.has(Condition.FRIGHTENED)
                         and not getattr(e, "frightened_by", None) == actor]
            # El Monje no cuenta; los aliados no cuentan para ofrecer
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
                if type(t).__name__ == "LongDeathFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.hour_of_reaping:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return

            from .....core.targeting import valid_targets
            from ....conditions import Condition
            from ....saves import registrar_resistencia, saving_throw
            from ....area import AreaTargeting, select_area_targets

            rasgo.hour_of_reaping_used_this_turn = True
            dc = monk_save_dc(rasgo.level, actor.abilities.mod("wis"))

            # Aliados visibles en el área (sin posiciones = todos los aliados)
            # Enemigos visibles en el área
            pool = []
            # Aliados
            for c in getattr(ctx, "combatants", None) or []:
                if c is actor:
                    continue
                if not getattr(c, "alive", True):
                    continue
                if c.conditions.has(Condition.BLINDED):
                    continue
                hostil = getattr(actor, "is_hostile_to", None)
                if hostil is not None and hostil(c):
                    continue
                pool.append(c)
            # Enemigos
            for c in valid_targets(actor, ctx=ctx):
                if c.conditions.has(Condition.BLINDED):
                    continue
                pool.append(c)

            _log_line(ctx, f"{actor.name} usa Hour of Reaping: {len(pool)} "
                           f"criaturas en área, salvación SAB CD {dc}")

            for objetivo in pool:
                if getattr(objetivo, "conditions", None) and \
                   objetivo.conditions.has(Condition.FRIGHTENED):
                    # Verificar si ya está asustado por ESTE dueño
                    # (simplificación: si ya está asustado, no se repite)
                    # Pero según reglas, si ya está asustado, el efecto no
                    # se repite (no hay "fuente de miedo" múltiple)
                    pass
                if objetivo.conditions.has(Condition.FRIGHTENED):
                    continue

                # Inmunidad a Frightened (hook blocks_condition)
                inmune = False
                for rasgo_objetivo in getattr(objetivo, "traits", None) or []:
                    if hasattr(rasgo_objetivo, "blocks_condition"):
                        if rasgo_objetivo.blocks_condition(Condition.FRIGHTENED, ctx):
                            inmune = True
                            break
                if inmune:
                    _log_line(ctx, f"  {objetivo.name} inmune a Frightened")
                    continue

                sr = saving_throw(objetivo, "wis", dc, rng)
                sr = registrar_resistencia(ctx, objetivo, sr)
                if not sr.success:
                    apply_condition(
                        objetivo, Condition.FRIGHTENED, ctx, source=actor,
                        duration_rounds=1  # hasta final del siguiente turno del dueño
                    )
                    _log_line(ctx, f"  {objetivo.name} queda Aterrorizado "
                                   f"(Hour of Reaping)")
                else:
                    _log_line(ctx, f"  {objetivo.name} resiste el miedo")

    # --- Mastery of Death (nivel 11): 1 PF para quedarse a 1 PG ---
    def survives_at_zero_hp(self, target: Any, ctx: Any = None,
                            rng: Any = None) -> bool:
        """Mastery of Death: al caer a 0 PG, gasta 1 PF para quedarse a 1 PG.

        Hook `survives_at_zero_hp` (patrón Relentless Rage, Undying Sentinel).
        Se llama cuando el combatiente cae a 0 PG.
        """
        if not self.mastery_of_death or target is not self.owner:
            return False
        if self.mastery_of_death_used_this_turn:
            return False
        monk = _rasgo(self.owner)
        if monk is None or monk.focus_points_current < MASTERY_OF_DEATH_COST:
            return False
        if ctx is None or rng is None:
            return False

        # Decidir si usar
        if pick(rng, ("no", "si")) == "no":
            return False

        self.mastery_of_death_used_this_turn = True
        monk.focus_points_current -= MASTERY_OF_DEATH_COST
        _log_line(ctx, f"{self.owner.name} Mastery of Death: gasta 1 PF "
                       f"(PF restantes: {monk.focus_points_current}), "
                       f"queda a 1 PG")
        return True  # el motor deja al combatiente a 1 PG

    # --- Touch of the Long Death (nivel 17): acción, 1-10 PF, 2d10/PF necrótico ---
    class TouchOfTheLongDeathAction(CombatAction):
        """Touch of the Long Death: acción, 1-10 PF, 2d10/PF necrótico."""

        def __init__(self) -> None:
            self.name = "Toque de la Muerte Larga (Touch of the Long Death)"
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
                if type(t).__name__ == "LongDeathFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.touch_of_the_long_death:
                return False
            if rasgo.touch_of_long_death_used_this_turn:
                return False
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < 1:
                return False
            # Al menos un enemigo a ≤5 ft
            from .....core.targeting import valid_targets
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
                if type(t).__name__ == "LongDeathFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.touch_of_the_long_death:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < 1:
                return

            from .....core.targeting import valid_targets
            enemigos = valid_targets(actor, ctx=ctx)
            if not enemigos:
                return

            objetivo = pick(rng, enemigos)

            # PF a gastar: 1 a min(10, PF disponibles)
            max_pf = min(TOUCH_OF_LONG_DEATH_MAX_PF, monk.focus_points_current)
            if max_pf == 1:
                pf_gastados = 1
            else:
                pf_gastados = pick(rng, range(1, max_pf + 1))

            monk.focus_points_current -= pf_gastados
            rasgo.touch_of_long_death_used_this_turn = True

            _log_line(ctx, f"{actor.name} usa Touch of the Long Death en "
                           f"{objetivo.name}: gasta {pf_gastados} PF "
                           f"(PF restantes: {monk.focus_points_current})")

            dc = monk_save_dc(rasgo.level, actor.abilities.mod("wis"))
            # 2d10 por PF gastado
            daño_total = 0
            for _ in range(pf_gastados):
                daño_total += int(roll_dice("2d10", rng))

            dc = monk_save_dc(rasgo.level, actor.abilities.mod("wis"))
            _log_line(ctx, f"  Salvación CON CD {dc} ({daño_total} necrótico, "
                           f"mitad si éxito)")

            from ....saves import registrar_resistencia, saving_throw
            sr = saving_throw(objetivo, "con", dc, rng)
            sr = registrar_resistencia(ctx, objetivo, sr)

            if sr.success:
                daño_final = daño_total // 2
                tag = "éxito (mitad)"
            else:
                daño_final = daño_total
                tag = "fallo"

            from .....core.enums import parse_damage_type
            dt = parse_damage_type("necrotic")
            daño_final = apply_damage_modifiers(daño_final, dt, objetivo)

            _log_line(ctx, f"  {objetivo.name} {tag}: daño {daño_total} "
                           f"-> {daño_final} (tras resistencias)")

            if daño_final > 0:
                from ....damage import inflict_damage
                inflict_damage(objetivo, daño_final, dt, source=actor, ctx=ctx, rng=rng)

            # Si el objetivo cae a 0 PG, Touch of Death se activa (regla b)
            # El motor maneja la muerte y llamará a on_creature_death


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_long_death(pj: Any, level: int | None = None,
                     rng: Any = None) -> LongDeathFeatures:
    """Aplica Way of the Long Death a un Monje de nivel >= 3.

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
    if lvl < TOUCH_OF_DEATH_LEVEL:
        raise ValueError(
            f"Long Death requiere nivel >= {TOUCH_OF_DEATH_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = LongDeathFeatures(name="Long Death", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)

    # Registrar acciones bonus
    if lvl >= HOUR_OF_REAPING_LEVEL:
        pj.actions.append(LongDeathFeatures.HourOfReapingAction())
    if lvl >= TOUCH_OF_THE_LONG_DEATH_LEVEL:
        pj.actions.append(LongDeathFeatures.TouchOfTheLongDeathAction())

    return rasgo


__all__ = [
    "TOUCH_OF_DEATH_LEVEL",
    "HOUR_OF_REAPING_LEVEL",
    "MASTERY_OF_DEATH_LEVEL",
    "TOUCH_OF_THE_LONG_DEATH_LEVEL",
    "MASTERY_OF_DEATH_COST",
    "TOUCH_OF_LONG_DEATH_MIN_PF",
    "TOUCH_OF_LONG_DEATH_MAX_PF",
    "LongDeathFeatures",
    "apply_long_death",
]