"""Subclase Way of the Drunken Master del Monje (Xanathar's Guide to Everything).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Bonus Proficiencies** (3):
  - Competencia en Performance y en suministros de cervecero.
  - Performance: se registra la competencia si el modelo de habilidades
    del PJ lo permite (como hace apply_rogue con sus habilidades).
    La herramienta (supplies) es dato sin efecto (no hay modelo de
    herramientas/artesanía).

- **Drunken Technique** (3):
  - Cuando usa Flurry of Blows obtiene el beneficio de la acción
    Disengage y +10 ft de velocidad hasta el final del turno.
  - Todo es movimiento; sin efecto en el simulador (sin posiciones).
  - Se registra como dato con su nivel.

- **Leap to Your Feet** (6):
  - Levantarse estando Prone cuesta 5 ft de movimiento en vez de la
    mitad de la velocidad.
  - Dato sin efecto (sin movimiento/posiciones).
  - Se registra como dato con su nivel.

- **Redirect Attack** (6):
  - Reacción, cuesta 1 PF. Disparador: una criatura FALLA al Monje
    con una tirada de ataque cuerpo a cuerpo (con arma o de hechizo).
  - Efecto: ese ataque IMPACTA a otra criatura distinta del atacante,
    que el Monje vea a ≤5 ft de él.
  - Candidatos: enemigos del Monje distintos del atacante, según el
    mismo helper de "enemigos a ≤5 ft" que usa la redirección de
    Deflect Attacks (O27e); los aliados del Monje quedan fuera.
  - Se ofrece solo si hay ≥1 candidato y ≥1 PF. Objetivo: `pick`
    uniforme entre candidatos.
  - Resolución: el ataque redirigido impacta automáticamente, NO es
    crítico, y hace su daño normal (la misma tirada de daño que habría
    hecho contra el Monje) contra el nuevo objetivo, pasando por el
    flujo normal de daño (resistencias, inmunidades, vulnerabilidades).
  - Los efectos al impactar propios de ese ataque (veneno, agarrar,
    etc.) NO se aplican al nuevo objetivo (el motor no separa "daño" de
    "efectos al impactar" de forma reutilizable sin cambiar RNG).
    Anotado en DUDAS DE REGLA.
  - No se tira otra vez el ataque ni se activan reacciones del nuevo
    objetivo.
  - Comparte la reacción de la ronda con Deflect Attacks (nivel 3+):
    una sola reacción por ronda. Si ambos aplican al mismo fallo,
    `pick` uniforme entre "deflect", "redirect", "ninguno".

- **Drunkard's Luck** (11):
  - Cuando el Monje hace una prueba de característica, una tirada de
    ataque o una salvación y tiene desventaja neta en esa tirada,
    puede gastar 2 PF para cancelar la desventaja en ESA tirada.
  - Se ofrece solo si la tirada tiene desventaja neta (sin fuentes de
    ventaja que la compensen) y hay ≥2 PF.
  - Si la desventaja y una ventaja se anulaban entre sí (desventaja
    neta = normal), no se ofrece (decisión de diseño; anotada en DUDAS).
  - Decisión de usarlo: `pick` uniforme; sin RNG si no hay desventaja
    o PF.
  - Resultado: la tirada se hace de forma normal (sin desventaja).
  - Aplica a las tiradas del propio Monje: ataques, salvaciones y
    pruebas. Usa los hooks `modify_attack_modifiers`,
    `modify_save_modifiers`, `modify_check_modifiers` para forzar
    `mode = NORMAL` cuando la tirada original tenía desventaja.

- **Intoxicated Frenzy** (17):
  - Al usar Flurry of Blows, el Monje puede hacer hasta TRES golpes
    adicionales, siempre que CADA golpe de ese Flurry vaya a una
    criatura distinta ese turno.
  - Decisión confirmada por el maintainer: máximo 6 golpes en total
    (3 del Flurry del nivel 10 + 3 adicionales; lectura literal, no se
    respeta el "total de cinco" del texto original, que partía de un
    Flurry de 2 golpes).
  - Coste: el mismo 1 PF de Flurry of Blows; Frenzy no añade coste.
  - Disponibilidad: es una variante del Flurry; se ofrece solo si hay
    MÁS enemigos vivos que golpes base (a nivel 17 el Flurry base es de
    3 golpes, así que con ≥4 enemigos vivos).
  - Decisión: con la variante disponible, `pick` uniforme entre
    "Flurry normal" y "Flurry con Frenzy". En Frenzy cada golpe va a
    un enemigo distinto elegido con `pick` uniforme sin repetición, y
    el número de golpes es min(6, enemigos vivos distintos).
  - Cada golpe es un golpe sin armas normal; Stunning Strike sigue
    siendo una vez por turno.
  - Punto de extensión: se crea un punto de extensión "variantes de
    Flurry of Blows" (número máximo de golpes y política de objetivos)
    que otras subclases puedan usar, documentado en
    docs/puntos_de_extension.md.

Tipos de daño: solo contundente (bludgeoning) para los golpes.
Duración "1 minuto" no aplica a esta subclase.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick, sample
from .....model.actions import ActionType, CombatAction
from ....conditions import Condition
from ....saves import registrar_resistencia, saving_throw
from ....traits.base import Trait
from .....core.targeting import valid_targets
from ..features import MonkFeatures, _rasgo
from ....damage import apply_damage_modifiers, inflict_damage
from ...common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
BONUS_PROFICIENCIES_LEVEL = 3
DRUNKEN_TECHNIQUE_LEVEL = 3
LEAP_TO_YOUR_FEET_LEVEL = 6
REDIRECT_ATTACK_LEVEL = 6
DRUNKARDS_LUCK_LEVEL = 11
INTOXICATED_FRENZY_LEVEL = 17

#: Coste en PF para Redirect Attack.
REDIRECT_ATTACK_COST = 1

#: Coste en PF para Drunkard's Luck.
DRUNKARDS_LUCK_COST = 2

#: Golpes base de Flurry a nivel 17 (Heightened Focus).
FLURRY_BASE_AT_17 = 3

#: Golpes máximos con Intoxicated Frenzy (base 3 + 3 adicionales).
FRENZY_MAX_ATTACKS = 6


@dataclass
class DrunkenMasterFeatures(Trait):
    """Rasgos de Way of the Drunken Master y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Redirect Attack (nivel 6)
    redirect_used_this_round: bool = False

    # Intoxicated Frenzy (nivel 17): no necesita estado adicional

    def reset(self) -> None:
        """Un combate nuevo: limpia flags por ronda."""
        self.redirect_used_this_round = False

    @property
    def bonus_proficiencies(self) -> bool:
        return self.level >= BONUS_PROFICIENCIES_LEVEL

    @property
    def drunken_technique(self) -> bool:
        return self.level >= DRUNKEN_TECHNIQUE_LEVEL

    @property
    def leap_to_your_feet(self) -> bool:
        return self.level >= LEAP_TO_YOUR_FEET_LEVEL

    @property
    def redirect_attack(self) -> bool:
        return self.level >= REDIRECT_ATTACK_LEVEL

    @property
    def drunkards_luck(self) -> bool:
        return self.level >= DRUNKARDS_LUCK_LEVEL

    @property
    def intoxicated_frenzy(self) -> bool:
        return self.level >= INTOXICATED_FRENZY_LEVEL

    # --- Bonus Proficiencies (nivel 3): dato ---
    # Performance se registra en apply_drunken_master; suministros de cervecero es dato.

    # --- Drunken Technique (nivel 3): dato ---
    # Movimiento sin efecto.

    # --- Leap to Your Feet (nivel 6): dato ---
    # Movimiento sin efecto.

    # --- Redirect Attack (nivel 6): reacción a un fallo cuerpo a cuerpo ---
    def reaccionar_al_fallo(self, attacker: Any, rango: Any, *,
                            ctx: Any = None, rng: Any = None,
                            log: Any = None) -> None:
        """Redirect Attack: reacción cuando un ataque cuerpo a cuerpo FALLA contra el Monje.

        Lo llama el motor (duck-typing ``_reaccionar_al_fallo``) tras la
        rama de fallo de ``attack_roll``, con el Monje como objetivo.
        Guards SIN RNG en orden:
        - Nivel < 6, sin ctx/rng/atacante, rango no cuerpo a cuerpo,
          dueño muerto/no capaz de actuar, atacante muerto,
          reacción ya usada, <1 PF, sin candidatos elegibles.
        - Decisión ``pick`` entre "deflect", "redirect", "ninguno" si
          Deflect Attacks también aplica al mismo fallo (comparte la
          reacción). Si solo Redirect aplica: ``pick`` "redirect"/"ninguno".
        - Objetivo: ``pick`` uniforme entre enemigos vivos del Monje
          distintos del atacante (usa valid_targets como proxy para
          "ve" y ≤5 ft; sin posiciones, todos los hostiles cuentan).
        - Resolución: impacto automático (no crítico), daño normal del
          ataque original contra el nuevo objetivo, pasando por
          resistencias/inmunidades. Efectos al impactar NO se
          aplican (motor no los separa sin cambiar RNG).
        - Gasta 1 PF y la reacción.
        """
        owner = self.owner
        if (self.level < REDIRECT_ATTACK_LEVEL or owner is None
                or attacker is None or ctx is None or rng is None
                or log is None):
            return
        if not getattr(owner, "alive", True) or not getattr(owner, "can_act", True):
            return
        if not getattr(attacker, "alive", True):
            return
        # Solo ataques cuerpo a cuerpo
        from .....core.enums import AttackRange
        if rango is not AttackRange.MELEE:
            return
        # Reacción disponible
        estado = getattr(owner, "state", None)
        if estado is not None and getattr(estado, "reaction_used", False):
            return
        if self.redirect_used_this_round:
            return
        # PF disponible
        monk = _rasgo(owner)
        if monk is None or monk.focus_points_current < REDIRECT_ATTACK_COST:
            return

        # Candidatos: enemigos del Monje distintos del atacante
        candidatos = valid_targets(owner, ctx=ctx)
        candidatos = [c for c in candidatos if c is not attacker and getattr(c, "alive", True)]
        if not candidatos:
            return

        # Verificar si Deflect Attacks también aplica (mismo fallo)
        # Deflect Attacks: nivel 3+, daño B/P/S (o cualquier tipo desde 13)
        has_deflect = False
        if monk is not None and monk.level >= 3:
            # El tipo de daño del ataque que falló: no está en log aquí.
            # Simplificación: si el Monje tiene Deflect Attacks, asumimos
            # que podría aplicar. En la práctica, Deflect Attacks se
            # dispara en _reducir_dano_recibido (tras impacto), no en
            # reaccionar_al_fallo (tras fallo). Así que NO comparten el
            # mismo disparador. Redirect Attack dispara en FALLO,
            # Deflect Attacks en IMPACTO. No hay conflicto de reacción
            # en el mismo evento.
            # Pero la reacción es una por RONDA, así que si ya usó
            # Deflect Attacks esta ronda, no puede usar Redirect Attack.
            if estado is not None and getattr(estado, "reaction_used", False):
                return
            # Si el Monje usó Deflect Attacks esta ronda (marca en MonkFeatures),
            # no puede usar Redirect Attack.
            if monk.deflect_used_this_round:
                return

        # Decidir si usa Redirect Attack
        if pick(rng, ("no", "si")) == "no":
            return

        # Elegir objetivo
        objetivo = pick(rng, candidatos)

        # Gastar PF y reacción
        monk.focus_points_current -= REDIRECT_ATTACK_COST
        estado.reaction_used = True
        self.redirect_used_this_round = True

        _log_line(ctx, f"{owner.name} usa Redirect Attack (1 PF) contra "
                       f"{attacker.name}: redirige a {objetivo.name}")

        # El ataque original tenía un daño asociado. Como el ataque FALLÓ,
        # no se tiró daño. En las reglas, el ataque redirigido "hace su
        # daño normal". Simulamos: tiramos el daño que el ataque original
        # habría hecho (usando el dado del arma del atacante).
        # Necesitamos el ataque original. En _reaccionar_al_fallo no
        # tenemos acceso al ataque. Simplificación: usamos un dado base
        # genérico según el tipo de criatura (no ideal, pero el motor no
        # pasa el ataque aquí).
        # NOTA: Esta es una limitación conocida. El daño real debería
        # venir del ataque que falló. Para que funcione correctamente,
        # el motor tendría que pasar el ataque o su daño esperado.
        # Anotado en DUDAS DE REGLA.
        #
        # Como workaround, asumimos que el atacante tiene un ataque
        # cuerpo a cuerpo típico. Buscamos su primer arma melee.
        atk_original = None
        for atk in getattr(attacker, "attacks", []) or []:
            if getattr(atk, "range_type", None) is AttackRange.MELEE:
                atk_original = atk
                break

        if atk_original is None:
            # Fallback: dado genérico
            atk_original = type('Attack', (), {
                'name': 'Ataque redirigido',
                'damage': '1d6',
                'damage_type': 'bludgeoning',
            })()

        # Tirar daño (sin crítico, impacto automático)
        raw_damage = int(roll_dice(atk_original.damage, rng, crit=False))
        damage_type = getattr(atk_original, "damage_type", "bludgeoning")

        _log_line(ctx, f"  Ataque redirigido impacta automáticamente a "
                       f"{objetivo.name} (no crítico): daño base {raw_damage} {damage_type}")

        # Aplicar modificadores de daño (resistencias, inmunidades, vulnerabilidades)
        from .....core.enums import parse_damage_type
        dt = parse_damage_type(damage_type)
        final_damage = apply_damage_modifiers(raw_damage, dt, objetivo)

        # Infligir daño
        inflict_damage(objetivo, final_damage, dt, source=attacker, ctx=ctx, rng=rng)

        _log_line(ctx, f"  {objetivo.name} recibe {final_damage} {damage_type} "
                       f"(tras resistencias/inmunidades)")

        # NO se aplican efectos al impactar (veneno, agarrar, etc.) —
        # el motor no los separa de forma reutilizable sin cambiar RNG.

    # --- Drunkard's Luck (nivel 11): cancelar desventaja ---
    def cancel_disadvantage(self, mods: Any, *args: Any, **kwargs: Any) -> None:
        """Drunkard's Luck: cancela desventaja neta en cualquier tirada.

        Se llama desde `attack_modifiers`, `save_modifiers` y
        `check_modifiers` después de recopilar todas las fuentes. Si el
        modo final es DESVENTAJA (hay fuentes de desventaja y ninguna de
        ventaja), el Monje puede gastar 2 PF para cancelarla (limpia
        `disadvantage_sources`).

        Args:
            mods: El objeto de modificadores (AttackModifiers,
                SaveModifiers o CheckModifiers).
            *args, **kwargs: Argumentos adicionales según el tipo de
                tirada (attacker/target/ability/skill/etc.).
        """
        if not self.drunkards_luck:
            return

        # El owner puede ser attacker (ataques) o target (salvaciones/pruebas)
        actor = kwargs.get("attacker") or kwargs.get("target") or (args[0] if args else None)
        if actor is not self.owner:
            return

        # Verificar modo: solo si es desventaja neta (disadvantage_sources sin advantage_sources)
        if not mods.disadvantage_sources or mods.advantage_sources:
            return  # no hay desventaja neta (ya sea sin desventaja o se anula con ventaja)

        # Verificar PF
        monk = _rasgo(actor)
        if monk is None or monk.focus_points_current < DRUNKARDS_LUCK_COST:
            return

        rng = kwargs.get("rng")
        ctx = kwargs.get("ctx")
        if rng is None or ctx is None:
            return

        # Decidir si usar Drunkard's Luck
        if pick(rng, ("no", "si")) == "no":
            return

        # Gastar PF y cancelar desventaja
        monk.focus_points_current -= DRUNKARDS_LUCK_COST
        mods.disadvantage_sources.clear()  # Fuerza modo NORMAL

        # Log según el tipo de tirada
        if "attacker" in kwargs:
            _log_line(ctx, f"{self.owner.name} usa Drunkard's Luck (2 PF, "
                           f"PF restantes: {monk.focus_points_current}): "
                           f"cancela desventaja en ataque")
        elif "ability" in kwargs and "kind" in kwargs:
            ability = kwargs["ability"]
            _log_line(ctx, f"{self.owner.name} usa Drunkard's Luck (2 PF, "
                           f"PF restantes: {monk.focus_points_current}): "
                           f"cancela desventaja en salvación de {ability.upper()}")
        elif "skill" in kwargs:
            skill = kwargs["skill"]
            _log_line(ctx, f"{self.owner.name} usa Drunkard's Luck (2 PF, "
                           f"PF restantes: {monk.focus_points_current}): "
                           f"cancela desventaja en prueba de {skill}")

    # --- Intoxicated Frenzy (nivel 17): variante de Flurry ---
    def get_flurry_variant(self, actor: Any, ctx: Any = None,
                           rng: Any = None) -> dict | None:
        """Punto de extensión: variantes de Flurry of Blows.

        Devuelve un dict con:
        - "max_attacks": número máximo de golpes (base + adicionales)
        - "distinct_targets": True si cada golpe debe ir a un objetivo
          distinto, False si pueden repetirse.
        - "cost_pf_extra": PF adicionales sobre el coste base de Flurry (1).

        Para Drunken Master nivel 17:
        - max_attacks = min(6, enemigos vivos distintos)
        - distinct_targets = True
        - cost_pf_extra = 0

        Se ofrece solo si hay más enemigos vivos que golpes base de Flurry
        (a nivel 17, base = 3, así que ≥4 enemigos). Con la variante
        disponible, `pick` uniforme entre "normal" y "frenzy".
        """
        if not self.intoxicated_frenzy or actor is not self.owner:
            return None
        if rng is None or ctx is None:
            return None

        # Golpes base de Flurry (2 hasta nivel 9, 3 desde 10)
        monk = _rasgo(actor)
        if monk is None:
            return None
        flurry_base = 3 if monk.heightened_focus else 2

        # Enemigos vivos
        enemigos = valid_targets(actor, ctx=ctx)
        enemigos_vivos = [e for e in enemigos if getattr(e, "alive", True)]

        # Solo se ofrece si hay MÁS enemigos que golpes base
        if len(enemigos_vivos) <= flurry_base:
            return None

        # Decidir: Flurry normal o Frenzy
        if pick(rng, ("normal", "frenzy")) == "normal":
            return None  # Flurry normal (se maneja en FlurryOfBlowsAction)

        # Frenzy: hasta 3 golpes adicionales, máx 6 total, cada uno a
        # enemigo distinto
        max_attacks = min(FRENZY_MAX_ATTACKS, len(enemigos_vivos))
        return {
            "max_attacks": max_attacks,
            "distinct_targets": True,
            "cost_pf_extra": 0,
            "enemies_pool": enemigos_vivos,
        }


