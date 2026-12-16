"""Clase Sorcerer (Hechicero, PHB 2024): rasgos base y aplicación.

Este módulo concentra el código base del hechicero. Los rasgos de combate
(Font of Magic, Metamagic, Sorcerous Restoration...) se añaden aquí;
la subclase (Origen Hechicero) vive en :mod:`subclasses`.
``apply_sorcerer`` es la puerta de entrada y equivale a
``apply_class(pj, "sorcerer")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (dagas, dardos, hondas, bastones,
  ballestas ligeras): el modelo de PJ no guarda competencias de arma/armadura;
  son dato sin efecto (mismo criterio que Bard/Wizard).
- **Spellcasting** (nivel 1): lanzador completo con Carisma, lista ``sorcerer``,
  trucos conocidos y hechizos preparados según tabla. Usa la
  infraestructura común de lanzador de PJ (``SpellcastingDef`` +
  ``aplicar_lanzamiento``).
- **Font of Magic** (nivel 2): pool de Puntos de Hechicería (2 en nivel 2,
  escala +1/nivel). Acciones: crear slot (Action, coste tabla), convertir
  slot gastado en puntos (Bonus Action, 1 pt/nivel slot).
- **Metamagic** (nivel 2): 2 opciones conocidas, +1 en nivel 10, +1 en 17.
  Cada opción cuesta puntos (tabla METAMAGIC_COSTS). Se aplican al lanzar.
- **Sorcerous Origin** (nivel 3): subclase (Draconic, Wild Magic, etc.).
- **Sorcerous Restoration** (nivel 20): al terminar descanso corto, recupera
  hasta mitad nivel (redondeo abajo) puntos de hechicería, 1/descanso largo.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, ClassVar

from ....core.classes.sorcerer import (
    MIN_LEVEL,
    MAX_LEVEL,
    SORCERER_ASI_LEVELS,
    SORCERER_EPIC_BOON_LEVEL,
    SORCERER_SAVES,
    SORCERER_SKILLS,
    SORCERER_SUBCLASS_LEVEL,
    SORCERER_SUBCLASS_FEATURE_LEVELS,
    sorcerer_cantrips_known,
    sorcerer_prepared_spells,
    SORCERY_POINTS_BY_LEVEL,
    METAMAGIC_COSTS,
    METAMAGIC_KNOWN,
    SPELL_SLOT_COST,
    max_creatable_slot_level,
    slot_to_sorcery_points,
    sorcerous_restoration_points,
    spell_save_dc,
    spell_attack_bonus,
    _proficiency_bonus,
)
from ....core.dice import roll_dice
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.skills import normalize_skill
from ....core.spellcasting import SpellcastingDef
from ....core.classes.base_caster import FullCaster
from ...spells import aplicar_lanzamiento
from ...traits.base import Trait
from ..common import _de, _es_aliado_vivo, asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class SorcererFeatures(FullCaster):
    """Rasgos de la clase Hechicero.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    Hereda de FullCaster: cantrips_known, prepared_spells_count, spell_slots,
    spell_save_dc, spell_attack_bonus, prepare_spells, reset, etc.
    """

    # Name para compatibilidad con Trait base
    name: str = ""

    # Characteristic para lanzador: Carisma
    characteristic: ClassVar[str] = "cha"

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = SORCERER_ASI_LEVELS
    epic_boon_level: int = SORCERER_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)

    # Font of Magic (nivel 2).
    sorcery_points_max: int = 0
    sorcery_points_current: int = 0

    # Metamagic (nivel 2).
    metamagic_known: list[str] = field(default_factory=list)  # keys de METAMAGIC_COSTS

    # Sorcerous Restoration (nivel 20).
    sorcerous_restoration: bool = False
    sorcerous_restoration_used: bool = False  # 1 por descanso largo

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga puntos de hechicería y limpia flags."""
        super().reset()
        self.sorcery_points_current = self.sorcery_points_max

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga completa y resetea Sorcerous Restoration."""
        super().on_long_rest(actor, ctx) if hasattr(super(), "on_long_rest") else None
        if actor is not self.owner:
            return
        self.sorcery_points_current = self.sorcery_points_max
        self.sorcerous_restoration_used = False
        _log_line(ctx, f"{self.owner.name} recupera todos los Puntos de Hechicería (descanso largo)")

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Sorcerous Restoration (nivel 20): recupera hasta nivel//2 puntos."""
        if actor is not self.owner:
            return
        if self.sorcerous_restoration and not self.sorcerous_restoration_used:
            recovered = sorcerous_restoration_points(self.level)
            self.sorcery_points_current = min(
                self.sorcery_points_max,
                self.sorcery_points_current + recovered
            )
            self.sorcerous_restoration_used = True
            _log_line(ctx, f"{self.owner.name} recupera {recovered} Puntos de Hechicería (Sorcerous Restoration)")

    def can_apply_metamagic(self, metamagic: str) -> bool:
        """True si conoce la metamagia."""
        return metamagic in self.metamagic_known

    def spend_sorcery_points(self, cost: int) -> bool:
        """Gasta puntos de hechicería si hay suficientes."""
        if self.sorcery_points_current >= cost:
            self.sorcery_points_current -= cost
            return True
        return False

    def create_spell_slot(self, slot_level: int) -> bool:
        """Font of Magic: crea slot gastando puntos (Action).
        
        Coste según SPELL_SLOT_COST. Máx nivel = proficiency bonus.
        """
        if slot_level > max_creatable_slot_level(self.level):
            return False
        cost = SPELL_SLOT_COST.get(slot_level, 99)
        return self.spend_sorcery_points(cost)

    def convert_slot_to_points(self, slot_level: int) -> int:
        """Font of Magic: convierte slot gastado en puntos (Bonus Action).
        
        Gana 1 punto por nivel de slot.
        """
        gained = slot_to_sorcery_points(slot_level)
        self.sorcery_points_current = min(
            self.sorcery_points_max,
            self.sorcery_points_current + gained
        )
        return gained


