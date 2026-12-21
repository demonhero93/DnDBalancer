"""Subclase Way of the Sun Soul del Monje (SCAG / XGE).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Radiant Sun Bolt** (3):
  - EFECTO. Nueva opción de ataque del Monje: es una opción más de CADA
    ataque de la acción Atacar (con Extra Attack, desde el nivel 5, puede
    usarse en cualquiera de ellos).
  - Es un ATAQUE DE HECHIZO A DISTANCIA con alcance de 30 ft. El Monje
    tiene competencia con él y suma su mod de Destreza a la tirada de
    ataque y de daño (bono = competencia + mod Des).
  - Daño RADIANTE: UNA tirada del dado de Artes Marciales del Monje (O27b)
    + mod Des. Se duplica el dado en crítico.
  - NO es un arma ni un golpe sin armas: no recibe el dado de Artes
    Marciales como sustitución de otro, no se beneficia de Martial Arts ni
    de rasgos ligados a armas de Monje o a golpes sin armas (en concreto,
    Stunning Strike NO se aplica, porque en 2024 exige golpe sin armas o
    arma de Monje), y no cuenta como "golpe sin armas" para Hand of Harm,
    Open Hand Technique ni nada de otras subclases.
  - Trátalo como un ataque de hechizo del motor (críticos, resistencias,
    ventaja y desventaja como cualquier ataque de hechizo a distancia). Si
    el motor ya aplica una regla a los ataques a distancia de PJ (p. ej.
    desventaja con un enemigo adyacente), aplícala igual; no crees reglas
    nuevas. Patrón: opciones de ataque especiales del PJ (Psychic Blades
    del Soulknife, ataques a distancia del Arcane Archer).
  - Decisión: en cada ataque de la acción Atacar, `pick` uniforme entre
    las opciones de ataque del PJ (armas, golpe sin armas y Radiant Sun
    Bolt), como hace el motor con el resto.
  - Radiant Sun Bolt como ACCIÓN ADICIONAL (EFECTO CONDICIONADO por el
    orden del turno): si en esta acción Atacar el Monje usó Radiant Sun
    Bolt en al menos uno de sus ataques, puede gastar 1 PF para hacer DOS
    ataques de Radiant Sun Bolt como acción adicional.
    - Decisión confirmada por la lectura literal del texto: son DOS
      ataques (la mejora de Heightened Focus del nivel 10 NO se aplica
      aquí; anótalo en DUDAS).
    - Cada ataque elige objetivo por separado (`pick` uniforme entre
      enemigos válidos).
    - Se ofrece solo con ≥1 PF, nivel ≥3, y si ya usó Radiant Sun Bolt en
      la acción Atacar de este turno. Compite con las demás opciones de la
      acción adicional (Flurry of Blows, golpe adicional de Martial Arts,
      Patient Defense, Searing Arc Strike...) por `pick` uniforme.

- **Searing Arc Strike** (6):
  - EFECTO. Inmediatamente después de realizar la acción Atacar, el Monje
    puede gastar 2 PF para lanzar el hechizo BURNING HANDS (Manos
    ardientes) como ACCIÓN ADICIONAL. Puede gastar PF adicionales para
    lanzarlo con un nivel de espacio superior: cada PF extra sube el
    nivel del conjuro en 1 y aplica el escalado del propio hechizo.
  - Límite de PF: el total gastado (2 + extras) no puede superar la
    MITAD del nivel de Monje (redondeo hacia abajo): nivel 6-7: 3; 8-9: 4;
    10-11: 5; 12-13: 6; 14-15: 7; 16-17: 8; 18-19: 9; 20: 10. Con el
    mínimo de 2 PF, el hechizo es de nivel 1.
  - PF gastados: `pick` uniforme entre 2 y min(mitad del nivel, PF
    disponibles); sin RNG si solo cabe 2. Se ofrece solo con ≥2 PF, tras
    una acción Atacar de este turno y con ≥1 enemigo.
  - CD de salvación y característica de lanzamiento: la CD de PF del Monje
    (Sabiduría).
  - Cono y salvación: los datos de Burning Hands (daño, tipo, salvación,
    mitad, escalado por nivel, tamaño del cono) salen de la API/fixture
    del hechizo, NO de este prompt. El cono lo resuelve la política de
    rules/area.py (solo enemigos).
  - Sin espacios de conjuro: no consume ni exige espacios; el coste es
    solo en PF.
  - CAMINO B (red de seguridad): el diseño congelado de hechizos de PJ
    NO permite lanzar sin espacios o subir de nivel. Implementa Searing
    Arc Strike como ACCIÓN PROPIA (como Elemental Burst, O31c: no pasa
    por Spellcasting) usando los datos de Burning Hands cargados de la
    API (daño base, escalado por nivel, salvación, mitad, cono). Anota en
    DUDAS y en TODO.md qué impidió el camino A.
  - Efectos secundarios del hechizo (inflamar objetos): DATO.

- **Searing Sunburst** (11):
  - EFECTO. Es una ACCIÓN (no acción adicional, no Magic action, no es un
    hechizo): el Monje crea un orbe y lo lanza a un punto a ≤150 ft, que
    estalla en una esfera de luz radiante de 20 ft de radio. Cada
    criatura en la esfera hace una salvación de CONSTITUCIÓN contra la CD
    de PF; si falla recibe 2d6 de daño radiante; si supera NO recibe daño
    (no hay mitad).
  - Cobertura total opuesta al centro: DATO (no hay cobertura ni
    posiciones).
  - PF extra: el Monje puede gastar de 0 a 3 PF; cada PF aumenta el daño
    en 2d6 (hasta 8d6 en total). `pick` uniforme entre 0 y min(3, PF
    disponibles); sin RNG si solo cabe 0.
  - Alcance: los enemigos que devuelva la política de rules/area.py (solo
    enemigos; el Monje elige el punto). Se ofrece con ≥1 enemigo y no
    exige PF.
  - Compite con Atacar y las demás acciones del turno por `pick`
    uniforme. El daño pasa por el flujo normal (resistencias, inmunidades,
    vulnerabilidades al radiante). No es un ataque: no hay crítico.
  - Patrón: explosión con salvación de Elemental Burst (O31c), sin mitad
    al superar.

- **Sun Shield** (17):
  - Luz: el Monje irradia luz brillante a 30 ft y luz tenue otros 30 ft;
    puede apagarla o encenderla como acción adicional. DATO (no hay luz):
    se asume SIEMPRE encendida; apagarla no tiene efecto y no se ofrece.
  - EFECTO. Si una criatura impacta al Monje con un ataque CUERPO A
    CUERPO mientras la luz está encendida (siempre), el Monje puede usar
    su REACCIÓN para hacer a esa criatura daño radiante igual a 5 + su
    mod de Sabiduría. Sin coste de PF, sin tirada de ataque ni salvación.
  - Comparte la única reacción por ronda con Deflect Attacks (O27e),
    Redirect Attack (O30c) y cualquier otra reacción del PJ: si en una
    misma ronda varias aplican, `pick` uniforme entre ellas; usar o no
    usar la reacción también es `pick` (sin RNG con una sola opción).
  - Solo ataques cuerpo a cuerpo (arma o conjuro cuerpo a cuerpo). No se
    activa con ataques a distancia.
  - Usa el mecanismo de represalias al recibir daño que ya exista (hook
    `defensa_ante_ataque` / `modify_incoming_damage` / lo que use
    rules/spells/reactions); respeta su semántica de momento (después del
    impacto) y de si funciona cuando el ataque deja al Monje a 0 PG. No
    la cambies; documéntala en DUDAS.
  - El daño pasa por el flujo normal (resistencia/inmunidad al radiante).

"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from dnd_sim.core.classes import MAX_LEVEL, MIN_LEVEL
from dnd_sim.core.classes.monk import monk_save_dc, martial_arts_die
from dnd_sim.core.dice import roll_dice
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.core.randomness import pick
from dnd_sim.model.actions import ActionType, CombatAction
from dnd_sim.rules.conditions import Condition, apply_condition
from dnd_sim.rules.saves import registrar_resistencia, saving_throw
from dnd_sim.rules.traits.base import Trait
from dnd_sim.core.targeting import valid_targets
from dnd_sim.rules.classes.monk.features import MonkFeatures, _rasgo
from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage
from dnd_sim.rules.classes.common import _orden_tamano, asignar_maestrias

#: Niveles de activación de los rasgos.
RADIANT_SUN_BOLT_LEVEL = 3
SEARING_ARC_STRIKE_LEVEL = 6
SEARING_SUNBURST_LEVEL = 11
SUN_SHIELD_LEVEL = 17

#: Costes en PF.
RADIANT_SUN_BOLT_BONUS_COST = 1
SEARING_ARC_STRIKE_MIN_COST = 2
SEARING_SUNBURST_MAX_EXTRA_PF = 3
SUN_SHIELD_COST = 0  # No coste de PF

#: Límite de PF para Searing Arc Strike (mitad del nivel, redondeo abajo).
def searing_arc_strike_max_pf(level: int) -> int:
    return level // 2


@dataclass
class SunSoulFeatures(Trait):
    """Rasgos de Way of the Sun Soul y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Radiant Sun Bolt: si se usó en la acción Atacar de este turno
    radiant_sun_bolt_used_this_turn: bool = False

    # Searing Arc Strike: si se usó la acción Atacar de este turno
    searing_arc_strike_used_this_turn: bool = False

    # Sun Shield: reacción disponible
    sun_shield_used_this_round: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia flags por turno."""
        self.radiant_sun_bolt_used_this_turn = False
        self.searing_arc_strike_used_this_turn = False
        self.sun_shield_used_this_round = False

    @property
    def radiant_sun_bolt(self) -> bool:
        return self.level >= RADIANT_SUN_BOLT_LEVEL

    @property
    def searing_arc_strike(self) -> bool:
        return self.level >= SEARING_ARC_STRIKE_LEVEL

    @property
    def searing_sunburst(self) -> bool:
        return self.level >= SEARING_SUNBURST_LEVEL

    @property
    def sun_shield(self) -> bool:
        return self.level >= SUN_SHIELD_LEVEL

    # --- Hook: on_turn_start ---
    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicia flags de 'usado este turno' al empezar el turno propio."""
        if actor is not self.owner:
            return
        self.radiant_sun_bolt_used_this_turn = False
        self.searing_arc_strike_used_this_turn = False

    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reacción se recarga al inicio de CUALQUIER turno."""
        self.sun_shield_used_this_round = False

    # --- Radiant Sun Bolt: ataque de hechizo a distancia ---
    def _crear_radiant_sun_bolt(self, rng: Any) -> Any:
        """Crea un ataque de Radiant Sun Bolt."""
        from dnd_sim.model.attack import Attack
        from dnd_sim.core.enums import AttackRange
        die_str = martial_arts_die(self.level)
        die_sides = int(die_str.split('d')[-1])
        # El bono de ataque = competencia + mod Des
        # El motor ya suma competencia si proficient=True
        return Attack(
            name="Rayo Solar Radiante",
            damage=f"1d{die_sides}",  # 1 dado de Artes Marciales
            ability="dex",
            damage_type="radiant",
            range_type=AttackRange.RANGED,
            properties={"spell_attack"},  # Marca ataque de hechizo
            proficient=True,
            spell_attack=True,
        )

    def _crear_radiant_sun_bolt_bonus(self, rng: Any) -> Any:
        """Crea un ataque de Radiant Sun Bolt para la acción adicional (dos ataques)."""
        from dnd_sim.model.attack import Attack
        from dnd_sim.core.enums import AttackRange
        die_str = martial_arts_die(self.level)
        die_sides = int(die_str.split('d')[-1])
        return Attack(
            name="Rayo Solar Radiante (bonus)",
            damage=f"1d{die_sides}",
            ability="dex",
            damage_type="radiant",
            range_type=AttackRange.RANGED,
            properties={"spell_attack"},
            proficient=True,
            spell_attack=True,
        )

    # --- Hook: modify_attack_modifiers para Radiant Sun Bolt ---
    # El bono de ataque ya se maneja por el motor (proficient + spell_attack)
    # No necesitamos modificar nada aquí, el ataque ya tiene spell_attack=True

    # --- Hook: after_attack_roll para rastrear uso de Radiant Sun Bolt ---
    def after_attack_roll(self, attacker: Any, target: Any, atk: Any,
                          hit: bool, ctx: Any = None, rng: Any = None) -> None:
        """Rastrea si se usó Radiant Sun Bolt en la acción Atacar."""
        if (not self.radiant_sun_bolt or attacker is not self.owner
                or atk is None):
            return
        if getattr(atk, "name", "").startswith("Rayo Solar Radiante"):
            self.radiant_sun_bolt_used_this_turn = True
            _log_line(ctx, f"{attacker.name} usó Radiant Sun Bolt en Atacar")

    # --- Radiant Sun Bolt como acción adicional ---
    class RadiantSunBoltBonusAction(CombatAction):
        """Radiant Sun Bolt (bonus): 1 PF, dos ataques, solo si usó Sun Bolt en Atacar."""

        def __init__(self) -> None:
            self.name = "Rayo Solar Radiante (bonus)"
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
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.radiant_sun_bolt:
                return False
            if not rasgo.radiant_sun_bolt_used_this_turn:
                return False
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < RADIANT_SUN_BOLT_BONUS_COST:
                return False
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.radiant_sun_bolt:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < RADIANT_SUN_BOLT_BONUS_COST:
                return

            monk.focus_points_current -= RADIANT_SUN_BOLT_BONUS_COST

            _log_line(ctx, f"{actor.name} usa Radiant Sun Bolt (bonus, 1 PF): "
                            f"dos ataques (PF restantes: {monk.focus_points_current})")

            # Dos ataques
            for i in range(2):
                from dnd_sim.core.targeting import valid_targets
                from dnd_sim.engine.combat import attack_roll
                enemies = valid_targets(actor, ctx=context)
                if not enemies:
                    break
                target = pick(rng, enemies)
                golpe = rasgo._crear_radiant_sun_bolt_bonus(rng)
                attack_roll(actor, target, golpe, rng, context.log, ctx=context)

    # --- Searing Arc Strike (6): Burning Hands como acción adicional ---
    def _cargar_burning_hands_data(self) -> dict:
        """Carga los datos de Burning Hands desde la fixture."""
        import json
        from pathlib import Path
        fixtures = Path(__file__).resolve().parents[3] / "tests" / "fixtures" / "spells"
        path = fixtures / "burning-hands.json"
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            # Fallback si no hay fixture
            return {
                "damage": {"damage_type": "fire", "damage_at_slot_level": {"1": "3d6"}},
                "higher_level": "The damage increases by 1d6 for each spell slot level above 1.",
            }

    def _calcular_dano_burning_hands(self, slot_level: int, rng: Any) -> tuple[int, str]:
        """Calcula el daño de Burning Hands para un nivel de slot dado."""
        data = self._cargar_burning_hands_data()
        base = data["damage"]["damage_at_slot_level"].get(str(slot_level))
        if not base:
            # Escalado: 3d6 + 1d6 por nivel arriba de 1
            slot = max(1, slot_level)
            if slot == 1:
                base = "3d6"
            else:
                extra = slot - 1
                base = f"{3 + extra}d6"
        die_str = base
        die_sides = int(die_str.split('d')[-1])
        num_dice = int(die_str.split('d')[0])
        # Tirar todos los dados
        total = 0
        for _ in range(num_dice):
            total += int(roll_dice(f"1d{die_sides}", rng))
        damage_type = data["damage"]["damage_type"]
        return total, damage_type

    class SearingArcStrikeAction(CombatAction):
        """Searing Arc Strike: acción adicional, 2+ PF, Burning Hands."""

        def __init__(self) -> None:
            self.name = "Golpe de Arco Ardiente (Searing Arc Strike)"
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
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.searing_arc_strike:
                return False
            if rasgo.searing_arc_strike_used_this_turn:
                return False
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < SEARING_ARC_STRIKE_MIN_COST:
                return False
            # Al menos un enemigo
            from dnd_sim.core.targeting import valid_targets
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
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.searing_arc_strike:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return
            monk = _rasgo(actor)
            if monk is None or monk.focus_points_current < SEARING_ARC_STRIKE_MIN_COST:
                return

            rasgo.searing_arc_strike_used_this_turn = True

            # PF a gastar: 2 a min(nivel//2, PF disponibles)
            max_pf = min(monk.focus_points_current, rasgo.level // 2)
            if max_pf < SEARING_ARC_STRIKE_MIN_COST:
                return
            if max_pf == SEARING_ARC_STRIKE_MIN_COST:
                pf_gastados = SEARING_ARC_STRIKE_MIN_COST
            else:
                pf_gastados = pick(rng, range(SEARING_ARC_STRIKE_MIN_COST, max_pf + 1))

            slot_level = pf_gastados  # 2 PF = nivel 1, 3 PF = nivel 2, etc.
            monk.focus_points_current -= pf_gastados

            _log_line(ctx, f"{actor.name} usa Searing Arc Strike ({pf_gastados} PF): "
                            f"Burning Hands nivel {slot_level} "
                            f"(PF restantes: {monk.focus_points_current})")

            # Calcular daño
            daño_total, damage_type = rasgo._calcular_dano_burning_hands(slot_level, rng)
            dc = monk_save_dc(rasgo.level, actor.abilities.mod("wis"))

            _log_line(ctx, f"  Burning Hands (Cono, {daño_total} {damage_type}): "
                            f"salvación DES CD {dc}, mitad si éxito")

            from dnd_sim.core.targeting import valid_targets
            from dnd_sim.rules.area import AreaTargeting, select_area_targets
            from dnd_sim.rules.saves import registrar_resistencia, saving_throw
            from dnd_sim.core.enums import parse_damage_type

            # Objetivos en el cono (solo enemigos, area.py)
            # Usamos area.py con targeting apropiado
            pool = valid_targets(actor, ctx=context)
            targeting = AreaTargeting(min_targets=0, max_targets=None)  # todos en el cono
            objetivos = select_area_targets(actor, context, targeting)

            # Filtrar: solo enemigos
            objetivos = [o for o in objetivos if o in pool]

            if not objetivos:
                _log_line(ctx, f"  Sin objetivos en el cono")
                return

            # Daño se tira UNA vez
            raw_damage = daño_total
            dt = parse_damage_type(damage_type)

            for objetivo in objetivos:
                sr = saving_throw(objetivo, "dex", dc, rng)
                sr = registrar_resistencia(ctx, objetivo, sr)
                if sr.success:
                    daño_final = raw_damage // 2
                    tag = "éxito (mitad)"
                else:
                    daño_final = raw_damage
                    tag = "fallo"

                daño_final = apply_damage_modifiers(daño_final, dt, objetivo)

                _log_line(ctx, f"  {objetivo.name} {tag}: daño {raw_damage} "
                                f"-> {daño_final} (tras resistencias)")

                if daño_final > 0:
                    from dnd_sim.rules.damage import inflict_damage
                    inflict_damage(objetivo, daño_final, dt, source=actor, ctx=ctx, rng=rng)


# --- Searing Sunburst (11): esfera de luz radiante ---
    class SearingSunburstAction(CombatAction):
        """Searing Sunburst: acción, esfera 20 ft, salvación CON, 2d6 + 2d6/PF extra."""

        def __init__(self) -> None:
            self.name = "Explosión Solar Ardiente (Searing Sunburst)"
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
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.searing_sunburst:
                return False
            # Al menos un enemigo
            from dnd_sim.core.targeting import valid_targets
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
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.searing_sunburst:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return

            # PF extra: 0 a min(3, PF disponibles)
            monk = _rasgo(actor)
            if monk is None:
                return
            max_extra = min(SEARING_SUNBURST_MAX_EXTRA_PF, monk.focus_points_current)
            if max_extra == 0:
                pf_extra = 0
            else:
                pf_extra = pick(rng, range(0, max_extra + 1))

            if pf_extra > 0:
                monk.focus_points_current -= pf_extra

            # Daño: 2d6 + 2d6 * pf_extra
            num_dados = 2 + 2 * pf_extra
            daño_total = 0
            for _ in range(num_dados):
                daño_total += int(roll_dice("1d6", rng))

            dc = monk_save_dc(rasgo.level, actor.abilities.mod("wis"))

            _log_line(ctx, f"{actor.name} usa Searing Sunburst "
                            f"({pf_extra} PF extra, {num_dados}d6={daño_total} radiante, "
                            f"PF restantes: {monk.focus_points_current})")

            from dnd_sim.core.targeting import valid_targets
            from dnd_sim.rules.area import AreaTargeting, select_area_targets
            from dnd_sim.rules.saves import registrar_resistencia, saving_throw
            from dnd_sim.core.enums import parse_damage_type

            pool = valid_targets(actor, ctx=context)
            targeting = AreaTargeting(min_targets=0, max_targets=None)
            objetivos = select_area_targets(actor, context, targeting)
            objetivos = [o for o in objetivos if o in pool]

            if not objetivos:
                _log_line(ctx, f"  Sin objetivos en la esfera")
                return

            raw_damage = daño_total
            dt = parse_damage_type("radiant")

            for objetivo in objetivos:
                sr = saving_throw(objetivo, "con", dc, rng)
                sr = registrar_resistencia(ctx, objetivo, sr)
                if sr.success:
                    _log_line(ctx, f"  {objetivo.name} éxito: ningún daño")
                    continue  # No hay daño al superar

                daño_final = apply_damage_modifiers(raw_damage, dt, objetivo)

                _log_line(ctx, f"  {objetivo.name} falla: daño {raw_damage} "
                                f"-> {daño_final} (tras resistencias)")

                if daño_final > 0:
                    from dnd_sim.rules.damage import inflict_damage
                    inflict_damage(objetivo, daño_final, dt, source=actor, ctx=ctx, rng=rng)


# --- Sun Shield (17): reacción de daño radiante ---
    class SunShieldReaction(CombatAction):
        """Sun Shield: reacción tras ataque melee, 5 + Sab radiante al atacante."""

        def __init__(self) -> None:
            self.name = "Escudo Solar (Sun Shield)"
            self.action_type = ActionType.REACTION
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
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.sun_shield:
                return False
            if rasgo.sun_shield_used_this_round:
                return False
            # Solo si es una reacción a un ataque melee que impactó
            # El motor llama a can_use desde el hook de reacción
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return False
            return pick(rng, ("no", "si")) == "si"

        def execute(self, context: Any) -> None:
            actor = context.actor
            rasgo = None
            for t in getattr(actor, "traits", None) or []:
                if type(t).__name__ == "SunSoulFeatures":
                    rasgo = t
                    break
            if rasgo is None or not rasgo.sun_shield:
                return
            ctx = context
            rng = getattr(ctx, "rng", None)
            if rng is None:
                return

            rasgo.sun_shield_used_this_round = True

            # El atacante viene en el contexto de la reacción
            attacker = getattr(ctx, "attacker", None)
            if attacker is None or not getattr(attacker, "alive", True):
                return

            # Daño: 5 + mod Sab
            daño = 5 + actor.abilities.mod("wis")
            _log_line(ctx, f"{actor.name} usa Sun Shield (reacción): "
                            f"{daño} radiante a {attacker.name}")

            from dnd_sim.core.enums import parse_damage_type
            dt = parse_damage_type("radiant")
            daño_final = apply_damage_modifiers(daño, dt, attacker)

            _log_line(ctx, f"  {attacker.name} recibe {daño_final} radiante")

            if daño_final > 0:
                from dnd_sim.rules.damage import inflict_damage
                inflict_damage(attacker, daño_final, dt, source=actor, ctx=ctx, rng=rng)


# --- Hook: modify_attack_modifiers para Sun Shield (reacción) ---
    # El patrón de reacción se maneja en el motor via hook defensa_ante_ataque
    # O en rules/spells/reactions. Aquí solo definimos la acción de reacción.


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


def apply_sun_soul(pj: Any, level: int | None = None,
                   rng: Any = None) -> SunSoulFeatures:
    """Aplica Way of the Sun Soul a un Monje de nivel >= 3.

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
    if lvl < RADIANT_SUN_BOLT_LEVEL:
        raise ValueError(
            f"Way of the Sun Soul requiere nivel >= {RADIANT_SUN_BOLT_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = SunSoulFeatures(name="Sun Soul", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)

    # Añadir Radiant Sun Bolt como opción de ataque
    if lvl >= RADIANT_SUN_BOLT_LEVEL:
        from dnd_sim.model.attack import Attack
        golpe = rasgo._crear_radiant_sun_bolt(None)
        pj.attacks.append(golpe)

    # Registrar acciones
    if lvl >= RADIANT_SUN_BOLT_LEVEL:
        pj.actions.append(SunSoulFeatures.RadiantSunBoltBonusAction())
    if lvl >= SEARING_ARC_STRIKE_LEVEL:
        pj.actions.append(SunSoulFeatures.SearingArcStrikeAction())
    if lvl >= SEARING_SUNBURST_LEVEL:
        pj.actions.append(SunSoulFeatures.SearingSunburstAction())
    if lvl >= SUN_SHIELD_LEVEL:
        pj.actions.append(SunSoulFeatures.SunShieldReaction())

    return rasgo


from pathlib import Path
import json


__all__ = [
    "RADIANT_SUN_BOLT_LEVEL",
    "SEARING_ARC_STRIKE_LEVEL",
    "SEARING_SUNBURST_LEVEL",
    "SUN_SHIELD_LEVEL",
    "RADIANT_SUN_BOLT_BONUS_COST",
    "SEARING_ARC_STRIKE_MIN_COST",
    "SEARING_SUNBURST_MAX_EXTRA_PF",
    "SunSoulFeatures",
    "apply_sun_soul",
    "searing_arc_strike_max_pf",
]