"""Subclase War Domain (Dominio de la Guerra, PHB 2024).

Rasgos por nivel:
- **War Priest** (1): acción bonus para hacer un ataque con arma. Usos = max(1, mod SAB).
  Recarga en descanso largo (reset de combate).
- **Channel Divinity: Guided Strike** (2): tras ver la tirada de ataque, +10 al resultado.
  Gasta 1 uso de Canalizar Divinidad.
- **Channel Divinity: War God's Blessing** (6): aliado a ≤30 pies (cobertura 1.0) gana +10
  a una tirada de ataque o salvación. Gasta 1 uso de Canalizar Divinidad.
- **Divine Strike** (8): una vez por turno, ataque con arma añade 1d8 daño radiante o
  necrótico (pick). Usa hook ``after_dealing_hit`` (Blessed Strikes = divine_strike).
- **Avatar of Battle** (17): resistencia a contundente/perforante/cortante no mágico;
  velocidad de vuelo = velocidad de tierra.

Decisiones de simulación:
- Sin posiciones: "a ≤30 pies" = cobertura 1.0 (todos los aliados válidos).
- War Priest: acción bonus, pick uniforme («no»/«sí»); «no» no gasta uso.
  El ataque usa el mismo arma que el ataque principal del turno (o pick si hay varias).
- Guided Strike: se dispara en hook ``after_attack_roll`` (nuevo) tras ver el total.
  Decisión ``pick`` uniforme («no»/«sí»); «no» no gasta uso CD.
- War God's Blessing: hook ``grant_attack_modifiers`` / ``grant_save_modifiers``.
  Elige un aliado al azar entre elegibles; +10 plano (no dado).
- Divine Strike: sobrescribe comportamiento base en ``after_dealing_hit`` para
  pick(radiant, necrotic) en lugar de pick(radiant, necrotic) del Cleric base.
  (Nota: War Domain PHB 2024 permite elegir radiante o necrótico igual que base).
- Avatar of Battle: resistencia a B/P/S no mágico via hook ``grant_damage_resistance``
  (nuevo, se añade en apply_war). Vuelo via hook ``grant_speed_modifiers``.
- 1 minuto = 10 rondas.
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
    WAR_DOMAIN_SPELLS,
    spell_save_dc,
    divine_strike_dice,
)
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ..features import ClericFeatures, _rasgo, _encadenar_hook
from ....spells.caster import PCSpellcasting
from ....conditions import Condition, apply_condition
from ....traits.base import Trait
from ...common import _es_aliado_vivo, _cobertura
from ....saves import saving_throw
from ....damage import apply_damage_modifiers, inflict_damage
from .....core.enums import DamageType, parse_damage_type


_RNG_CREACION = random.Random(0)


@dataclass
class WarFeatures(Trait):
    """Rasgos del Dominio de la Guerra y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # War Priest (1): acción bonus ataque, usos = max(1, mod SAB)
    war_priest_max: int = 0
    war_priest_current: int = 0

    # Guided Strike (2, CD): +10 a tirada de ataque tras ver resultado
    # War God's Blessing (6, CD): aliado +10 a ataque o salvación
    # Se gestionan via hooks en ClericFeatures (duck-typing)

    # Divine Strike (8): 1d8 radiante/necrótico una vez por turno
    divine_strike_data: bool = False
    _divine_strike_used_this_turn: bool = False

    # Avatar of Battle (17): resistencia a B/P/S no mágico + vuelo
    avatar_of_battle_data: bool = False

    def reset(self) -> None:
        """Un combate nuevo: recarga reservas y limpia estado."""
        owner = self.owner
        if owner is not None:
            wis_mod = owner.abilities.mod("wis")
            self.war_priest_max = max(1, wis_mod)
        else:
            self.war_priest_max = 1
        self.war_priest_current = self.war_priest_max
        self._divine_strike_used_this_turn = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: limpia flag Divine Strike."""
        if actor is self.owner:
            self._divine_strike_used_this_turn = False

    # --- War Priest (nivel 1) ---
    def can_war_priest(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar War Priest? (nivel 1+, usos disponibles, vivo, puede actuar)."""
        if self.level < 1 or rng is None:
            return False
        if self.war_priest_current <= 0:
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

    def apply_war_priest(self, ctx: Any, rng: Any) -> None:
        """Usa War Priest: ataque con arma como acción bonus."""
        owner = self.owner
        if owner is None:
            return

        # Decisión aleatoria: no gasta si dice "no"
        if pick(rng, ("no", "si")) == "no":
            return

        self.war_priest_current -= 1

        # Buscar arma del PJ (usar ataques disponibles)
        ataques = getattr(owner, "attacks", None)
        if not ataques:
            _log_line(ctx, f"{owner.name} War Priest: sin ataques disponibles")
            return

        # Elegir arma (pick si hay varias)
        arma = pick(rng, ataques)

        # Objetivo: enemigo al azar
        enemigos = []
        for c in getattr(ctx, "combatants", []) or []:
            if c is owner:
                continue
            if getattr(c, "hostile", True) and getattr(c, "alive", True):
                enemigos.append(c)

        if not enemigos:
            _log_line(ctx, f"{owner.name} War Priest: sin enemigos válidos")
            return

        objetivo = pick(rng, enemigos)

        # Ejecutar ataque con el arma elegida
        from dnd_sim.model.actions import AttackAction
        # El attacker se toma de context.actor, así que no hace falta pasarlo
        atk_action = AttackAction(attack=arma)
        # Temporalmente cambiar el actor del contexto para que sea el objetivo correcto
        # Pero AttackAction usa context.actor, así que necesitamos un contexto con el owner como actor
        # y el objetivo como target. AttackAction usa _living_enemies para elegir target.
        # Para War Priest, queremos atacar al objetivo específico que elegimos.
        # Crear un contexto modificado o usar attack_roll directamente.
        from dnd_sim.engine.combat import attack_roll
        attack_roll(owner, objetivo, arma, rng, ctx.log if ctx else None, ctx=ctx)

        _log_line(ctx, f"{owner.name} War Priest: ataque bonus con {arma.name} contra {objetivo.name}")

    # --- Channel Divinity: Guided Strike (nivel 2) ---
    def can_guided_strike(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Guided Strike? (nivel 2+, uso CD, vivo)."""
        if self.level < 2 or rng is None:
            return False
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

    def apply_guided_strike(self, attack_roll_total: int, ctx: Any, rng: Any) -> int:
        """Aplica Guided Strike: +10 a la tirada de ataque tras ver el resultado."""
        owner = self.owner
        if owner is None:
            return attack_roll_total

        # Decisión aleatoria: no gasta si dice "no"
        if pick(rng, ("no", "si")) == "no":
            return attack_roll_total

        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is not None:
            rasgo_base.use_channel_divinity(rng)

        nuevo_total = attack_roll_total + 10
        _log_line(ctx, f"{owner.name} Guided Strike: tirada {attack_roll_total} -> {nuevo_total} (+10)")
        return nuevo_total

    # --- Channel Divinity: War God's Blessing (nivel 6) ---
    def can_war_gods_blessing(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar War God's Blessing? (nivel 6+, uso CD, vivo, hay aliados)."""
        if self.level < 6 or rng is None:
            return False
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
        # Debe haber al menos un aliado vivo (excluyendo al propio Clérigo)
        if not self._hay_aliados_vivos(ctx):
            return False
        return True

    def _hay_aliados_vivos(self, ctx: Any) -> bool:
        if not ctx or not hasattr(ctx, "combatants"):
            return False
        owner = self.owner
        for c in ctx.combatants:
            if c is owner:
                continue
            if not getattr(c, "alive", True):
                continue
            try:
                if owner.is_hostile_to(c):
                    continue
            except Exception:
                continue
            return True
        return False

    def apply_war_gods_blessing(self, ctx: Any, rng: Any) -> None:
        """Aplica War God's Blessing: elige aliado, +10 a siguiente ataque o salvación."""
        owner = self.owner
        if owner is None:
            return

        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is not None:
            rasgo_base.use_channel_divinity(rng)

        # Elegir aliado al azar
        aliados = []
        for c in getattr(ctx, "combatants", []) or []:
            if c is owner:
                continue
            if not getattr(c, "alive", True):
                continue
            try:
                if owner.is_hostile_to(c):
                    continue
            except Exception:
                continue
            aliados.append(c)

        if not aliados:
            return

        objetivo = pick(rng, aliados)

        # Marcar al objetivo para que los hooks grant_* sepan dar +10
        # Usamos un atributo temporal en el objetivo
        objetivo._war_gods_blessing_active = True
        objetivo._war_gods_blessing_source = owner
        _log_line(ctx, f"{owner.name} War God's Blessing en {objetivo.name}: +10 a siguiente ataque o salvación")

    def grant_attack_modifiers_war_blessing(self, mods: Any, creature: Any, ctx: Any = None) -> None:
        """Hook: War God's Blessing da +10 a ataque del aliado bendecido."""
        if not getattr(creature, "_war_gods_blessing_active", False):
            return
        if getattr(creature, "_war_gods_blessing_source", None) is not self.owner:
            return
        mods.bonus = getattr(mods, "bonus", 0) + 10
        _log_line(ctx, f"War God's Blessing: {creature.name} gana +10 a ataque")

    def grant_save_modifiers_war_blessing(self, mods: Any, target: Any, ability: str,
                                           kind: str | None = None, ctx: Any = None) -> None:
        """Hook: War God's Blessing da +10 a salvación del aliado bendecido."""
        if not getattr(target, "_war_gods_blessing_active", False):
            return
        if getattr(target, "_war_gods_blessing_source", None) is not self.owner:
            return
        mods.bonus = getattr(mods, "bonus", 0) + 10
        _log_line(ctx, f"War God's Blessing: {target.name} gana +10 a salvación {ability}")

    # Limpieza del blessing tras usarse (en after_attack_roll o after_saving_throw)
    def limpiar_war_gods_blessing(self, creature: Any) -> None:
        """Limpia el blessing tras usarse en un ataque o salvación."""
        if getattr(creature, "_war_gods_blessing_active", False):
            creature._war_gods_blessing_active = False
            creature._war_gods_blessing_source = None

    # --- Divine Strike (nivel 8) ---
    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                           ctx: Any = None, atk: Any = None,
                           damage: int | None = None) -> None:
        """Hook: Divine Strike añade 1d8 radiante/necrótico a ataques con arma (una vez por turno)."""
        if not self.divine_strike_data:
            return
        if attacker is not self.owner:
            return
        if self._divine_strike_used_this_turn:
            return
        # Solo ataques con arma (no hechizos, no Divine Spark)
        # attack_type se infiere del rango
        if rango not in ("melee", "ranged", "weapon"):
            return
        # Decisión aleatoria: pick uniforme
        rng = getattr(ctx, "rng", None) if ctx else None
        if rng is None or pick(rng, ("no", "si")) == "no":
            return

        self._divine_strike_used_this_turn = True
        extra = roll_dice("1d8", rng)
        # War Domain PHB 2024: elegir radiante o necrótico (pick)
        tipo, _ = pick(rng, (("radiant", "radiante"), ("necrotic", "necrótico")))
        dt = parse_damage_type(tipo)
        extra_aplicado = apply_damage_modifiers(extra, dt, target, magical=True)
        inflict_damage(target, extra_aplicado, dt, source=attacker, ctx=ctx, rng=rng, magical=True)
        _log_line(ctx, f"{attacker.name} Divine Strike ({tipo}): +{extra_aplicado} daño extra a {target.name}")

    # --- Avatar of Battle (nivel 17) ---
    def grant_damage_resistance_avatar(self, mods: Any, target: Any, damage_type: DamageType,
                                        source: Any = None, ctx: Any = None) -> None:
        """Hook: Avatar of Battle da resistencia a contundente/perforante/cortante no mágico."""
        if not self.avatar_of_battle_data:
            return
        if target is not self.owner:
            return
        # Solo daño no mágico (magical=False en apply_damage_modifiers)
        # El hook recibe magical en ctx o source; simplificación: asumimos que
        # si source no es hechizo, es no mágico.
        # DamageType: BLUDGEONING, PIERCING, SLASHING
        if damage_type in (DamageType.BLUDGEONING, DamageType.PIERCING, DamageType.SLASHING):
            # Verificar si es mágico (source tiene spell_attack o es SpellAction)
            es_magico = False
            if source is not None:
                if getattr(source, "spell_attack", False):
                    es_magico = True
                if hasattr(source, "spell") and source.spell is not None:
                    es_magico = True
            if not es_magico:
                mods.resistance_sources.append("Avatar of Battle")
                _log_line(ctx, f"Avatar of Battle: {target.name} resistencia a {damage_type.value} no mágico")

    def grant_speed_modifiers_avatar(self, mods: Any, creature: Any, ctx: Any = None) -> None:
        """Hook: Avatar of Battle da velocidad de vuelo = velocidad de tierra."""
        if not self.avatar_of_battle_data:
            return
        if creature is not self.owner:
            return
        if not hasattr(mods, "fly_speed_bonus"):
            mods.fly_speed_bonus = 0
        base_speed = getattr(creature, "speed", 30)
        mods.fly_speed_bonus = max(mods.fly_speed_bonus, base_speed)
        _log_line(ctx, f"Avatar of Battle: {creature.name} gana velocidad de vuelo {base_speed} ft")


