"""Subclase Trickery Domain (Dominio del Engaño, PHB 2024 / TCoE 2021).

Rasgos por nivel:
- **Blessing of the Trickster** (1): ventaja en Sigilo (fuera de combate). Dato sin efecto.
- **Domain Spells** (3): hechizos siempre preparados (tabla TRICKERY_DOMAIN_SPELLS).
  Solo mirror image y blink tienen efecto de combate; el resto se filtran.
- **Invoke Duplicity** (2, Channel Divinity): acción Mágica, crea duplicado ilusorio
  10 rondas. Concede Ventaja en ataques de hechizo del Clérigo contra enemigos
  e ignora cobertura. No se rompe al atacar/castear.
- **Cloak of Shadows** (6, Channel Divinity): acción Mágica, Invisible hasta final
  de próximo turno del Clérigo o hasta atacar/lanzar/dañar
  (break_on_attack/cast/damage=True).
- **Divine Strike** (8): daño psíquico/radiante (pick), sobrescribe base.
- **Improved Duplicity** (17): hasta 4 duplicados, Ventaja acumulativa en ataques
  de hechizo.

Decisiones de simulación:
- Sin posiciones: Invoke Duplicity = Ventaja en ataques de hechizo + ignora cobertura.
- Mirror Image: probabilidad fija 75% (3/4) de que ataque falle contra duplicado.
- Blink: 50% miss chance en ataques + 50% etéreo fin de turno (inmune).
- Domain spells filtrados: charm person, disguise self, pass without trace,
  dispel magic, dimension door, polymorph, dominate person, modify memory.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    CLERIC_SUBCLASS_LEVEL,
    MAX_LEVEL,
    MIN_LEVEL,
    TRICKERY_DOMAIN_SPELLS,
    spell_save_dc,
)
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ..features import ClericFeatures, _rasgo
from ....spells.caster import PCSpellcasting
from ....conditions import Condition, apply_condition, remove_condition
from ....traits.base import Trait
from ...common import _es_aliado_vivo, _cobertura

_RNG_CREACION = random.Random(0)


@dataclass
class TrickeryFeatures(Trait):
    """Rasgos del Dominio del Engaño y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Blessing of the Trickster (1): dato sin efecto
    blessing_of_the_trickster_data: bool = False

    # Invoke Duplicity (2): duplicado ilusorio 10 rondas
    invoke_duplicity_active: bool = False
    invoke_duplicity_rounds_left: int = 0
    invoke_duplicity_count: int = 1  # 1 base, 4 en nivel 17+

    # Cloak of Shadows (6): Invisible con breaks
    cloak_of_shadows_active: bool = False
    cloak_of_shadows_rounds_left: int = 0

    # Mirror Image (hechizo de dominio nivel 3): concentración, 75% miss
    mirror_image_active: bool = False
    mirror_image_rounds_left: int = 0

    # Blink (hechizo de dominio nivel 5): concentración, 50% miss + etéreo
    blink_active: bool = False
    blink_rounds_left: int = 0
    blink_ethereal: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.invoke_duplicity_active = False
        self.invoke_duplicity_rounds_left = 0
        self.cloak_of_shadows_active = False
        self.cloak_of_shadows_rounds_left = 0
        self.mirror_image_active = False
        self.mirror_image_rounds_left = 0
        self.blink_active = False
        self.blink_rounds_left = 0
        self.blink_ethereal = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: blink_ethereal se apaga al inicio del turno del Clérigo."""
        if actor is not self.owner:
            return
        # Blink: al inicio de nuestro turno, ya no estamos etéreos
        if self.blink_ethereal:
            self.blink_ethereal = False
            _log_line(ctx, f"{self.owner.name} Blink: reaparece del Plano Etéreo")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Decrementa duraciones al final de cada turno."""
        owner = self.owner
        if owner is None:
            return

        # Invoke Duplicity: 10 rondas
        if self.invoke_duplicity_active:
            self.invoke_duplicity_rounds_left -= 1
            if self.invoke_duplicity_rounds_left <= 0:
                self.invoke_duplicity_active = False
                self.invoke_duplicity_rounds_left = 0
                _log_line(ctx, f"{owner.name} Invoke Duplicity termina")

        # Cloak of Shadows: hasta final de próximo turno (2 rondas total)
        if self.cloak_of_shadows_active:
            self.cloak_of_shadows_rounds_left -= 1
            if self.cloak_of_shadows_rounds_left <= 0:
                self._terminar_cloak(ctx)

        # Mirror Image: concentración, 10 rondas
        if self.mirror_image_active:
            self.mirror_image_rounds_left -= 1
            if self.mirror_image_rounds_left <= 0:
                self.mirror_image_active = False
                self.mirror_image_rounds_left = 0
                _log_line(ctx, f"{owner.name} Mirror Image termina (concentración)")

        # Blink: concentración, 10 rondas; 50% etéreo al final de cada turno
        if self.blink_active:
            self.blink_rounds_left -= 1
            if self.blink_rounds_left <= 0:
                self.blink_active = False
                self.blink_rounds_left = 0
                self.blink_ethereal = False
                _log_line(ctx, f"{owner.name} Blink termina (concentración)")
            else:
                # 50% chance de volverse etéreo al final del turno
                if not self.blink_ethereal:
                    if pick(ctx.rng if ctx else _RNG_CREACION, ("stay", "ethereal")) == "ethereal":
                        self.blink_ethereal = True
                        _log_line(ctx, f"{owner.name} Blink: se vuelve etéreo (inmune)")

    def _terminar_cloak(self, ctx: Any = None) -> None:
        """Termina Cloak of Shadows y quita condición Invisible."""
        if not self.cloak_of_shadows_active:
            return
        owner = self.owner
        self.cloak_of_shadows_active = False
        self.cloak_of_shadows_rounds_left = 0
        # Quitar condición Invisible si la tiene
        if owner and owner.conditions.has(Condition.INVISIBLE):
            # Buscar la instancia de Cloak of Shadows y removerla
            for inst in list(owner.conditions.instances):
                if (inst.condition is Condition.INVISIBLE
                        and getattr(inst, "source", None) == "Cloak of Shadows"):
                    owner.conditions.remove_instance(inst)
                    break
        _log_line(ctx, f"{owner.name} Cloak of Shadows termina")

    # --- Invoke Duplicity (Channel Divinity, nivel 2) ---
    def can_invoke_duplicity(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Invoke Duplicity?"""
        if self.level < 2 or rng is None:
            return False
        if self.invoke_duplicity_active:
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
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        return True

    def apply_invoke_duplicity(self, ctx: Any, rng: Any) -> None:
        """Activa Invoke Duplicity: 10 rondas, Ventaja en ataques de hechizo."""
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

        self.invoke_duplicity_active = True
        self.invoke_duplicity_rounds_left = 10  # 1 minuto = 10 rondas
        # Improved Duplicity (nivel 17): 4 duplicados
        self.invoke_duplicity_count = 4 if self.level >= 17 else 1
        _log_line(ctx, f"{owner.name} Invoke Duplicity: {self.invoke_duplicity_count} duplicado(s), 10 rondas, Ventaja en ataques de hechizo")

    # --- Cloak of Shadows (Channel Divinity, nivel 6) ---
    def can_cloak_of_shadows(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Cloak of Shadows?"""
        if self.level < 6 or rng is None:
            return False
        if self.cloak_of_shadows_active:
            return False
        # Verificar usos de Canalizar Divinidad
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
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        return True

    def apply_cloak_of_shadows(self, ctx: Any, rng: Any) -> None:
        """Activa Cloak of Shadows: Invisible 2 rondas (turno actual + próximo) con breaks."""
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

        self.cloak_of_shadows_active = True
        self.cloak_of_shadows_rounds_left = 2  # turno actual + próximo turno

        # Aplicar condición Invisible con break_on_attack y ends_on_damage
        # break_on_cast se maneja en after_spell_cast hook
        apply_condition(owner, Condition.INVISIBLE, ctx, source="Cloak of Shadows",
                        duration_rounds=2, break_on_attack=True,
                        ends_on_damage=True, magical=True)

        _log_line(ctx, f"{owner.name} Cloak of Shadows: Invisible 2 rondas (breaks en ataque/castear/daño)")

    # --- Divine Strike sobrescrito (nivel 8): psíquico/radiante ---
    def apply_divine_strike(self, target: Any, ctx: Any = None,
                            rng: Any = None) -> int:
        """Aplica Divine Strike: +Xd8 psíquico/radiante (pick).

        Sobrescribe ClericFeatures.apply_divine_strike para cambiar necrótico -> psíquico.
        """
        from dnd_sim.core.classes import divine_strike_dice
        dice = divine_strike_dice(self.level)  # "1d8" o "2d8"
        if dice == "0d8":
            return 0
        tipo, _ = pick(rng, (("radiant", "radiante"), ("psychic", "psíquico")))
        crit = bool(getattr(ctx, "crit", False)) if ctx else False
        daño = roll_dice(dice, rng, crit=crit)
        self.owner.divine_strike_used_this_turn = True  # type: ignore[attr-defined]
        # Improved Blessed Strikes (nivel 14): PG temporales = 2 * mod SAB
        if self.level >= 14:
            wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
            temp_hp = max(1, 2 * wis_mod)
            actual = int(getattr(self.owner, "temp_hp", 0) or 0)
            self.owner.temp_hp = max(actual, temp_hp)
            _log_line(ctx, f"  Improved Blessed Strikes: {self.owner.name} gana "
                           f"{temp_hp} PG temporales (total {self.owner.temp_hp})")
        return daño

    # --- after_spell_cast: break Cloak of Shadows on casting ---
    def after_spell_cast(self, actor: Any, spell: Any, slot_level: int,
                         ctx: Any = None) -> None:
        """Hook: rompe Cloak of Shadows al lanzar un hechizo."""
        if actor is not self.owner:
            return
        if self.cloak_of_shadows_active:
            self._terminar_cloak(ctx)

    # --- Hooks para Mirror Image y Blink (defensa_ante_ataque) ---
    def defensa_ante_ataque(self, target: Any, attacker: Any, rango: Any,
                            total: int | None = None, ca: int | None = None,
                            ctx: Any = None, rng: Any = None) -> Any:
        """Hook: Mirror Image (75% miss) y Blink (50% miss + etéreo)."""
        from types import SimpleNamespace
        owner = self.owner
        if owner is None or target is not owner:
            return None
        # Solo contra ataques de enemigos
        try:
            if not owner.is_hostile_to(attacker):
                return None
        except Exception:
            pass

        # Mirror Image: 75% miss (3 duplicados)
        if self.mirror_image_active:
            if pick(rng, ("hit", "miss", "miss", "miss")) == "miss":
                _log_line(ctx, f"{owner.name} Mirror Image: ataque absorbido por duplicado")
                return SimpleNamespace(ac_extra=0, resistencia=True)

        # Blink: 50% miss si no etéreo; si etéreo, inmune total
        if self.blink_active:
            if self.blink_ethereal:
                _log_line(ctx, f"{owner.name} Blink: etéreo, inmune al ataque")
                return SimpleNamespace(ac_extra=0, resistencia=True)
            if pick(rng, ("hit", "miss")) == "miss":
                _log_line(ctx, f"{owner.name} Blink: ataque falla (50% miss chance)")
                return SimpleNamespace(ac_extra=0, resistencia=True)

        return None

    # --- Hook para Invoke Duplicity: Ventaja en ataques de hechizo ---
    def grant_attack_modifiers(self, mods: Any, attacker: Any, target: Any, rango: Any,
                               ctx: Any = None, rng: Any = None, atk: Any = None) -> None:
        """Hook: Invoke Duplicity concede Ventaja en ataques de hechizo del Clérigo."""
        if not self.invoke_duplicity_active:
            return
        owner = self.owner
        if owner is None or attacker is not owner:
            return
        # Solo para ataques de hechizo del Clérigo contra enemigos
        if atk is None or not getattr(atk, "spell_attack", False):
            return
        try:
            if not owner.is_hostile_to(target):
                return
        except Exception:
            pass
        # Añadir fuentes de Ventaja = número de duplicados
        for _ in range(self.invoke_duplicity_count):
            mods.advantage_sources.append("Invoke Duplicity")
        # Ignorar cobertura: en nuestro modelo sin posiciones, cobertura = 1.0
        # No hay penalizador por cobertura que remover; documentamos la decisión


def apply_trickery(pj: Any, level: int | None = None, rng: Any = None,
                   lista: Any = None) -> TrickeryFeatures:
    """Aplica el Dominio del Engaño al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``TrickeryFeatures`` en ``pj.traits``.
    - Añade opciones "Invoke Duplicity" y "Cloak of Shadows" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Trickery Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = TrickeryFeatures(name="Trickery Domain", level=lvl)
    trait.owner = pj
    trait.blessing_of_the_trickster_data = (lvl >= 1)
    trait.reset()

    # Registrar hooks en el rasgo base (duck-typing)
    _encadenar_hooks(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Trickery Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    Solo mirror-image y blink tienen efecto de combate (hechizo_soportado = True).
    """
    from .....core.classes import TRICKERY_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in TRICKERY_DOMAIN_SPELLS.items():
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
                ya_accion = any(getattr(a, "spell", None) is spell
                                for a in pj.actions)
                if not ya_accion:
                    pj.actions.append(pj_action)


def _encadenar_hooks(base: ClericFeatures, domain: TrickeryFeatures) -> None:
    """Encadena hooks de TrickeryFeatures tras los de ClericFeatures."""
    # Encadenar defensa_ante_ataque (para Mirror Image, Blink)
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
        return domain.defensa_ante_ataque(target, attacker, rango, total, ca, ctx, rng)

    base.defensa_ante_ataque = defensa_encadenada

    # Encadenar grant_attack_modifiers (para Invoke Duplicity Ventaja)
    original_grant_atk = getattr(base, "grant_attack_modifiers", None)

    def grant_atk_encadenada(mods: Any, attacker: Any, target: Any, rango: Any,
                             ctx: Any = None, rng: Any = None, atk: Any = None) -> None:
        if original_grant_atk:
            original_grant_atk(mods, attacker, target, rango, ctx=ctx, rng=rng, atk=atk)
        domain.grant_attack_modifiers(mods, attacker, target, rango, ctx=ctx, rng=rng, atk=atk)

    base.grant_attack_modifiers = grant_atk_encadenada

    # Encadenar apply_divine_strike (para psíquico/radiante en nivel 8+)
    # Sobrescribimos directamente en el rasgo base para que use la versión del dominio
    if domain.level >= 8:
        base.apply_divine_strike = domain.apply_divine_strike.__get__(base, ClericFeatures)

    # Encadenar after_spell_cast (para romper Cloak of Shadows al castear)
    original_after_spell = getattr(base, "after_spell_cast", None)

    def after_spell_encadenada(actor: Any, spell: Any, slot_level: int,
                               ctx: Any = None) -> None:
        if original_after_spell:
            original_after_spell(actor, spell, slot_level, ctx)
        domain.after_spell_cast(actor, spell, slot_level, ctx)

    base.after_spell_cast = after_spell_encadenada


__all__ = ["TrickeryFeatures", "apply_trickery"]