"""Clase Wizard (Mago, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del mago. Los rasgos de combate
(Arcane Recovery, Spell Mastery, Signature Spells...) se implementan aquí;
las subclases (escuelas) viven en :mod:`subclasses`.
``apply_wizard`` es la puerta de entrada y equivale a
``apply_class(pj, "wizard")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura**: el modelo de PJ no guarda competencias
  de arma/armadura; son dato sin efecto (mismo criterio que Cleric/Bard).

- **Spellcasting** (nivel 1): lanzador completo con Inteligencia, lista
  ``wizard``, 2 trucos (3 a nivel 4, 4 a nivel 10), hechizos preparados
  según tabla. Usa la infraestructura común (``SpellcastingDef`` +
  ``aplicar_lanzamiento``).

- **Arcane Recovery** (nivel 1): 1/descanso corto, recupera slots totales
  ≤ nivel/2 redondeado arriba (máx nivel 6). Se implementa como acción
  bonus ``ArcaneRecoveryAction`` que recarga slots elegibles.

- **Spell Mastery** (nivel 18): 2 trucos + 1 hechizo nivel 1/2 siempre
  preparados, no cuentan contra límite, pueden lanzarse a nivel base sin
  gastar slot. Se configura en ``apply_wizard`` marcando los hechizos
  elegidos con ``mastery=True``.

- **Signature Spells** (nivel 20): 2 hechizos nivel 3 siempre preparados,
  pueden lanzarse 1/descanso corto cada uno sin gastar slot. Se configura
  en ``apply_wizard`` marcando con ``signature=True``.

- **Escuelas (Subclases)**: cada escuela tiene hechizos siempre preparados
  (no cuentan contra límite) en niveles 2, 6, 10, 14. Se añaden en
  ``apply_<school>`` vía ``_añadir_hechizos_escuela``.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from functools import cached_property
from typing import Any

from ....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    WIZARD_ASI_LEVELS,
    WIZARD_EPIC_BOON_LEVEL,
    WIZARD_SAVES,
    WIZARD_SKILLS,
    WIZARD_SUBCLASS_LEVEL,
    WIZARD_SUBCLASS_FEATURE_LEVELS,
    wizard_cantrips_known,
    wizard_prepared_spells,
    arcane_recovery_slots_max,
    arcane_recovery_max_slot_level,
    SPELL_MASTERY_CANTRIPS_COUNT,
    SPELL_MASTERY_SPELLS_COUNT,
    SPELL_MASTERY_MAX_SPELL_LEVEL,
    SIGNATURE_SPELLS_COUNT,
    SIGNATURE_SPELLS_LEVEL,
    SCHOOL_SPELLS_MAP,
)
from ....core.dice import roll_dice
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.shared import proficiency_bonus
from ....core.spellcasting import SpellcastingDef
from ....core.skills import normalize_skill
from ...spells import aplicar_lanzamiento, hechizo_soportado
from ...spells.caster import PJSpellAction
from ...traits.base import Trait
from ..common import _de, _es_aliado_vivo, _cobertura, asignar_maestrias

# RNG por defecto para creación; apply_wizard acepta rng override
_RNG_CREACION = random.Random(0)


@dataclass
class WizardFeatures(Trait):
    """Rasgos de la clase Mago.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = WIZARD_ASI_LEVELS
    epic_boon_level: int = WIZARD_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas.
    maestrias: list[str] = field(default_factory=list)

    # Arcane Recovery (nivel 1): un uso por descanso corto.
    arcane_recovery_used: bool = False

    # Spell Mastery (nivel 18): índices de hechizos marcados como mastery.
    spell_mastery_spell_indices: set[str] = field(default_factory=set)
    spell_mastery_cantrip_indices: set[str] = field(default_factory=set)

    # Signature Spells (nivel 20): índices de hechizos marcados como signature.
    signature_spell_indices: set[str] = field(default_factory=set)
    signature_spells_used_this_rest: set[str] = field(default_factory=set)

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga Arcane Recovery y limpia flags por descanso."""
        self.arcane_recovery_used = False
        self.signature_spells_used_this_rest.clear()
        self._invalidate_cache()

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Arcane Recovery y Signature Spells en descanso corto."""
        if actor is not self.owner:
            return
        self.arcane_recovery_used = False
        self.signature_spells_used_this_rest.clear()

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno (no hay flags por turno en base)."""
        pass

    def _invalidate_cache(self) -> None:
        """Invalida cached_property (level/INT pueden haber cambiado)."""
        for prop in ("int_mod", "spell_save_dc", "spell_attack_bonus"):
            self.__dict__.pop(prop, None)

    # --- Spellcasting: CD y ataque de conjuro (cached_property) ---

    @cached_property
    def int_mod(self) -> int:
        """Modificador de Inteligencia cacheado."""
        if self.owner is not None:
            return self.owner.abilities.mod("int")
        return 0

    @cached_property
    def spell_save_dc(self) -> int:
        """CD de conjuros cacheada: 8 + mod INT + competencia."""
        if self.owner is not None:
            return 8 + self.int_mod + proficiency_bonus(self.level)
        return 0

    @cached_property
    def spell_attack_bonus(self) -> int:
        """Bonificador de ataque de conjuro cacheado: competencia + mod INT."""
        if self.owner is not None:
            return proficiency_bonus(self.level) + self.int_mod
        return 0


def _get_wizard_trait(actor: Any) -> WizardFeatures | None:
    """WizardFeatures del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, WizardFeatures):
            return trait
    return None


