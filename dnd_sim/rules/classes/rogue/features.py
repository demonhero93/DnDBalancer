"""Clase Rogue (Pícaro, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del pícaro. Los rasgos de combate
(Sneak Attack, Cunning Strike, defensas...) se añaden en pasos
posteriores; la subclase vive en :mod:`subclasses` y de momento está
vacía. ``apply_rogue`` es la puerta de entrada y equivale a
``apply_class(pj, "rogue")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (sencillas y marciales con
  Finesse, armadura ligera): el modelo de PJ no guarda competencias de
  arma/armadura; son dato sin efecto (mismo criterio que Fighter).
- **Expertise** (1 y 6): doble competencia sobre habilidades YA
  competentes. Sin lista explícita se eligen al azar con ``sample``
  entre las competentes del PJ (2 hasta nivel 5, 4 desde el 6); con
  lista explícita se valida que sean competentes y que no se supere el
  cupo.
- **Weapon Mastery** (1): siempre 2 armas, elegidas del pool con
  :func:`~dnd_sim.rules.classes.common.asignar_maestrias` (mismo helper
  que Fighter).
- **Reliable Talent** (7): en pruebas de habilidad con competencia, un
  d20 de 9 o menos cuenta como 10. Se implementa como suelo del total
  (``CheckModifiers.minimum_total``), equivalente exacto sin consumir
  RNG adicional; nunca en ataques ni salvaciones.
- **Slippery Mind** (15): añade competencia en salvaciones de Sabiduría
  y Carisma al aplicar la clase.
- **Thieves' Cant** y herramientas de ladrón: dato sin efecto salvo la
  competencia en herramientas (el modelo no tiene idiomas).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from ....core.backgrounds import normalize_tool
from ....core.classes.rogue import (
    MIN_LEVEL,
    ROGUE_ASI_LEVELS,
    ROGUE_CUNNING_STRIKES,
    ROGUE_EPIC_BOON_LEVEL,
    ROGUE_SAVES,
    ROGUE_SKILLS,
    cunning_strike_max_effects,
    expertise_count,
    rogue_weapon_mastery_count,
    sneak_attack_dice,
)
from ....core.dice import roll_dice
from ....core.enums import AttackRange
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.skills import normalize_skill
from ...conditions import Condition, EscapeCheck, RepeatSave, apply_condition
from ...damage import apply_damage_modifiers, inflict_damage
from ...roll_modifiers import CheckModifiers
from ...saves import registrar_resistencia, saving_throw
from ...traits.base import Trait
from ...traits.defense import _ve_al_atacante
from ...traits.offense import _condicion_posicional
from ..common import _orden_tamano, asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class RogueFeatures(Trait):
    """Rasgos de la clase Pícaro.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = ROGUE_ASI_LEVELS
    epic_boon_level: int = ROGUE_EPIC_BOON_LEVEL
    # Habilidades con Expertise y armas con Maestría elegidas.
    expertise: list[str] = field(default_factory=list)
    maestrias: list[str] = field(default_factory=list)
    # Cunning Strike Poison exige kit de envenenador (parámetro explícito).
    poisoner_kit: bool = False
    # Envenom Weapons (Assassin 13): Poison añade 2d6 de veneno al fallar
    # la salvación inicial y cada repetición.
    envenom_weapons: bool = False
    # «Una vez por turno» de Sneak Attack: se reinicia al empezar el
    # turno de CUALQUIER criatura (``on_any_turn_start``).
    sneak_used_this_turn: bool = False
    # ¿El Sneak Attack se aplicó en el ataque que se está resolviendo?
    # Lo leen las subclases (Assassinate) sin recalcular la regla.
    sneak_aplicado: bool = field(default=False, repr=False, compare=False)
    # Objetivos que ya recibieron Sneak Attack en el turno (Sudden Strike).
    sneak_targets_this_turn: list = field(default_factory=list, repr=False,
                                          compare=False)
    # Steady Aim (3): ventaja encolada para el siguiente ataque; caduca
    # al empezar el turno propio (patrón Feinting Attack).
    ventaja_pendiente: bool = False
    # Cunning Strike (5): efectos elegidos que se aplican tras el daño
    # del Sneak Attack de este ataque.
    _cunning_pendiente: tuple[str, ...] = field(
        default=(), repr=False, compare=False)
    # Daze: objetivos que deben limitar su siguiente turno.
    _daze_targets: list = field(default_factory=list, repr=False,
                                compare=False)
    # Stroke of Luck (20): un uso por combate.
    stroke_used: bool = False
    owner: Any = field(default=None, repr=False, compare=False)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Steady Aim caduca al empezar el turno propio."""
        if actor is self.owner:
            self.ventaja_pendiente = False

    def on_any_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Sneak Attack se reinicia; Daze limita el turno del objetivo."""
        self.sneak_used_this_turn = False
        self.sneak_targets_this_turn = []
        if actor not in self._daze_targets:
            return
        self._daze_targets.remove(actor)
        resources = getattr(ctx, "resources", None)
        rng = getattr(ctx, "rng", None)
        if resources is None or rng is None:
            return
        conserva = pick(rng, ("mover", "accion", "bonus"))
        if conserva != "mover":
            resources.movement_used = True
        if conserva != "accion":
            resources.action_used = True
        if conserva != "bonus":
            resources.bonus_action_used = True
        _log_line(ctx, f"{getattr(actor, 'name', actor)} está Aturdido "
                       f"por Daze: solo conserva {conserva}")

    def reset(self) -> None:
        """Un combate nuevo: el flag por turno vuelve a estar libre."""
        self.sneak_used_this_turn = False
        self.sneak_aplicado = False
        self.sneak_targets_this_turn = []
        self.ventaja_pendiente = False
        self._cunning_pendiente = ()
        self._daze_targets = []
        self.stroke_used = False

    def modify_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                rango: Any, ctx: Any = None,
                                rng: Any = None, atk: Any = None) -> None:
        """Steady Aim (3): concede Ventaja al siguiente ataque y la gasta."""
        if attacker is not self.owner or not self.ventaja_pendiente:
            return
        self.ventaja_pendiente = False
        mods.advantage_sources.append("Puntería Firme")

    def extra_attack_damage(self, attacker: Any, target: Any, rango: Any, *,
                            crit: bool = False, ctx: Any = None,
                            rng: Any = None, atk: Any = None) -> int:
        """Sneak Attack (1): +Xd6 una vez por turno si se cumple la regla.

        Requisitos: ataque con arma Finesse o a distancia, dueño del
        rasgo, flag del turno libre, sin Desventaja y con Ventaja neta,
        un aliado capaz del atacante (convención ``_condicion_posicional``
        de Martial Advantage/Pack Tactics) o una marca de subclase
        (Insightful Fighting, vía ``marca_permite_sneak``). Los dados se
        duplican en crítico (``roll_dice(..., crit=crit)``) y el motor
        los suma al daño del arma, así que conservan su tipo. Sin
        condiciones no se consulta el RNG.
        """
        segundo = False
        if ctx is not None:
            # Solo vale para ESTE ataque: un ataque posterior sin Sneak no
            # debe ver el flag del anterior (Rend Mind del Soulknife).
            ctx.sneak_en_este_ataque = False
            ctx.sneak_atk = atk
            ctx.sneak_rango = rango
        if (self.sneak_used_this_turn and target is not None
                and getattr(ctx, "sudden_strike_attack", False)
                and target not in self.sneak_targets_this_turn):
            segundo = self._permite_sneak_extra(attacker, target, ctx)
        if (attacker is not self.owner or rng is None or target is None
                or (self.sneak_used_this_turn and not segundo)):
            return 0
        self.sneak_aplicado = False
        if not _es_arma_apta(atk, rango):
            return 0
        if not getattr(target, "alive", True):
            return 0
        ventaja = bool(getattr(ctx, "ataque_con_ventaja", False))
        desventaja = bool(getattr(ctx, "ataque_con_desventaja", False))
        if desventaja:
            return 0
        if not ventaja and not _condicion_posicional(attacker, ctx, rng):
            if not _marca_permite_sneak(attacker, target, ctx):
                return 0
        self.sneak_aplicado = True
        if ctx is not None:
            ctx.sneak_en_este_ataque = True
        if target not in self.sneak_targets_this_turn:
            self.sneak_targets_this_turn.append(target)
        efectos = self._elegir_cunning_strike(target, rng, ctx)
        pagados = sum(ROGUE_CUNNING_STRIKES[e] for e in efectos)
        self.sneak_used_this_turn = True
        self._cunning_pendiente = efectos
        dados = sneak_attack_dice(self.level) - pagados
        dano = 0
        if dados > 0:
            dano = int(roll_dice(f"{dados}d6", rng, crit=crit))
        # Eye for Weakness (Inquisitive 17): 3d6 aparte del pool, no
        # sacrificables y sumados tras los costes de Cunning Strike.
        return dano + _dano_ojo_debilidad(attacker, target, ctx, rng, crit)

    def _permite_sneak_extra(self, attacker: Any, target: Any,
                             ctx: Any) -> bool:
        """¿Un rasgo autoriza otro Sneak Attack contra este objetivo?

        Duck-typing: Sudden Strike (Scout 17) expone
        ``permite_sneak_extra(target, ctx)``. Sin rasgo que lo defina no
        se concede el segundo Sneak Attack.
        """
        for rasgo in (getattr(attacker, "traits", None) or []):
            metodo = getattr(rasgo, "permite_sneak_extra", None)
            if callable(metodo) and metodo(target, ctx):
                return True
        return False

    def _elegir_cunning_strike(self, target: Any, rng: Any,
                               ctx: Any = None) -> tuple[str, ...]:
        """Elige el efecto (o pareja, nivel 11+) de Cunning Strike.

        Opciones elegibles: «sin efecto» más cada efecto cuyo coste quepa
        en los dados disponibles; Poison exige kit y Trip exige objetivo
        Large o menor. Stealth Attack (Thief 9) solo si el atacante está
        Invisible por Esconderse. Con una sola opción no se consume RNG.
        """
        if self.level < 5:
            return ()
        dados = sneak_attack_dice(self.level)
        disponibles = []
        nombres = ["poison", "trip"]
        if self.level >= 14:  # Devious Strikes.
            nombres += ["daze", "obscure", "knock_out"]
        if _permite_stealth_attack(self.owner, ctx):
            nombres.append("stealth")
        for nombre in nombres:
            coste = ROGUE_CUNNING_STRIKES[nombre]
            if coste > dados:
                continue
            if nombre == "poison" and not self.poisoner_kit:
                continue
            if (nombre == "trip"
                    and _orden_tamano(target) > _orden_tamano("large")):
                continue
            disponibles.append(nombre)
        opciones: list[tuple[str, ...]] = [()]
        opciones += [(nombre,) for nombre in disponibles]
        if cunning_strike_max_effects(self.level) >= 2:
            for i, primero in enumerate(disponibles):
                for segundo in disponibles[i + 1:]:
                    coste = (ROGUE_CUNNING_STRIKES[primero]
                             + ROGUE_CUNNING_STRIKES[segundo])
                    if coste <= dados:
                        opciones.append((primero, segundo))
        return tuple(pick(rng, opciones))

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Cunning Strike: aplica los efectos pagados tras el daño.

        Solo si el ataque causó daño y el objetivo sigue en pie; el
        efecto ocurre justo después del daño del Sneak Attack.
        """
        if attacker is not self.owner:
            return
        efectos = self._cunning_pendiente
        self._cunning_pendiente = ()
        if not efectos or int(damage or 0) <= 0:
            return
        rng = getattr(ctx, "rng", None) if ctx is not None else None
        if rng is None:
            return
        # Stealth Attack afecta al atacante, no al objetivo: se resuelve
        # aunque el objetivo muera con el daño de este ataque.
        if "stealth" in efectos:
            efectos = tuple(e for e in efectos if e != "stealth")
            _resolver_stealth_attack(attacker, ctx, rng)
        if not efectos or not getattr(target, "alive", True):
            return
        for efecto in efectos:
            self._aplicar_cunning_strike(efecto, target, ctx, rng)

    def _envenom(self, target: Any, ctx: Any, rng: Any) -> None:
        """Envenom Weapons (13): 2d6 de veneno al fallar la salvación inicial.

        Ignora la resistencia al veneno, no la inmunidad (ver
        ``apply_damage_modifiers``). Sin el rasgo no consume RNG.
        """
        if not self.envenom_weapons or rng is None:
            return
        dados = int(roll_dice("2d6", rng))
        cantidad = apply_damage_modifiers(dados, "poison", target,
                                          ignore_resistance=True)
        inflict_damage(target, cantidad, "poison", source=self.owner,
                       ctx=ctx, rng=rng)
        _log_line(ctx, f"{target.name} recibe {cantidad} de veneno extra "
                       f"(Envenom Weapons)")

    def _aplicar_cunning_strike(self, efecto: str, target: Any,
                                ctx: Any, rng: Any) -> None:
        """Resuelve un efecto de Cunning Strike (salvación y estado)."""
        owner = self.owner
        dc = 8 + int(owner.abilities.mod("dex")) + int(
            getattr(owner, "proficiency", 2) or 0)
        if efecto == "poison":
            sr = saving_throw(target, "con", dc, rng, ctx=ctx)
            sr = registrar_resistencia(ctx, target, sr)
            if sr.success:
                return
            apply_condition(target, Condition.POISONED, ctx, source=owner,
                            duration_rounds=10,
                            repeat_save=RepeatSave("con", dc),
                            envenom=self.envenom_weapons)
            _log_line(ctx, f"{target.name} queda Envenenado "
                           f"(CD {dc})")
            self._envenom(target, ctx, rng)
        elif efecto == "trip":
            sr = saving_throw(target, "dex", dc, rng, ctx=ctx)
            sr = registrar_resistencia(ctx, target, sr)
            if sr.success:
                return
            apply_condition(
                target, Condition.PRONE, ctx, source=owner,
                escape=EscapeCheck(abilities=("str", "dex"), dc=10,
                                   consumes_action=False))
            _log_line(ctx, f"{target.name} cae Derribado (CD {dc})")
            # Versatile Trickster (Arcane Trickster 13): segundo objetivo Trip
            for rasgo in (getattr(owner, "traits", None) or []):
                fn = getattr(rasgo, "trip_objetivos_adicionales", None)
                if not callable(fn):
                    continue
                for objetivo_extra in fn(target, ctx) or []:
                    if objetivo_extra is target or not getattr(objetivo_extra, "alive", True):
                        continue
                    sr2 = saving_throw(objetivo_extra, "dex", dc, rng, ctx=ctx)
                    sr2 = registrar_resistencia(ctx, objetivo_extra, sr2)
                    if sr2.success:
                        continue
                    apply_condition(
                        objetivo_extra, Condition.PRONE, ctx, source=owner,
                        escape=EscapeCheck(abilities=("str", "dex"), dc=10,
                                           consumes_action=False))
                    _log_line(ctx,
                              f"{objetivo_extra.name} cae Derribado (Versatile Trickster, CD {dc})")
        elif efecto == "daze":
            sr = saving_throw(target, "con", dc, rng, ctx=ctx)
            sr = registrar_resistencia(ctx, target, sr)
            if sr.success:
                return
            self._daze_targets.append(target)
            _log_line(ctx, f"{target.name} queda Aturdido por Daze "
                           f"(CD {dc})")
        elif efecto == "obscure":
            sr = saving_throw(target, "dex", dc, rng, ctx=ctx)
            sr = registrar_resistencia(ctx, target, sr)
            if sr.success:
                return
            apply_condition(target, Condition.BLINDED, ctx, source=owner,
                            duration_rounds=1)
            _log_line(ctx, f"{target.name} queda Cegado (CD {dc})")
        elif efecto == "knock_out":
            sr = saving_throw(target, "con", dc, rng, ctx=ctx)
            sr = registrar_resistencia(ctx, target, sr)
            if sr.success:
                return
            apply_condition(
                target, Condition.UNCONSCIOUS, ctx, source=owner,
                duration_rounds=10, repeat_save=RepeatSave("con", dc),
                ends_on_damage=True)
            _log_line(ctx, f"{target.name} queda Inconsciente (CD {dc})")

    def golpe_de_suerte(self, attacker: Any, target: Any, atk: Any,
                        rango: Any, *, roll: int, total: int, ca: int,
                        hit: bool, ctx: Any = None, rng: Any = None,
                        log: Any = None):
        """Stroke of Luck (20): convierte un ataque fallido en un 20.

        Devuelve ``(hit, total, crit)`` o ``None``. Un ataque convertido
        en 20 es crítico si impacta. Un uso por combate; sin RNG si no
        es elegible.
        """
        if (attacker is not self.owner or hit or self.level < 20
                or self.stroke_used or rng is None):
            return None
        if pick(rng, ("no", "si")) == "no":
            return None
        self.stroke_used = True
        nuevo_total = int(total) - int(roll) + 20
        nuevo_hit = nuevo_total >= int(ca)
        _log_line(ctx, f"{getattr(attacker, 'name', attacker)} usa Golpe "
                       f"de Suerte: 20 natural")
        return (nuevo_hit, nuevo_total, bool(nuevo_hit))

    def after_failed_check(self, target: Any, ability: Any, result: Any,
                           ctx: Any = None):
        """Stroke of Luck (20): convierte una prueba fallida en un 20."""
        if (target is not self.owner or self.level < 20
                or self.stroke_used or ctx is None):
            return None
        rng = getattr(ctx, "rng", None)
        if rng is None or pick(rng, ("no", "si")) == "no":
            return None
        self.stroke_used = True
        total = 20 + int(result.bonus)
        _log_line(ctx, f"{getattr(target, 'name', target)} usa Golpe de "
                       f"Suerte en una prueba: 20 natural")
        return type(result)(
            ability=result.ability, dc=result.dc, rolls=[20],
            bonus=result.bonus, total=total, success=total >= result.dc,
            mode=result.mode, skill=getattr(result, "skill", None))

    def after_failed_save(self, target: Any, ability: Any, result: Any,
                          ctx: Any = None):
        """Stroke of Luck (20): convierte una salvación fallida en un 20."""
        if (target is not self.owner or self.level < 20
                or self.stroke_used or ctx is None):
            return None
        rng = getattr(ctx, "rng", None)
        if rng is None or pick(rng, ("no", "si")) == "no":
            return None
        self.stroke_used = True
        total = 20 + int(result.bonus)
        _log_line(ctx, f"{getattr(target, 'name', target)} usa Golpe de "
                       f"Suerte en una salvación: 20 natural")
        return type(result)(
            ability=result.ability, dc=result.dc, rolls=[20],
            bonus=result.bonus, total=total, success=total >= result.dc,
            mode=result.mode)

    def reducir_dano_recibido(self, attacker: Any, rango: Any, dmg: int,
                              *, ctx: Any = None, rng: Any = None,
                              log: Any = None) -> int:
        """Uncanny Dodge (5): reacción para reducir a la mitad el daño.

        Requiere reacción libre, ver al atacante y daño > 0; la decisión
        es ``pick`` «no»/«sí» (cero RNG si no es elegible). Comparte la
        reacción del turno con las demás reacciones del PJ. Redondeo
        hacia abajo.
        """
        owner = self.owner
        if (self.level < 5 or owner is None or attacker is owner
                or int(dmg) <= 0 or rng is None):
            return int(dmg)
        estado = getattr(owner, "state", None)
        if estado is None or bool(getattr(estado, "reaction_used", False)):
            return int(dmg)
        if not _ve_al_atacante(attacker):
            return int(dmg)
        if pick(rng, ("no", "si")) == "no":
            return int(dmg)
        estado.reaction_used = True
        reducido = int(dmg) // 2
        _log_line(ctx, f"{owner.name} usa Esquiva Asombrosa: "
                       f"{int(dmg)} -> {reducido} daño")
        return reducido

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

    def eludir_ventaja(self) -> bool:
        """Elusive (18): sin Ventaja contra el pícaro salvo Incapacitated."""
        if self.level < 18:
            return False
        owner = self.owner
        tracker = getattr(owner, "conditions", None)
        try:
            if tracker is not None and tracker.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        return True

    def modify_check_modifiers(self, mods: CheckModifiers, target: Any,
                               ability: str, skill: str | None = None,
                               **kwargs: Any) -> None:
        """Reliable Talent (7): d20 mínimo 10 en habilidades competentes.

        Solo pruebas de habilidad (``skill`` no nulo) del propio dueño y
        con competencia o Expertise; se aplica como suelo del total, que
        es matemáticamente ``max(d20, 10) + bono`` sin tocar el RNG.
        """
        if (self.level < 7 or target is not self.owner
                or skill is None):
            return
        nombre = normalize_skill(skill)
        competentes = (set(getattr(target, "skill_proficiencies", None) or ())
                       | set(getattr(target, "skill_expertise", None) or ()))
        if nombre not in competentes:
            return
        suelo = 10 + int(target.skill_bonus(nombre))
        actual = mods.minimum_total
        mods.minimum_total = suelo if actual is None else max(actual, suelo)


def _rasgo(actor: Any) -> RogueFeatures | None:
    """Primer ``RogueFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, RogueFeatures):
            return trait
    return None


