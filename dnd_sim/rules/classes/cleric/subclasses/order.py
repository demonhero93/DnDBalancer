"""Subclase Order Domain (Dominio del Orden, TCoE 2014).

Rasgos por nivel:
- **Bonus Proficiencies** (3): competencia con armadura pesada e Intimidation o
  Persuasion. Dato sin efecto (no hay pruebas de habilidad en combate).
- **Voice of Authority** (3): al lanzar hechizo con espacio (slot >= 1) que
  tiene como objetivo a un aliado (incluido el Clérigo), ese aliado puede usar
  su reacción para hacer UN ataque con arma contra un enemigo que elija el
  Clérigo. Usa hook ``after_spell_cast``.
- **Domain Spells** (3): hechizos de dominio siempre preparados (tabla
  ORDER_DOMAIN_SPELLS). No cuentan contra el límite de preparados.
- **Channel Divinity: Order's Demand** (3): acción, gasta 1 uso CD. Enemigos
  a ≤30 ft (cobertura 1.0) salvación SAB; fallo = Encantado por el Clérigo
  hasta el final de su siguiente turno o hasta recibir daño.
- **Embodiment of the Law** (6): al lanzar hechizo de escuela ENCANTAMIENTO
  con tiempo normal 1 acción, puede cambiarlo a acción adicional. Usos =
  max(1, mod SAB); se recargan en ``reset()``.
- **Divine Strike** (8): 1d8 daño psíquico extra al impactar con arma (2d8
  desde nivel 14). Reutiliza el Divine Strike de Blessed Strikes (misma
  contabilidad "una vez por turno", mismo crítico). Tipo fijo: psíquico.
- **Order's Wrath** (17): al infligir Divine Strike, maldice al objetivo hasta
  el inicio del siguiente turno del Clérigo. La siguiente vez que un ALIADO
  (distinto del Clérigo) impacte a la criatura maldita, hace 2d8 psíquicos
  extra (duplicados en crítico) y la maldición termina.

Decisiones de simulación:
- Sin posiciones: "a ≤30 pies" = cobertura 1.0 (todos los enemigos válidos).
- Voice of Authority: el aliado elegido decide si usa la reacción con la
  política de reacciones del proyecto (``state.reaction_used``). Objetivo del
  ataque = ``pick`` uniforme entre enemigos vivos. Un solo ataque (sin Extra
  Attack). Consume la reacción del aliado.
- Order's Demand: elige a todos los enemigos válidos; solo enemigos. Encantado
  termina al daño o al final del siguiente turno del Clérigo (duración 1 ronda
  en términos de motor: expira al inicio del turno del Clérigo). El encantado
  no puede elegir al Clérigo como objetivo (regla CHARMED del motor).
- Embodiment of the Law: se ofrece como variante "lanzar X como acción
  adicional (gasta 1 uso)" además de "lanzar X como acción". Compite por
  ``pick`` uniforme. Respeta regla R5 (tras acción adicional solo truco 1
  acción). Solo para hechizos de encantamiento con tiempo normal 1 acción.
- Divine Strike psíquico: habilitado desde nivel 8 (también si el PJ eligió
  Potent Spellcasting). Fija tipo de daño a PSÍQUICO. No hay dos Divine
  Strike por turno.
- Order's Wrath: se dispara siempre al infligir Divine Strike del dominio
  (sin decisión). Cuenta cualquier ataque de aliado que impacte (arma o
  ataque de hechizo con tirada). No cuenta daño sin tirada (salvaciones,
  áreas). Incluye el ataque por reacción de Voice of Authority.
- 1 minuto = 10 rondas.
- Hechizos filtrados (dato sin efecto): Command, Zone of Truth, Slow,
  Compulsion, Locate Creature, Commune, Dominate Person.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    CLERIC_SUBCLASS_LEVEL,
    MAX_LEVEL,
    MIN_LEVEL,
    ORDER_DOMAIN_SPELLS,
    spell_save_dc,
)
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ..features import ClericFeatures, _rasgo
from ....spells.caster import PCSpellcasting
from ....conditions import Condition, apply_condition
from ....traits.base import Trait
from ...common import _es_aliado_vivo, _cobertura

_RNG_CREACION = random.Random(0)


# Hechizos de Order Domain que SÍ tienen efecto en combate y deben añadirse
# aunque el parser los marque como "utility" (el parser a veces falla con la API).
_ORDER_DOMAIN_SUPPORTED: set[str] = {
    "heroism",
    "hold-person",
    "mass-healing-word",  # ya existente (Life Domain)
}


@dataclass


@dataclass
class OrderFeatures(Trait):
    """Rasgos del Dominio del Orden y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Bonus Proficiencies (3): competencia armadura pesada + Intimidation/Persuasion (dato)
    bonus_proficiencies_data: bool = False

    # Voice of Authority (3): no hay estado persistente, se dispara en after_spell_cast

    # Channel Divinity: Order's Demand (3)
    order_demand_data: bool = False

    # Embodiment of the Law (6): usos = max(1, mod SAB)
    embodiment_max: int = 0
    embodiment_current: int = 0

    # Divine Strike (8/14): daño psíquico, reutiliza Blessed Strikes
    # Order's Wrath (17): maldición activa (objetivo, ronda de expiración)
    _wrath_target: Any = field(default=None, repr=False)
    _wrath_expires_round: int = 0

    def reset(self) -> None:
        """Un combate nuevo: recarga reservas y limpia estado."""
        from ...cleric import _proficiency_bonus
        wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
        self.embodiment_max = max(1, wis_mod)
        self.embodiment_current = self.embodiment_max
        self._wrath_target = None
        self._wrath_expires_round = 0

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: expira Order's Wrath al inicio del turno del Clérigo."""
        if actor is not self.owner:
            return
        # Order's Wrath expira al inicio del siguiente turno del Clérigo
        if self._wrath_target is not None and ctx is not None:
            if getattr(ctx, "round", 0) >= self._wrath_expires_round:
                self._limpiar_maldicion(ctx)

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Comprobar fin de Order's Demand (Encantado termina al final del siguiente turno del Clérigo)."""
        # Order's Demand dura hasta el final del siguiente turno del Clérigo
        # Se gestiona mediante duration_rounds=1 en apply_condition

    def _limpiar_maldicion(self, ctx: Any = None) -> None:
        """Limpia la maldición de Order's Wrath."""
        if self._wrath_target is not None:
            _log_line(ctx, f"Order's Wrath en {self._wrath_target.name} expira")
            self._wrath_target = None
            self._wrath_expires_round = 0

    def order_wrath_marcar(self, objetivo: Any, ctx: Any) -> None:
        """Marca un objetivo con Order's Wrath (dura hasta inicio siguiente turno del Clérigo)."""
        self._wrath_target = objetivo
        # Expira al inicio del siguiente turno del Clérigo (ronda actual + 1)
        if ctx is not None:
            self._wrath_expires_round = ctx.round + 1
        _log_line(ctx, f"Order's Wrath: {objetivo.name} maldito hasta inicio del siguiente turno del Clérigo")

    def order_wrath_consumir(self, atacante: Any, objetivo: Any, ctx: Any, rng: Any) -> int:
        """Si el atacante es un aliado (distinto del Clérigo) y el objetivo está maldito,
        consume la maldición e inflige 2d8 psíquicos extra. Devuelve el daño extra (0 si no aplica)."""
        if self._wrath_target is not objetivo:
            return 0
        # El atacante debe ser aliado del Clérigo y distinto del Clérigo
        owner = self.owner
        if owner is None or atacante is owner:
            return 0
        try:
            if owner.is_hostile_to(atacante):
                return 0
        except Exception:
            return 0
        # Consumir maldición
        _log_line(ctx, f"Order's Wrath consumida por {atacante.name} contra {objetivo.name}")
        self._limpiar_maldicion(ctx)
        # 2d8 psíquico, crítico duplica dados
        crit = bool(getattr(ctx, "crit", False)) if ctx else False
        return roll_dice("2d8", rng, crit=crit)

    # --- Divine Strike psíquico (nivel 8/14) ---
    # Reutiliza el contador "una vez por turno" de Blessed Strikes
    # pero fija el tipo de daño a PSÍQUICO y habilita desde nivel 8

    def can_divine_strike_order(self, attacker: Any, atk: Any, ctx: Any = None,
                                rng: Any = None) -> bool:
        """¿Puede usar el Divine Strike psíquico del Order Domain?
        Nivel >= 8, arma (no hechizo), flag de turno libre (reutiliza el de base)."""
        if (self.level < 8
                or attacker is not self.owner
                or rng is None
                or atk is None
                or getattr(atk, "spell_attack", False)):
            return False
        # Verificar que el contador base no esté usado (compartido)
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None:
            return False
        # Si ya usó Divine Strike este turno (base o domain), no puede
        if rasgo_base.divine_strike_used_this_turn:
            return False
        return True

    def apply_divine_strike_order(self, target: Any, ctx: Any = None,
                                  rng: Any = None) -> int:
        """Aplica Divine Strike psíquico: +Xd8 psíquico (sin pick).
        Crítico duplica dados. Marca used_this_turn en el rasgo base."""
        from .....core.classes import divine_strike_dice
        dice = divine_strike_dice(self.level)  # "1d8" (7-13) o "2d8" (14+)
        if dice == "0d8":
            return 0
        crit = bool(getattr(ctx, "crit", False)) if ctx else False
        daño = roll_dice(dice, rng, crit=crit)
        # Marcar como usado en el rasgo base (compartido)
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is not None:
            rasgo_base.divine_strike_used_this_turn = True
        # Improved Blessed Strikes (nivel 14): PG temporales = 2 * mod SAB
        # Solo si el rasgo base tiene la opción divine_strike
        if self.level >= 14:
            rasgo_base = None
            for trait in getattr(self.owner, "traits", None) or ():
                if isinstance(trait, ClericFeatures):
                    rasgo_base = trait
                    break
            if (rasgo_base is not None
                    and rasgo_base.blessed_strikes == "divine_strike"):
                wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
                temp_hp = max(1, 2 * wis_mod)
                actual = int(getattr(self.owner, "temp_hp", 0) or 0)
                self.owner.temp_hp = max(actual, temp_hp)
                _log_line(ctx, f"  Improved Blessed Strikes: {self.owner.name} gana "
                               f"{temp_hp} PG temporales (total {self.owner.temp_hp})")
        return daño

    def after_dealing_hit_order(self, target: Any, attacker: Any, rango: Any,
                                ctx: Any = None, atk: Any = None,
                                damage: int | None = None) -> None:
        """Divine Strike psíquico: una vez por turno al impactar con arma.
        También marca Order's Wrath si impacta."""
        if not self.can_divine_strike_order(attacker, atk, ctx, getattr(ctx, "rng", None)):
            return
        if int(damage or 0) <= 0:
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return
        daño_extra = self.apply_divine_strike_order(target, ctx, rng)
        if daño_extra > 0:
            from ....damage import apply_damage_modifiers, inflict_damage
            from .....core.enums import DamageType, parse_damage_type
            dt = parse_damage_type("psychic")
            daño_final = apply_damage_modifiers(daño_extra, dt, target, magical=True)
            inflict_damage(target, daño_final, dt, source=attacker, ctx=ctx, rng=rng, magical=True)
            _log_line(ctx, f"{attacker.name} Divine Strike (psíquico): {daño_final} daño extra")
            # Order's Wrath: marcar objetivo para el rider
            self.order_wrath_marcar(target, ctx)

    def can_use_order_demand(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Order's Demand? (nivel 3+, uso CD, enemigos no inmunes/encantados)."""
        if self.level < 3 or rng is None:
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
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        # Debe haber al menos un enemigo elegible (no inmune a Encantado, no ya encantado por el Clérigo)
        return bool(self._elegibles_order_demand(ctx))

    def _elegibles_order_demand(self, ctx: Any) -> list[Any]:
        """Enemigos vivos no inmunes a Encantado y no ya encantados por el Clérigo."""
        if not ctx or not hasattr(ctx, "combatants"):
            return []
        owner = self.owner
        res = []
        for c in ctx.combatants:
            if c is owner:
                continue
            if not getattr(c, "alive", True):
                continue
            # Debe ser hostil (enemigo)
            try:
                if not owner.is_hostile_to(c):
                    continue
            except Exception:
                continue
            # No inmune a Encantado
            try:
                if c.conditions.has(Condition.CHARMED):
                    # Verificar si ya está encantado por este Clérigo
                    for inst in c.conditions.instances:
                        if inst.condition is Condition.CHARMED and inst.source is owner:
                            continue
            except Exception:
                pass
            # Nota: inmunidad a condiciones se modelaría en el monstruo; aquí asumimos que no hay inmunidad
            res.append(c)
        return res

    def apply_order_demand(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Order's Demand: Encantado hasta final siguiente turno del Clérigo o daño."""
        owner = self.owner
        elegibles = self._elegibles_order_demand(ctx)
        if not elegibles:
            return
        # Gasta uso de CD (lo hace la acción ChannelDivinityAction)
        # Aplicar Encantado a todos los elegibles
        for objetivo in elegibles:
            apply_condition(objetivo, Condition.CHARMED, ctx, source=owner,
                            duration_rounds=1, ends_on_damage=True)
        _log_line(ctx, f"{owner.name} usa Order's Demand: {len(elegibles)} enemigos Encantados")

    def embodiment_usos_disponibles(self) -> int:
        return self.embodiment_current

    def can_use_embodiment(self, spell: Any) -> bool:
        """¿El hechizo es elegible para Embodiment of the Law?
        - Escuela encantamiento (enchantment)
        - Tiempo de lanzamiento normal: 1 acción
        - Nivel de espacio >= 1 (se verifica en la acción)
        """
        if self.level < 6:
            return False
        if self.embodiment_current <= 0:
            return False
        # Verificar escuela del hechizo
        school = getattr(spell, "school", None)
        if school != "enchantment":
            return False
        # Verificar tiempo de lanzamiento normal = 1 acción
        casting_time = getattr(spell, "casting_time", "")
        if "bonus action" in casting_time.lower() or "reaction" in casting_time.lower():
            return False
        # "1 action" o "action" normal
        return True

    def use_embodiment(self) -> None:
        """Gasta un uso de Embodiment of the Law."""
        if self.embodiment_current > 0:
            self.embodiment_current -= 1


def apply_order(pj: Any, level: int | None = None, rng: Any = None,
                lista: Any = None) -> OrderFeatures:
    """Aplica el Dominio del Orden al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``OrderFeatures`` en ``pj.traits``.
    - Añade opción "Order's Demand" a Channel Divinity (en actions.py se engancha).

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Order Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = OrderFeatures(name="Order Domain", level=lvl)
    trait.owner = pj
    # Registrar datos sin efecto
    trait.bonus_proficiencies_data = (lvl >= 3)
    trait.order_demand_data = (lvl >= 3)

    # Registrar hook after_spell_cast en el rasgo base (duck-typing) para Voice of Authority
    _encadenar_after_spell_cast(rasgo_base, trait)

    # Registrar hook after_dealing_hit para Order's Wrath (se dispara al infligir Divine Strike)
    _encadenar_after_dealing_hit(rasgo_base, trait)

    # Embodiment of the Law (nivel 6): añadir acción de acción adicional
    if lvl >= 6:
        from ....spells.actions import EmbodimentOfLawAction
        pj.actions.append(EmbodimentOfLawAction())

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Order Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import ORDER_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction
    from ....spells.actions import HeroismAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in ORDER_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Buscar en lista_clase los hechizos con esos índices
    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and (hechizo_soportado(spell) or idx in _ORDER_DOMAIN_SUPPORTED):
            # Verificar que no esté ya preparado
            ya_preparado = any(getattr(s, "index", None) == idx
                               for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)
                # Para Heroism: usar acción custom en lugar de PJSpellAction genérica
                if idx == "heroism":
                    heroism_action = HeroismAction(spell=spell)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(heroism_action)
                else:
                    # También crear PJSpellAction para el hechizo y añadir a pj.actions
                    pj_action = PJSpellAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(pj_action)


def _encadenar_after_spell_cast(base: ClericFeatures, domain: OrderFeatures) -> None:
    """Encadena after_spell_cast de OrderFeatures tras el de ClericFeatures (Voice of Authority)."""
    original = base.after_spell_cast

    def encadenado(actor: Any, spell: Any, slot_level: int, ctx: Any = None) -> None:
        if original:
            original(actor, spell, slot_level, ctx)
        # Voice of Authority: disparar tras lanzar hechizo con espacio que apunte a aliado
        domain._voice_of_authority(actor, spell, slot_level, ctx)

    base.after_spell_cast = encadenado


# --- Order's Wrath ---

def _order_wrath_on_divine_strike(self: OrderFeatures, target: Any, attacker: Any,
                                  ctx: Any, atk: Any, damage: int | None) -> None:
    """Se dispara tras infligir Divine Strike: marca objetivo con Order's Wrath."""
    if attacker is not self.owner:
        return
    # Verificar que fue Divine Strike del dominio (psíquico) el que impactó
    # El Divine Strike base ya se ejecutó en after_dealing_hit; aquí solo marcamos
    # Asumimos que si hay damage > 0 y el atacante es el Clérigo Order, fue Divine Strike
    if damage and damage > 0:
        self.order_wrath_marcar(target, ctx)


def _encadenar_after_dealing_hit(base: ClericFeatures, domain: OrderFeatures) -> None:
    """Encadena after_dealing_hit para Divine Strike psíquico + Order's Wrath.
    Para Order Domain nivel 8+: reemplaza el Divine Strike base (necrotic/radiant)
    por el psíquico, reutilizando el contador 'una vez por turno'."""
    original = base.after_dealing_hit

    def encadenado(target: Any, attacker: Any, rango: Any,
                   ctx: Any = None, atk: Any = None,
                   damage: int | None = None) -> None:
        # Primero: intentar Divine Strike psíquico del Order Domain (nivel 8+)
        # Si aplica, lo ejecuta y NO llama al original (evita doble Divine Strike)
        if domain.can_divine_strike_order(attacker, atk, ctx, getattr(ctx, "rng", None)):
            domain.after_dealing_hit_order(target, attacker, rango, ctx, atk, damage)
            return
        # Si no aplica Order Domain DS, llamar al original (base Cleric DS u otros)
        if original:
            original(target, attacker, rango, ctx, atk, damage)
        # Order's Wrath: si el Divine Strike del dominio impactó, marcar objetivo
        # (ya se marca dentro de after_dealing_hit_order)
        # Nota: el original también puede disparar Order's Wrath si es base DS
        _order_wrath_on_divine_strike(domain, target, attacker, ctx, atk, damage)

    base.after_dealing_hit = encadenado


# --- Voice of Authority ---

def _voice_of_authority(self: OrderFeatures, actor: Any, spell: Any, slot_level: int,
                        ctx: Any = None) -> None:
    """Voice of Authority: al lanzar hechizo con slot >= 1 que apunta a aliado,
    ese aliado puede usar reacción para atacar a un enemigo."""
    if actor is not self.owner:
        return
    if slot_level is None or slot_level < 1:
        return  # solo hechizos con espacio (no trucos, no Divine Intervention, no Divine Spark)
    if not getattr(spell, "heal", None) and not _hechizo_apunta_a_aliado(spell, actor, ctx):
        return  # solo hechizos que tienen al menos un aliado como objetivo (curación, buff, etc.)

    owner = self.owner
    if owner is None:
        return

    # Encontrar aliados objetivo del hechizo que tengan reacción libre y arma
    aliados_elegibles = _aliados_para_voice_of_authority(owner, ctx)
    if not aliados_elegibles:
        return

    # Clérigo elige un aliado (pick uniforme)
    aliado_elegido = pick(ctx.rng, aliados_elegibles) if len(aliados_elegibles) > 1 else aliados_elegibles[0]

    # El aliado decide si usa su reacción (política de reacciones del proyecto)
    # Verificar state.reaction_used
    if getattr(aliado_elegido.state, "reaction_used", False):
        return  # reacción ya usada esta ronda

    # Encontrar enemigos vivos
    enemigos = _enemigos_vivos(owner, ctx)
    if not enemigos:
        return

    # Objetivo del ataque: pick uniforme entre enemigos vivos
    objetivo = pick(ctx.rng, enemigos) if len(enemigos) > 1 else enemigos[0]

    # Aliado hace UN ataque con arma (sin Extra Attack)
    _aliado_ataca_con_arma(aliado_elegido, objetivo, ctx)


def _hechizo_apunta_a_aliado(spell: Any, caster: Any, ctx: Any) -> bool:
    """Verifica si el hechizo tiene al menos un aliado como objetivo potencial.
    Heurística: hechizos de curación (heal=True), buffs conocidos (bless, heroism, aid, etc.).
    """
    # Hechizos de curación explícitos
    if getattr(spell, "heal", None):
        return True
    # Hechizos de buff conocidos por índice
    idx = getattr(spell, "index", "")
    buff_spells = {"bless", "heroism", "aid", "mass-healing-word", "prayer-of-healing",
                   "aura-of-vitality", "aura-of-life", "death-ward", "beacon-of-hope"}
    if idx in buff_spells:
        return True
    return False


def _aliados_para_voice_of_authority(owner: Any, ctx: Any) -> list[Any]:
    """Aliados objetivo del hechizo que pueden atacar: reacción libre, arma, no Incapacitado."""
    if not ctx or not hasattr(ctx, "combatants"):
        return []
    res = []
    for c in ctx.combatants:
        if c is owner:
            continue
        if not _es_aliado_vivo(owner, c):
            continue
        # No Incapacitado
        try:
            if c.conditions.has(Condition.INCAPACITATED):
                continue
        except Exception:
            pass
        # Reacción libre
        if getattr(c.state, "reaction_used", False):
            continue
        # Tiene al menos un arma con la que atacar
        armas = _armas_propias(c)
        if not armas:
            continue
        res.append(c)
    return res


def _enemigos_vivos(owner: Any, ctx: Any) -> list[Any]:
    """Enemigos vivos del dueño."""
    if not ctx or not hasattr(ctx, "combatants"):
        return []
    res = []
    for c in ctx.combatants:
        if c is owner:
            continue
        if not getattr(c, "alive", True):
            continue
        try:
            if owner.is_hostile_to(c):
                res.append(c)
        except Exception:
            pass
    return res


def _aliado_ataca_con_arma(aliado: Any, objetivo: Any, ctx: Any) -> None:
    """El aliado hace un ataque con arma contra el objetivo (consume reacción)."""
    from ....model.actions import AttackEntry
    from .....core.dice import roll_dice
    from ....damage import apply_damage_modifiers, inflict_damage
    from .....core.enums import DamageType, parse_damage_type

    # Elegir arma (el motor ya tiene lógica para elegir arma)
    armas = _armas_propias(aliado)
    if not armas:
        return
    # Usar la primera arma (simplificación: pick uniforme si varias)
    arma = armas[0] if len(armas) == 1 else pick(ctx.rng, armas)

    # Marcar reacción usada
    aliado.state.reaction_used = True

    # Resolver ataque (simplificado: tirada de ataque + daño)
    # Nota: esto es una simplificación; el motor completo está en engine/combat/attack.py
    # Para Voice of Authority usamos attack_roll del motor
    from engine.combat.attack import attack_roll
    atk_entry = AttackEntry(
        name=arma.name,
        damage=arma.damage,
        ability=arma.ability,
        range_type=getattr(arma, "range_type", "melee"),
        attack_bonus=getattr(arma, "attack_bonus", None),
        damage_bonus=getattr(arma, "damage_bonus", None),
        mastery=getattr(arma, "mastery", None),
        spell_attack=False,
        magical=getattr(arma, "magical", False),
    )
    # Usar attack_roll del motor
    attack_roll(aliado, objetivo, atk_entry, ctx)
    _log_line(ctx, f"Voice of Authority: {aliado.name} ataca a {objetivo.name} con {arma.name} (reacción)")


def _armas_propias(criatura: Any) -> tuple:
    """Armas propias: attacks, o weapons junto a dynamic_weapons."""
    ataques = list(getattr(criatura, "attacks", None) or []) or (
        list(getattr(criatura, "weapons", None) or [])
        + list(getattr(criatura, "dynamic_weapons", None) or []))
    return tuple(ataques)


__all__ = ["OrderFeatures", "apply_order"]