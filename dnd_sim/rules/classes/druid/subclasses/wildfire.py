"""Circle of the Wildfire (Círculo del Fuego Salvaje) - TCE p39, adaptado a PHB 2024 levels 3, 6, 10, 14.

Features por nivel:
- 3: Circle Spells (multi-lista: druid/wizard/sorcerer/cleric, patrón light.py)
     + Summon Wildfire Spirit (Acción, gasta 1 uso de Wild Shape)
- 6: Enhanced Bond (+1d8 a daño de fuego/curación con espíritu invocado)
- 10: Cauterizing Flames (criatura Small+ muere -> llama espectral; efecto
      2d10+SAB; usos = PB, recarga long rest)
- 14: Blazing Revival (al caer a 0 PV con espíritu invocado -> espíritu a
      0 PG, recuperas mitad de PV; 1/long rest)

Aproximaciones (el motor no tiene posiciones ni pipeline de invocaciones):
- shortcut: el estallido de 2d6 al invocar es solo log (sin posiciones).
- shortcut: Enhanced Bond expone enhanced_bond_bonus(); after_spell_cast
  corre DESPUÉS de resolverse el hechizo y no hay hook de modificación de
  tirada de hechizo para druid (apply_spell_damage es solo de bard).
- shortcut: Cauterizing aplica su efecto en el mismo on_creature_death
  (aliado herido primero, si no enemigo vivo) en vez de esperar a que una
  criatura entre en el espacio de la llama.
- shortcut: sin acción de comando: el espíritu solo hace Dodge tras el
  turno del druida (patrón drakewarden sin command action).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from dnd_sim.core.abilities import Abilities
from dnd_sim.core.classes import (
    WILDFIRE_CIRCLE_SPELLS,
    WILDFIRE_SPIRIT_AC,
    WILDFIRE_SPIRIT_BLAST_DAMAGE,
    WILDFIRE_SPIRIT_BLAST_RADIUS,
    WILDFIRE_SPIRIT_DURATION_ROUNDS,
    ENHANCED_BOND_DIE,
    CAUTERIZING_FLAME_DAMAGE,
    _proficiency_bonus,
    spell_save_dc,
    wildfire_spirit_attack_bonus,
    wildfire_spirit_max_hp,
)
from dnd_sim.core.dice import roll_dice
from dnd_sim.core.enums import AttackRange, DamageType
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.model.attack import Attack
from dnd_sim.model.combatant import Combatant
from dnd_sim.rules.conditions import Condition
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction
from dnd_sim.rules.classes.common import _encadenar_hook
from ..features import DruidFeatures


def _añadir_circle_spells(pj: Any, caster: Any, nivel: int, lista=None) -> None:
    """Añade Circle of Wildfire Spells a preparados (no cuentan contra límite).

    Multi-lista (patrón light.py): burning-hands, scorching-ray,
    aura-of-life, fire-shield y flame-strike no están en la lista de
    druida; se buscan también en wizard, sorcerer y cleric.
    Con ``lista`` (tests) solo se busca en esa lista y no se toca la red.
    """
    from dnd_sim.data.class_spells import load_class_spell_list

    indices: set[str] = set()
    for clvl, spells in WILDFIRE_CIRCLE_SPELLS.items():
        if clvl <= nivel:
            indices.update(spells)

    listas: list = []
    if lista is not None:
        listas.append(lista)
    else:
        listas.append(load_class_spell_list("druid", nivel_lanzador=nivel))
        for clase in ("wizard", "sorcerer", "cleric"):
            cache_attr = f"_{clase}_spell_list_cache"
            spell_list = getattr(pj, cache_attr, None)
            if spell_list is None:
                try:
                    spell_list = load_class_spell_list(clase, nivel_lanzador=nivel)
                except Exception:
                    spell_list = []
                setattr(pj, cache_attr, spell_list)
            if spell_list:
                listas.append(spell_list)

    for spell_list in listas:
        for spell in spell_list:
            idx = getattr(spell, "index", None)
            if idx in indices and hechizo_soportado(spell):
                ya_preparado = any(getattr(s, "index", None) == idx
                                   for s in caster.preparados)
                if not ya_preparado:
                    caster.preparados.append(spell)
                    pj_action = PJSpellAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(pj_action)


@dataclass
class WildfireFeatures(DruidFeatures):
    """Rasgos del Circle of the Wildfire."""

    # Summon Wildfire Spirit (nivel 3)
    wildfire_spirit: Combatant | None = None
    spirit_rounds_remaining: int = 0

    # Enhanced Bond (nivel 6)
    enhanced_bond: bool = False

    # Cauterizing Flames (nivel 10): usos = PB, recarga long rest
    cauterizing_uses: int = 0
    cauterizing_max: int = 0
    cauterizing_flames: list = field(default_factory=list)

    # Blazing Revival (nivel 14): 1/long rest
    blazing_revival_used: bool = False

    # ------------------------------------------------------------------
    # Summon Wildfire Spirit (nivel 3)
    # ------------------------------------------------------------------
    def _druid_base(self) -> DruidFeatures | None:
        """Trait base del druida (el dominio es subclase, no coincide en type)."""
        return next((t for t in getattr(self.owner, "traits", ())
                     if type(t) is DruidFeatures), None)

    def can_summon_spirit(self) -> bool:
        """Nivel 3+ con al menos un uso de Wild Shape disponible."""
        if self.level < 3:
            return False
        base = self._druid_base()
        return base is not None and base.wild_shape_uses_current > 0

    def _build_spirit(self) -> Combatant:
        """Wildfire Spirit stat block (TCE p40): Small elemental, CA 13,
        PG 5 + 5 × nivel, Flame Seed 1d6+PB a 60 ft."""
        lvl = self.level
        pb = _proficiency_bonus(lvl)
        wis_mod = self.owner.abilities.mod("wis")
        hp = wildfire_spirit_max_hp(lvl)

        flame_seed = Attack(
            name="Flame Seed",
            damage="1d6",
            ability="dex",
            proficient=True,
            # to_hit fija la tirada completa: PB + mod SAB del druida
            attack_bonus=wildfire_spirit_attack_bonus(lvl, wis_mod),
            damage_bonus=pb,
            range_type=AttackRange.RANGED,
            damage_type=DamageType.FIRE,
            magical=True,
        )

        spirit = Combatant(
            name="Wildfire Spirit",
            max_hp=hp,
            ac=WILDFIRE_SPIRIT_AC,
            abilities=Abilities(str=10, dex=14, con=14, int=13, wis=15, cha=11),
            attacks=[flame_seed],
            proficiency=pb,
            creature_type="elemental",
            size="small",
            combatant_type="PLAYER",
        )
        spirit.hp = hp
        spirit.speed = 30
        spirit.damage_immunities = {DamageType.FIRE}
        spirit.condition_immunities = {
            Condition.CHARMED, Condition.FRIGHTENED, Condition.GRAPPLED,
            Condition.PRONE, Condition.RESTRAINED,
        }
        spirit.save_proficiencies = {"dex"}
        spirit.darkvision = 60
        spirit.passive_perception = 12
        return spirit

    def summon_spirit(self, ctx: Any = None) -> bool:
        """Invoca el espíritu gastando 1 uso de Wild Shape (reinvoca = reemplaza)."""
        if not self.can_summon_spirit():
            return False
        base = self._druid_base()
        base.wild_shape_uses_current -= 1
        self.wildfire_spirit = self._build_spirit()
        self.spirit_rounds_remaining = WILDFIRE_SPIRIT_DURATION_ROUNDS
        dc = spell_save_dc(self.level, self.owner.abilities.mod("wis"))
        # shortcut: sin posiciones el estallido de 2d6 no se resuelve
        _log_line(ctx,
                  f"{self.owner.name} invoca Wildfire Spirit "
                  f"(estallido {WILDFIRE_SPIRIT_BLAST_DAMAGE} fuego a "
                  f"{WILDFIRE_SPIRIT_BLAST_RADIUS}ft, CD {dc}; "
                  f"sin posiciones: efecto no resuelto)")
        return True

    # ------------------------------------------------------------------
    # Turno: el espíritu actúa tras el druida (Dodge por defecto) y dura
    # 1 hora = 600 rondas (patrón drakewarden).
    # ------------------------------------------------------------------
    def on_turn_end(self, actor: Any, ctx: Any = None) -> None:
        if actor is not self.owner:
            return
        spirit = self.wildfire_spirit
        if spirit is None or not spirit.alive:
            return
        if self.spirit_rounds_remaining > 0:
            self.spirit_rounds_remaining -= 1
            if self.spirit_rounds_remaining <= 0:
                spirit.hp = 0
                spirit.dead = True
                _log_line(ctx, f"{spirit.name} desaparece (1 hora)")
                return
        # Dodge tras el turno del druida (sin command action: solo Dodge)
        spirit.state.dodging = True

    # ------------------------------------------------------------------
    # Enhanced Bond (nivel 6)
    # ------------------------------------------------------------------
    def enhanced_bond_bonus(self, spell: Any, rng: Any = None) -> int:
        """Nivel 6: +1d8 a una tirada de daño de fuego o curación si el
        espíritu está invocado. Devuelve 0 si no aplica.

        shortcut: no hay hook que modifique la tirada de un hechizo del
        druida (after_spell_cast corre después de resolverse); este método
        queda listo para tests y futuros hooks.
        """
        if not self.enhanced_bond:
            return 0
        spirit = self.wildfire_spirit
        if spirit is None or not spirit.alive:
            return 0
        es_fuego = (str(getattr(spell, "damage_type", "")).lower() == "fire"
                    and bool(getattr(spell, "damage", "")))
        es_curacion = (str(getattr(spell, "kind", "")) == "heal"
                       or bool(getattr(spell, "heal", "")))
        if not (es_fuego or es_curacion):
            return 0
        return int(roll_dice(ENHANCED_BOND_DIE, rng))

    # ------------------------------------------------------------------
    # Cauterizing Flames (nivel 10)
    # ------------------------------------------------------------------
    def _aliado_herido(self, ctx: Any, muerto: Any) -> Any:
        for c in getattr(ctx, "combatants", None) or ():
            if c is muerto or c is self.wildfire_spirit:
                continue
            if getattr(c, "combatant_type", "") != "PLAYER":
                continue
            if not getattr(c, "alive", True):
                continue
            if c.hp < c.max_hp:
                return c
        return None

    def _enemigo_vivo(self, ctx: Any, muerto: Any) -> Any:
        for c in getattr(ctx, "combatants", None) or ():
            if c is muerto or c is self.wildfire_spirit:
                continue
            if getattr(c, "combatant_type", "") == "PLAYER":
                continue
            if getattr(c, "alive", True):
                return c
        return None

    def on_creature_death(self, muerto: Any, *, source: Any = None,
                          ctx: Any = None, rng: Any = None) -> None:
        """Muerte del druida/espíritu (patrón drakewarden) + Cauterizing."""
        if muerto is self.owner:
            spirit = self.wildfire_spirit
            if spirit is not None:
                spirit.hp = 0
                spirit.dead = True
                _log_line(ctx, f"{spirit.name} desaparece (su druida ha muerto)")
            return
        if muerto is self.wildfire_spirit:
            _log_line(ctx, f"{getattr(muerto, 'name', 'Wildfire Spirit')} "
                           f"ha sido reducido a 0 PG y desaparece")
            self.wildfire_spirit = None
            return

        # Cauterizing Flames (nivel 10): Small o más grande muere a 30ft
        if self.level < 10 or self.cauterizing_uses <= 0:
            return
        size = str(getattr(muerto, "size", "medium")).lower()
        if size not in ("small", "medium", "large", "huge", "gargantuan"):
            return
        self.cauterizing_uses -= 1
        # shortcut: sin posiciones la llama no persiste por rondas; se
        # registra como dato y su efecto se aplica en el mismo trigger
        self.cauterizing_flames.append({
            "rounds": 10,
            "pos": getattr(muerto, "position", (0, 0)),
        })
        _log_line(ctx,
                  f"Llama espectral en el espacio de "
                  f"{getattr(muerto, 'name', muerto)} (Cauterizing Flames, "
                  f"usos restantes: {self.cauterizing_uses})")

        amount = (int(roll_dice(CAUTERIZING_FLAME_DAMAGE, rng))
                  + self.owner.abilities.mod("wis"))
        aliado = self._aliado_herido(ctx, muerto)
        if aliado is not None:
            cura = min(amount, aliado.max_hp - aliado.hp)
            aliado.hp += cura
            _log_line(ctx, f"{aliado.name} recupera {cura} PG por "
                           f"Cauterizing Flames")
            return
        enemigo = self._enemigo_vivo(ctx, muerto)
        if enemigo is not None:
            from dnd_sim.rules.damage import inflict_damage
            inflict_damage(enemigo, amount, DamageType.FIRE,
                           source=self.owner, ctx=ctx, rng=rng, magical=True)
            _log_line(ctx, f"{enemigo.name} recibe {amount} de fuego por "
                           f"Cauterizing Flames")

    # ------------------------------------------------------------------
    # Blazing Revival (nivel 14): hook que decide al instante
    # ------------------------------------------------------------------
    def on_reduced_to_zero_hp(self, owner: Any, amount: int,
                              damage_type: Any = None, source: Any = None,
                              crit: bool = False, ctx: Any = None,
                              rng: Any = None) -> int | None:
        if owner is not self.owner or self.level < 14:
            return None
        if self.blazing_revival_used:
            return None
        spirit = self.wildfire_spirit
        if spirit is None or not spirit.alive:
            return None
        self.blazing_revival_used = True
        spirit.hp = 0
        spirit.dead = True
        hp = max(1, int(owner.max_hp) // 2)
        _log_line(ctx, f"{owner.name} Blazing Revival: el espíritu cae a 0 PG "
                       f"y recupera {hp} PG")
        return hp

    # ------------------------------------------------------------------
    # Descansos
    # ------------------------------------------------------------------
    def on_long_rest(self, actor: Any, ctx: Any = None, rng: Any = None) -> None:
        """Recarga Cauterizing Flames y Blazing Revival. Idempotente, por eso
        se encadena al trait base (patrón land/dreams)."""
        if actor is not self.owner:
            return
        if self.cauterizing_max and self.cauterizing_uses != self.cauterizing_max:
            self.cauterizing_uses = self.cauterizing_max
            _log_line(ctx, f"{actor.name} recupera usos de Cauterizing Flames "
                           f"({self.cauterizing_max})")
        if self.blazing_revival_used:
            self.blazing_revival_used = False
            _log_line(ctx, f"{actor.name} recupera Blazing Revival")


def apply_wildfire(pj, level: int | None = None, rng=None,
                   lista=None) -> WildfireFeatures:
    """Aplica Circle of the Wildfire al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "wildfire")

    trait.circle = "wildfire"
    domain = WildfireFeatures(name="Circle of the Wildfire", level=trait.level)
    domain.owner = pj
    domain.circle = "wildfire"

    # Circle Spells (nivel 3+): siempre preparados, no cuentan contra límite
    caster = getattr(pj, "spellcasting_pc", None)
    if trait.level >= 3 and caster is not None:
        _añadir_circle_spells(pj, caster, trait.level, lista)

    # Summon Wildfire Spirit (nivel 3): Acción, gasta 1 uso de Wild Shape
    if trait.level >= 3:
        from .actions import SummonWildfireSpiritAction
        pj.actions.append(SummonWildfireSpiritAction())

    # Enhanced Bond (nivel 6)
    if trait.level >= 6:
        domain.enhanced_bond = True
        _log_line(None, f"{pj.name} gana Enhanced Bond (+1d8 a daño de fuego/"
                        f"curación con espíritu invocado)")

    # Cauterizing Flames (nivel 10): usos = PB, recarga long rest
    if trait.level >= 10:
        pb = _proficiency_bonus(trait.level)
        domain.cauterizing_max = pb
        domain.cauterizing_uses = pb
        _log_line(None, f"{pj.name} gana Cauterizing Flames ({pb} usos, "
                        f"recarga long rest)")

    # Blazing Revival (nivel 14): 1/long rest
    if trait.level >= 14:
        domain.blazing_revival_used = False
        _log_line(None, f"{pj.name} gana Blazing Revival (1/long rest)")

    # Recarga en long rest: un solo encadenamiento (WildfireFeatures.
    # on_long_rest cubre Cauterizing + Blazing). on_turn_end,
    # on_creature_death y on_reduced_to_zero_hp NO se encadenan: el motor
    # despacha por trait y encadenarlos al base sería doble ejecución.
    _encadenar_hook(trait, domain, "on_long_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["WildfireFeatures", "apply_wildfire"]
