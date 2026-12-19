"""Subclase Way of the Astral Self del Monje (Tasha's Cauldron of Everything).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Arms of the Astral Self** (3):
  - Activación: acción adicional, cuesta 1 PF, solo si los brazos NO están
    ya activos (se ofrece solo con ≥1 PF). Al activarlos, cada enemigo que
    devuelva la política de area.py hace salvación de Destreza contra la CD
    de PF; si falla recibe daño de fuerza (Force) igual a 2 tiradas del
    dado de Artes Marciales. Si supera la salvación NO recibe daño (no hay
    mitad). Duran 100 rondas (10 minutos) o hasta que el Monje queda
    Incapacitado/muerto.
  - Mientras los brazos están presentes:
    a) El Monje puede usar su mod de Sabiduría en lugar del de Fuerza en
       SALVACIONES de Fuerza (EFECTO; usa el mayor de los dos, sin RNG; hook
       `modify_save_modifiers`) y en PRUEBAS de Fuerza (EFECTO solo si el
       simulador ya hace pruebas de Fuerza para PJ, p. ej. al
       agarrar/escapar; si no, DATO; hook `modify_check_modifiers`).
    b) Puede usar los brazos para hacer golpes sin armas. Mientras los brazos
       estén activos, TODOS sus golpes sin armas (los de la acción Atacar, el
       golpe adicional de Martial Arts y los de Flurry of Blows) se hacen con
       los brazos: es la opción dominante, no hay RNG ni decisión. Los golpes
       con armas no usan los brazos.
    c) Los golpes con los brazos pueden usar el mod de Sabiduría en lugar del
       de Fuerza o Destreza para tirada de ataque y daño (usa el mayor de los
       tres; sin RNG), y su tipo de daño es fuerza (Force). El tipo FIJO de
       los brazos manda: no se ofrece la decisión de "tipos alternativos del
       golpe sin armas" para estos golpes (el daño de Empowered Strikes ya
       es fuerza, así que no hay conflicto). El dado de Artes Marciales y
       Stunning Strike siguen aplicándose con normalidad (son golpes sin
       armas).
    d) Alcance +5 ft en esos golpes: DATO (no hay posiciones).

- **Visage of the Astral Self** (6):
  - Activación: acción adicional, o como parte de la misma acción adicional
    que activa los brazos; cuesta 1 PF. Dura 100 rondas.
  - Todos sus beneficios son DATOS sin efecto en combate: Astral Sight (ver
    en la oscuridad, mágica o no, a 120 ft), Wisdom of the Spirit (ventaja
    en pruebas de Insight e Intimidation) y Word of the Spirit (hablar solo
    a una criatura a ≤60 ft o amplificar la voz a 600 ft).
  - Como solo sirve de requisito del Body (nivel 11) y del despertar, el
    rostro SOLO se ofrece a partir del nivel 11 (regla R3: no se ofrecen
    opciones sin efecto mecánico). Entre los niveles 6 y 10 es DATO
    registrado.
  - Opciones de la acción adicional a partir del nivel 11: activar solo el
    rostro (si los brazos están activos, ≥1 PF), o brazos + rostro juntos en
    la misma acción adicional (si ninguno está activo, ≥2 PF).

- **Body of the Astral Self** (11):
  - Aparece SIN acción ni coste cuando brazos y rostro están presentes a la
    vez; no es una opción que se elija. Decisión de diseño: el cuerpo es un
    estado DERIVADO (existe mientras existan brazos y rostro), no tiene
    duración propia.
  - Mientras el cuerpo está presente:
    a) Deflect Energy (de la subclase): cuando el Monje recibe daño ácido,
       de frío, de fuego, de fuerza (Force), de rayo o de trueno, de CUALQUIER
       origen (ataque o efecto de salvación; no solo tiradas de ataque),
       puede usar su reacción para reducir ese daño en 1d10 + mod Sab
       (reducción mínima 1). Sin redirección. Comparte la reacción de la
       ronda con Deflect Attacks (O27): una sola reacción por ronda. Si ambos
       aplican al mismo daño, `pick` uniforme entre usar uno u otro o
       ninguno; usar la reacción también es decisión `pick` (sin RNG si solo
       hay una opción). Pistas: hooks `modify_incoming_damage` /
       `defensa_ante_ataque`; mira cómo O27e reparte la reacción.
    b) Empowered Arms: una vez en cada turno propio, cuando impacta a un
       objetivo con los brazos, hace daño extra igual a una tirada del dado
       de Artes Marciales (daño de fuerza; los dados se duplican en crítico
       como los demás dados de daño extra del motor; patrón: hook
       `extra_attack_damage`/Sneak Attack del Rogue para "una vez por
       turno"). Sin RNG.

- **Awakened Astral Self** (17):
  - Activación: acción adicional, cuesta 5 PF (se ofrece solo con ≥5 PF y
    sin despertar activo). Invoca brazos, rostro y cuerpo a la vez (los que
    no estuvieran) y los pone a 100 rondas; el despertar dura 100 rondas.
    Decisión confirmada por el maintainer (estricta): invocar los brazos
    mediante el despertar NO dispara la explosión de 2 dados; esa explosión
    es solo del rasgo Arms de 1 PF. Anótalo en DUDAS DE REGLA.
  - Mientras el despertar está activo:
    a) Armor of the Spirit: +2 a la CA (hook `defensive_ac_bonus`).
    b) Astral Barrage: cada vez que usa Extra Attack para atacar dos veces
       con la acción Atacar, puede atacar TRES veces si todos los ataques
       son con los brazos. Decisión: al empezar la acción Atacar con el
       despertar activo, `pick` uniforme entre "barrage" (3 golpes con los
       brazos) y "ataque normal" (2 ataques, con arma o sin ella según las
       reglas existentes). Flurry of Blows y el golpe adicional no cambian.
  - Todo termina si queda Incapacitado o muere (el despertar y lo invocado
    con él).

Tipos de daño: solo Fuerza (Force) para los brazos y explosión.
Duración "10 minutos" = 100 rondas.
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.classes.monk import monk_save_dc
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....area import AreaTargeting, select_area_targets
from ....conditions import Condition, apply_condition
from ....saves import SaveDamage, apply_save_damage, registrar_resistencia, saving_throw
from ....traits.base import Trait
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
ARMS_LEVEL = 3
VISAGE_LEVEL = 6
BODY_LEVEL = 11
AWAKENED_LEVEL = 17

#: Duración de los brazos/rostro/cuerpo/despertar en rondas (10 min = 100 rondas).
ASTRAL_DURATION_ROUNDS = 100

#: Costes en PF.
ARMS_COST = 1
VISAGE_COST = 1
AWAKENED_COST = 5

#: Tipos de daño para Deflect Energy de la subclase (Body).
ASTRAL_DEFLECT_TYPES: tuple[str, ...] = (
    "acid", "cold", "fire", "force", "lightning", "thunder"
)


@dataclass
class AstralSelfFeatures(Trait):
    """Rasgos de Way of the Astral Self y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Arms of the Astral Self (nivel 3)
    arms_active: bool = False
    arms_rounds_left: int = 0
    # Visage of the Astral Self (nivel 6)
    visage_active: bool = False
    visage_rounds_left: int = 0
    # Awakened Astral Self (nivel 17)
    awakened_active: bool = False
    awakened_rounds_left: int = 0
    # Empowered Arms (nivel 11): una vez por turno
    empowered_arms_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia todo el estado astral."""
        self.arms_active = False
        self.arms_rounds_left = 0
        self.visage_active = False
        self.visage_rounds_left = 0
        self.awakened_active = False
        self.awakened_rounds_left = 0
        self.empowered_arms_used_this_turn = False

    @property
    def arms_of_the_astral_self(self) -> bool:
        return self.level >= ARMS_LEVEL

    @property
    def visage_of_the_astral_self(self) -> bool:
        return self.level >= VISAGE_LEVEL

    @property
    def body_of_the_astral_self(self) -> bool:
        return self.level >= BODY_LEVEL

    @property
    def awakened_astral_self(self) -> bool:
        return self.level >= AWAKENED_LEVEL

    # --- Body of the Astral Self: derivado (existe si brazos + rostro) ---
    @property
    def body_active(self) -> bool:
        """El cuerpo aparece automáticamente cuando ambos brazos y rostro están activos."""
        return self.body_of_the_astral_self and self.arms_active and self.visage_active

    # --- Arms of the Astral Self (nivel 3) ---
    def activar_brazos(self, actor: Any, ctx: Any, rng: Any) -> None:
        """Activa Arms of the Astral Self: 1 PF, explosión, 100 rondas."""
        if not self.arms_of_the_astral_self or self.arms_active:
            return
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < ARMS_COST:
            return

        monk.focus_points_current -= ARMS_COST
        self.arms_active = True
        self.arms_rounds_left = ASTRAL_DURATION_ROUNDS

        # Explosión al activar: enemigos en área (area.py)
        dc = monk_save_dc(self.level, actor.abilities.mod("wis"))
        damage_die = f"2d{self._martial_arts_die_sides(actor)}"

        _log_line(ctx, f"{actor.name} invoca Arms of the Astral Self "
                       f"(1 PF, PF restantes: {monk.focus_points_current})")

        effect = SaveDamage(
            ability="dex",
            dc=dc,
            damage=damage_die,
            damage_type="force",
            on_success="none",  # NO hay daño si supera la salvación
            magical=False,
        )

        targeting = AreaTargeting(min_targets=1, max_targets=None)
        raw_damage = roll_dice(damage_die, rng)
        pool = valid_targets(actor, ctx)
        targets = select_area_targets(actor, ctx, targeting)

        _log_line(ctx, f"  Explosión astral ({damage_die} fuerza): "
                       f"{len(targets)} de {len(pool)} objetivos")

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

    def _martial_arts_die_sides(self, actor: Any) -> int:
        """Obtiene las caras del dado de Artes Marciales (d6/d8/d10/d12)."""
        from .....core.classes.monk import martial_arts_die
        die_str = martial_arts_die(self.level)
        return int(die_str.split('d')[-1])

    # --- Visage of the Astral Self (nivel 6) ---
    def activar_rostro(self, actor: Any, ctx: Any, rng: Any) -> None:
        """Activa Visage of the Astral Self: 1 PF, 100 rondas (dato en combate)."""
        if not self.visage_of_the_astral_self or self.visage_active:
            return
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < VISAGE_COST:
            return

        monk.focus_points_current -= VISAGE_COST
        self.visage_active = True
        self.visage_rounds_left = ASTRAL_DURATION_ROUNDS
        _log_line(ctx, f"{actor.name} invoca Visage of the Astral Self "
                       f"(1 PF, PF restantes: {monk.focus_points_current})")

    # --- Awakened Astral Self (nivel 17) ---
    def activar_despertar(self, actor: Any, ctx: Any, rng: Any) -> None:
        """Activa Awakened Astral Self: 5 PF, invoca todo SIN explosión."""
        if not self.awakened_astral_self or self.awakened_active:
            return
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < AWAKENED_COST:
            return

        monk.focus_points_current -= AWAKENED_COST
        # Invoca brazos, rostro y cuerpo SIN explosión
        self.arms_active = True
        self.arms_rounds_left = ASTRAL_DURATION_ROUNDS
        self.visage_active = True
        self.visage_rounds_left = ASTRAL_DURATION_ROUNDS
        self.awakened_active = True
        self.awakened_rounds_left = ASTRAL_DURATION_ROUNDS
        _log_line(ctx, f"{actor.name} invoca Awakened Astral Self "
                       f"(5 PF, PF restantes: {monk.focus_points_current})")

    # --- Hooks de turno ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Decrementa duraciones y limpia flags de 1/turno."""
        if actor is not self.owner:
            return

        # Empowered Arms: reset flag
        self.empowered_arms_used_this_turn = False

        # Decrementar duraciones
        if self.arms_active:
            self.arms_rounds_left -= 1
            if self.arms_rounds_left <= 0:
                self.arms_active = False
                _log_line(ctx, f"{actor.name} Arms of the Astral Self termina")

        if self.visage_active:
            self.visage_rounds_left -= 1
            if self.visage_rounds_left <= 0:
                self.visage_active = False
                _log_line(ctx, f"{actor.name} Visage of the Astral Self termina")

        if self.awakened_active:
            self.awakened_rounds_left -= 1
            if self.awakened_rounds_left <= 0:
                self.awakened_active = False
                self.arms_active = False
                self.visage_active = False
                _log_line(ctx, f"{actor.name} Awakened Astral Self termina")

    def on_incapacitated(self, actor: Any, ctx: Any = None) -> None:
        """Si queda Incapacitado, todo termina."""
        if actor is not self.owner:
            return
        if self.arms_active or self.visage_active or self.awakened_active:
            _log_line(ctx, f"{actor.name} pierde concentración astral (Incapacitado)")
            self.arms_active = False
            self.visage_active = False
            self.awakened_active = False
            self.arms_rounds_left = 0
            self.visage_rounds_left = 0
            self.awakened_rounds_left = 0

    # --- Sabiduría en salvaciones/pruebas de Fuerza (Arms) ---
    def modify_save_modifiers(self, mods: Any, target: Any, ability: str,
                              ctx: Any = None, rng: Any = None) -> None:
        """Arms: usa Sab en lugar de Fue en salvaciones de Fuerza si es mayor."""
        if not self.arms_active or target is not self.owner:
            return
        if ability != "str":
            return
        owner = self.owner
        mod_wis = owner.abilities.mod("wis")
        mod_str = owner.abilities.mod("str")
        if mod_wis > mod_str:
            # Forzar uso de Sabiduría (similar a cómo Finesse usa DEX > FUE)
            mods.ability = "wis"

    def modify_check_modifiers(self, mods: Any, actor: Any, skill: str,
                               ctx: Any = None, rng: Any = None) -> None:
        """Arms: usa Sab en lugar de Fue en pruebas de Fuerza si es mayor."""
        if not self.arms_active or actor is not self.owner:
            return
        if skill != "athletics":
            return
        owner = self.owner
        mod_wis = owner.abilities.mod("wis")
        mod_str = owner.abilities.mod("str")
        if mod_wis > mod_str:
            mods.ability = "wis"

    # --- Golpes con los brazos: modificador y tipo de daño fijo ---
    def _usar_brazos_para_golpe(self, atk: Any) -> bool:
        """¿Este ataque debe usar los brazos astrales?

        Se usa si: brazos activos, es un golpe sin armas (no arma de Monje).
        """
        if not self.arms_active:
            return False
        if atk is None:
            return False
        # Golpe sin armas (lo creamos en apply_monk)
        if getattr(atk, "name", "") == "Golpe sin armas":
            return True
        return False

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Arms: usa Sab (mayor de Fue/Des/Sab) para ataque y daño con los brazos."""
        if attacker is not self.owner or atk is None:
            return
        if not self._usar_brazos_para_golpe(atk):
            return
        owner = self.owner
        mod_str = owner.abilities.mod("str")
        mod_dex = owner.abilities.mod("dex")
        mod_wis = owner.abilities.mod("wis")
        # Usar el mayor de los tres
        best = max(mod_str, mod_dex, mod_wis)
        if best == mod_wis:
            mods.ability_override = "wis"
        elif best == mod_dex:
            mods.ability_override = "dex"
        else:
            mods.ability_override = "str"

    # --- Tipo de daño fijo Fuerza para brazos ---
    def _tipos_alternativos_golpe_sin_armas(self) -> list[str]:
        """Arms: NO ofrece tipos alternativos cuando brazos están activos.

        El daño de los brazos es FUERZA fijo. La decisión de
        get_unarmed_damage_type en MonkFeatures respeta esto si
        devolvemos lista vacía cuando brazos están activos.
        """
        if self.arms_active and self.level >= ARMS_LEVEL:
            return []  # Fuerza fijo, sin RNG extra
        return []

    def get_unarmed_damage_type_override(self, rng: Any = None,
                                         target: Any = None) -> str | None:
        """Override del tipo de daño para brazos: siempre 'force' si activos."""
        if self.arms_active and self.level >= ARMS_LEVEL:
            return "force"
        return None

    # --- Body of the Astral Self (nivel 11): Deflect Energy ---
    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Body (nivel 11): Deflect Energy de la subclase.

        Reduce daño de tipos específicos (ácido, frío, fuego, fuerza,
        rayo, trueno) en 1d10 + mod Sab (mín 1). Comparte reacción con
        Deflect Attacks. Si ambos aplican, pick uniforme.
        """
        if not self.body_active or amount <= 0:
            return None

        dmg_type = str(damage_type).lower()
        if dmg_type not in ASTRAL_DEFLECT_TYPES:
            return None

        # Verificar reacción disponible
        estado = getattr(target, "state", None)
        if estado is not None and getattr(estado, "reaction_used", False):
            return None

        # Deflect Attacks también aplica? (nivel 3+)
        monk = _rasgo(target)
        has_deflect = monk is not None and monk.level >= 3
        dmg_type_for_deflect = dmg_type
        # Deflect Attacks: B/P/S antes de 13, todos desde 13
        if has_deflect and monk.level < 13:
            if dmg_type_for_deflect not in ("bludgeoning", "piercing", "slashing"):
                has_deflect = False

        if has_deflect:
            # Ambos aplican: pick entre deflect_attacks, deflect_energy, ninguno
            from .....core.randomness import pick
            rng = getattr(ctx, "rng", None) if ctx is not None else None
            if rng is not None:
                opciones = ["deflect_attacks", "deflect_energy", "ninguno"]
                eleccion = pick(rng, opciones)
                if eleccion == "deflect_attacks":
                    return None  # Deja que Deflect Attacks lo maneje
                elif eleccion == "ninguno":
                    return None
                # Si "deflect_energy", continúa aquí

        # Usar reacción
        if estado is not None:
            estado.reaction_used = True

        # Reducción: 1d10 + mod Sab (mín 1)
        from .....core.dice import roll_dice
        rng = getattr(ctx, "rng", None) if ctx is not None else None
        if rng is None:
            return None  # Sin RNG no reduce

        reduction = int(roll_dice("1d10", rng)) + target.abilities.mod("wis")
        reduction = max(1, reduction)
        remaining = max(0, amount - reduction)
        _log_line(ctx, f"{target.name} usa Astral Deflect Energy "
                       f"({dmg_type}): reduce {amount} en {reduction} "
                       f"(queda {remaining})")
        return remaining

    # --- Empowered Arms (nivel 11): 1 dado AM extra 1/turno ---
    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any, *,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """Body (nivel 11): Empowered Arms.

        Una vez por turno propio, al impactar con los brazos, 1 dado AM
        extra de fuerza. Sin RNG.
        """
        if not self.body_active or attacker is not self.owner:
            return 0
        if self.empowered_arms_used_this_turn:
            return 0
        if not self._usar_brazos_para_golpe(atk):
            return 0
        if ctx is not None and getattr(ctx, "is_reaction", False):
            return 0
        if rng is None:
            return 0

        self.empowered_arms_used_this_turn = True
        from .....core.classes.monk import martial_arts_die
        die_str = martial_arts_die(self.level)
        return int(roll_dice(die_str, rng, crit=crit))

    # --- Awakened (nivel 17): +2 CA ---
    def defensive_ac_bonus(self, target: Any, attacker: Any, rango: Any,
                           *, total: int = 0, ca: int = 0, ctx: Any = None,
                           rng: Any = None) -> int:
        """Awakened (nivel 17): Armor of the Spirit +2 CA."""
        if self.awakened_active and target is self.owner:
            return 2
        return 0

    # --- Awakened (nivel 17): Astral Barrage (3 ataques vs 2) ---
    def decide_astral_barrage(self, attacker: Any, ctx: Any = None,
                              rng: Any = None) -> bool:
        """Awakened: al empezar acción Atacar, pick entre 3 golpes (barrage)
        o 2 normales. Solo si despierto activo y acción Atacar.
        """
        if not self.awakened_active or attacker is not self.owner:
            return False
        if rng is None:
            return False
        return pick(rng, ("normal", "barrage")) == "barrage"

    # --- Hook para Astral Barrage (nivel 17) ---
    def modify_multiattack_options(self, actor: Any, chosen: list,
                                   ctx: Any = None, rng: Any = None) -> list | None:
        """Astral Barrage (nivel 17): si despierto activo y elige barrage,
        cambia el count del golpe sin armas de 2 a 3.
        """
        if not self.awakened_active or actor is not self.owner:
            return None
        if rng is None:
            return None
        # Decidir barrage vs normal
        if not self.decide_astral_barrage(actor, ctx, rng):
            return None
        # Modificar el count del golpe sin armas en la alternativa elegida
        nuevo = []
        for entry in chosen:
            if getattr(entry, "attack_name", "") == "Golpe sin armas":
                # Crear copia con count=3
                from dataclasses import replace
                nuevo.append(replace(entry, count=3))
            else:
                nuevo.append(entry)
        _log_line(ctx, f"{actor.name} usa Astral Barrage (3 golpes)")
        return nuevo