# Hechizos de War Domain que SÍ tienen efecto en combate
_WAR_DOMAIN_SUPPORTED: set[str] = {
    "divine-favor",
    "shield-of-faith",
    "magic-weapon",
    "spiritual-weapon",
    "crusaders-mantle",
    "spirit-guardians",
    "freedom-of-movement",
    "stoneskin",
}


def apply_war(pj: Any, level: int | None = None, rng: Any = None,
              lista: Any = None) -> WarFeatures:
    """Aplica el Dominio de la Guerra al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``WarFeatures`` en ``pj.traits``.
    - Añade opciones "Guided Strike" y "War God's Blessing" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"War Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = WarFeatures(name="War Domain", level=lvl)
    trait.owner = pj
    trait.reset()
    # Registrar datos / flags por nivel
    trait.divine_strike_data = (lvl >= 8)
    trait.avatar_of_battle_data = (lvl >= 17)

    # Registrar hooks en el rasgo base (duck-typing)
    _encadenar_hooks(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de War Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import WAR_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in WAR_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Buscar en lista_clase los hechizos con esos índices
    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and (hechizo_soportado(spell) or idx in _WAR_DOMAIN_SUPPORTED):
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


def _encadenar_hooks(base: ClericFeatures, domain: WarFeatures) -> None:
    """Encadena hooks de WarFeatures tras los de ClericFeatures."""
    # Encadenar on_turn_start (para War Priest reset / Divine Strike reset)
    _encadenar_hook(base, domain, "on_turn_start")

    # Encadenar grant_attack_modifiers (para War God's Blessing + Avatar of Battle vuelo)
    # Necesitamos un wrapper que llame a ambos hooks del dominio
    original_grant_attack = getattr(base, "grant_attack_modifiers", None)

    def grant_attack_encadenada(mods: Any, creature: Any, ctx: Any = None) -> None:
        if original_grant_attack:
            original_grant_attack(mods, creature, ctx)
        domain.grant_attack_modifiers_war_blessing(mods, creature, ctx)
        domain.grant_speed_modifiers_avatar(mods, creature, ctx)

    base.grant_attack_modifiers = grant_attack_encadenada

    # Encadenar grant_save_modifiers (para War God's Blessing)
    _encadenar_hook(base, domain, "grant_save_modifiers")

    # Encadenar after_dealing_hit (para Divine Strike)
    _encadenar_hook(base, domain, "after_dealing_hit")

    # Encadenar grant_damage_resistance (para Avatar of Battle) - NUEVO HOOK
    # Añadir hook grant_damage_resistance a ClericFeatures si no existe
    if not hasattr(base, "grant_damage_resistance"):
        base.grant_damage_resistance = lambda mods, target, dt, source=None, ctx=None: None

    original_grant_resistance = getattr(base, "grant_damage_resistance", None)

    def grant_resistance_encadenada(mods: Any, target: Any, damage_type: DamageType,
                                     source: Any = None, ctx: Any = None) -> None:
        if original_grant_resistance:
            original_grant_resistance(mods, target, damage_type, source, ctx)
        domain.grant_damage_resistance_avatar(mods, target, damage_type, source, ctx)

    base.grant_damage_resistance = grant_resistance_encadenada


__all__ = ["WarFeatures", "apply_war"]