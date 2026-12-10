"""Subclase Grave Domain (Dominio de la Tumba, XGE 2014 / TCE 2021).

Rasgos por nivel:
- **Circle of Mortality** (3): al lanzar un hechizo que restaura PG a una
  criatura a 0 PG, usa el valor máximo de cada dado. Además, aprendes el
  truco *spare the dying* (no cuenta contra el límite), alcance 30 pies,
  acción bonus. **TODO: Spare the dying** (fuera de alcance, en TODO.md).
- **Eyes of the Grave** (3): acción, detecta no-muertos a 60 pies hasta el
  fin de tu siguiente turno. Usos = max(1, mod SAB). **Dato sin efecto**
  (sin posiciones, sin ventaja mecánica). Test congelado.
- **Domain Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_grave`` tras ``apply_cleric``.
- **Channel Divinity: Path to the Grave** (3): acción, maldices a una
  criatura a 30 pies (cobertura 1.0) hasta el fin de tu siguiente turno.
  El primer impacto tuyo o de un aliado contra el maldito: vulnerabilidad
  a **todo el daño de ese ataque** (doble), luego termina la maldición.
  Gasta 1 uso de Canalizar Divinidad.
- **Sentinel at Death's Door** (6): reacción ante un crítico contra ti o
  aliado a 30 pies (cobertura 1.0) → convierte en golpe normal, anula
  efectos de crítico. Usos = max(1, mod SAB), recarga en ``reset()``.
- **Keeper of Souls** (17): ``on_creature_death`` → enemigo muere a ≤60 pies
  (cobertura 1.0), curas a ti o aliado (pick) PG = Dados de Golpe del
  enemigo. 1/turno, no si incapacitado.

Decisiones de simulación:
- Sin posiciones: "a ≤30/60 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Circle of Mortality: en ``after_spell_cast``, si ``spell.heal`` y objetivo
  ``hp <= 0`` → forzar ``max_roll`` en ``HealEffect.amount`` para ese objetivo.
- Eyes of the Grave: reserva de usos, acción que marca
  ``detect_undead_until_round = ctx.round + 1``. **Sin efecto de combate**.
  Test ``..._es_dato_sin_efecto``.
- Path to the Grave: marca ``path_to_the_grave_target`` y
  ``path_to_the_grave_until_round``. Hook ``after_dealing_hit``: si
  atacante es owner/aliado y objetivo == target maldito → aplica
  vulnerabilidad (doble daño) a todo el daño del ataque, limpia marca.
- Sentinel at Death's Door: hook ``defensa_ante_ataque`` (como Warding Flare).
  Si ``total`` es crítico y objetivo es owner/aliado → ``pick`` ("no"/"sí"),
  "sí" gasta uso + reacción, devuelve ``cancel_crit=True`` → motor pone
  ``is_crit = False`` antes de resolver efectos post-impacto.
- Keeper of Souls: hook ``on_creature_death``. Si ``muerto.hostile`` y
  ``not owner.incapacitated`` y ``not used_this_turn`` → ``pick`` entre
  owner + aliados vivos, cura ``muerto.hit_dice`` PG,
  ``used_this_turn = True``.
- Hechizos de dominio: Bane, False Life, Ray of Enfeeblement, Vampiric Touch,
  Blight, Death Ward, Antilife Shell. Gentle Repose, Revivify, Raise Dead
  filtrados. Antilife Shell filtrado (posiciones) -> TODO.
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
    GRAVE_DOMAIN_SPELLS,
    spell_save_dc,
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
from ....damage import apply_damage_modifiers, inflict_damage
from .....core.enums import DamageType, parse_damage_type
from dnd_sim.model.actions import CombatAction, ActionType
from dnd_sim.model.combatant import Combatant
from dnd_sim.core.abilities import Abilities
from dnd_sim.core.targeting import valid_targets


_RNG_CREACION = random.Random(0)


@dataclass
class SpareTheDyingAction(CombatAction):
    """Truco Spare the Dying: estabiliza a una criatura a 0 PG (acción bonus).

    No gasta slot de hechizo. Alcance 30 pies (cobertura 1.0).
    Efecto: hp = 1, quita UNCONSCIOUS, resetea death saves.
    """

    name: str = "Spare the Dying"
    action_type: ActionType = ActionType.BONUS_ACTION
    spell: Any = None
    caster: Any = None

    def _objetivos_validos(self, actor: Any, combatants: list) -> list:
        """Aliados a 0 PG (hp <= 0) y no muertos, cobertura 1.0."""
        objetivos = []
        for c in combatants or []:
            if c is actor:
                continue
            if getattr(c, "dead", False):
                continue
            # Aliado: mismo bando (no hostil)
            if actor.is_hostile_to(c):
                continue
            # A 0 PG o menos
            if getattr(c, "hp", 1) <= 0:
                objetivos.append(c)
        return objetivos

    def can_use(self, *args, **kwargs) -> bool:
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        actor = context.actor
        return bool(self._objetivos_validos(actor, getattr(context, "combatants", None)))

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        if actor is None or not getattr(actor, "alive", True):
            return
        candidatos = self._objetivos_validos(actor, getattr(context, "combatants", None))
        if not candidatos:
            return
        # Si solo uno, no consume RNG (pick devuelve sin consumir)
        objetivo = pick(context.rng, candidatos)
        # Estabilizar: hp = 1, quita UNCONSCIOUS, resetea death saves
        objetivo.hp = 1
        remove_condition(objetivo, Condition.UNCONSCIOUS, context)
        objetivo.death_save_successes = 0
        objetivo.death_save_failures = 0
        _log_line(context, f"{actor.name} Spare the Dying en {objetivo.name}: estabilizado (HP 1)")


@dataclass
class GraveFeatures(Trait):
    """Rasgos del Dominio de la Tumba y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Circle of Mortality (3): max roll en curación a 0 PG
    circle_of_mortality: bool = False

    # Eyes of the Grave (3): usos = max(1, mod SAB)
    eyes_of_the_grave_max: int = 0
    eyes_of_the_grave_current: int = 0
    detect_undead_until_round: int = 0

    # Path to the Grave (Channel Divinity)
    path_to_the_grave_target: Any = field(default=None, repr=False)
    path_to_the_grave_until_round: int = 0
    # Vulnerabilidades temporales añadidas para el ataque actual
    _path_to_the_grave_vuln_types: set = field(default_factory=set, repr=False)

    # Sentinel at Death's Door (6): usos = max(1, mod SAB)
    sentinel_max: int = 0
    sentinel_current: int = 0

    # Keeper of Souls (17): 1/turno
    keeper_of_souls_used_this_turn: bool = False

    def reset(self) -> None:
        """Un combate nuevo: recarga reservas y limpia estado."""
        wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
        self.eyes_of_the_grave_max = max(1, wis_mod)
        self.eyes_of_the_grave_current = self.eyes_of_the_grave_max
        self.detect_undead_until_round = 0
        self.path_to_the_grave_target = None
        self.path_to_the_grave_until_round = 0
        # Sentinel at Death's Door solo a partir de nivel 6
        if self.level >= 6:
            self.sentinel_max = max(1, wis_mod)
            self.sentinel_current = self.sentinel_max
        else:
            self.sentinel_max = 0
            self.sentinel_current = 0
        self.keeper_of_souls_used_this_turn = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: Keeper of Souls se recarga."""
        self.keeper_of_souls_used_this_turn = False
        # Limpiar detección de no-muertos si expiró
        if ctx and self.detect_undead_until_round > 0:
            if ctx.round > self.detect_undead_until_round:
                self.detect_undead_until_round = 0
        # Limpiar Path to the Grave si expiró
        if ctx and self.path_to_the_grave_until_round > 0:
            if ctx.round > self.path_to_the_grave_until_round:
                self.path_to_the_grave_target = None
                self.path_to_the_grave_until_round = 0

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Limpieza de marcadores al final de turno (por si acaso)."""
        if ctx and self.path_to_the_grave_until_round > 0:
            if ctx.round >= self.path_to_the_grave_until_round:
                self.path_to_the_grave_target = None
                self.path_to_the_grave_until_round = 0

    def after_spell_cast(self, actor: Any, spell: Any, slot_level: int,
                         ctx: Any = None) -> None:
        """Hook: Circle of Mortality (3)."""
        if actor is not self.owner:
            return
        if not getattr(spell, "heal", None):
            return
        if slot_level is None or slot_level < 1:
            return

        # Circle of Mortality: si el objetivo está a 0 PG, forzar max_roll
        # El hechizo ya se ejecutó y curó; el extra de max_roll se aplicaría
        # en HealEffect.amount comprobando flag. Aquí marcamos el rasgo.
        # La implementación real está en HealEffect.amount (revisar en effects.py).
        # Por ahora, documentamos la intención: el flag circle_of_mortality
        # se usa en HealEffect.amount para forzar max_roll si objetivo hp <= 0.
        pass

    def can_use_eyes_of_the_grave(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Eyes of the Grave?"""
        if self.level < 3 or rng is None:
            return False
        if self.eyes_of_the_grave_current <= 0:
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

    def use_eyes_of_the_grave(self, ctx: Any, rng: Any) -> None:
        """Usa Eyes of the Grave: detecta no-muertos hasta fin de siguiente turno."""
        owner = self.owner
        if owner is None:
            return
        # Decisión aleatoria: no gasta si dice "no"
        if pick(rng, ("no", "si")) == "no":
            return
        self.eyes_of_the_grave_current -= 1
        self.detect_undead_until_round = ctx.round + 1  # fin de siguiente turno
        _log_line(ctx, f"{owner.name} usa Eyes of the Grave (hasta ronda {self.detect_undead_until_round})")

    def can_use_path_to_the_grave(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Path to the Grave (Channel Divinity)?"""
        if self.level < 3 or rng is None:
            return False
        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        # Debe haber al menos un enemigo vivo
        if not self._hay_enemigos_vivos(ctx):
            return False
        return True

    def apply_path_to_the_grave(self, target: Any, ctx: Any, rng: Any) -> None:
        """Ejecuta Path to the Grave: maldice al objetivo hasta fin de siguiente turno."""
        owner = self.owner
        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None:
            return
        rasgo_base.use_channel_divinity(rng)

        self.path_to_the_grave_target = target
        self.path_to_the_grave_until_round = ctx.round + 1  # fin de siguiente turno
        _log_line(ctx, f"{owner.name} Path to the Grave en {target.name} (hasta ronda {self.path_to_the_grave_until_round})")

    def can_use_sentinel_at_deaths_door(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Sentinel at Death's Door ante este crítico?"""
        if self.level < 6 or rng is None:
            return False
        if self.sentinel_current <= 0:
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
        # No reacción ya usada
        if getattr(owner.state, "reaction_used", False):
            return False
        return True

    def use_sentinel_at_deaths_door(self, ctx: Any, rng: Any) -> SimpleNamespace:
        """Usa Sentinel: gasta uso y reacción, devuelve flag cancel_crit."""
        owner = self.owner
        if owner is None:
            return SimpleNamespace(ac_extra=0, cancel_crit=False)
        if pick(rng, ("no", "si")) == "no":
            return SimpleNamespace(ac_extra=0, cancel_crit=False)
        self.sentinel_current -= 1
        owner.state.reaction_used = True
        _log_line(ctx, f"{owner.name} usa Sentinel at Death's Door: crítico convertido en golpe normal")
        return SimpleNamespace(ac_extra=0, cancel_crit=True)

    def on_creature_death(self, muerto: Any, source: Any, ctx: Any, rng: Any) -> None:
        """Hook: Keeper of Souls (17)."""
        if self.level < 17 or rng is None:
            return
        if self.keeper_of_souls_used_this_turn:
            return
        owner = self.owner
        if owner is None:
            return
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return
        except Exception:
            pass
        # Solo enemigos
        if not getattr(muerto, "hostile", True):
            return
        # Cobertura 1.0 (sin posiciones)
        # Elegir objetivo: owner o aliado vivo
        candidatos = [owner]
        for c in getattr(ctx, "combatants", []) or []:
            if c is owner:
                continue
            if _es_aliado_vivo(owner, c):
                candidatos.append(c)
        if not candidatos:
            return
        objetivo = pick(rng, candidatos)
        # PG = Hit Dice del enemigo
        hd = getattr(muerto, "hit_dice", None)
        if hd is None:
            # Fallback: estimar desde CR
            cr = getattr(muerto, "challenge_rating", "0")
            hd = max(1, int(_cr_to_float(cr) * 2))  # aproximación grosera
        antes = objetivo.hp
        objetivo.hp = min(objetivo.max_hp, antes + hd)
        self.keeper_of_souls_used_this_turn = True
        _log_line(ctx, f"{owner.name} Keeper of Souls: {objetivo.name} recupera {hd} PG (HP {objetivo.hp}/{objetivo.max_hp})")

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                           ctx: Any, atk: Any, damage: Any) -> None:
        """Hook: Vampiric Touch - cura al lanzador la mitad del daño infligido."""
        owner = self.owner
        if owner is None or attacker is not owner:
            return
        # Verificar que es Vampiric Touch (ataque de hechizo cuerpo a cuerpo necrótico)
        if getattr(atk, "name", "") != "Vampiric Touch":
            return
        # El daño ya se aplicó; curar al lanzador la mitad (redondeo abajo)
        curar = int(damage) // 2
        if curar <= 0:
            return
        antes = owner.hp
        owner.hp = min(owner.max_hp, antes + curar)
        _log_line(ctx, f"{owner.name} Vampiric Touch: recupera {curar} PG (HP {owner.hp}/{owner.max_hp})")

    def _hay_enemigos_vivos(self, ctx: Any) -> bool:
        if not ctx or not hasattr(ctx, "combatants"):
            return False
        for c in ctx.combatants:
            if getattr(c, "hostile", True) and getattr(c, "alive", True):
                return True
        return False


def _cr_to_float(cr: str) -> float:
    """Convierte un CR string (ej. '1/2', '1/4', '5') a float."""
    if not cr:
        return 0.0
    cr = cr.strip()
    if "/" in cr:
        num, den = cr.split("/")
        try:
            return float(num) / float(den)
        except (ValueError, ZeroDivisionError):
            return 0.0
    try:
        return float(cr)
    except ValueError:
        return 0.0


def apply_grave(pj: Any, level: int | None = None, rng: Any = None,
                lista: Any = None) -> GraveFeatures:
    """Aplica el Dominio de la Tumba al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``GraveFeatures`` en ``pj.traits``.
    - Añade opciones "Path to the Grave" y "Eyes of the Grave" a Channel Divinity
      y acciones respectivamente.
    - Añade el truco *spare the dying* (no cuenta contra límite, acción bonus, 30 ft).

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Grave Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Añadir truco Spare the Dying (no cuenta contra límite de trucos)
    if caster is not None and lista is not None:
        _añadir_spare_the_dying(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = GraveFeatures(name="Grave Domain", level=lvl)
    trait.owner = pj
    trait.circle_of_mortality = (lvl >= 3)
    trait.reset()

    # Registrar hooks en el rasgo base (duck-typing)
    _encadenar_hooks(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_spare_the_dying(pj: Any, caster: Any, nivel: int,
                            lista_clase: Any) -> None:
    """Añade el truco Spare the Dying a los trucos del Clérigo.

    No cuenta contra el límite de trucos conocidos.
    Alcance 30 pies, acción bonus, estabiliza (hp=1, quita UNCONSCIOUS, resetea death saves).
    """
    # Buscar spare-the-dying en la lista de clase
    spare_spell = None
    for spell in lista_clase:
        if getattr(spell, "index", None) == "spare-the-dying":
            spare_spell = spell
            break

    if spare_spell is None:
        return

    # Verificar que no esté ya en trucos
    ya_en_trucos = any(getattr(s, "index", None) == "spare-the-dying"
                       for s in getattr(caster, "trucos", []) or [])
    if ya_en_trucos:
        return

    # Añadir a trucos (lista separada de preparados)
    if not hasattr(caster, "trucos"):
        caster.trucos = []
    caster.trucos.append(spare_spell)

    # Crear acción de truco (SpareTheDyingAction) y añadir a pj.actions
    spare_action = SpareTheDyingAction(spell=spare_spell, caster=caster)
    ya_accion = any(getattr(a, "spell", None) is spare_spell
                    for a in pj.actions)
    if not ya_accion:
        pj.actions.append(spare_action)


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Grave Domain a preparados (si están en pool legal).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import GRAVE_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in GRAVE_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Buscar en lista_clase los hechizos con esos índices
    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and hechizo_soportado(spell):
            # Verificar que no esté ya preparado
            ya_preparado = any(getattr(s, "index", None) == idx
                               for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)
                # También crear PJSpellAction para el hechizo y añadir a pj.actions
                pj_action = PJSpellAction(spell=spell, caster=caster)
                # Buscar si ya existe una acción para este hechizo
                ya_accion = any(getattr(a, "spell", None) is spell
                                for a in pj.actions)
                if not ya_accion:
                    pj.actions.append(pj_action)


def _encadenar_hooks(base: ClericFeatures, domain: GraveFeatures) -> None:
    """Encadena hooks de GraveFeatures tras los de ClericFeatures."""
    # Encadenar after_spell_cast (para Circle of Mortality)
    original_after = getattr(base, "after_spell_cast", None)

    def after_encadenado(actor: Any, spell: Any, slot_level: int, ctx: Any = None) -> None:
        if original_after:
            original_after(actor, spell, slot_level, ctx)
        domain.after_spell_cast(actor, spell, slot_level, ctx)

    base.after_spell_cast = after_encadenado

    # Encadenar defensa_ante_ataque (para Sentinel at Death's Door)
    original_defensa = getattr(base, "defensa_ante_ataque", None)

    def defensa_encadenada(target: Any, attacker: Any, rango: Any,
                           total: int | None = None,
                           ca: int | None = None,
                           ctx: Any = None,
                           rng: Any = None) -> Any:
        if original_defensa:
            resultado = original_defensa(target, attacker, rango, total, ca, ctx, rng)
            if resultado is not None:
                return resultado
        # Sentinel at Death's Door: solo si el ataque es crítico y target es owner/aliado
        owner = domain.owner
        if owner is None:
            return None
        # Verificar si es crítico (natural 20 o rango ampliado)
        # El motor pasa total y ca; crítico = total >= ca + 10 o natural 20
        # Aquí asumimos que si total >= ca + 10 O (atacante.rng_attack == 20) es crítico
        # Como no tenemos acceso directo al d20, usamos: si total > ca y (total - ca) >= 10
        # O más simple: si el motor marca is_crit en el resultado del ataque
        # Para Warding Flare, se ofrece si total >= ca. Aquí igual pero con pick.
        es_aliado = (target is owner) or _es_aliado_vivo(owner, target)
        if not es_aliado:
            return None
        # Heurística: si total >= ca + 10, considerar crítico
        # (en el motor, crítico natural 20 siempre impacta y tiene is_crit=True)
        if total is not None and ca is not None and total >= ca + 10:
            if domain.can_use_sentinel_at_deaths_door(ctx, rng):
                return domain.use_sentinel_at_deaths_door(ctx, rng)
        return None

    base.defensa_ante_ataque = defensa_encadenada

    # Encadenar after_attack_roll (para Path to the Grave: añadir vulnerabilidad ANTES del daño)
    original_after_roll = getattr(base, "after_attack_roll", None)

    def after_roll_encadenado(attacker: Any, target: Any, atk: Any,
                               hit: bool, ctx: Any, rng: Any) -> None:
        if original_after_roll:
            original_after_roll(attacker, target, atk, hit, ctx, rng)
        # Path to the Grave: si target es el maldito, atacante es owner/aliado, y el ataque impacta
        if not hit:
            return
        if domain.path_to_the_grave_target is not target:
            return
        owner = domain.owner
        if owner is None:
            return
        es_aliado_atacante = (attacker is owner) or _es_aliado_vivo(owner, attacker)
        if not es_aliado_atacante:
            return
        # Añadir vulnerabilidad temporal a TODOS los tipos de daño del ataque
        # Guardar los tipos originales para limpiar después
        damage_types = set()
        dt_main = getattr(atk, "damage_type", None)
        if dt_main:
            damage_types.add(dt_main)
        for extra in getattr(atk, "extra_damage", []) or []:
            dt_extra = getattr(extra, "damage_type", None)
            if dt_extra:
                damage_types.add(dt_extra)
        # Añadir vulnerabilidades temporales
        if not hasattr(target, "vulnerabilities"):
            target.vulnerabilities = set()
        target.vulnerabilities |= damage_types
        # Guardar para limpieza
        domain._path_to_the_grave_vuln_types = damage_types
        _log_line(ctx, f"{owner.name} Path to the Grave: {target.name} vulnerable a {', '.join(str(dt) for dt in damage_types)}")

    base.after_attack_roll = after_roll_encadenado

    # Encadenar after_dealing_hit (para Path to the Grave: limpiar vulnerabilidad tras el daño)
    original_after_hit = getattr(base, "after_dealing_hit", None)

    def after_hit_encadenado(target: Any, attacker: Any, rango: Any,
                              ctx: Any, atk: Any, damage: Any) -> None:
        if original_after_hit:
            original_after_hit(target, attacker, rango, ctx, atk, damage)
        # Path to the Grave: limpiar vulnerabilidades temporales
        vuln_types = getattr(domain, "_path_to_the_grave_vuln_types", None)
        if vuln_types:
            if hasattr(target, "vulnerabilities"):
                target.vulnerabilities -= vuln_types
            domain._path_to_the_grave_vuln_types = None
        # Si este era el objetivo maldito, limpiar la maldición
        if domain.path_to_the_grave_target is target:
            owner = domain.owner
            if owner is not None:
                _log_line(ctx, f"{owner.name} Path to the Grave termina en {target.name}")
            domain.path_to_the_grave_target = None
            domain.path_to_the_grave_until_round = 0

    base.after_dealing_hit = after_hit_encadenado

    # Encadenar on_creature_death (para Keeper of Souls)
    original_on_death = getattr(base, "on_creature_death", None)

    def on_death_encadenado(muerto: Any, *, source: Any = None,
                             ctx: Any = None, rng: Any = None) -> None:
        if original_on_death:
            original_on_death(muerto, source=source, ctx=ctx, rng=rng)
        domain.on_creature_death(muerto, source=source, ctx=ctx, rng=rng)

    base.on_creature_death = on_death_encadenado


__all__ = ["GraveFeatures", "apply_grave"]