class VisageBodyAction(CombatAction):
    """Activar Visage y/o Body of the Astral Self: bonus action (nivel ≥ 11).

    Opciones:
    - Solo Visage (si brazos ya activos): 1 PF
    - Brazos + Visage (si ninguno activo): 2 PF
    El Body aparece automáticamente cuando ambos están activos.
    """

    def __init__(self) -> None:
        self.name = "Visage / Body of the Astral Self"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        if actor is None:
            return False
        # Buscar AstralSelfFeatures
        rasgo = None
        for t in getattr(actor, "traits", None) or []:
            if type(t).__name__ == "AstralSelfFeatures":
                rasgo = t
                break
        if rasgo is None or not rasgo.body_of_the_astral_self:
            return False
        # Ya todo activo?
        if rasgo.arms_active and rasgo.visage_active:
            return False
        # Verificar PF
        monk = _rasgo(actor)
        if monk is None:
            return False
        pf_necesarios = 1 if rasgo.arms_active else 2
        if monk.focus_points_current < pf_necesarios:
            return False
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        if actor is None:
            return
        # Buscar AstralSelfFeatures
        rasgo = None
        for t in getattr(actor, "traits", None) or []:
            if type(t).__name__ == "AstralSelfFeatures":
                rasgo = t
                break
        if rasgo is None or not rasgo.body_of_the_astral_self:
            return
        rng = getattr(context, "rng", None)
        if rng is None:
            return
        monk = _rasgo(actor)
        if monk is None:
            return
        pf_necesarios = 1 if rasgo.arms_active else 2
        if monk.focus_points_current < pf_necesarios:
            return
        monk.focus_points_current -= pf_necesarios
        if not rasgo.arms_active:
            rasgo.activar_brazos(actor, context, rng)
        if not rasgo.visage_active:
            rasgo.activar_rostro(actor, context, rng)
        _log_line(context, f"{actor.name} invoca Visage/Body "
                           f"(gasta {pf_necesarios} PF, "
                           f"PF restantes: {monk.focus_points_current})")