def _rasgo(actor: Any) -> SorcererFeatures | None:
    """Primer ``SorcererFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, SorcererFeatures):
            return trait
    return None


def _validar_habilidades(skills) -> set[str]:
    """Valida habilidades contra la lista de la clase Hechicero."""
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in SORCERER_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Hechicero: "
                f"opciones {sorted(SORCERER_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Hechicero elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        restantes = [s for s in SORCERER_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def _elegir_metamagic(pj, level: int, metamagic, rng) -> list[str]:
    """Valida o elige al azar las metamagias conocidas según nivel."""
    cupo = METAMAGIC_KNOWN.get(level, 0)
    if metamagic:
        elegidas = []
        for m in metamagic:
            if m not in METAMAGIC_COSTS:
                raise ValueError(f"Metamagia desconocida: {m!r}. Válidas: {sorted(METAMAGIC_COSTS)}")
            if m not in elegidas:
                elegidas.append(m)
        if len(elegidas) > cupo:
            raise ValueError(
                f"Metamagic permite {cupo} opciones en nivel {level}: "
                f"{len(elegidas)} indicadas."
            )
        return elegidas
    if cupo > 0:
        return [str(x) for x in sample(rng, sorted(METAMAGIC_COSTS.keys()), cupo)]
    return []


def apply_sorcerer(pj, skills=(), level=None, rng=None, metamagic=(),
                   origin_spells=(), lista=None) -> SorcererFeatures:
    """Aplica la clase Hechicero a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Destreza y Carisma, 2 habilidades
    indicadas (validadas contra la lista de la clase).

    Parámetros de build:
    - ``metamagic``: lista de keys de metamagia (ej. ["quickened", "subtle"]).
    - ``origin_spells``: lista de índices de hechizos de origen (subclase).
    - ``lista``: lista de hechizos de la clase (opcional, la carga apply_class).
    """
    from .actions import MetamagicAction, FontOfMagicAction
    from . import SORCERER_SPELLS

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(SORCERER_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = SorcererFeatures(name="Hechicero", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas

    # Maestría con armas (PHB 2024: 2 armas sencillas, no escala).
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Font of Magic
    trait.sorcery_points_max = SORCERY_POINTS_BY_LEVEL.get(lvl, 0)
    trait.sorcery_points_current = trait.sorcery_points_max

    # Metamagic
    trait.metamagic_known = _elegir_metamagic(
        pj, lvl, metamagic, rng if rng is not None else _RNG_CREACION)

    # Sorcerous Restoration
    trait.sorcerous_restoration = lvl >= 20

    # Spellcasting (nivel 1): lanzador completo con CHA, lista sorcerer.
    from dnd_sim.data.class_spells import load_class_spell_list
    spell_list = lista if lista is not None else load_class_spell_list("sorcerer")
    aplicar_lanzamiento(pj, lvl, SORCERER_SPELLS, spell_list, rng=rng)

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 2:  # Font of Magic + Metamagic (en pj.actions; execute tolera candidate=None para el motor)
        acciones.append(FontOfMagicAction())
        acciones.append(MetamagicAction())

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


def _añadir_hechizos_origen(
    pj: Any,
    caster: Any,
    nivel: int,
    lista_clase: Any,
    origin_spells: list[str],
) -> None:
    """Añade hechizos de origen hechicero a preparados (siempre preparados, no cuentan contra límite).
    
    Similar a _añadir_hechizos_escuela para Wizard.
    """
    from ...spells import hechizo_soportado
    from ...spells.caster import PJSpellAction

    if lista_clase is None:
        return

    # Construir mapa índice -> spell para O(1) lookup
    spell_map = {
        getattr(s, "index", None): s
        for s in lista_clase
        if getattr(s, "index", None) is not None
    }

    # Índices ya preparados para O(1) check
    prepared_indices = {getattr(s, "index", None) for s in caster.preparados}
    action_spell_indices = {getattr(a.spell, "index", None) for a in pj.actions if getattr(a, "spell", None)}

    for idx in origin_spells:
        if idx in prepared_indices:
            continue
        spell = spell_map.get(idx)
        if spell and hechizo_soportado(spell):
            caster.preparados.append(spell)
            prepared_indices.add(idx)
            if idx not in action_spell_indices:
                pj.actions.append(PJSpellAction(spell=spell, caster=caster))
                action_spell_indices.add(idx)


__all__ = ["SorcererFeatures", "apply_sorcerer", "_añadir_hechizos_origen"]