def _marca_permite_sneak(attacker: Any, target: Any, ctx: Any) -> bool:
    """¿Algún rasgo del atacante marca al objetivo para Sneak Attack?

    Duck-typing para subclases (Insightful Fighting): el primer método
    ``marca_permite_sneak(target, ctx)`` que devuelva True habilita el
    Sneak Attack sin Ventaja. Sin rasgo que lo defina no se consume RNG.
    """
    for trait in getattr(attacker, "traits", None) or ():
        metodo = getattr(trait, "marca_permite_sneak", None)
        if metodo is not None and metodo(target, ctx):
            return True
    return False


def _permite_stealth_attack(attacker: Any, ctx: Any) -> bool:
    """¿Algún rasgo del atacante habilita Stealth Attack (Thief 9)?

    Duck-typing: sin rasgo que defina ``permite_stealth_attack(ctx)`` no
    se ofrece el efecto y no se consume RNG.
    """
    for trait in getattr(attacker, "traits", None) or ():
        metodo = getattr(trait, "permite_stealth_attack", None)
        if metodo is not None and metodo(ctx):
            return True
    return False


def _resolver_stealth_attack(attacker: Any, ctx: Any, rng: Any) -> None:
    """Aplica el efecto Stealth Attack del rasgo que lo definió.

    Devuelve el control al primer rasgo con
    ``resolver_stealth_attack(ctx, rng)``; sin rasgo no hace nada.
    """
    for trait in getattr(attacker, "traits", None) or ():
        metodo = getattr(trait, "resolver_stealth_attack", None)
        if metodo is not None:
            metodo(ctx, rng)
            return


