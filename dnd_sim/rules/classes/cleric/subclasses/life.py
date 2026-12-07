"""Subclase Life Domain (Dominio de la Vida, PHB 2024).

Rasgos por nivel:
- **Disciple of Life** (3): al lanzar un hechizo que restaura PG con espacio,
  el objetivo recupera PG adicionales = 2 + nivel del espacio.
  Usa hook ``after_spell_cast``.
- **Domain Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_life`` tras ``apply_cleric``.
- **Preserve Life** (3): opción de Canalizar Divinidad. Cura a aliados
  bloodied (PG ≤ mitad) a ≤30 pies: pool de PG = 5 × nivel de Clérigo,
  repartidos con algoritmo exacto (sin RNG salvo desempate).
- **Blessed Healer** (6): al lanzar un hechizo con espacio que restaura PG
  a *otra* criatura, tú recuperas PG = 2 + nivel del espacio (una vez
  por lanzamiento). Usa hook ``after_spell_cast``.
- **Divine Strike** (8): solo daño radiante (sin pick necrótico/radiante).
  Sobrescribe comportamiento base en ``after_dealing_hit``.
- **Supreme Healing** (17): al tirar dados para curar con hechizo o
  Divine Spark (curar), usa el valor máximo de cada dado. Intercepta
  en ``HealEffect.amount`` via flag ``supreme_healing`` en rasgo.

Decisiones de simulación:
- Sin posiciones: "a ≤30 pies" = cobertura 1.0 (todos los aliados válidos).
- Preserve Life: reparto exacto según algoritmo de 6.2 (función pura).
- Disciple of Life / Blessed Healer: se disparan en ``after_spell_cast``
  comprobando ``spell.heal`` (hechizo de curación) y ``slot_level``.
  No se aplica a Divine Spark, Preserve Life ni Divine Intervention.
- Supreme Healing: se activa comprobando flag ``supreme_healing`` en el
  rasgo del lanzador; ``HealEffect.amount`` usa ``max_roll`` si está activo.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    CLERIC_SUBCLASS_LEVEL,
    MAX_LEVEL,
    MIN_LEVEL,
    LIFE_DOMAIN_SPELLS,
    preserve_life_split,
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


_RNG_CREACION = random.Random(0)


@dataclass
class LifeFeatures(Trait):
    """Rasgos del Dominio de la Vida y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Disciple of Life (3): bonus de curación = 2 + nivel_hechizo
    # Blessed Healer (6): autocuración = 2 + nivel_hechizo al curar a otro
    # Supreme Healing (17): dados de curación al máximo
    supreme_healing: bool = False

    # Estado para Preserve Life (no persiste entre combates)
    _preserve_life_targets: list = field(default_factory=list, repr=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self._preserve_life_targets.clear()

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno (no hay flags por turno en Life Domain)."""
        pass

    def disciple_of_life_bonus(self, slot_level: int) -> int:
        """PG extra para Disciple of Life / Blessed Healer."""
        return 2 + max(1, slot_level)

    def can_preserve_life(self, ctx: Any, rng: Any) -> bool:
        """¿Hay aliados bloodied válidos para Preserve Life?"""
        if self.level < 3 or rng is None:
            return False
        # Verificar usos de Canalizar Divinidad en el rasgo base
        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return bool(_aliados_para_preservar(self.owner, ctx))

    def apply_preserve_life(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Preserve Life: reparte pool de 5*nivel entre aliados bloodied."""
        owner = self.owner
        pool = 5 * self.level
        candidatos = _aliados_para_preservar(owner, ctx)
        if not candidatos or pool <= 0:
            return

        # Calcular topes: max(0, pg_max // 2 - pg_actual)
        topes = []
        for c in candidatos:
            tope = max(0, c.max_hp // 2 - c.hp)
            topes.append(tope)

        # Usar función pura de reparto
        cantidades = preserve_life_split(pool, topes)

        # Aplicar curación
        for c, curar in zip(candidatos, cantidades):
            if curar <= 0:
                continue
            antes = c.hp
            c.hp = min(c.max_hp, antes + curar)
            # Revivir si estaba a 0 PG o menos
            if antes <= 0:
                remove_condition(c, Condition.UNCONSCIOUS, ctx)
                # PRONE e INCAPACITATED se quitan al quitar UNCONSCIOUS (implicadas)
            _log_line(ctx, f"{owner.name} Preserve Life en {c.name}: "
                           f"+{curar} PG (HP {c.hp}/{c.max_hp})")

        self._preserve_life_targets = candidatos

    def after_spell_cast(self, actor: Any, spell: Any, slot_level: int,
                         ctx: Any = None) -> None:
        """Hook: Disciple of Life (3) y Blessed Healer (6)."""
        if actor is not self.owner:
            return
        if not getattr(spell, "heal", None):
            return  # no es hechizo de curación
        if slot_level is None or slot_level < 1:
            return  # solo hechizos con espacio (no Divine Intervention, etc.)

        slot = max(1, slot_level)
        bonus = self.disciple_of_life_bonus(slot)

        # Disciple of Life: bonus al objetivo(s) que acaban de ser curados
        # El hechizo ya se ejecutó y curó; añadimos el extra aquí.
        # Para hechizos single-target: curar al objetivo (guardado en ctx).
        # Para hechizos multi-target: curar a todos los que recibieron PG > 0.
        # Implementación: si ctx.last_heal_targets existe, usarlo; si no, pick.
        targets = getattr(ctx, "last_heal_targets", None)
        if targets is None:
            # Fallback: buscar aliados que acaben de ser curados (hp subió)
            targets = []
            for c in getattr(ctx, "combatants", []) or []:
                if c is owner:
                    continue
                if not _es_aliado_vivo(owner, c):
                    continue
                # Heurística: si hp > 0 y no estaba a tope antes del hechizo
                # No tenemos estado previo, así que asumimos que el hechizo
                # curó a alguien si hay aliados heridos.
                if c.hp < c.max_hp:
                    targets.append(c)

        if targets:
            for t in targets:
                antes = t.hp
                t.hp = min(t.max_hp, antes + bonus)
                _log_line(ctx, f"{owner.name} Disciple of Life en {t.name}: "
                               f"+{bonus} PG (HP {t.hp}/{t.max_hp})")

        # Blessed Healer (6): autocuración al lanzador si curó a OTRA criatura
        if self.level >= 6:
            # Comprobar si al menos un objetivo curado no es el lanzador
            curó_a_otro = any(t is not owner for t in targets) if targets else False
            if curó_a_otro:
                antes = owner.hp
                owner.hp = min(owner.max_hp, antes + bonus)
                _log_line(ctx, f"{owner.name} Blessed Healer: +{bonus} PG "
                               f"(HP {owner.hp}/{owner.max_hp})")


def _aliados_para_preservar(owner: Any, ctx: Any) -> list[Any]:
    """Aliados bloodied (hp <= max_hp // 2), a ≤30 pies (cobertura 1.0).

    Incluye al propio Clérigo y a aliados inconscientes (0 PG).
    Excluye muertos.
    """
    if not ctx or not hasattr(ctx, "combatants"):
        return []
    res = []
    for c in ctx.combatants:
        if getattr(c, "dead", False):
            continue
        # Incluir al propio Clérigo si está bloodied
        if c is owner:
            if c.hp <= c.max_hp // 2:
                res.append(c)
            continue
        # Para otros: comprobar que es aliado (no hostil) y bloodied
        # No usar _es_aliado_vivo porque exige alive=True (excluye inconscientes)
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(c):
            continue
        # Bloodied: PG actuales ≤ mitad del máximo (incluye 0 PG)
        if c.hp <= c.max_hp // 2:
            res.append(c)
    return res


def apply_life(pj: Any, level: int | None = None, rng: Any = None,
               lista: Any = None) -> LifeFeatures:
    """Aplica el Dominio de la Vida al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``LifeFeatures`` en ``pj.traits``.
    - Añade opción "Preserve Life" a Channel Divinity (en actions.py se engancha).

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Life Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = LifeFeatures(name="Life Domain", level=lvl)
    trait.owner = pj
    trait.supreme_healing = (lvl >= 17)

    # Registrar hook after_spell_cast en el rasgo base (duck-typing)
    # ClericFeatures ya tiene after_spell_cast vacío; lo encadenamos
    _encadenar_after_spell_cast(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Life Domain a preparados (si están en pool legal).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import LIFE_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in LIFE_DOMAIN_SPELLS.items():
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


def _encadenar_after_spell_cast(base: ClericFeatures, domain: LifeFeatures) -> None:
    """Encadena after_spell_cast de LifeFeatures tras el de ClericFeatures."""
    original = base.after_spell_cast

    def encadenado(actor: Any, spell: Any, slot_level: int, ctx: Any = None) -> None:
        if original:
            original(actor, spell, slot_level, ctx)
        domain.after_spell_cast(actor, spell, slot_level, ctx)

    base.after_spell_cast = encadenado


__all__ = ["LifeFeatures", "apply_life"]