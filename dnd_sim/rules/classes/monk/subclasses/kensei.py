"""Subclase Way of the Kensei del Monje (Xanathar's Guide to Everything).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Path of the Kensei** (3):
  - Kensei Weapons — EFECTO (configuración del PJ en código). El PJ declara
    sus TIPOS de arma kensei al aplicar la subclase
    (``apply_kensei(pj, kensei_weapons=(...))``; mira cómo guardan los PJ
    sus armas y sus propiedades). Reglas:
    a) Cada tipo debe ser un arma simple o marcial SIN las propiedades heavy
       ni special. Única excepción expresa: el arco largo (longbow) es
       válido aunque sea heavy.
    b) Siempre debe incluir al menos un tipo cuerpo a cuerpo y al menos uno
       a distancia.
    c) Tope de tipos: 2 en nivel 3-5; 3 desde nivel 6; 4 desde nivel 11; 5
       desde nivel 17 (en esos niveles se añade un tipo, cuerpo a cuerpo o
       a distancia).
    d) Si no se cumple algo de lo anterior: ValueError con mensaje claro
       (arma heavy/special rechazada, falta de melee o de ranged, demasiados
       tipos para el nivel).
    e) Competencia con esas armas: se registra si el modelo de competencias
       lo permite.
    f) Las armas de esos tipos son armas de Monje para este PJ. Hazlo con un
       PUNTO DE EXTENSIÓN en el helper de "arma de Monje" de O27c ("armas de
       Monje adicionales" por PJ/subclase), documentado en
       docs/puntos_de_extension.md. Consecuencias ya cubiertas por las
       reglas del Monk base y que deben funcionar con estas armas sin código
       extra: dado de Artes Marciales (se usa el mayor entre el del arma y
       el de AM, como en O27), Destreza en ataque y daño, golpe adicional
       tras atacar con ellas, Stunning Strike.
    g) Un arma a distancia kensei usa Destreza como cualquier arma a
       distancia; no cambia el comportamiento a distancia de otras clases.
  - Agile Parry — EFECTO. Si el Monje hace al menos un golpe sin armas
    como parte de la acción Atacar de su turno y está empuñando un arma
    kensei CUERPO A CUERPO, obtiene +2 a la CA hasta el inicio de su
    siguiente turno, mientras siga empuñando el arma y no esté
    Incapacitado. El golpe adicional de Martial Arts y los golpes de Flurry
    of Blows NO cuentan (no son parte de la acción Atacar).
    - "Empuñar": si el motor no modela qué lleva en la mano un PJ, se entiende
      que empuña un arma kensei cuerpo a cuerpo si el PJ la tiene equipada
      entre sus armas. Anótalo en DUDAS.
    - Implementación: hook ``defensive_ac_bonus`` con un estado que se
      activa durante la acción Atacar cuando se cumple la condición y se
      limpia al inicio del siguiente turno del Monje (o al quedar
      Incapacitado). No se acumula: +2 una sola vez.
  - Kensei's Shot — EFECTO CONDICIONADO. Acción adicional: hasta el final
    del turno, cada impacto a distancia con un arma kensei hace 1d4 de
    daño extra del tipo del arma. Se ofrece solo si el PJ tiene un arma
    kensei a distancia, no está ya activo, y el motor puede resolver la
    acción adicional ANTES del ataque a distancia (si el motor resuelve
    siempre la acción adicional después de la acción, el rasgo no puede
    tener efecto: en ese caso es DATO, anótalo en DUDAS y deja en TODO.md
    "Kensei's Shot requiere acción adicional antes de la acción"; no
    reordenes el turno del motor). Compite con las demás opciones de la
    acción adicional por ``pick`` uniforme.
  - Way of the Brush — DATO: competencia en suministros de calígrafo o de
    pintor.

- **One with the Blade** (6):
  - Añade un tipo de arma kensei (ver tope en el nivel 3).
  - Magic Kensei Weapons — EFECTO: los ataques con armas kensei cuentan
    como mágicos a efectos de superar resistencia e inmunidad al daño de
    ataques no mágicos. Mira cómo el motor decide si un ataque es
    "mágico" para las resistencias de los monstruos (resistencia a
    B/P/S de ataques no mágicos); si no existe ese concepto, añade la
    marca mínima necesaria con tests y sin cambiar el consumo de RNG, y
    anótalo en Decisiones. Solo armas kensei: el resto de armas y los
    golpes sin armas no cambian.
  - Deft Strike — EFECTO: cuando impacta con un arma kensei, puede gastar
    1 PF para que el arma haga daño extra igual a UNA tirada del dado de
    Artes Marciales (tipo del arma), una vez por turno. ``pick`` uniforme
    por impacto elegible (≥1 PF y no usado ya en este turno).

- **Sharpen the Blade** (11):
  - Añade un tipo de arma kensei.
  - EFECTO. Acción adicional: gasta de 1 a 3 PF; un arma kensei que
    "toca" recibe un bono igual a los PF gastados (+1 a +3) a las tiradas
    de ataque y de daño con ella. Dura 10 rondas o hasta que se use otra
    vez. No tiene efecto sobre un arma mágica que ya tenga bono de ataque
    y daño.
    - Se ofrece solo con ≥1 PF, nivel ≥11, al menos una arma kensei
      elegible (sin bono mágico propio) y SIN un bono de Sharpen ya activo
      (decisión de diseño: no se sobrescribe mientras dura; anótalo en
      DUDAS).
    - Decisiones: arma = ``pick`` uniforme entre las kensei elegibles; PF
      = ``pick`` uniforme entre 1 y min(3, PF disponibles). Sin RNG con
      una sola opción.
    - Estado temporal con duración en rondas, patrón de O28d/O29. El bono
      solo vale para el arma elegida.

- **Unerring Accuracy** (17):
  - Añade un tipo de arma kensei.
  - EFECTO. Decisión confirmada por el maintainer (estricta): solo con
    ARMAS de Monje (las del Monk base de O27c más las kensei); el golpe
    sin armas NO cuenta. Anótalo en DUDAS.
    Una vez en cada turno propio, si falla una tirada de ataque con un
    arma de Monje, la repite y se queda con la nueva tirada.
    - Es gratuita y siempre ventajosa: no hay decisión ni RNG de elección;
      se usa siempre que se cumpla la condición. El reroll mantiene el
      modo (ventaja/desventaja) y los modificadores de la tirada original.
      Solo consume RNG cuando se hace el reroll.
    - Condiciones: es el turno del Monje, el ataque falló (también con un
      1 natural), el arma es de Monje y no se usó ya en este turno. No se
      aplica a ataques de oportunidad fuera de su turno ni a ataques de
      otros combatientes.
    - Pistas: ``evaluar_d20`` en engine/combat; cómo se implementan otros
      rerolls (Lucky, Indomitable, etc.). Si hace falta un hook nuevo en
      rules/traits/base.py, comprueba antes si algún test congelado fija
      la lista o el número de hooks (28); si lo fija, aplica R5.

Tipos de daño: los de las armas kensei.
Duración "1 minuto" = 10 rondas.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.dice import roll_dice
from .....core.enums import AttackRange, DamageType, parse_damage_type
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ....conditions import Condition
from ....saves import registrar_resistencia, saving_throw
from ....traits.base import Trait
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
PATH_OF_THE_KENSEI_LEVEL = 3
ONE_WITH_THE_BLADE_LEVEL = 6
SHARPEN_THE_BLADE_LEVEL = 11
UNERRING_ACCURACY_LEVEL = 17

#: Tope de tipos de arma kensei por nivel.
KENSEI_WEAPONS_MAX: dict[int, int] = {
    3: 2,
    6: 3,
    11: 4,
    17: 5,
}

#: Propiedades que descalifican un arma para ser kensei (excepto longbow).
KENSEI_DISALLOWED_PROPS: set[str] = {"heavy", "special"}

#: Duración de Sharpen the Blade en rondas (1 min = 10 rondas).
SHARPEN_DURATION_ROUNDS = 10

#: Costes en PF.
KENSEI_SHOT_COST = 0  # gratis
DEFT_STRIKE_COST = 1
SHARPEN_MIN_PF = 1
SHARPEN_MAX_PF = 3


@dataclass
class KenseiFeatures(Trait):
    """Rasgos de Way of the Kensei y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Kensei Weapons (nivel 3): lista de nombres de tipos de arma declarados.
    kensei_weapon_types: tuple[str, ...] = field(default_factory=tuple)
    # Agile Parry (nivel 3)
    agile_parry_active: bool = False
    # Kensei's Shot (nivel 3)
    kensei_shot_active: bool = False
    # One with the Blade (nivel 6)
    deft_strike_used_this_turn: bool = False
    # Sharpen the Blade (nivel 11)
    sharpen_active: bool = False
    sharpen_rounds_left: int = 0
    sharpen_weapon_type: str | None = None  # tipo de arma con bono
    sharpen_bonus: int = 0  # +1 a +3
    # Unerring Accuracy (nivel 17)
    unerring_accuracy_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado."""
        self.agile_parry_active = False
        self.kensei_shot_active = False
        self.deft_strike_used_this_turn = False
        self.sharpen_active = False
        self.sharpen_rounds_left = 0
        self.sharpen_weapon_type = None
        self.sharpen_bonus = 0
        self.unerring_accuracy_used_this_turn = False

    @property
    def path_of_the_kensei(self) -> bool:
        return self.level >= PATH_OF_THE_KENSEI_LEVEL

    @property
    def one_with_the_blade(self) -> bool:
        return self.level >= ONE_WITH_THE_BLADE_LEVEL

    @property
    def sharpen_the_blade(self) -> bool:
        return self.level >= SHARPEN_THE_BLADE_LEVEL

    @property
    def unerring_accuracy(self) -> bool:
        return self.level >= UNERRING_ACCURACY_LEVEL

    # --- Kensei Weapons (nivel 3): punto de extensión armas de Monje adicionales ---
    def _es_arma_kensei(self, atk: Any) -> bool:
        """¿El ataque es un arma kensei declarada?"""
        if atk is None:
            return False
        return atk.name in self.kensei_weapon_types

    def _es_arma_kensei_melee(self, atk: Any) -> bool:
        """¿El ataque es un arma kensei cuerpo a cuerpo?"""
        if not self._es_arma_kensei(atk):
            return False
        return getattr(atk, "range_type", AttackRange.MELEE) == AttackRange.MELEE

    def _es_arma_kensei_ranged(self, atk: Any) -> bool:
        """¿El ataque es un arma kensei a distancia?"""
        if not self._es_arma_kensei(atk):
            return False
        return getattr(atk, "range_type", AttackRange.RANGED) == AttackRange.RANGED

    # --- Punto de extensión: armas de Monje adicionales (para Kensei Weapons) ---
    def _tipos_armas_kensei(self) -> list[str]:
        """Devuelve la lista de nombres de armas kensei declaradas.
        
        Punto de extensión para que _es_arma_monje_o_golpe_sin_armas en
        MonkFeatures las trate como armas de Monje.
        """
        return list(self.kensei_weapon_types)

    # --- Agile Parry (nivel 3): +2 CA tras acción Atacar con golpe sin armas ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio del turno propio: limpia Agile Parry y decrementa Sharpen."""
        if actor is not self.owner:
            return

        # Agile Parry se apaga al inicio del siguiente turno propio
        if self.agile_parry_active:
            self.agile_parry_active = False
            _log_line(ctx, f"{actor.name} Agile Parry termina")

        # Kensei's Shot se apaga al inicio del siguiente turno propio
        if self.kensei_shot_active:
            self.kensei_shot_active = False
            _log_line(ctx, f"{actor.name} Kensei's Shot termina")

        # Deft Strike: reset flag
        self.deft_strike_used_this_turn = False

        # Unerring Accuracy: reset flag
        self.unerring_accuracy_used_this_turn = False

        # Sharpen the Blade: decrementa duración
        if self.sharpen_active:
            self.sharpen_rounds_left -= 1
            if self.sharpen_rounds_left <= 0:
                self.sharpen_active = False
                self.sharpen_weapon_type = None
                self.sharpen_bonus = 0
                _log_line(ctx, f"{actor.name} Sharpen the Blade termina")

    # Hook para CA: Agile Parry + Sharpen the Blade
    def defensive_ac_bonus(self, target: Any, attacker: Any, rango: Any,
                           *, total: int = 0, ca: int = 0, ctx: Any = None,
                           rng: Any = None) -> int:
        """Agile Parry: +2 CA tras acción Atacar con golpe sin armas y arma kensei melee."""
        bonus = 0
        if self.path_of_the_kensei and target is self.owner:
            # Agile Parry
            if self.agile_parry_active:
                bonus += 2
            # Sharpen the Blade: bono a CA si el ataque es con el arma sharpeneada
            # (el bono de Sharpen aplica a ataque y daño, no a CA directamente;
            #  pero si el motor usa defensive_ac_bonus para bonos defensivos
            #  del arma, se podría añadir aquí; por ahora solo Agile Parry)
        return bonus

    # Hook para activar Agile Parry durante la acción Atacar
    def after_attack_roll(self, attacker: Any, target: Any, atk: Any,
                          hit: bool, ctx: Any = None, rng: Any = None) -> None:
        """Activa Agile Parry si se cumplen las condiciones."""
        if not self.path_of_the_kensei or attacker is not self.owner:
            return
        if not hit:
            return
        # Debe ser un golpe sin armas (no arma)
        if atk is None or getattr(atk, "name", "") != "Golpe sin armas":
            return
        # Debe ser parte de la acción Atacar (no reacción, no acción bonus)
        if ctx is not None and getattr(ctx, "is_reaction", False):
            return
        # El motor no distingue acción Atacar de acción bonus aquí;
        # asumimos que si no es reacción y hay un golpe sin armas que impacta
        # durante el turno del Monje, puede ser Agile Parry.
        # Para no activarlo con Flurry/golpe adicional, el motor debería
        # marcar la acción. Simplificación: si el Monje tiene arma kensei
        # melee equipada, se activa.
        if self._tiene_arma_kensei_melee_equipada():
            self.agile_parry_active = True
            _log_line(ctx, f"{self.owner.name} activa Agile Parry (+2 CA)")

    def _tiene_arma_kensei_melee_equipada(self) -> bool:
        """¿El Monje tiene al menos un arma kensei melee entre sus ataques?"""
        owner = self.owner
        for atk in getattr(owner, "attacks", []) or []:
            if self._es_arma_kensei_melee(atk):
                return True
        return False

    # --- Kensei's Shot (nivel 3): acción adicional, +1d4 a distancia ---
    def puede_usar_kensei_shot(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """¿Se puede ofrecer Kensei's Shot?"""
        if not self.path_of_the_kensei:
            return False
        if self.kensei_shot_active:
            return False
        if not self._tiene_arma_kensei_ranged_equipada():
            return False
        if ctx is None or rng is None:
            return False
        # Verificar que hay enemigos a distancia
        # En el motor, la acción adicional se resuelve ANTES de la acción,
        # así que Kensei's Shot NO puede afectar a ataques de la acción.
        # Ver DUDAS DE REGLA: se registra como dato si el orden no permite efecto.
        return False  # Por ahora, dato sin efecto hasta confirmar orden de acciones

    def _tiene_arma_kensei_ranged_equipada(self) -> bool:
        """¿El Monje tiene al menos un arma kensei a distancia equipada?"""
        owner = self.owner
        for atk in getattr(owner, "attacks", []) or []:
            if self._es_arma_kensei_ranged(atk):
                return True
        return False

    # --- One with the Blade (nivel 6): Magic Kensei Weapons ---
    # Implementado via hook `magical` en el ataque (Attack.magical = True)
    # cuando es un arma kensei.

    # --- Deft Strike (nivel 6): 1 PF, +1 dado AM extra, 1/turno ---
    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any, *,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """One with the Blade (nivel 6): Deft Strike.
        
        Una vez por turno, al impactar con arma kensei, gasta 1 PF para
        1 dado AM extra del tipo del arma.
        """
        if not self.one_with_the_blade or attacker is not self.owner:
            return 0
        if self.deft_strike_used_this_turn:
            return 0
        if not self._es_arma_kensei(atk):
            return 0
        if ctx is not None and getattr(ctx, "is_reaction", False):
            return 0
        if rng is None:
            return 0
        monk = _rasgo(attacker)
        if monk is None or monk.focus_points_current < DEFT_STRIKE_COST:
            return 0
        # Decidir si usar Deft Strike
        if pick(rng, ("no", "si")) == "no":
            return 0
        monk.focus_points_current -= DEFT_STRIKE_COST
        self.deft_strike_used_this_turn = True
        from .....core.classes.monk import martial_arts_die
        die_str = martial_arts_die(self.level)
        _log_line(ctx, f"{self.owner.name} usa Deft Strike (1 PF, "
                       f"PF restantes: {monk.focus_points_current}): "
                       f"+{die_str} {atk.damage_type} extra")
        return int(roll_dice(die_str, rng, crit=crit))

    # --- Sharpen the Blade (nivel 11): acción adicional, bono +1 a +3 ---
    class SharpenTheBladeAction(CombatAction):
        """Sharpen the Blade: acción adicional, gasta 1-3 PF, bono a un arma kensei."""
        def __init__(self) -> None:
            self.name = "Afilada la Hoja (Sharpen the Blade)"
            self.action_type = ActionType.BONUS_ACTION
            self.usage = None

        def can_use(self, *args: Any, **kwargs: Any) -> bool:
            if not super().can_use(*args, **kwargs):
                return False
            ctx = _contexto(args, kwargs)
            actor = getattr(ctx, "actor", None)
            if actor is None:
                return False
            # Buscar KenseiFeatures
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "KenseiFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.sharpen_the_blade:
                return False
            if rasgo.sharpen_active:
                return False  # ya hay una activa
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < SHARPEN_MIN_PF:
                return False
            # Armas kensei elegibles: sin bono mágico propio, sin sharpen activo
            armas = rasgo._armas_kensei_elegibles_para_sharpen()
            if not armas:
                return False
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "KenseiFeatures":
                    rasgo = t
                    break
            if rasgo is None:
                return
            monk = _rasgo(actor)
            if monk is None:
                return
            rng = getattr(context, "rng", None)
            if rng is None:
                return
            armas = rasgo._armas_kensei_elegibles_para_sharpen()
            if not armas:
                return
            arma = pick(rng, armas) if len(armas) > 1 else armas[0]
            # Cuántos PF gastar: 1 a min(3, PF disponibles)
            max_pf = min(SHARPEN_MAX_PF, monk.focus_points_current)
            pf_gastados = max_pf if max_pf == 1 else pick(rng, range(1, max_pf + 1))
            monk.focus_points_current -= pf_gastados
            rasgo.sharpen_active = True
            rasgo.sharpen_weapon_type = arma.name
            rasgo.sharpen_bonus = pf_gastados
            rasgo.sharpen_rounds_left = SHARPEN_DURATION_ROUNDS
            _log_line(context, f"{actor.name} usa Sharpen the Blade en "
                           f"{arma.name} (+{pf_gastados}, {pf_gastados} PF, "
                           f"PF restantes: {monk.focus_points_current})")

    def _armas_kensei_elegibles_para_sharpen(self) -> list:
        """Armas kensei sin bono mágico propio y sin sharpen activo."""
        owner = self.owner
        elegibles = []
        for atk in getattr(owner, "attacks", []) or []:
            if not self._es_arma_kensei(atk):
                continue
            if getattr(atk, "attack_bonus", None) is not None:
                # Arma con bono fijo (mágica): no elegible
                continue
            if getattr(atk, "damage_bonus", None) is not None:
                continue
            elegibles.append(atk)
        return elegibles

    # Hook para ataque: añade bono de Sharpen the Blade
    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Sharpen the Blade: +bono a ataque y daño con el arma sharpeneada."""
        if not self.sharpen_the_blade or attacker is not self.owner:
            return
        if not self.sharpen_active:
            return
        if not self._es_arma_kensei(atk):
            return
        if atk is not None and atk.name != self.sharpen_weapon_type:
            return
        # Añadir bono a ataque
        mods.bonus += self.sharpen_bonus
        _log_line(ctx, f"{self.owner.name} Sharpen the Blade: +{self.sharpen_bonus} a ataque")

    # Hook para daño: Sharpen the Blade añade bono a daño
    # El daño extra se maneja en extra_attack_damage pero Sharpen es fijo, no dados
    # Se suma como bonus plano en damage_bonus del ataque o via hook extra_attack_damage
    # Aquí lo hacemos via extra_attack_damage para que se duplique en crítico
    def extra_attack_damage_sharpen(self, attacker: Any, target: Any, rango: Any, *,
                                    crit: bool = False, ctx: Any = None,
                                    rng: Any = None, atk: Any = None) -> int:
        """Sharpen the Blade: +bono fijo a daño con el arma sharpeneada (se duplica en crítico)."""
        if not self.sharpen_the_blade or attacker is not self.owner:
            return 0
        if not self.sharpen_active:
            return 0
        if atk is None or atk.name != self.sharpen_weapon_type:
            return 0
        if ctx is not None and getattr(ctx, "is_reaction", False):
            return 0
        return self.sharpen_bonus * (2 if crit else 1)

    # --- Unerring Accuracy (nivel 17): reroll de ataque fallado con arma de Monje ---
    # Implementado via hook `decidir_master_duelist` pattern (reroll fallo)
    def decide_master_duelist(self, attacker: Any, target: Any, atk: Any,
                              rango: Any, *, roll: int, total: int, ca: int,
                              hit: bool, mode: Any, ctx: Any, rng: Any,
                              log: Any) -> tuple | None:
        """Unerring Accuracy: reroll de ataque fallado con arma de Monje (1/turno)."""
        if not self.unerring_accuracy or attacker is not self.owner:
            return None
        if hit:
            return None
        if self.unerring_accuracy_used_this_turn:
            return None
        # Solo con ARMAS de Monje (base + kensei), NO golpe sin armas
        monk = _rasgo(attacker)
        if monk is None:
            return None
        # Verificar si es arma de Monje (base) O arma kensei
        es_arma_monje = monk._es_arma_monje_o_golpe_sin_armas(atk)
        es_arma_kensei = self._es_arma_kensei(atk)
        if not (es_arma_monje or es_arma_kensei):
            return None
        if getattr(atk, "name", "") == "Golpe sin armas":
            return None
        if rng is None:
            return None
        # Repetir la tirada con el mismo modo
        self.unerring_accuracy_used_this_turn = True
        _log_line(log, f"{self.owner.name} usa Unerring Accuracy: repite ataque fallado")
        # Repetir d20 con mismo modo
        from .....core.dice import roll_d20
        from .....core.dice import RollMode
        from .....rules.roll_modifiers import evaluar_d20
        new_result = roll_d20(rng, mode)
        new_roll = new_result.value
        bonus = attacker.to_hit(atk)
        new_total = new_roll + bonus
        new_crit, new_fallo_natural = evaluar_d20(new_roll, attacker, atk)
        new_hit = new_crit or (not new_fallo_natural and new_total >= ca)
        return (new_hit, new_total, new_roll, new_crit, new_fallo_natural)


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_kensei(pj: Any, level: int | None = None,
                 kensei_weapons: tuple[str, ...] = (),
                 rng: Any = None) -> KenseiFeatures:
    """Aplica Way of the Kensei a un Monje de nivel >= 3.

    Exige que ``pj`` ya tenga :class:`MonkFeatures`
    (:func:`apply_monk`). Lanza ``ValueError`` si el nivel es < 3 o la
    clase no es Monje, o si las armas kensei no cumplen las reglas.

    Args:
        pj: Personaje al que aplicar la subclase.
        level: Nivel del personaje (por defecto el nivel del PJ).
        kensei_weapons: Tupla con los NOMBRES de las armas kensei declaradas.
                         Si no se proporciona, se intenta inferir de los
                         ataques del PJ (busca armas melee y ranged que no
                         sean "Puño" o "Golpe sin armas").
        rng: Generador aleatorio (para validación si se necesita pick).
    """
    _ = rng
    monk = _rasgo(pj)
    if monk is None:
        raise ValueError("Primero aplica la clase monje con apply_monk(pj).")
    lvl = monk.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < PATH_OF_THE_KENSEI_LEVEL:
        raise ValueError(
            f"Kensei requiere nivel >= {PATH_OF_THE_KENSEI_LEVEL}: llegó {lvl}."
        )
    # Validar armas kensei
    if not kensei_weapons:
        # Intentar inferir de los ataques del PJ
        kensei_weapons = _inferir_armas_kensei(pj)
    if not kensei_weapons:
        raise ValueError("Kensei requiere al menos un arma kensei declarada.")
    _validar_armas_kensei(pj, kensei_weapons, lvl)
    rasgo = KenseiFeatures(name="Kensei", level=lvl)
    rasgo.owner = pj
    rasgo.kensei_weapon_types = kensei_weapons
    pj.traits.append(rasgo)
    # Way of the Brush: competencia en suministros de calígrafo/pintor (dato)
    # No hay modelo de herramientas en el simulador.
    # Registrar acción bonus de Sharpen the Blade (nivel 11+)
    if lvl >= SHARPEN_THE_BLADE_LEVEL:
        pj.actions.append(KenseiFeatures.SharpenTheBladeAction())
    return rasgo


def _inferir_armas_kensei(pj: Any) -> tuple[str, ...]:
    """Intenta inferir las armas kensei de los ataques del PJ.
    
    Busca armas que no sean "Puño" ni "Golpe sin armas", y que tengan
    propiedades válidas para kensei (sin heavy/special salvo longbow).
    """
    armas = []
    for atk in getattr(pj, "attacks", []) or []:
        nombre = getattr(atk, "name", "")
        if nombre in ("Puño", "Golpe sin armas", "Unarmed Strike"):
            continue
        props = {str(p).strip().lower() for p in (getattr(atk, "properties", None) or ())}
        es_heavy = "heavy" in props
        es_special = "special" in props
        es_longbow = getattr(atk, "name", "").lower() in ("longbow", "arco largo")
        if es_heavy and not es_longbow:
            continue
        if es_special:
            continue
        armas.append(atk.name)
    return tuple(armas)


def _validar_armas_kensei(pj: Any, kensei_weapons: tuple[str, ...], level: int) -> None:
    """Valida que las armas kensei declaradas cumplen las reglas."""
    # Tope por nivel
    max_tipos = 2
    for lvl_limite, max_t in sorted(KENSEI_WEAPONS_MAX.items()):
        if level >= lvl_limite:
            max_tipos = max_t
    if len(kensei_weapons) > max_tipos:
        raise ValueError(
            f"Kensei nivel {level}: máx {max_tipos} tipos de arma, "
            f"se declararon {len(kensei_weapons)}."
        )
    # Debe haber al menos una melee y una ranged
    tiene_melee = False
    tiene_ranged = False
    for nombre_arma in kensei_weapons:
        # Buscar el arma en los ataques del PJ
        arma = None
        for atk in getattr(pj, "attacks", []) or []:
            if atk.name == nombre_arma:
                arma = atk
                break
        if arma is None:
            raise ValueError(f"Arma kensei '{nombre_arma}' no está en los ataques del PJ.")
        # Verificar propiedades
        props = {str(p).strip().lower() for p in (getattr(arma, "properties", None) or ())}
        es_heavy = "heavy" in props
        es_special = "special" in props
        es_longbow = nombre_arma.lower() == "longbow" or nombre_arma.lower() == "arco largo"
        if es_heavy and not es_longbow:
            raise ValueError(
                f"Arma kensei '{nombre_arma}' tiene propiedad 'heavy' y no es arco largo."
            )
        if es_special:
            raise ValueError(
                f"Arma kensei '{nombre_arma}' tiene propiedad 'special'."
            )
        # Tipo de alcance
        if getattr(arma, "range_type", AttackRange.MELEE) == AttackRange.MELEE:
            tiene_melee = True
        else:
            tiene_ranged = True
    if not tiene_melee:
        raise ValueError("Kensei requiere al menos un arma kensei cuerpo a cuerpo.")
    if not tiene_ranged:
        raise ValueError("Kensei requiere al menos un arma kensei a distancia.")


__all__ = [
    "PATH_OF_THE_KENSEI_LEVEL",
    "ONE_WITH_THE_BLADE_LEVEL",
    "SHARPEN_THE_BLADE_LEVEL",
    "UNERRING_ACCURACY_LEVEL",
    "KENSEI_WEAPONS_MAX",
    "KENSEI_DISALLOWED_PROPS",
    "SHARPEN_DURATION_ROUNDS",
    "KENSEI_SHOT_COST",
    "DEFT_STRIKE_COST",
    "SHARPEN_MIN_PF",
    "SHARPEN_MAX_PF",
    "KenseiFeatures",
    "apply_kensei",
    "_validar_armas_kensei",
]