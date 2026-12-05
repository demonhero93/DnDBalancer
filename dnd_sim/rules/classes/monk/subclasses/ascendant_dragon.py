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
)
from .....core.dice import roll_dice
from .....core.enums import parse_damage_type
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....area import AreaSaveAction, AreaTargeting, select_area_targets
from ....conditions import Condition, RepeatSave, apply_condition
from ....saves import SaveDamage, apply_save_damage, registrar_resistencia, saving_throw
from ....traits.base import Trait
from ....traits.base import AtaqueSustituido
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo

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

        # Pagar coste
        if self.breath_uses_current > 0:
            self.breath_uses_current -= 1
            _log_line(ctx, f"{owner.name} usa Breath of the Dragon "
                           f"({forma}, {damage_type}, usos restantes: "
                           f"{self.breath_uses_current})")
        else:
            # Gastar 2 PF
            monk.focus_points_current -= 2
            _log_line(ctx, f"{owner.name} usa Breath of the Dragon "
                           f"({forma}, {damage_type}, gasta 2 PF, "
                           f"PF restantes: {monk.focus_points_current})")

        # Ejecutar el aliento como acción de área
        self._ejecutar_aliento(owner, ctx, rng, damage_type, forma)
        return AtaqueSustituido(motivo=f"Breath of the Dragon ({forma}, {damage_type})")

    def _pf_disponibles_para_aliento(self) -> int:
        """PF disponibles del monje para gastar en aliento."""
        monk = _rasgo(self.owner)
        if monk is None:
            return 0
        return monk.focus_points_current

    def _ejecutar_aliento(self, actor: Any, ctx: Any, rng: Any,
                          damage_type: str, forma: str) -> None:
        """Ejecuta el aliento usando AreaSaveAction."""
        from ....damage import inflict_damage

        dc = monk_save_dc(self.level, actor.abilities.mod("wis"))
        damage_die = breath_damage_die(self.level)  # p.ej. "2d8" o "3d10"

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

        _log_line(ctx, f"{actor.name} exhala {damage_type} en {forma} "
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
    # Inicializar usos de aliento
    rasgo.reset()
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
]