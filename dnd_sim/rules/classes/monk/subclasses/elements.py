"""Subclase Warrior of the Elements del Monje (PHB 2024).

Reglas 2024: usa los Puntos de Enfoque (PF) y la CD de PF del Monje
(8 + mod Sab + competencia). No hay adaptación de ki (ya usa PF).

Decisiones de simulación documentadas:

- **Elemental Attunement** (3):
  - Activación: AL INICIO DE SU TURNO (hook ``on_turn_start``), cuesta 1 PF,
    solo si no está ya activo y hay ≥1 PF. ``pick`` uniforme entre activar o no.
    Dura 100 rondas (10 min) o hasta que el Monje queda Incapacitado.
    Mismo patrón de estado temporal que Ascendant Dragon (O28) y Astral Self (O29).
  - Mientras está activo:
    a) Reach: alcance de sus golpes sin armas +10 ft. DATO (sin posiciones).
    b) Elemental Strikes — EFECTO: cuando impacta con un golpe sin armas, puede
       hacer que su daño sea de uno de los cinco tipos elementales en lugar de
       su tipo normal. Entra en la decisión ÚNICA de tipo del golpe sin armas
       (punto de extensión "tipos alternativos del golpe sin armas" de O28):
       alternativas = tipo normal, los 5 elementales, y Force si Empowered
       Strikes del Monk base (nivel 6) ya está disponible. Una sola ``pick``
       por golpe; sin RNG si todas son equivalentes contra el objetivo.
       Solo golpes sin armas.
    c) Empuje/atracción: cuando el daño es de uno de los cinco tipos
       elementales, puede forzar una salvación de Fuerza del objetivo (CD de PF);
       si falla, lo mueve hasta 10 ft hacia él o alejándolo. DATO (es
       movimiento; sin efecto).
  - Manipulate Elements — DATO: conoce el conjuro Elementalism (Sabiduría como
    característica); no tiene efecto en combate. No se añade a las listas de
    hechizos de PJ.

- **Elemental Burst** (6):
  - EFECTO. Es una Magic action (una acción normal; NO es un conjuro: no
    pasa por Spellcasting, no se puede contrarrestar y no dispara reacciones
    de hechizo). Cuesta 2 PF y se ofrece solo con ≥2 PF y al menos un enemigo
    elegible. Elige un punto a ≤120 ft y crea una esfera de 20 ft de radio;
    elige un tipo elemental con ``pick``. Cada enemigo que devuelva la
    política de area.py hace salvación de Destreza contra la CD de PF: si
    falla, recibe daño de ese tipo igual a 3 tiradas del dado de Artes
    Marciales; si supera, la mitad. El daño pasa por el flujo normal de
    daño (resistencias, inmunidades, vulnerabilidades).
  - Decisión: es una opción más de la ACCIÓN del turno (junto a Atacar y
    las demás): ``pick`` uniforme entre las acciones disponibles, como hacen
    las otras acciones de PJ. No requiere Elemental Attunement activo.
  - No consume el golpe adicional ni el Flurry (son acción adicional).
    Patrón de explosión con salvación y mitad: Breath of the Dragon (O28c).

- **Stride of the Elements** (11):
  - DATO: mientras Elemental Attunement está activo, tiene velocidad de
    vuelo y de nado iguales a su velocidad.

- **Elemental Epitome** (17):
  - Damage Resistance — EFECTO: resistencia a UNO de los cinco tipos
    elementales; al inicio de cada uno de sus turnos puede cambiar la
    elección. Implementación: al inicio de cada turno propio con
    Attunement activo (y en el turno en que se activa), UNA ``pick``
    uniforme entre los 5 tipos (puede repetir el actual); la resistencia
    vigente es la del último tipo elegido. Mismo mecanismo de resistencias
    temporales que O28d (Aspect of the Wyrm); la resistencia termina con
    Attunement.
  - Empowered Strikes (de la subclase) — EFECTO: una vez en cada turno
    propio, cuando impacta con un golpe sin armas, hace daño extra igual
    a UNA tirada del dado de Artes Marciales, del mismo tipo que el daño
    de ese golpe. Los dados se duplican en crítico como los demás dados
    extra del motor. Sin RNG propio. (Patrón: Empowered Arms de Astral
    Self, O29d.)
  - Destructive Stride — EFECTO (decisión confirmada por el maintainer):
    al usar Step of the Wind, su velocidad sube 20 ft hasta el final del
    turno (DATO) y cada criatura de su elección que pase a ≤5 ft de él
    durante el movimiento recibe daño igual a UNA tirada del dado de
    Artes Marciales; el tipo es uno de los cinco elementales (una ``pick``
    por uso); una misma criatura solo recibe este daño una vez por turno.
    Sin salvación.
    - Implementación: Step of the Wind es un DATO en el Monk base (O27:
      movimiento sin efecto). Para esta subclase se OFRECE como opción de
      la acción adicional SOLO si nivel ≥17, Attunement activo y hay ≥1
      enemigo elegible. Se ofrece únicamente la versión GRATUITA (solo
      Dash): la versión de 1 PF (Disengage + Dash) está dominada sin
      efecto mecánico y no se ofrece (R3). No cambies el comportamiento de
      Step of the Wind en el Monk base ni en otras subclases.
    - Enemigos alcanzados: los que devuelva la política de area.py para
      "criaturas de tu elección a ≤5 ft durante el movimiento" (si area.py
      no distingue ese caso, usa su política de enemigos a ≤5 ft o de
      aura; anótalo en DUDAS). Solo enemigos.
    - Compite con Flurry of Blows, Patient Defense y el golpe adicional
      por la acción adicional: ``pick`` uniforme entre las opciones
      disponibles.

Tipos de daño elementales de la subclase: ácido, frío, fuego, rayo y
trueno (acid, cold, fire, lightning, thunder).
Se elige con ``pick`` uniforme cada vez que hay que elegir.
Duración "10 minutos" = 100 rondas.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.classes.monk import (
    martial_arts_die,
    monk_save_dc,
)
from .....core.dice import roll_dice
from .....core.enums import parse_damage_type
from .....core.log import log_line as _log_line
from .....core.randomness import pick, sample
from .....model.actions import ActionType, CombatAction
from ....area import AreaSaveAction, AreaTargeting, select_area_targets
from ....conditions import Condition
from ....saves import SaveDamage, apply_save_damage, registrar_resistencia, saving_throw
from ....traits.base import Trait
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
ELEMENTAL_ATTUNEMENT_LEVEL = 3
ELEMENTAL_BURST_LEVEL = 6
STRIDE_OF_THE_ELEMENTS_LEVEL = 11
ELEMENTAL_EPITOME_LEVEL = 17

#: Duración de Elemental Attunement en rondas (10 min = 100 rondas).
ATTUNEMENT_DURATION_ROUNDS = 100

#: Costes en PF.
ATTUNEMENT_COST = 1
ELEMENTAL_BURST_COST = 2

#: Tipos de daño elementales de la subclase.
ELEMENTAL_DAMAGE_TYPES: tuple[str, ...] = ("acid", "cold", "fire", "lightning", "thunder")

#: Dados de daño para Elemental Burst (3 dados de Artes Marciales).
def elemental_burst_damage_die(level: int) -> str:
    """Dado de daño del Elemental Burst: 3dX según nivel."""
    from .....core.classes.monk import martial_arts_die
    die = martial_arts_die(level).split('d')[-1]
    return f"3d{die}"

#: Radio de la esfera de Elemental Burst (20 ft).
ELEMENTAL_BURST_RADIUS = 20


@dataclass
class ElementsFeatures(Trait):
    """Rasgos de Warrior of the Elements y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Elemental Attunement (nivel 3)
    attunement_active: bool = False
    attunement_rounds_left: int = 0
    # Elemental Epitome - Damage Resistance (nivel 17)
    damage_resistance_type: str | None = None  # tipo elemental actual de la resistencia

    def reset(self) -> None:
        """Un combate nuevo: limpia estado de Attunement."""
        self.attunement_active = False
        self.attunement_rounds_left = 0
        self.damage_resistance_type = None

    @property
    def elemental_attunement(self) -> bool:
        return self.level >= ELEMENTAL_ATTUNEMENT_LEVEL

    @property
    def elemental_burst(self) -> bool:
        return self.level >= ELEMENTAL_BURST_LEVEL

    @property
    def stride_of_the_elements(self) -> bool:
        return self.level >= STRIDE_OF_THE_ELEMENTS_LEVEL

    @property
    def elemental_epitome(self) -> bool:
        return self.level >= ELEMENTAL_EPITOME_LEVEL

    # --- Elemental Attunement (nivel 3): activación al inicio del turno ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio del turno del monje: decrementa Attunement y elige resistencia."""
        if actor is not self.owner:
            return

        # Decrementar duración de Attunement
        if self.attunement_active:
            self.attunement_rounds_left -= 1
            if self.attunement_rounds_left <= 0:
                self._terminar_attunement(actor, ctx)
                return

        # Elemental Epitome - Damage Resistance: al inicio de cada turno con
        # Attunement activo, UNA pick uniforme entre los 5 tipos elementales.
        if self.elemental_epitome and self.attunement_active:
            self._elegir_resistencia_elemental(actor, ctx)

        # Intentar activar Attunement si no está activo
        self._maybe_activate_attunement(actor, ctx)

    def _maybe_activate_attunement(self, actor: Any, ctx: Any = None) -> None:
        """Intenta activar Elemental Attunement al inicio del turno."""
        if not self.elemental_attunement:
            return
        if self.attunement_active:
            return
        if ctx is None:
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < ATTUNEMENT_COST:
            return

        # Decidir si activar: pick uniforme
        if pick(rng, ("no", "si")) == "no":
            return

        # Activar Attunement
        monk.focus_points_current -= ATTUNEMENT_COST
        self.attunement_active = True
        self.attunement_rounds_left = ATTUNEMENT_DURATION_ROUNDS
        _log_line(ctx, f"{actor.name} activa Elemental Attunement "
                       f"(1 PF, PF restantes: {monk.focus_points_current})")

    def _terminar_attunement(self, actor: Any, ctx: Any) -> None:
        """Termina Elemental Attunement y revoca resistencia."""
        if self.damage_resistance_type is not None:
            self._revocar_resistencia(actor, ctx)
        self.attunement_active = False
        self.attunement_rounds_left = 0
        _log_line(ctx, f"{actor.name} Elemental Attunement termina")

    # --- Elemental Epitome - Damage Resistance (nivel 17) ---
    def _elegir_resistencia_elemental(self, actor: Any, ctx: Any) -> None:
        """Al inicio de cada turno con Attunement activo, elige una resistencia."""
        if not self.elemental_epitome:
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        # Pick uniforme entre los 5 tipos (puede repetir el actual)
        nuevo_tipo = pick(rng, ELEMENTAL_DAMAGE_TYPES)

        # Si cambió, revocar la anterior y otorgar la nueva
        if self.damage_resistance_type != nuevo_tipo:
            if self.damage_resistance_type is not None:
                self._revocar_resistencia(actor, ctx)
            self._otorgar_resistencia(actor, ctx, nuevo_tipo)
            self.damage_resistance_type = nuevo_tipo
            _log_line(ctx, f"{actor.name} Elemental Epitome: resistencia a "
                           f"{nuevo_tipo}")

    def _otorgar_resistencia(self, actor: Any, ctx: Any, damage_type: str) -> None:
        """Concede resistencia al tipo elemental al Monje."""
        from ....damage import parse_damage_type
        tipo = parse_damage_type(damage_type)
        actor.resistances = set(actor.resistances or set()) | {tipo}

    def _revocar_resistencia(self, actor: Any, ctx: Any) -> None:
        """Revoca la resistencia concedida por Elemental Epitome."""
        if self.damage_resistance_type is None:
            return
        from ....damage import parse_damage_type
        tipo = parse_damage_type(self.damage_resistance_type)
        actor.resistances = set(actor.resistances or set()) - {tipo}
        self.damage_resistance_type = None

    # --- Elemental Strikes: punto de extensión tipos alternativos ---
    def _tipos_alternativos_golpe_sin_armas(self) -> list[str]:
        """Elemental Strikes (nivel 3): ofrece los 5 tipos elementales."""
        if self.attunement_active and self.level >= ELEMENTAL_ATTUNEMENT_LEVEL:
            return list(ELEMENTAL_DAMAGE_TYPES)
        return []

    # --- Elemental Burst (nivel 6): acción con esfera ---
    def ejecutar_elemental_burst(self, actor: Any, ctx: Any, rng: Any) -> None:
        """Elemental Burst: Magic action, 2 PF, esfera 20 ft, 3dAM, mitad si éxito."""
        if not self.elemental_burst:
            return
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < ELEMENTAL_BURST_COST:
            return
        if ctx is None or rng is None:
            return

        # Seleccionar objetivos (política de área: solo enemigos) ANTES de gastar PF
        pool = valid_targets(actor, ctx=ctx)
        if not pool:
            return  # Sin objetivos, no gasta PF ni log

        # Decidir si usar Elemental Burst (pick uniforme entre acciones
        # disponibles la hace el motor; aquí solo comprobamos que se llamó)
        monk.focus_points_current -= ELEMENTAL_BURST_COST

        # Elegir tipo elemental
        damage_type = pick(rng, ELEMENTAL_DAMAGE_TYPES)
        dc = monk_save_dc(self.level, actor.abilities.mod("wis"))
        die_str = elemental_burst_damage_die(self.level)  # p.ej. "3d8"

        _log_line(ctx, f"{actor.name} usa Elemental Burst ({damage_type}, "
                       f"{die_str}, 2 PF, PF restantes: {monk.focus_points_current})")

        # Crear efecto de salvación
        effect = SaveDamage(
            ability="dex",
            dc=dc,
            damage=die_str,
            damage_type=damage_type,
            on_success="half",
            magical=False,
        )

        # Targeting: esfera (todos los hostiles en el área = todos los hostiles)
        targeting = AreaTargeting(min_targets=1, max_targets=None)

        # Tirar daño una vez (compartido)
        raw_damage = roll_dice(die_str, rng)

        targets = select_area_targets(actor, ctx, targeting)

        _log_line(ctx, f"  Esfera {damage_type} ({die_str}): {len(targets)} "
                       f"de {len(pool)} objetivo(s)")

        for target in targets:
            outcome = apply_save_damage(actor, target, effect, raw_damage, ctx)
            sr = outcome.save
            roll_value = sr.total - sr.bonus
            from ....saves import _outcome_tag
            tag = _outcome_tag(sr, effect.on_success)
            mode_str = ""
            if sr.mode.value == "advantage":
                mode_str = f" (ventaja: {sr.rolls[0]}, {sr.rolls[1]} -> {roll_value})"
            elif sr.mode.value == "disadvantage":
                mode_str = f" (desventaja: {sr.rolls[0]}, {sr.rolls[1]} -> {roll_value})"
            _log_line(ctx,
                      f"  {target.name}: salvación DEX {roll_value}{mode_str}"
                      f"+{sr.bonus}={sr.total} vs CD {sr.dc}, "
                      f"{'éxito' if sr.success else 'fallo'}, "
                      f"daño base {outcome.rolled_damage} -> "
                      f"{outcome.damage_after_save} ({tag}), "
                      f"daño final {outcome.final_damage}")

    # --- Empowered Strikes de la subclase (nivel 17) ---
    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any, *,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """Elemental Epitome - Empowered Strikes (nivel 17):
        Una vez por turno propio, al impactar con un golpe sin armas,
        1 dado AM extra del mismo tipo que el daño del golpe.
        """
        if not self.elemental_epitome or attacker is not self.owner:
            return 0
        # Solo una vez por turno
        if getattr(self, "empowered_strikes_used_this_turn", False):
            return 0
        # Solo golpes sin armas
        if atk is None or getattr(atk, "name", "") != "Golpe sin armas":
            return 0
        # No en reacciones
        if ctx is not None and getattr(ctx, "is_reaction", False):
            return 0
        if rng is None:
            return 0

        self.empowered_strikes_used_this_turn = True
        from .....core.classes.monk import martial_arts_die
        die_str = martial_arts_die(self.level)
        return int(roll_dice(die_str, rng, crit=crit))

    # --- Hook para resetear flag de Empowered Strikes ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio del turno propio: resetear flag de Empowered Strikes."""
        if actor is not self.owner:
            return
        # Flag de Empowered Strikes
        self.empowered_strikes_used_this_turn = False

        # Decrementar Attunement (se llama después)
        if self.attunement_active:
            self.attunement_rounds_left -= 1
            if self.attunement_rounds_left <= 0:
                self._terminar_attunement(actor, ctx)
                return

        # Elemental Epitome - Damage Resistance
        if self.elemental_epitome and self.attunement_active:
            self._elegir_resistencia_elemental(actor, ctx)

        # Intentar activar Attunement
        self._maybe_activate_attunement(actor, ctx)

    # --- Hook para reacciones (si se usa la reacción en Deflect Attacks, etc.) ---
    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio de CUALQUIER turno: Attunement no se decrementa aquí."""
        pass


def apply_elements(pj: Any, level: int | None = None,
                   rng: Any = None) -> ElementsFeatures:
    """Aplica Warrior of the Elements a un Monje de nivel >= 3.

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
    if lvl < ELEMENTAL_ATTUNEMENT_LEVEL:
        raise ValueError(
            f"Warrior of the Elements requiere nivel >= {ELEMENTAL_ATTUNEMENT_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = ElementsFeatures(name="Warrior of the Elements", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    return rasgo


__all__ = [
    "ELEMENTAL_ATTUNEMENT_LEVEL",
    "ELEMENTAL_BURST_LEVEL",
    "STRIDE_OF_THE_ELEMENTS_LEVEL",
    "ELEMENTAL_EPITOME_LEVEL",
    "ATTUNEMENT_DURATION_ROUNDS",
    "ATTUNEMENT_COST",
    "ELEMENTAL_BURST_COST",
    "ELEMENTAL_DAMAGE_TYPES",
    "ELEMENTAL_BURST_RADIUS",
    "elemental_burst_damage_die",
    "ElementsFeatures",
    "apply_elements",
]