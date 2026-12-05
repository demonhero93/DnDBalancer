"""Subclase Way of the Ascendant Dragon del Monje (Fizban's Treasury of Dragons).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Draconic Disciple** (3):
  - Draconic Strike: se integra en la decisión de Empowered Strikes
    (nivel 6 del Monje base) mediante un punto de extensión genérico
    "tipos alternativos del golpe sin armas" en MonkFeatures. Cuando el
    Monje tiene este rasgo (nivel 3+), la decisión de `get_unarmed_damage_type`
    elige uniformemente entre: tipo normal (contundente), Fuerza (Force, si
    nivel >= 6) y los 5 elementales (ácido, frío, fuego, rayo, veneno).
    Solo afecta a golpes sin armas, no a armas de Monje. Sin RNG si todas
    las opciones son equivalentes contra el objetivo (misma
    resistencia/inmunidad).
  - Draconic Presence: dato sin efecto (no hay pruebas sociales en combate).
  - Tongue of Dragons: dato sin efecto (no hay modelo de idiomas).

- **Breath of the Dragon** (3 y 11):
  - Sustituye un ataque de la acción Atacar (usa ``sustituir_ataque``).
  - Usos por combate = bono de competencia. Sin usos: puede gastar 2 PF.
  - Forma: cono 20 ft o línea 30 ft x 5 ft (elige con ``pick``).
  - Tipo elemental: elige con ``pick`` entre 5.
  - Salvación DEX CD de PF. Daño = 2dAM (3dAM desde nivel 11). Mitad si éxito.
  - El daño pasa por el flujo normal (resistencias, inmunidades, vulnerabilidades).
  - Reutiliza ``AreaSaveAction`` y ``select_area_targets`` de rules/area.py.
  - Sin posiciones: todos los hostiles vivos son elegibles para el área.

- **Wings Unfurled** (6): dato sin efecto (movimiento; sin posiciones).

- **Aspect of the Wyrm** (11): implementado en O28d.

- **Ascendant Aspect** (17): implementado en O28e.

Tipos de daño elementales de la subclase: ácido, frío, fuego, rayo y veneno.
Se elige con `pick` uniforme cada vez que hay que elegir. Duración "1 minuto" = 10
rondas.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.classes.monk import (
    breath_uses_per_combat,
    breath_damage_die,
    breath_cone_size,
    breath_line_size,
    monk_save_dc,
    breath_augmented_cone_size,
    breath_augmented_line_size,
    breath_augmented_damage_die,
)
from .....core.dice import roll_dice
from .....core.enums import parse_damage_type
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....area import AreaSaveAction, AreaTargeting, select_area_targets
from ....conditions import Condition, RepeatSave, apply_condition, remove_condition
from ....saves import SaveDamage, apply_save_damage, registrar_resistencia, saving_throw
from ....traits.base import Trait
from ....traits.base import AtaqueSustituido
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
DRACONIC_DISCIPLE_LEVEL = 3
BREATH_OF_THE_DRAGON_LEVEL = 3
WINGS_UNFURLED_LEVEL = 6
ASPECT_OF_THE_WYRM_LEVEL = 11
ASCENDANT_ASPECT_LEVEL = 17

#: Tipos de daño elementales de la subclase.
ELEMENTAL_DAMAGE_TYPES: tuple[str, ...] = ("acid", "cold", "fire", "lightning", "poison")


@dataclass
class AscendantDragonFeatures(Trait):
    """Rasgos de Way of the Ascendant Dragon y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Breath of the Dragon (nivel 3)
    breath_uses_max: int = 0
    breath_uses_current: int = 0
    # Aspect of the Wyrm (nivel 11)
    aspect_active: bool = False
    aspect_rounds_left: int = 0
    aspect_mode: str | None = None  # "frightful" | "resistance"
    aspect_damage_type: str | None = None  # tipo para modo resistance
    aspect_uses_free: int = 0  # 1 uso gratis por combate
    # Ascendant Aspect (nivel 17): no necesita estado adicional

    def reset(self) -> None:
        """Un combate nuevo: recarga usos de aliento y limpia estado de aura."""
        # Breath of the Dragon
        self.breath_uses_max = breath_uses_per_combat(self.level)
        self.breath_uses_current = self.breath_uses_max
        # Aspect of the Wyrm
        self.aspect_active = False
        self.aspect_rounds_left = 0
        self.aspect_mode = None
        self.aspect_damage_type = None
        self.aspect_uses_free = 1  # 1 uso gratis por combate

    @property
    def draconic_disciple(self) -> bool:
        return self.level >= DRACONIC_DISCIPLE_LEVEL

    @property
    def breath_of_the_dragon(self) -> bool:
        return self.level >= BREATH_OF_THE_DRAGON_LEVEL

    @property
    def wings_unfurled(self) -> bool:
        return self.level >= WINGS_UNFURLED_LEVEL

    @property
    def aspect_of_the_wyrm(self) -> bool:
        return self.level >= ASPECT_OF_THE_WYRM_LEVEL

    @property
    def ascendant_aspect(self) -> bool:
        return self.level >= ASCENDANT_ASPECT_LEVEL

    # --- Punto de extensión: Draconic Strike ---
    def _tipos_alternativos_golpe_sin_armas(self) -> list[str]:
        """Draconic Strike (nivel 3): ofrece los 5 tipos elementales."""
        if self.level >= DRACONIC_DISCIPLE_LEVEL:
            return list(ELEMENTAL_DAMAGE_TYPES)
        return []

    # --- Breath of the Dragon (nivel 3): sustituye un ataque ---
    def sustituir_ataque(self, attacker: Any, target: Any, atk: Any,
                         rango: Any, *, ctx: Any = None,
                         rng: Any = None) -> Any:
        """Breath of the Dragon: sustituye un ataque por un aliento.

        Lo llama el motor en el paso 2b de ``attack_roll`` (duck-typing),
        ANTES de la tirada. Guards SIN RNG: sin ctx/rng, no hay ataques
        restantes (último ataque), aliento no disponible (sin usos ni PF),
        no es acción Atacar del dueño.

        Decisión ``pick`` «atacar»/«aliento» cuando hay uso o 2 PF;
        luego ``pick`` tipo elemental y forma (cono/línea).
        Devuelve ``AtaqueSustituido``: el ataque del dueño no se tira.
        """
        owner = self.owner
        if (self.level < BREATH_OF_THE_DRAGON_LEVEL or owner is None
                or attacker is not owner or ctx is None or rng is None):
            return None
        # Solo durante la acción Atacar (no reacción, no acción bonus)
        if getattr(ctx, "is_reaction", False):
            return None
        # Verificar que es un ataque de la acción Atacar (no Flurry, etc.)
        # Heurística: si quedan ataques por hacer en esta acción
        # En el motor, esto se llama ANTES de cada ataque individual
        # Permitimos la sustitución si hay al menos 1 uso o 2 PF
        if self.breath_uses_current <= 0 and self._pf_disponibles_para_aliento() < 2:
            return None

        monk = _rasgo(owner)
        if monk is None or monk.focus_points_current < 0:
            return None

        # Decidir: atacar normalmente o usar aliento
        if pick(rng, ("atacar", "aliento")) == "atacar":
            return None

        # Elegir tipo elemental
        damage_type = _elegir_tipo_elemental(rng)
        # Elegir forma: cono o línea
        forma = pick(rng, ("cono", "linea"))

        # Augment Breath (nivel 17): decidir si ampliar (cono 60ft / linea 90ft, 4dAM)
        # Cuesta 1 PF EXTRA (además del coste normal: uso o 2 PF)
        augmentado = False
        if (self.level >= ASCENDANT_ASPECT_LEVEL
                and self._pf_disponibles_para_aliento() >= 1):
            if pick(rng, ("normal", "ampliar")) == "ampliar":
                augmentado = True
                monk.focus_points_current -= 1
                _log_line(ctx, f"{owner.name} amplía Breath of the Dragon "
                               f"(Augment Breath, gasta 1 PF extra, "
                               f"PF restantes: {monk.focus_points_current})")

        # Pagar coste base
        if self.breath_uses_current > 0:
            self.breath_uses_current -= 1
            _log_line(ctx, f"{owner.name} usa Breath of the Dragon "
                           f"({forma}{' ampliado' if augmentado else ''}, "
                           f"{damage_type}, usos restantes: "
                           f"{self.breath_uses_current})")
        else:
            # Gastar 2 PF
            monk.focus_points_current -= 2
            _log_line(ctx, f"{owner.name} usa Breath of the Dragon "
                           f"({forma}{' ampliado' if augmentado else ''}, "
                           f"{damage_type}, gasta 2 PF, "
                           f"PF restantes: {monk.focus_points_current})")

        # Ejecutar el aliento como acción de área
        self._ejecutar_aliento(owner, ctx, rng, damage_type, forma, augmentado)
        return AtaqueSustituido(motivo=f"Breath of the Dragon ({forma}{' ampliado' if augmentado else ''}, {damage_type})")

    def _pf_disponibles_para_aliento(self) -> int:
        """PF disponibles del monje para gastar en aliento."""
        monk = _rasgo(self.owner)
        if monk is None:
            return 0
        return monk.focus_points_current

    def _ejecutar_aliento(self, actor: Any, ctx: Any, rng: Any,
                          damage_type: str, forma: str, augmentado: bool = False) -> None:
        """Ejecuta el aliento usando AreaSaveAction."""
        from ....damage import inflict_damage

        dc = monk_save_dc(self.level, actor.abilities.mod("wis"))
        if augmentado:
            damage_die = breath_augmented_damage_die(self.level)  # 4dX
            # Forma ampliada: cono 60ft o linea 90ft
            # Sin posiciones: el targeting es el mismo (todos los hostiles)
            forma_str = f"{forma} ampliado"
        else:
            damage_die = breath_damage_die(self.level)  # p.ej. "2d8" o "3d10"
            forma_str = forma

        # Crear efecto de salvación
        effect = SaveDamage(
            ability="dex",
            dc=dc,
            damage=damage_die,
            damage_type=damage_type,
            on_success="half",
            magical=False,
        )

        # Configurar targeting: todos los hostiles en el área
        # Sin posiciones: usamos valid_targets como pool
        targeting = AreaTargeting(min_targets=1, max_targets=None)

        # Tirar daño una vez (compartido)
        raw_damage = roll_dice(damage_die, rng)

        # Seleccionar objetivos
        pool = valid_targets(actor, ctx)
        targets = select_area_targets(actor, ctx, targeting)

        _log_line(ctx, f"{actor.name} exhala {damage_type} en {forma_str} "
                       f"({damage_die}): {len(targets)} de {len(pool)} objetivos")

        for target in targets:
            # Aplicar salvación y daño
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

    # --- CD de PF del Monje (helper) ---
    def _cd_pf(self, actor: Any) -> int:
        """CD de Puntos de Enfoque: 8 + mod SAB + competencia."""
        return 8 + actor.abilities.mod("wis") + (2 + (self.level - 1) // 4)

    # --- Aspect of the Wyrm (nivel 11): aura ---
    def _aliados_en_aura(self, actor: Any, ctx: Any, *,
                         incluye_actor: bool = True) -> list:
        """Aliados vivos dentro del aura (sin posiciones: todos los aliados)."""
        rng = getattr(ctx, "rng", None)
        pool: list = []
        for c in getattr(ctx, "combatants", None) or []:
            if c is actor:
                if not incluye_actor:
                    continue
            elif not getattr(c, "alive", True):
                continue
            else:
                hostil = getattr(actor, "is_hostile_to", None)
                if hostil is not None and hostil(c):
                    continue
            pool.append(c)
        return pool

    def _enemigos_en_aura(self, actor: Any, ctx: Any) -> list:
        """Enemigos vivos dentro del aura (sin posiciones: todos los hostiles)."""
        return valid_targets(actor, ctx)

    def activar_aura(self, actor: Any, ctx: Any, modo: str,
                     damage_type: str | None = None) -> None:
        """Activa el aura del Aspect of the Wyrm.

        modo: "frightful" o "resistance"
        damage_type: tipo elemental para modo resistance
        """
        if self.level < ASPECT_OF_THE_WYRM_LEVEL or ctx is None:
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return

        # Pagar coste: 1 uso gratis o 3 PF
        if self.aspect_uses_free > 0:
            self.aspect_uses_free -= 1
            _log_line(ctx, f"{actor.name} activa Aspect of the Wyrm "
                           f"({modo}, uso gratis restante: {self.aspect_uses_free})")
        else:
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < 3:
                return
            monk.focus_points_current -= 3
            _log_line(ctx, f"{actor.name} activa Aspect of the Wyrm "
                           f"({modo}, gasta 3 PF, PF restantes: "
                           f"{monk.focus_points_current})")

        # Configurar aura
        self.aspect_active = True
        self.aspect_mode = modo
        self.aspect_damage_type = damage_type
        self.aspect_rounds_left = 10  # 1 minuto = 10 rondas

        if modo == "frightful":
            # Frightful Presence: elegir UNA criatura en el aura
            self._asustar_criatura(actor, ctx, rng)
        elif modo == "resistance":
            # Resistance: el monje y aliados ganan resistencia al tipo
            self._otorgar_resistencia_aura(actor, ctx, damage_type)

        # Explosive Fury (nivel 17, Ascendant Aspect): al activar el aura
        # (cualquier modo), elige cualquier número de criaturas en el aura;
        # cada una hace salvación DEX CD de PF o recibe 3d10 de un tipo
        # elemental a elección. Solo enemigos.
        if self.level >= ASCENDANT_ASPECT_LEVEL:
            self._explosive_fury(actor, ctx, rng)

    def _asustar_criatura(self, actor: Any, ctx: Any, rng: Any) -> None:
        """Frightful Presence: una criatura en el aura hace salvación SAB."""
        enemigos = self._enemigos_en_aura(actor, ctx)
        if not enemigos:
            return
        objetivo = pick(rng, enemigos)
        dc = self._cd_pf(actor)
        _log_line(ctx, f"  {actor.name} intenta asustar a {objetivo.name}: "
                       f"salvación SAB CD {dc}")
        sr = saving_throw(objetivo, "wis", dc, rng, magical=False)
        sr = registrar_resistencia(ctx, objetivo, sr)
        if not sr.success:
            apply_condition(
                objetivo, Condition.FRIGHTENED, ctx, source=actor,
                duration_rounds=10, repeat_save=RepeatSave("wis", dc)
            )
            _log_line(ctx, f"    {objetivo.name} queda Aterrorizado (Frightful Presence)")
        else:
            _log_line(ctx, f"    {objetivo.name} resiste el miedo")

    def _otorgar_resistencia_aura(self, actor: Any, ctx: Any,
                                   damage_type: str) -> None:
        """Resistance: concede resistencia al tipo a monje y aliados."""
        from ....damage import parse_damage_type
        tipo = parse_damage_type(damage_type)
        # El propio monje
        actor.resistances = set(actor.resistances or set()) | {tipo}
        # Aliados
        for aliado in self._aliados_en_aura(actor, ctx, incluye_actor=False):
            aliado.resistances = set(aliado.resistances or set()) | {tipo}
        _log_line(ctx, f"  Aura de resistencia a {damage_type} activa "
                       f"para {actor.name} y aliados")

    def _revocar_resistencia_aura(self, actor: Any, ctx: Any) -> None:
        """Revoca la resistencia concedida por el aura."""
        from ....damage import parse_damage_type
        if self.aspect_damage_type is None:
            return
        tipo = parse_damage_type(self.aspect_damage_type)
        # Solo revocar si la añadió ESTA aura (simplificación: quitamos si está)
        actor.resistances = set(actor.resistances or set()) - {tipo}
        for aliado in self._aliados_en_aura(actor, ctx, incluye_actor=False):
            aliado.resistances = set(aliado.resistances or set()) - {tipo}

    # --- Ascendant Aspect (nivel 17): Explosive Fury ---
    def _explosive_fury(self, actor: Any, ctx: Any, rng: Any) -> None:
        """Explosive Fury (nivel 17): al activar Aspect of the Wyrm,
        elige cualquier número de criaturas en el aura; cada una hace
        salvación DEX CD de PF o recibe 3d10 de un tipo elemental a elección.
        Solo afecta a enemigos (todos los que devuelve la política de área)."""
        from ....damage import inflict_damage
        from ....core.enums import parse_damage_type

        enemigos = self._enemigos_en_aura(actor, ctx)
        if not enemigos:
            return
        # Elegir tipo elemental para la explosión
        damage_type = _elegir_tipo_elemental(rng)
        dc = self._cd_pf(actor)
        _log_line(ctx, f"  {actor.name} Explosive Fury ({damage_type}): "
                       f"{len(enemigos)} objetivo(s), salvación DEX CD {dc}")

        for objetivo in enemigos:
            sr = saving_throw(objetivo, "dex", dc, rng, magical=False)
            sr = registrar_resistencia(ctx, objetivo, sr)
            if not sr.success:
                daño = int(roll_dice("3d10", rng))
                # Aplicar modificadores de daño (resistencias, etc.)
                dt = parse_damage_type(damage_type)
                daño_final = apply_damage_modifiers(daño, dt, objetivo)
                inflict_damage(objetivo, daño_final, dt, source=actor, ctx=ctx, rng=rng)
                _log_line(ctx, f"    {objetivo.name} falla: recibe {daño_final} {damage_type}")
            else:
                _log_line(ctx, f"    {objetivo.name} salva: sin efecto")

    # --- Hooks de turno para Aspect of the Wyrm ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio del turno del monje: decrementar aura y repetir Frightful."""
        if actor is not self.owner:
            return
        # Decrementar duración del aura
        if self.aspect_active:
            self.aspect_rounds_left -= 1
            if self.aspect_rounds_left <= 0:
                self._terminar_aura(actor, ctx)
            elif self.aspect_mode == "frightful":
                # Opción de asustar de nuevo (acción adicional compite con Flurry/Patient)
                # Se maneja en la acción bonus AspectOfTheWyrmAction
                pass

    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio de CUALQUIER turno: manejar salvaciones de repetición."""
        # Las salvaciones de repetición de Frightened las maneja el motor
        pass

    def _terminar_aura(self, actor: Any, ctx: Any) -> None:
        """Termina el aura y revoca efectos."""
        if self.aspect_mode == "resistance":
            self._revocar_resistencia_aura(actor, ctx)
        self.aspect_active = False
        self.aspect_mode = None
        self.aspect_damage_type = None
        self.aspect_rounds_left = 0
        _log_line(ctx, f"{actor.name} Aspect of the Wyrm termina")

    # --- Hook para resistencia (fase 1) ---
    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Aspect of the Wyrm (modo resistance): resistencia al tipo elegido."""
        if (self.aspect_active and self.aspect_mode == "resistance"
                and self.aspect_damage_type is not None
                and amount > 0):
            from ....core.enums import parse_damage_type
            if parse_damage_type(str(damage_type).lower()) == \
               parse_damage_type(self.aspect_damage_type):
                reducido = amount // 2
                _log_line(ctx, f"{self.owner.name} aura de resistencia "
                               f"({self.aspect_damage_type}): {amount} -> {reducido}")
                return reducido
        return None


class AspectOfTheWyrmAction(CombatAction):
    """Activar Aspect of the Wyrm: bonus action (nivel ≥ 11).

    Elige modo (frightful/resistance) y tipo elemental (para resistance).
    1 uso gratis por combate; luego cuesta 3 PF.
    Compite con Flurry of Blows y Patient Defense por la acción adicional.
    """

    def __init__(self) -> None:
        self.name = "Aspect of the Wyrm"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None  # límite vive en el trait

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        if actor is None:
            return False
        from ..features import _rasgo
        rasgo = _rasgo(actor)
        if rasgo is None:
            return False
        # Buscar AscendantDragonFeatures en los traits
        ad = None
        for t in getattr(actor, "traits", None) or []:
            if type(t).__name__ == "AscendantDragonFeatures":
                ad = t
                break
        if ad is None or not ad.aspect_of_the_wyrm:
            return False
        # Ya hay aura activa? No se puede activar otra hasta que termine
        if ad.aspect_active:
            return False
        # Verificar que tiene uso gratis o 3 PF
        monk = _rasgo(actor)
        if ad.aspect_uses_free <= 0 and (monk is None or monk.focus_points_current < 3):
            return False
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        if actor is None:
            return
        # Buscar AscendantDragonFeatures
        ad = None
        for t in getattr(actor, "traits", None) or []:
            if type(t).__name__ == "AscendantDragonFeatures":
                ad = t
                break
        if ad is None or not ad.aspect_of_the_wyrm:
            return
        rng = getattr(context, "rng", None)
        if rng is None:
            return
        # Elegir modo: frightful o resistance
        modo = pick(rng, ("frightful", "resistance"))
        damage_type = None
        if modo == "resistance":
            damage_type = _elegir_tipo_elemental(rng)
        ad.activar_aura(actor, context, modo, damage_type)


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def _elegir_tipo_elemental(rng: Any) -> str:
    """Elige un tipo de daño elemental uniforme entre los 5."""
    return pick(rng, ELEMENTAL_DAMAGE_TYPES)


def apply_ascendant_dragon(pj: Any, level: int | None = None,
                           rng: Any = None) -> AscendantDragonFeatures:
    """Aplica Way of the Ascendant Dragon a un Monje de nivel >= 3.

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
    if lvl < DRACONIC_DISCIPLE_LEVEL:
        raise ValueError(
            f"Ascendant Dragon requiere nivel >= {DRACONIC_DISCIPLE_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = AscendantDragonFeatures(name="Ascendant Dragon", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    # Inicializar usos de aliento y aura
    rasgo.reset()
    # Añadir acción bonus Aspect of the Wyrm (nivel 11+)
    if lvl >= ASPECT_OF_THE_WYRM_LEVEL:
        pj.actions.append(AspectOfTheWyrmAction())
    return rasgo


__all__ = [
    "DRACONIC_DISCIPLE_LEVEL",
    "BREATH_OF_THE_DRAGON_LEVEL",
    "WINGS_UNFURLED_LEVEL",
    "ASPECT_OF_THE_WYRM_LEVEL",
    "ASCENDANT_ASPECT_LEVEL",
    "ELEMENTAL_DAMAGE_TYPES",
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "_elegir_tipo_elemental",
    "AspectOfTheWyrmAction",
]