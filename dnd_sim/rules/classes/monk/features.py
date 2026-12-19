"""Clase Monk (Monje, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del monje. Los rasgos de combate
(Martial Arts, Unarmored Defense, Flurry of Blows, Patient Defense,
Stunning Strike, etc.) se añaden en pasos posteriores; la subclase vive
en :mod:`subclasses` y de momento está vacía. ``apply_monk`` es la puerta
de entrada y equivale a ``apply_class(pj, "monk")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (armas simples y marciales con
  Light, sin armaduras ni escudos): el modelo de PJ no guarda
  competencias de arma/armadura; son dato sin efecto (mismo criterio
  que Fighter/Rogue).
- **Unarmored Defense** (nivel 1): sin armadura ni escudo, CA = 10 + mod
  DES + mod SAB. Se aplica como ``ac = max(ac, 10+DEX+WIS)`` porque
  el modelo no distingue armaduras (patrón Bárbaro).
- **Martial Arts** (nivel 1): solo se aplica si el Monje no lleva
  armadura ni escudo y va sin arma o solo con armas de Monje (cuerpo a
  cuerpo simples + cuerpo a cuerpo marciales con Light). Entonces:
  a) El dado de Artes Marciales sustituye al dado de daño del golpe
     sin armas o del arma de Monje. Se usa el mayor de los dos dados.
  b) Ataque y daño con Destreza en lugar de Fuerza en esos ataques
     (usa el mayor de los dos modificadores, como Finesse; reutiliza
     esa lógica del motor).
  c) Golpe sin armas adicional como acción adicional. En 2024 NO
     exige haber usado la acción Atacar.
- **Monk's Focus** (nivel 2): reserva de PF = nivel de monje. Se recarga
  en ``reset()`` (un combate = un día descansado). CD = 8 + mod SAB + PB.
- **Flurry of Blows** (nivel 2): acción adicional, gasta 1 PF, 2 golpes
  (3 desde nivel 10). No exige acción Atacar.
- **Patient Defense** (nivel 2): acción adicional, gasta 1 PF = Dodge.
  Nivel 10: +2dAM PG temporales. Dodge da desventaja a atacantes y
  ventaja en salvaciones de DES (motor ya lo maneja vía state.dodging).
- **Step of the Wind** (nivel 2): Dash/Disengage/saltos = dato sin efecto.
- **Deflect Attacks** (nivel 3, reacción): reduce daño 1d10+DEX+nivel
  (mín 0) si daño es B/P/S. Si reduce a 0, puede gastar 1 PF para
  redirigir 2dAM+DEX a criatura cercana (salvación DES, CD de PF).
- **Extra Attack** (nivel 5): 2 ataques con acción Atacar (tabla).
- **Stunning Strike** (nivel 5): 1/turno al impactar con arma de monje
  o golpe sin armas, gasta 1 PF. Objetivo salvación CON (CD de PF).
  Fallo = Stunned hasta inicio siguiente turno del monje. Éxito =
  velocidad mitad (dato) y ventaja siguiente ataque contra él (marca
  estilo Ambush Master).
- **Empowered Strikes** (nivel 6): daño de golpes sin armas puede ser
  Fuerza (Force) en lugar de su tipo normal. Elección ``pick`` uniforme.
- **Evasion** (nivel 7): reutiliza implementación del Rogue.
- **Heightened Focus** (nivel 10): Flurry = 3 golpes, Patient Defense
  = +2dAM PG temporales.
- **Self-Restoration** (nivel 10): fin de turno, termina uno de
  Charmed/Frightened/Poisoned (pick uniforme).
- **Deflect Energy** (nivel 13): Deflect Attacks vale para cualquier tipo.
- **Disciplined Survivor** (nivel 14): competencia en TODAS las salvaciones;
  tras fallar una, puede gastar 1 PF y repetir (pick).
- **Perfect Focus** (nivel 15): dato sin efecto (PF ya al máximo al empezar).
- **Superior Defense** (nivel 18): inicio de turno, gasta 3 PF para
  resistencia a todo daño excepto Fuerza (1 min / 10 rondas o hasta
  Incapacitado). Pick uniforme.
- **Golpe sin armas**: se modela como arma "Golpe sin armas" con dado
  base 1 (se sobrescribe por Martial Arts).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from ....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    MONK_ASI_LEVELS,
    MONK_EPIC_BOON_LEVEL,
    MONK_SAVES,
    MONK_SKILLS,
    focus_points,
    martial_arts_die,
    extra_attacks_for,
    monk_save_dc,
    unarmored_movement_bonus,
    deflect_reduce_damage,
    deflect_redirect_damage,
)
from ....core.dice import roll_dice
from ....core.enums import AttackRange
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.skills import normalize_skill
from ....core.targeting import valid_targets
from ....core.enums import DamageType, parse_damage_type
from ...conditions import Condition, apply_condition, remove_condition
from ...damage import apply_damage_modifiers, inflict_damage
from ...saves import registrar_resistencia, saving_throw
from ...traits.base import Trait
from ...traits.defense import _ve_al_atacante
from ..common import _orden_tamano, asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class MonkFeatures(Trait):
    """Rasgos de la clase Monje.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = MONK_ASI_LEVELS
    epic_boon_level: int = MONK_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas.
    maestrias: list[str] = field(default_factory=list)

    # Puntos de Enfoque (Monk's Focus, nivel 2).
    focus_points_max: int = 0
    focus_points_current: int = 0

    # Flurry of Blows: contador de usos por turno (se reinicia en on_turn_start).
    flurry_used_this_turn: bool = False
    # Patient Defense: Dodge activo hasta inicio del siguiente turno.
    patient_defense_active: bool = False
    # Deflect Attacks (reacción, nivel 3).
    deflect_used_this_round: bool = False
    # Stunning Strike (una vez por turno, nivel 5).
    stunning_strike_used_this_turn: bool = False
    # Heightened Focus (nivel 10): Flurry = 3 golpes, Patient Defense = temp HP.
    heightened_focus: bool = False
    # Superior Defense (nivel 18).
    superior_defense_active: bool = False
    superior_defense_rounds_left: int = 0

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga PF y limpia flags por turno."""
        self.focus_points_current = self.focus_points_max
        self.flurry_used_this_turn = False
        self.patient_defense_active = False
        self.deflect_used_this_round = False
        self.stunning_strike_used_this_turn = False
        self.superior_defense_active = False
        self.superior_defense_rounds_left = 0

    # --- Martial Arts: modifica el dado de daño y el modificador de ataque ---

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Martial Arts: usa DEX en lugar de FUE para ataque y daño.

        Si el ataque es con arma de Monje o golpe sin armas y DEX > FUE,
        fuerza el uso de DEX (comportamiento tipo Finesse).
        """
        if attacker is not self.owner or atk is None:
            return
        if not self._es_arma_monje_o_golpe_sin_armas(atk):
            return
        dueño = self.owner
        mod_dex = dueño.abilities.mod("dex")
        mod_str = dueño.abilities.mod("str")
        if mod_dex > mod_str:
            # Fuerza el uso de DEX sobrescribiendo el ability del ataque
            atk.ability = "dex"

    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any, *,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """Martial Arts: sustituye el dado de daño por el de Artes Marciales.

        Si el ataque es con arma de Monje o golpe sin armas y el dado
        de Artes Marciales es mayor que el dado base del arma, usa el
        dado de Artes Marciales. Sin RNG: decisión determinista.
        """
        if attacker is not self.owner or atk is None:
            return 0
        if not self._es_arma_monje_o_golpe_sin_armas(atk):
            return 0
        # El motor suma el retorno al daño del arma; devolvemos el EXTRA
        # necesario para reemplazar el dado base por el de AM.
        die_base = getattr(atk, "damage", "") or "1"
        die_am = martial_arts_die(self.level)
        # Si el dado base ya es >= dado AM, no hay extra
        # (comparación simple de caras: d4=4, d6=6, d8=8, d10=10, d12=12)
        try:
            base_sides = int(''.join(filter(str.isdigit, die_base.split('d')[-1])))
        except Exception:
            base_sides = 1
        # die_am ahora es "1d8", "1d10", etc. Extraer el número después de 'd'
        am_sides = int(die_am.split('d')[-1])
        if base_sides >= am_sides:
            return 0
        # Devolvemos la tirada completa del dado AM.
        return int(roll_dice(die_am, rng, crit=crit))

    # --- Deflect Attacks (nivel 3, reacción) ---

    def reducir_dano_recibido(self, attacker: Any, rango: Any, dmg: int,
                              *, ctx: Any = None, rng: Any = None,
                              log: Any = None) -> int:
        """Deflect Attacks (nivel 3): reacción para reducir daño 1d10+DEX+nivel.

        Disparador: una tirada de ataque impacta al Monje y su daño incluye
        contundente, perforante o cortante (nivel 3-12) o cualquier tipo
        (nivel 13+, Deflect Energy). Efecto: reduce el daño total en
        1d10 + mod DES + nivel de Monje (mínimo 0). Si lo reduce a 0,
        puede gastar 1 PF para redirigir: elige una criatura que vea a
        ≤5 pies si el ataque fue cuerpo a cuerpo, o a ≤60 pies si fue a
        distancia; esa criatura hace salvación de Destreza (CD de PF) o
        recibe 2dAM + mod DES, del mismo tipo de daño que el ataque.

        Decisiones (usar la reacción, gastar el PF) y objetivo: ``pick``
        uniforme entre elegibles.
        """
        owner = self.owner
        if (self.level < 3 or owner is None or attacker is owner
                or int(dmg) <= 0 or rng is None):
            return int(dmg)
        estado = getattr(owner, "state", None)
        if estado is None or bool(getattr(estado, "reaction_used", False)):
            return int(dmg)
        # Verificar tipo de daño (B/P/S antes de nivel 13)
        dmg_type = str(getattr(log, "damage_type", "bludgeoning")).lower()
        if self.level < 13 and dmg_type not in ("bludgeoning", "piercing", "slashing"):
            return int(dmg)
        # Debe poder ver al atacante
        from ...traits.defense import _ve_al_atacante
        if not _ve_al_atacante(attacker):
            return int(dmg)
        # Decidir si usa la reacción
        if pick(rng, ("no", "si")) == "no":
            return int(dmg)

        estado.reaction_used = True
        self.deflect_used_this_round = True

        # Reducción: 1d10 + mod DES + nivel
        from ....core.classes import deflect_reduce_damage
        reduccion_str = deflect_reduce_damage(self.level, owner.abilities.mod("dex"))
        # Parsear "1d10+X"
        try:
            if '+' in reduccion_str:
                die_part, mod_part = reduccion_str.split('+')
                mod_val = int(mod_part)
            else:
                die_part = reduccion_str
                mod_val = 0
            # die_part es "1d10", extraer el número después de 'd'
            die_sides = int(die_part.split('d')[-1])
            reduccion_tirada = int(roll_dice(f"1d{die_sides}", rng)) + mod_val
        except Exception:
            reduccion_tirada = 0

        daño_restante = max(0, int(dmg) - reduccion_tirada)
        _log_line(ctx, f"{owner.name} usa Deflect Attacks: reduce {int(dmg)} "
                       f"en {reduccion_tirada} (queda {daño_restante})")

        # Si reduce a 0 y tiene ≥1 PF, puede redirigir
        if daño_restante == 0 and self.focus_points_current >= 1:
            if pick(rng, ("no", "si")) == "si":
                self.focus_points_current -= 1
                self._redirigir_ataque(attacker, rango, ctx, rng, dmg_type)

        return daño_restante

    def _redirigir_ataque(self, attacker: Any, rango: Any, ctx: Any,
                          rng: Any, dmg_type: str) -> None:
        """Redirige el ataque deflectado a otra criatura."""
        owner = self.owner
        from ....core.classes import deflect_redirect_damage
        from ....core.targeting import valid_targets
        from ...saves import registrar_resistencia, saving_throw
        from ...conditions import apply_condition
        from ....core.dice import roll_dice

        dc = monk_save_dc(self.level, owner.abilities.mod("wis"))
        # Objetivos: criaturas que el monje ve, a ≤5 pies (cuerpo) o ≤60 (distancia)
        # Sin posiciones: usamos valid_targets como proxy para "ve"
        candidatos = valid_targets(owner, ctx=ctx) if ctx else []
        # Filtrar: no el atacante original, vivo
        candidatos = [c for c in candidatos if c is not attacker and getattr(c, "alive", True)]
        if not candidatos:
            return
        objetivo = pick(rng, candidatos)
        # Daño: 2dAM + mod DES
        die_str = deflect_redirect_damage(self.level)  # p.ej. "2d6" o "2d12"
        # Parsear "2dX" -> X
        try:
            die_sides = int(die_str.split('d')[-1])
        except Exception:
            die_sides = 6
        roll1 = int(roll_dice(f"1d{die_sides}", rng))
        roll2 = int(roll_dice(f"1d{die_sides}", rng))
        daño = roll1 + roll2 + owner.abilities.mod("dex")
        _log_line(ctx, f"{owner.name} redirige a {objetivo.name}: "
                       f"salvación DES CD {dc} ({daño} {dmg_type})")
        sr = saving_throw(objetivo, "dex", dc, rng, ctx=ctx)
        sr = registrar_resistencia(ctx, objetivo, sr)
        if sr.success:
            _log_line(ctx, f"  {objetivo.name} salva: sin efecto")
            return
        from ...damage import apply_damage_modifiers, inflict_damage
        from ....core.enums import DamageType, parse_damage_type
        dt = parse_damage_type(dmg_type)
        daño_final = apply_damage_modifiers(daño, dt, objetivo)
        inflict_damage(objetivo, daño_final, dt, source=owner, ctx=ctx, rng=rng)
        _log_line(ctx, f"  {objetivo.name} falla: recibe {daño_final} {dmg_type}")

    # --- Hooks de turno ---

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicia flags de 'una vez por turno' al empezar el turno propio."""
        if actor is not self.owner:
            return
        self.flurry_used_this_turn = False
        self.stunning_strike_used_this_turn = False
        # Patient Defense (Dodge) caduca al inicio del turno propio
        if self.patient_defense_active:
            self.patient_defense_active = False
            state = getattr(self.owner, "state", None)
            if state is not None:
                state.dodging = False
            _log_line(ctx, f"{getattr(self.owner, 'name', self.owner)} "
                           f"deja de esquivar (Patient Defense)")
        # Superior Defense (nivel 18): decide si activar resistencia
        self._maybe_activate_superior_defense(ctx)

    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reacción se recarga al inicio de CUALQUIER turno (begin_turn)."""
        # Deflect Attacks: reacción disponible de nuevo
        self.deflect_used_this_round = False
        # Superior Defense: decrementa duración si activa
        if self.superior_defense_active:
            self.superior_defense_rounds_left -= 1
            if self.superior_defense_rounds_left <= 0:
                self.superior_defense_active = False
                _log_line(ctx, f"{getattr(self.owner, 'name', self.owner)} "
                               f"Superior Defense termina")

    # --- Stunning Strike (nivel 5) ---

    def can_stunning_strike(self, attacker: Any, target: Any, atk: Any,
                            ctx: Any = None, rng: Any = None) -> bool:
        """¿Puede usar Stunning Strike en este impacto?

        Requisitos: nivel >= 5, dueño del rasgo, flag de turno libre,
        ≥1 PF, arma de monje o golpe sin armas, objetivo vivo.
        Decisión: pick uniforme «no»/«sí».
        """
        if (self.level < 5 or attacker is not self.owner
                or self.stunning_strike_used_this_turn
                or self.focus_points_current <= 0
                or rng is None or target is None
                or not getattr(target, "alive", True)):
            return False
        if not self._es_arma_monje_o_golpe_sin_armas(atk):
            return False
        return pick(rng, ("no", "si")) == "si"

    def apply_stunning_strike(self, target: Any, ctx: Any = None,
                              rng: Any = None) -> bool:
        """Aplica Stunning Strike: gasta 1 PF, objetivo salvación CON.

        Fallo: Stunned hasta inicio del siguiente turno del monje.
        Éxito: marca para ventaja en siguiente ataque (estilo Ambush Master).
        """
        if target is None or ctx is None or rng is None:
            return False
        self.focus_points_current -= 1
        self.stunning_strike_used_this_turn = True
        dueño = self.owner
        dc = monk_save_dc(self.level, dueño.abilities.mod("wis"))
        _log_line(ctx, f"{getattr(dueño, 'name', dueño)} usa Stunning Strike "
                       f"(CD {dc}, PF restantes: {self.focus_points_current})")
        from ...saves import registrar_resistencia, saving_throw
        from ...conditions import Condition, RepeatSave, apply_condition
        sr = saving_throw(target, "con", dc, rng, ctx=ctx)
        sr = registrar_resistencia(ctx, target, sr)
        if not sr.success:
            apply_condition(target, Condition.STUNNED, ctx, source=dueño,
                            duration_rounds=10,
                            repeat_save=RepeatSave("con", dc))
            _log_line(ctx, f"{target.name} queda Aturdido (Stunning Strike)")
            return True
        # Éxito: velocidad mitad (dato sin efecto) + ventaja siguiente ataque
        # Patrón Ambush Master: marca en state del objetivo que expira
        # al inicio del siguiente turno del monje (owner).
        state = getattr(target, "state", None)
        if state is not None:
            state.maestria_desventaja = getattr(state, "maestria_desventaja", {})
            # Usamos una clave especial para la marca de Stunning Strike
            # La ronda actual se obtiene del contexto
            ronda_actual = getattr(ctx, "round", 1)
            state.maestria_desventaja["stunning_strike"] = ronda_actual + 1
        _log_line(ctx, f"{target.name} resiste Stunning Strike: "
                       f"ventaja al siguiente ataque contra él")
        return False

    # --- Empowered Strikes (nivel 6) ---

    def get_unarmed_damage_type(self, rng: Any = None, target: Any = None) -> str:
        """Tipo de daño del golpe sin armas: bludgeoning o force (nivel 6+).

        Nivel < 6: siempre bludgeoning.
        Nivel >= 6: pick uniforme entre bludgeoning y force.
        Si son equivalentes contra el objetivo (misma resistencia/inmunidad),
        no consume RNG y usa bludgeoning.

        Punto de extensión para subclases: ``_tipos_alternativos_golpe_sin_armas``
        devuelve una lista de tipos adicionales (p. ej. elementales del
        Ascendant Dragon). La decisión final elige uniformemente entre
        todas las opciones disponibles (normal, force si nivel >= 6,
        alternativos).
        """
        if self.level < 6:
            return "bludgeoning"
        if rng is None:
            return "bludgeoning"
        opciones = ["bludgeoning"]
        # Empowered Strikes (nivel 6+): añade force
        opciones.append("force")
        # Punto de extensión para subclases (Draconic Strike, etc.)
        alternativos = self._tipos_alternativos_golpe_sin_armas()
        opciones.extend(alternativos)
        # Si todas son equivalentes contra el objetivo, no consume RNG
        if target is not None and alternativos:
            from ....damage import apply_damage_modifiers
            base_tipo = "bludgeoning"
            # Verificar si todos los tipos dan el mismo modificador
            mods = set()
            for t in opciones:
                dmg = apply_damage_modifiers(1, t, target)
                mods.add(dmg)
            if len(mods) == 1:
                return base_tipo
        return pick(rng, tuple(opciones))

    def _tipos_alternativos_golpe_sin_armas(self) -> list[str]:
        """Punto de extensión para subclases: tipos de daño adicionales.

        Draconic Strike (Ascendant Dragon) añade los 5 elementales cuando
        la subclase está activa. Otras subclases pueden sobrescribir.
        Devuelve lista vacía por defecto (sin RNG extra si no hay opciones).
        """
        return []

    # --- Superior Defense (nivel 18) ---

    def _maybe_activate_superior_defense(self, ctx: Any = None) -> None:
        """Al inicio de su turno, decide si gasta 3 PF para Superior Defense.

        Requisitos: nivel >= 18, no activo, ≥3 PF.
        Duración: 10 rondas (1 min) o hasta Incapacitado.
        """
        if (self.level < 18 or self.superior_defense_active
                or self.focus_points_current < 3):
            return
        rng = getattr(ctx, "rng", None) if ctx is not None else None
        if rng is None:
            return
        if pick(rng, ("no", "si")) == "no":
            return
        self.focus_points_current -= 3
        self.superior_defense_active = True
        self.superior_defense_rounds_left = 10
        dueño = self.owner
        _log_line(ctx, f"{getattr(dueño, 'name', dueño)} activa Superior "
                       f"Defense (resistencia a todo daño salvo Fuerza, "
                       f"PF restantes: {self.focus_points_current})")

    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Superior Defense: resistencia a todo daño salvo Fuerza.

        Hook fase 1 (patrón base): ajusta el daño que ``target`` (self.owner)
        va a recibir. Devuelve el daño ajustado o None para no cambiarlo.
        """
        if (self.superior_defense_active
                and str(damage_type).lower() != "force"
                and amount > 0):
            reducido = amount // 2
            _log_line(ctx, f"{getattr(self.owner, 'name', self.owner)} "
                           f"Superior Defense: {amount} -> {reducido} "
                           f"(resistencia a {damage_type})")
            return reducido
        return None

    # --- Stunning Strike hook (nivel 5) ---

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Stunning Strike (nivel 5): tras impactar con arma de monje o
        golpe sin armas, puede gastar 1 PF para aturdir.

        Se llama desde el motor tras aplicar el daño. Solo una vez por turno.
        """
        if (self.level < 5 or attacker is not self.owner
                or self.stunning_strike_used_this_turn
                or self.focus_points_current <= 0):
            return
        if not self._es_arma_monje_o_golpe_sin_armas(atk):
            return
        if int(damage or 0) <= 0:
            return
        if not getattr(target, "alive", True):
            return
        rng = getattr(ctx, "rng", None) if ctx is not None else None
        if rng is None:
            return
        # Decidir si usar Stunning Strike
        if not self.can_stunning_strike(attacker, target, atk, ctx, rng):
            return
        self.apply_stunning_strike(target, ctx, rng)

    # --- Evasion (nivel 7): reutiliza patrón del Rogue ---

    def evasion(self, ability: Any, on_success: Any) -> bool:
        """Evasion (7): salvación de DES con mitad de daño, sin Incapacitated."""
        if self.level < 7 or str(ability).lower() != "dex":
            return False
        if str(on_success).lower() != "half":
            return False
        owner = self.owner
        tracker = getattr(owner, "conditions", None)
        try:
            if tracker is not None and tracker.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        return True

    # --- Self-Restoration (nivel 10) ---

    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Al final de su turno, termina uno de Charmed/Frightened/Poisoned."""
        if (actor is not self.owner or self.level < 10):
            return
        from ...conditions import Condition, remove_condition
        tracker = getattr(self.owner, "conditions", None)
        if tracker is None:
            return
        afectadas = [cond for cond in (Condition.CHARMED,
                                       Condition.FRIGHTENED,
                                       Condition.POISONED)
                     if tracker.has(cond)]
        if not afectadas:
            return
        rng = getattr(ctx, "rng", None) if ctx is not None else None
        if rng is None:
            return
        cond = pick(rng, afectadas)
        remove_condition(self.owner, cond, ctx)
        _log_line(ctx, f"{getattr(self.owner, 'name', self.owner)} "
                       f"termina {cond.value} (Self-Restoration)")

    # --- Disciplined Survivor (nivel 14) ---

    def after_failed_save(self, target: Any, ability: str, result: Any,
                          ctx: Any = None) -> Any:
        """Disciplined Survivor (nivel 14): tras fallar una salvación,
        puede gastar 1 PF para repetirla y quedarse con la segunda tirada.

        Decisión: pick uniforme «no»/«sí». Patrón Indomitable del Guerrero.
        """
        if (target is not self.owner or self.level < 14
                or self.focus_points_current <= 0 or ctx is None):
            return None
        rng = getattr(ctx, "rng", None)
        if rng is None or pick(rng, ("no", "si")) == "no":
            return None
        self.focus_points_current -= 1
        dueño = self.owner
        _log_line(ctx, f"{getattr(dueño, 'name', dueño)} usa Disciplined "
                       f"Survivor: repite salvación de {ability.upper()} "
                       f"(PF restantes: {self.focus_points_current})")
        # Repetir la salvación con el mismo DC
        from ...saves import registrar_resistencia, saving_throw
        sr = saving_throw(target, ability, result.dc, rng, ctx=ctx,
                          kind=result.kind if hasattr(result, 'kind') else None,
                          magical=result.magical if hasattr(result, 'magical') else False)
        sr = registrar_resistencia(ctx, target, sr)
        _log_line(ctx, f"  nueva tirada: {sr.total} vs CD {result.dc} "
                       f"({'éxito' if sr.success else 'fallo'})")
        return sr

    def apply_disciplined_survivor_proficiencies(self) -> None:
        """Añade competencia en TODAS las salvaciones (nivel 14).

        Se llama desde apply_monk al crear el personaje.
        """
        if self.level >= 14:
            all_saves = {"str", "dex", "con", "int", "wis", "cha"}
            dueño = self.owner
            if dueño is not None:
                dueño.save_proficiencies = (
                    set(dueño.save_proficiencies or set()) | all_saves
                )

    # --- Unarmored Defense: CA calculada ---

    @property
    def unarmored_ac(self) -> int:
        """CA sin armadura: 10 + mod DES + mod SAB."""
        dueño = self.owner
        if dueño is None:
            return 10
        return 10 + dueño.abilities.mod("dex") + dueño.abilities.mod("wis")

    # --- Helpers ---

    def _es_arma_monje_o_golpe_sin_armas(self, atk: Any) -> bool:
        """¿El ataque es un golpe sin armas o un arma de Monje?

        Arma de Monje = cuerpo a cuerpo simple O cuerpo a cuerpo marcial
        con propiedad Light. Golpe sin armas = nombre 'Golpe sin armas'.
        """
        if atk is None:
            return False
        # Golpe sin armas (lo creamos en apply_monk)
        if getattr(atk, "name", "") == "Golpe sin armas":
            return True
        # Arma simple cuerpo a cuerpo (simple = no martial)
        # Arma marcial cuerpo a cuerpo con Light
        props = {str(p).strip().lower() for p in (getattr(atk, "properties", None) or ())}
        es_cuerpo = getattr(atk, "range_type", AttackRange.MELEE) == AttackRange.MELEE
        if not es_cuerpo:
            return False
        # En el modelo no hay distinción simple/marcial en Attack.
        # Usamos proxy: si tiene property 'light' o es el golpe sin armas.
        return "light" in props


def _rasgo(actor: Any) -> MonkFeatures | None:
    """Primer ``MonkFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, MonkFeatures):
            return trait
    return None


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in MONK_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Monje: "
                f"opciones {sorted(MONK_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Monje elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        # Rellenar con sample entre las restantes
        restantes = [s for s in MONK_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def apply_monk(pj, skills=(), level=None, rng=None) -> MonkFeatures:
    """Aplica la clase Monje a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Fuerza y Destreza, las 2 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales. Unarmored
    Defense se aplica como max(ac, 10+DEX+WIS) en el motor.
    """
    # Import diferido para evitar ciclo: actions.py importa features.py
    from .actions import MartialArtsBonusAction, FlurryOfBlowsAction, PatientDefenseAction

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(20, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(MONK_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = MonkFeatures(name="Monje", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas
    trait.focus_points_max = focus_points(lvl)
    trait.focus_points_current = trait.focus_points_max
    trait.heightened_focus = (lvl >= 10)

    # Maestría con armas (PHB 2024: 2 armas de Monje, no escala)
    # Usamos el helper compartido; el monje elige de sus armas de Monje.
    # Por simplicidad, asignamos 2 si tiene armas; el helper filtra.
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 1:
        # Golpe sin armas adicional (Martial Arts)
        acciones.append(MartialArtsBonusAction())
    if lvl >= 2:
        # Flurry of Blows y Patient Defense
        acciones.append(FlurryOfBlowsAction())
        acciones.append(PatientDefenseAction())
    if lvl >= 3:
        # Deflect Attacks se maneja como reacción en features.py
        pass

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    # Disciplined Survivor (nivel 14): competencia en todas las salvaciones
    trait.apply_disciplined_survivor_proficiencies()
    return trait


__all__ = ["MonkFeatures", "apply_monk"]