class AwakenedAstralSelfAction(CombatAction):
    """Activar Awakened Astral Self: bonus action (nivel ≥ 17).

    Cuesta 5 PF, invoca brazos, rostro y cuerpo SIN explosión.
    Solo se ofrece si no hay despertar activo y hay ≥5 PF.
    """

    def __init__(self) -> None:
        self.name = "Awakened Astral Self"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        if actor is None:
            return False
        # Buscar AstralSelfFeatures
        rasgo = None
        for t in getattr(actor, "traits", None) or []:
            if type(t).__name__ == "AstralSelfFeatures":
                rasgo = t
                break
        if rasgo is None or not rasgo.awakened_astral_self:
            return False
        if rasgo.awakened_active:
            return False
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < AWAKENED_COST:
            return False
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        if actor is None:
            return
        rasgo = None
        for t in getattr(actor, "traits", None) or []:
            if type(t).__name__ == "AstralSelfFeatures":
                rasgo = t
                break
        if rasgo is None or not rasgo.awakened_astral_self:
            return
        rng = getattr(context, "rng", None)
        if rng is None:
            return
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < AWAKENED_COST:
            return
        monk.focus_points_current -= AWAKENED_COST
        rasgo.activar_despertar(actor, context, rng)


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_astral_self(pj: Any, level: int | None = None,
                      rng: Any = None) -> AstralSelfFeatures:
    """Aplica Way of the Astral Self a un Monje de nivel >= 3.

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
    if lvl < ARMS_LEVEL:
        raise ValueError(
            f"Astral Self requiere nivel >= {ARMS_LEVEL}: llegó {lvl}."
        )
    rasgo = AstralSelfFeatures(name="Astral Self", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    # Añadir acción bonus Visage/Body (nivel 11+)
    if lvl >= BODY_LEVEL:
        pj.actions.append(VisageBodyAction())
    # Añadir acción bonus Awakened (nivel 17+)
    if lvl >= AWAKENED_LEVEL:
        pj.actions.append(AwakenedAstralSelfAction())
    return rasgo


__all__ = [
    "ARMS_LEVEL",
    "VISAGE_LEVEL",
    "BODY_LEVEL",
    "AWAKENED_LEVEL",
    "ASTRAL_DURATION_ROUNDS",
    "ARMS_COST",
    "VISAGE_COST",
    "AWAKENED_COST",
    "ASTRAL_DEFLECT_TYPES",
    "AstralSelfFeatures",
    "apply_astral_self",
    "VisageBodyAction",
    "AwakenedAstralSelfAction",
]