def _dano_ojo_debilidad(attacker: Any, target: Any, ctx: Any, rng: Any,
                        crit: bool) -> int:
    """Daño extra de subclase al Sneak Attack (Eye for Weakness).

    Duck-typing: el primer método ``dano_ojo_debilidad(target, ctx, rng,
    crit)`` devuelve los dados aparte que correspondan (0 si no aplica).
    """
    for trait in getattr(attacker, "traits", None) or ():
        metodo = getattr(trait, "dano_ojo_debilidad", None)
        if metodo is not None:
            extra = metodo(target, ctx, rng, crit=crit)
            if extra:
                return int(extra)
    return 0


def _es_arma_apta(atk: Any, rango: Any) -> bool:
    """¿El ataque usa arma Finesse o es a distancia? (Sneak Attack)."""
    if atk is None or bool(getattr(atk, "spell_attack", False)):
        return False
    props = {str(p).strip().lower()
             for p in (getattr(atk, "properties", None) or ())}
    return "finesse" in props or rango == AttackRange.RANGED


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in ROGUE_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Pícaro: "
                f"opciones {sorted(ROGUE_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_expertise(pj, lvl: int, expertise, rng) -> list[str]:
    """Valida o elige al azar las habilidades con Expertise."""
    competentes = set(getattr(pj, "skill_proficiencies", None) or ())
    cupo = expertise_count(lvl)
    if expertise:
        elegidas = []
        for habilidad in expertise:
            nombre = normalize_skill(habilidad)
            if nombre not in competentes:
                raise ValueError(
                    f"Expertise requiere competencia previa en {nombre!r}."
                )
            if nombre not in elegidas:
                elegidas.append(nombre)
        if len(elegidas) > cupo:
            raise ValueError(
                f"Expertise permite {cupo} habilidades en nivel {lvl}: "
                f"{len(elegidas)} indicadas."
            )
        return elegidas
    return [str(x) for x in sample(rng, sorted(competentes), cupo)]