# Alias compatibilidad
_rasgo = _get_wizard_trait


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in WIZARD_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Mago: "
                f"opciones {sorted(WIZARD_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Mago elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        restantes = [s for s in WIZARD_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def apply_wizard(pj, skills=(), level=None, rng=None,
                 lista=None,
                 spell_mastery_cantrips=(),
                 spell_mastery_spells=(),
                 signature_spells=()) -> WizardFeatures:
    """Aplica la clase Mago a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Inteligencia y Sabiduría, las 2 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales.

    Parámetros de build (D2, D6, D18, D20):
    - ``spell_mastery_cantrips``: tupla de 2 índices de trucos (nivel 18+).
    - ``spell_mastery_spells``: tupla de 1 índice de hechizo nivel 1/2 (nivel 18+).
    - ``signature_spells``: tupla de 2 índices de hechizos nivel 3 (nivel 20+).
    - ``lista``: lista de hechizos de la clase (opcional, la carga apply_class).
    """
    # Import diferido para evitar ciclo: actions.py importa features.py
    from .actions import ArcaneRecoveryAction
    from ...spells import aplicar_lanzamiento
    from . import WIZARD_SPELLS

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(WIZARD_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = WizardFeatures(name="Mago", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas

    # Maestría con armas (PHB 2024: 2 armas sencillas, no escala).
    # El Mago elige de sus armas sencillas.
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Spellcasting (nivel 1): lanzador completo con INT, lista wizard.
    # La lista de clase se carga en data/ y se pasa vía apply_class(..., lista=...).
    # Si no se pasa lista, solo se crean los espacios de conjuros.
    aplicar_lanzamiento(pj, lvl, WIZARD_SPELLS, lista, rng=rng)

    # Configurar Spell Mastery (nivel 18+)
    if lvl >= 18:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            # Construir mapas índice -> spell para O(1) lookup
            cantrip_map = {getattr(s, "index", None): s for s in caster.trucos if getattr(s, "index", None)}
            prepared_map = {getattr(s, "index", None): s for s in caster.preparados if getattr(s, "index", None)}

            # Marcar trucos como mastery (no gastan slot al lanzarse a nivel base)
            for idx in spell_mastery_cantrips:
                spell = cantrip_map.get(idx)
                if spell:
                    spell.mastery = True
                    trait.spell_mastery_cantrip_indices.add(idx)
            # Marcar hechizo nivel 1/2 como mastery
            for idx in spell_mastery_spells:
                spell = prepared_map.get(idx)
                if spell:
                    spell.mastery = True
                    trait.spell_mastery_spell_indices.add(idx)

    # Configurar Signature Spells (nivel 20+)
    if lvl >= 20:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            prepared_map = {getattr(s, "index", None): s for s in caster.preparados if getattr(s, "index", None)}
            for idx in signature_spells:
                spell = prepared_map.get(idx)
                if spell:
                    spell.signature = True
                    trait.signature_spell_indices.add(idx)

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 1:
        # Arcane Recovery (acción Mágica, 1/descanso corto)
        acciones.append(ArcaneRecoveryAction())

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


def _añadir_hechizos_escuela(
    pj: Any,
    caster: Any,
    nivel: int,
    lista_clase: Any,
    school_name: str,
) -> None:
    """Añade hechizos de escuela a preparados (si están en pool legal y soportados).

    Función genérica para evitar duplicación en cada subclase.

    Args:
        pj: El personaje jugador
        caster: El caster del PJ (spellcasting_pc)
        nivel: Nivel de Mago del PJ
        lista_clase: Lista de hechizos de la clase Mago (puede ser None)
        school_name: Nombre de la escuela (clave en SCHOOL_SPELLS_MAP)
    """
    from ....core.classes import SCHOOL_SPELLS_MAP

    if lista_clase is None:
        return

    school_spells_table = SCHOOL_SPELLS_MAP.get(school_name)
    if not school_spells_table:
        return

    # Recolectar índices de school spells para niveles <= nivel del PJ
    school_indices = set()
    for clvl, spells in school_spells_table.items():
        if clvl <= nivel:
            school_indices.update(spells)

    # Construir mapa índice -> spell para O(1) lookup (local, no muta la lista)
    spell_map = {
        getattr(s, "index", None): s
        for s in lista_clase
        if getattr(s, "index", None) is not None
    }

    # Índices ya preparados para O(1) check
    prepared_indices = {getattr(s, "index", None) for s in caster.preparados}
    action_spell_indices = {getattr(a.spell, "index", None) for a in pj.actions if getattr(a, "spell", None)}

    # Orden estable: iterar el set directamente cambia con PYTHONHASHSEED.
    for idx in sorted(school_indices):
        if idx in prepared_indices:
            continue
        spell = spell_map.get(idx)
        if spell and hechizo_soportado(spell):
            caster.preparados.append(spell)
            prepared_indices.add(idx)
            if idx not in action_spell_indices:
                pj.actions.append(PJSpellAction(spell=spell, caster=caster))
                action_spell_indices.add(idx)


def _encadenar_hook(base: Any, domain: Any, hook_name: str) -> None:
    """Encadena un hook de la escuela tras el del rasgo base (modo 'chain': void-return)."""
    original = getattr(base, hook_name, None)
    domain_hook = getattr(domain, hook_name, None)

    if domain_hook is None:
        return

    def encadenado(*args: Any, **kwargs: Any) -> None:
        if original:
            original(*args, **kwargs)
        domain_hook(*args, **kwargs)

    setattr(base, hook_name, encadenado)


__all__ = ["WizardFeatures", "apply_wizard", "_añadir_hechizos_escuela", "_encadenar_hook", "WIZARD_SKILLS"]