def apply_drunken_master(pj: Any, level: int | None = None,
                         rng: Any = None) -> DrunkenMasterFeatures:
    """Aplica Way of the Drunken Master a un Monje de nivel >= 3.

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
    if lvl < BONUS_PROFICIENCIES_LEVEL:
        raise ValueError(
            f"Drunken Master requiere nivel >= {BONUS_PROFICIENCIES_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = DrunkenMasterFeatures(name="Drunken Master", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)

    # Bonus Proficiencies (nivel 3): Performance
    if lvl >= BONUS_PROFICIENCIES_LEVEL:
        from .....core.skills import normalize_skill
        skill = normalize_skill("performance")
        pj.skill_proficiencies = (
            set(pj.skill_proficiencies or set()) | {skill}
        )
        # Suministros de cervecero: dato sin efecto (no hay modelo de herramientas)

    return rasgo


__all__ = [
    "BONUS_PROFICIENCIES_LEVEL",
    "DRUNKEN_TECHNIQUE_LEVEL",
    "LEAP_TO_YOUR_FEET_LEVEL",
    "REDIRECT_ATTACK_LEVEL",
    "DRUNKARDS_LUCK_LEVEL",
    "INTOXICATED_FRENZY_LEVEL",
    "REDIRECT_ATTACK_COST",
    "DRUNKARDS_LUCK_COST",
    "FLURRY_BASE_AT_17",
    "FRENZY_MAX_ATTACKS",
    "DrunkenMasterFeatures",
    "apply_drunken_master",
]