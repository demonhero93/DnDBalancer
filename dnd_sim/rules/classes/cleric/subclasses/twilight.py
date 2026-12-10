"""Subclase Twilight Domain (Dominio del Crepúsculo, TCoE 2021).

Rasgos por nivel:
- **Domain Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_twilight`` tras ``apply_cleric``.
- **Eyes of Night** (1): visión en la oscuridad 300 ft, compartible.
  Dato sin efecto en combate (omitido por decisión de diseño).
- **Twilight Sanctuary** (2 / Channel Divinity): acción, gasta 1 uso CD.
  Crea esfera de luz tenue 30 ft por 1 min (10 rondas). Aliados que terminan
  turno en ella ganan PG temporales = 1d6 + nivel de Clérigo (nivel 17: 2d6 + nivel).
  Acción bonus: mover esfera hasta 60 ft. Cobertura 1.0 (todos los aliados válidos).
- **Steps of Night** (6): acción bonus, gasta 1 uso (max(1, mod SAB), recarga descanso largo).
  El Clérigo o criatura voluntaria a ≤30 ft gana velocidad de vuelo = velocidad de tierra
  por 1 min (10 rondas). Cobertura 1.0.
- **Twilight Shroud** (8): aliados en Twilight Sanctuary tienen Ventaja en salvaciones.
- **Divine Strike** (8): una vez por turno, ataque con arma añade 1d8 daño radiante.
- **Improved Twilight Sanctuary** (17): PG temporales de Twilight Sanctuary = 2d6 + nivel.

Decisiones de simulación:
- Sin posiciones: "a ≤30/60 pies" = cobertura 1.0 (todos los aliados válidos).
- Twilight Sanctuary: una sola tirada de PG temporales compartida por ronda
  (1d6/2d6 + nivel) aplicada a todos los aliados vivos al final de cada turno.
  Duración 10 rondas. Movimiento de esfera = no hace nada en cobertura 1.0.
- Steps of Night: usa ``grant_speed_modifiers`` hook para añadir velocidad de vuelo.
  Duración 10 rondas. Usos = max(1, mod SAB), recarga solo en reset (descanso largo).
- Twilight Shroud: hook ``grant_save_modifiers`` con flag ``twilight_shroud_active``.
- Divine Strike: hook ``after_dealing_hit`` (sobrescribe Divine Spark si elige radiante).
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any
from types import SimpleNamespace

from .....core.classes import (
    CLERIC_SUBCLASS_LEVEL,
    MAX_LEVEL,
    MIN_LEVEL,
    TWILIGHT_DOMAIN_SPELLS,
    spell_save_dc,
    _proficiency_bonus,
    divine_strike_dice,
)
from .....core.randomness import pick, sample
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ..features import ClericFeatures, _rasgo
from ....spells.caster import PCSpellcasting
from ....conditions import Condition, apply_condition, remove_condition
from ....traits.base import Trait
from ...common import _es_aliado_vivo, _cobertura
from ....saves import saving_throw

_RNG_CREACION = random.Random(0)


@dataclass
class TwilightFeatures(Trait):
    """Rasgos del Dominio del Crepúsculo y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Eyes of Night (1): visión en la oscuridad 300 ft (dato, omitido en combate)
    eyes_of_night_data: bool = False

    # Twilight Sanctuary (2 / CD): esfera de luz tenue 30 ft, 10 rondas
    twilight_sanctuary_active: bool = False
    twilight_sanctuary_rounds_left: int = 0
    # Nivel 17: Improved Twilight Sanctuary (2d6 en lugar de 1d6)
    improved_twilight_sanctuary: bool = False

    # Steps of Night (6): vuelo por 10 rondas, usos = max(1, mod SAB)
    steps_of_night_max: int = 0
    steps_of_night_current: int = 0
    steps_of_night_active: bool = False
    steps_of_night_rounds_left: int = 0
    steps_of_night_target: Any = field(default=None, repr=False)

    # Twilight Shroud (8): ventaja en salvaciones en Twilight Sanctuary
    twilight_shroud_data: bool = False

    # Divine Strike (8): 1d8 radiante una vez por turno
    divine_strike_data: bool = False
    _divine_strike_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: recarga reservas y limpia estado."""
        owner = self.owner
        if owner is not None:
            wis_mod = owner.abilities.mod("wis")
            self.steps_of_night_max = max(1, wis_mod)
        else:
            self.steps_of_night_max = 1
        self.steps_of_night_current = self.steps_of_night_max
        self.twilight_sanctuary_active = False
        self.twilight_sanctuary_rounds_left = 0
        self.steps_of_night_active = False
        self.steps_of_night_rounds_left = 0
        self.steps_of_night_target = None
        self._divine_strike_used_this_turn = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: limpia flag Divine Strike."""
        if actor is self.owner:
            self._divine_strike_used_this_turn = False

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Decrementa duraciones al final de cada turno."""
        owner = self.owner
        if owner is None:
            return
        rng = getattr(ctx, "rng", None)

        # Twilight Sanctuary: aplica PG temporales a aliados al final de su turno
        if self.twilight_sanctuary_active:
            # Termina si el Clérigo cae a 0 PG
            owner = self.owner
            if owner is not None and getattr(owner, "hp", 1) <= 0:
                self._terminar_sanctuary(ctx)
                return

            # La esfera dura 10 rondas
            self.twilight_sanctuary_rounds_left -= 1
            if self.twilight_sanctuary_rounds_left <= 0:
                self._terminar_sanctuary(ctx)
                return

            # Aplicar PG temporales a todos los aliados vivos (cobertura 1.0)
            self._aplicar_temp_hp_sanctuary(ctx, rng)

        # Steps of Night: duración 10 rondas
        if self.steps_of_night_active:
            if getattr(owner, "hp", 1) <= 0:
                self._terminar_steps_of_night(ctx)
                return
            self.steps_of_night_rounds_left -= 1
            if self.steps_of_night_rounds_left <= 0:
                self._terminar_steps_of_night(ctx)

    def _terminar_sanctuary(self, ctx: Any = None) -> None:
        """Termina Twilight Sanctuary."""
        if not self.twilight_sanctuary_active:
            return
        owner = self.owner
        self.twilight_sanctuary_active = False
        self.twilight_sanctuary_rounds_left = 0
        _log_line(ctx, f"{owner.name} Twilight Sanctuary termina")

    def _terminar_steps_of_night(self, ctx: Any = None) -> None:
        """Termina Steps of Night."""
        if not self.steps_of_night_active:
            return
        owner = self.owner
        self.steps_of_night_active = False
        self.steps_of_night_rounds_left = 0
        self.steps_of_night_target = None
        _log_line(ctx, f"{owner.name} Steps of Night termina")

    def _aplicar_temp_hp_sanctuary(self, ctx: Any, rng: Any) -> None:
        """Aplica PG temporales de Twilight Sanctuary a aliados vivos."""
        owner = self.owner
        if owner is None or not ctx or not hasattr(ctx, "combatants"):
            return

        # Tirada compartida: 1d6 o 2d6 + nivel
        dice = "2d6" if self.improved_twilight_sanctuary else "1d6"
        temp_hp_base = roll_dice(dice, rng) + self.level

        for c in ctx.combatants:
            if not getattr(c, "alive", True):
                continue
            # Solo aliados (no hostiles)
            try:
                if owner.is_hostile_to(c):
                    continue
            except Exception:
                continue

            # PG temporales no se acumulan: tomar el máximo
            antes = getattr(c, "temp_hp", 0)
            c.temp_hp = max(antes, temp_hp_base)
            _log_line(ctx, f"Twilight Sanctuary: {c.name} gana {temp_hp_base} PG temporales (total {c.temp_hp})")

    # --- Channel Divinity: Twilight Sanctuary (nivel 2) ---
    def can_twilight_sanctuary(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Twilight Sanctuary? (nivel 2+, uso CD, vivo)."""
        if self.level < 2 or rng is None:
            return False
        # Verificar usos de Canalizar Divinidad en el rasgo base
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        if not getattr(owner, "can_act", True):
            return False
        return True

    def apply_twilight_sanctuary(self, ctx: Any, rng: Any) -> None:
        """Activa Twilight Sanctuary: 10 rondas, PG temporales al final de cada turno."""
        owner = self.owner
        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is not None:
            rasgo_base.use_channel_divinity(rng)

        self.twilight_sanctuary_active = True
        self.twilight_sanctuary_rounds_left = 10  # 1 minuto = 10 rondas
        self.improved_twilight_sanctuary = (self.level >= 17)
        _log_line(ctx, f"{owner.name} activa Twilight Sanctuary (10 rondas)")

        # Aplicar PG temporales inmediatos (final del turno actual del Clérigo)
        self._aplicar_temp_hp_sanctuary(ctx, rng)

    # --- Steps of Night (nivel 6) ---
    def can_steps_of_night(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Steps of Night? (nivel 6+, usos disponibles, vivo)."""
        if self.level < 6 or rng is None:
            return False
        if self.steps_of_night_current <= 0:
            return False
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        if not getattr(owner, "can_act", True):
            return False
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        return True

    def apply_steps_of_night(self, target: Any, ctx: Any, rng: Any) -> None:
        """Otorga velocidad de vuelo = velocidad de tierra por 10 rondas."""
        owner = self.owner
        if owner is None:
            return

        self.steps_of_night_current -= 1
        self.steps_of_night_active = True
        self.steps_of_night_rounds_left = 10  # 1 minuto = 10 rondas
        self.steps_of_night_target = target

        # La velocidad de vuelo se aplica via hook grant_speed_modifiers
        _log_line(ctx, f"{owner.name} usa Steps of Night en {target.name}: "
                       f"velocidad de vuelo = velocidad de tierra (10 rondas)")

    def grant_speed_modifiers_steps(self, mods: Any, creature: Any, ctx: Any = None) -> None:
        """Hook: Steps of Night añade velocidad de vuelo al objetivo."""
        if not self.steps_of_night_active:
            return
        if creature is not self.steps_of_night_target:
            return
        # Añadir velocidad de vuelo igual a velocidad de tierra (asumimos 30 ft base)
        # El motor debe sumar fly_speed si existe
        if not hasattr(mods, "fly_speed_bonus"):
            mods.fly_speed_bonus = 0
        # Velocidad base típica = 30 ft (speed attribute)
        base_speed = getattr(creature, "speed", 30)
        mods.fly_speed_bonus = max(mods.fly_speed_bonus, base_speed)
        _log_line(ctx, f"Steps of Night: {creature.name} gana velocidad de vuelo {base_speed} ft")

    # --- Twilight Shroud (nivel 8) ---
    def grant_save_modifiers_shroud(self, mods: Any, target: Any, ability: str,
                                     kind: str | None = None, ctx: Any = None) -> None:
        """Hook: Twilight Shroud da ventaja en salvaciones a aliados en Twilight Sanctuary."""
        if not self.twilight_shroud_data:
            return
        if not self.twilight_sanctuary_active:
            return
        owner = self.owner
        if owner is None:
            return
        # Solo aliados
        try:
            if owner.is_hostile_to(target):
                return
        except Exception:
            return
        if not getattr(target, "alive", True):
            return
        mods.advantage_sources.append("Twilight Shroud")

    # --- Divine Strike (nivel 8) ---
    def after_dealing_hit(self, actor: Any, target: Any, damage: int, damage_type: Any,
                           attack_type: str | None = None, ctx: Any = None, rng: Any = None) -> None:
        """Hook: Divine Strike añade 1d8 radiante a ataques con arma (una vez por turno)."""
        if not self.divine_strike_data:
            return
        if actor is not self.owner:
            return
        if self._divine_strike_used_this_turn:
            return
        # Solo ataques con arma (no hechizos, no Divine Spark)
        if attack_type not in ("melee", "ranged", "weapon"):
            return
        # Decisión aleatoria: pick uniforme
        if rng is None or pick(rng, ("no", "si")) == "no":
            return

        self._divine_strike_used_this_turn = True
        extra = roll_dice("1d8", rng)
        from ....damage import apply_damage_modifiers, inflict_damage
        from .....core.enums import DamageType, parse_damage_type
        dt = parse_damage_type("radiant")
        extra_aplicado = apply_damage_modifiers(extra, dt, target, magical=True)
        inflict_damage(target, extra_aplicado, dt, source=actor, ctx=ctx, rng=rng, magical=True)
        _log_line(ctx, f"{actor.name} Divine Strike: +{extra_aplicado} radiante a {target.name}")


# Hechizos de Twilight Domain que SÍ tienen efecto en combate
_TWILIGHT_DOMAIN_SUPPORTED: set[str] = {
    "faerie-fire",
    "moonbeam",
    "see-invisibility",
    "aura-of-vitality",
    "aura-of-life",
}


def apply_twilight(pj: Any, level: int | None = None, rng: Any = None,
                   lista: Any = None) -> TwilightFeatures:
    """Aplica el Dominio del Crepúsculo al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``TwilightFeatures`` en ``pj.traits``.
    - Añade opción "Twilight Sanctuary" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Twilight Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = TwilightFeatures(name="Twilight Domain", level=lvl)
    trait.owner = pj
    trait.reset()
    # Registrar datos sin efecto / flags por nivel
    trait.eyes_of_night_data = True  # siempre (nivel 1)
    trait.improved_twilight_sanctuary = (lvl >= 17)
    trait.twilight_shroud_data = (lvl >= 8)
    trait.divine_strike_data = (lvl >= 8)

    # Registrar hooks en el rasgo base (duck-typing)
    _encadenar_hooks(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Twilight Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import TWILIGHT_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in TWILIGHT_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Buscar en lista_clase los hechizos con esos índices
    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and (hechizo_soportado(spell) or idx in _TWILIGHT_DOMAIN_SUPPORTED):
            # Verificar que no esté ya preparado
            ya_preparado = any(getattr(s, "index", None) == idx
                               for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)
                # Crear PJSpellAction genérica
                pj_action = PJSpellAction(spell=spell, caster=caster)
                ya_accion = any(getattr(a, "spell", None) is spell
                                for a in pj.actions)
                if not ya_accion:
                    pj.actions.append(pj_action)


def _encadenar_hooks(base: ClericFeatures, domain: TwilightFeatures) -> None:
    """Encadena hooks de TwilightFeatures tras los de ClericFeatures."""
    # Encadenar on_any_turn_end (para Twilight Sanctuary y Steps of Night)
    original_turn_end = getattr(base, "on_any_turn_end", None)

    def turn_end_encadenada(actor: Any, ctx: Any = None) -> None:
        if original_turn_end:
            original_turn_end(actor, ctx)
        domain.on_any_turn_end(actor, ctx)

    base.on_any_turn_end = turn_end_encadenada

    # Encadenar on_turn_start (para Divine Strike reset)
    original_turn_start = getattr(base, "on_turn_start", None)

    def turn_start_encadenada(actor: Any, ctx: Any = None) -> None:
        if original_turn_start:
            original_turn_start(actor, ctx)
        domain.on_turn_start(actor, ctx)

    base.on_turn_start = turn_start_encadenada

    # Encadenar grant_speed_modifiers (para Steps of Night)
    original_grant_speed = getattr(base, "grant_speed_modifiers", None)

    def grant_speed_encadenada(mods: Any, creature: Any, ctx: Any = None) -> None:
        if original_grant_speed:
            original_grant_speed(mods, creature, ctx)
        domain.grant_speed_modifiers_steps(mods, creature, ctx)

    base.grant_speed_modifiers = grant_speed_encadenada

    # Encadenar grant_save_modifiers (para Twilight Shroud)
    original_grant_save = getattr(base, "grant_save_modifiers", None)

    def grant_save_encadenada(mods: Any, target: Any, ability: str,
                               kind: str | None = None, ctx: Any = None,
                               rng: Any = None) -> None:
        if original_grant_save:
            original_grant_save(mods, target, ability, kind, ctx)
        domain.grant_save_modifiers_shroud(mods, target, ability, kind, ctx)

    base.grant_save_modifiers = grant_save_encadenada

    # Encadenar after_dealing_hit (para Divine Strike)
    original_after_hit = getattr(base, "after_dealing_hit", None)

    def after_hit_encadenada(actor: Any, target: Any, damage: int, damage_type: Any,
                              attack_type: str | None = None, ctx: Any = None, rng: Any = None) -> None:
        if original_after_hit:
            original_after_hit(actor, target, damage, damage_type, attack_type, ctx, rng)
        domain.after_dealing_hit(actor, target, damage, damage_type, attack_type, ctx, rng)

    base.after_dealing_hit = after_hit_encadenada


__all__ = ["TwilightFeatures", "apply_twilight"]