def apply_rogue(pj, skills=(), level=None, rng=None, expertise=(),
                poisoner_kit=False) -> RogueFeatures:
    """Aplica la clase Pícaro a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Destreza e Inteligencia, herramientas
    de ladrón, las habilidades indicadas (validadas contra la lista de
    la clase) y Sabiduría/Carisma desde nivel 15. Añade Expertise y
    Maestría con Armas. No toca PG, CA ni ataques: el PJ llega con sus
    características finales.
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(20, int(lvl))) if lvl is not None else MIN_LEVEL
    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(ROGUE_SAVES)
    )
    if lvl >= 15:  # Slippery Mind.
        pj.save_proficiencies |= {"wis", "cha"}
    pj.tool_proficiencies = (
        set(pj.tool_proficiencies or set())
        | {normalize_tool("Thieves' Tools")}
    )
    nuevas = _validar_habilidades(skills)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | nuevas
    )
    azar = rng if rng is not None else _RNG_CREACION
    trait = RogueFeatures(name="Pícaro", level=lvl,
                          poisoner_kit=bool(poisoner_kit))
    trait.owner = pj
    trait.expertise = _elegir_expertise(pj, lvl, expertise, azar)
    pj.skill_expertise = (
        set(pj.skill_expertise or set()) | set(trait.expertise)
    )
    trait.maestrias = asignar_maestrias(
        pj, azar, rogue_weapon_mastery_count(lvl))
    # Import diferido: actions.py importa este módulo en su nivel.
    from .actions import CunningHideAction, SteadyAimAction
    acciones = []
    if lvl >= 2:  # Cunning Action.
        acciones.append(CunningHideAction())
    if lvl >= 3:  # Steady Aim.
        acciones.append(SteadyAimAction())
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


__all__ = ["RogueFeatures", "apply_rogue"]
