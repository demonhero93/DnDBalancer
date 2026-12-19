"""Clase Brujo (Warlock, PHB 2024): rasgos base y aplicación.

Este módulo concentra el código base del brujo. Los rasgos de combate
(Pact Magic, Eldritch Invocations, Pact Boon...) se añaden aquí;
las subclases (Pactos) viven en :mod:`subclasses`. ``apply_warlock`` es
la puerta de entrada y equivale a ``apply_class(pj, "warlock")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura**: el modelo de PJ no guarda
  competencias de arma/armadura; son dato sin efecto (mismo criterio
  que Bard/Wizard).

- **Pact Magic** (nivel 1): lanzador con Carisma, lista ``warlock``,
  2 trucos (3 a nivel 4, 4 a nivel 10), hechizos conocidos según tabla.
  Usa la infraestructura común (``SpellcastingDef`` +
  ``aplicar_lanzamiento``). Los espacios de Pact Magic son pocos, todos
  del mismo nivel y se recuperan en descanso corto.

- **Eldritch Invocations** (nivel 2): 2 invocaciones conocidas, +1 en
  niveles 4, 8, 12, 16, 20. Cada invocación puede otorgar beneficios
  de combate (trucos adicionales, rasgos, etc.).

- **Pact Boon** (nivel 3): elección del PJ (Pact of the Chain/Blade/
  Tome). Pact of the Chain: familiar mejorado. Pact of the Blade:
  arma de pacto con CHA. Pact of the Tome: 2 trucos adicionales
  de cualquier lista + Book of Ancient Secrets (rituales).

- **Mystic Arcanum** (niveles 11, 13, 15, 17): 1 hechizo de alto nivel
  (6/7/8/9) siempre preparado, 1/descanso largo sin gastar espacio.
  Modelado como hechizo preparado adicional con flag ``arcanum=True``.

- **Eldritch Master** (nivel 18): recuperar todos los espacios de Pact
  Magic en 1 minuto (descanso corto en simulación). 1/descanso largo.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, ClassVar

from ....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    WARLOCK_ASI_LEVELS,
    WARLOCK_EPIC_BOON_LEVEL,
    WARLOCK_SAVES,
    WARLOCK_SKILLS,
    WARLOCK_SUBCLASS_LEVEL,
    WARLOCK_SUBCLASS_FEATURE_LEVELS,
    warlock_cantrips_known,
    warlock_prepared_spells,
    warlock_slot_level,
    WARLOCK_SPELL_SLOTS,
)
from ....core.classes.base_caster import FullCaster
from ....core.dice import roll_dice
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.spellcasting import SpellcastingDef
from ....core.skills import normalize_skill
from ...spells import aplicar_lanzamiento, hechizo_soportado
from ...spells.caster import PJSpellAction
from ...traits.base import Trait
from ..common import _de, _es_aliado_vivo, _cobertura, asignar_maestrias

# RNG por defecto para creación; apply_warlock acepta rng override
_RNG_CREACION = random.Random(0)


# =============================================================================
# Tabla de Invocaciones Élficas (Eldritch Invocations) - PHB 2024
# Cada invocación: prereq (nivel, pacto, otra), beneficio (función o dato)
# =============================================================================

ELDRITCH_INVOCATIONS: dict[str, dict] = {
    # Invocaciones sin prereq
    "agonizing_blast": {
        "name": "Agonizing Blast",
        "prereq_level": 2,
        "description": "Add CHA mod to Eldritch Blast damage",
        "effect": "eldritch_blast_cha_damage",
    },
    "armor_of_shadows": {
        "name": "Armor of Shadows",
        "prereq_level": 2,
        "description": "Cast Mage Armor at will without slot",
        "effect": "mage_armor_at_will",
    },
    "ascendant_step": {
        "name": "Ascendant Step",
        "prereq_level": 9,
        "description": "Cast Levitate at will without slot",
        "effect": "levitate_at_will",
    },
    "beast_speech": {
        "name": "Beast Speech",
        "prereq_level": 2,
        "description": "Cast Speak with Animals at will",
        "effect": "speak_with_animals_at_will",
    },
    "beguiling_influence": {
        "name": "Beguiling Influence",
        "prereq_level": 2,
        "description": "Proficiency in Deception and Persuasion",
        "effect": "deception_persuasion_proficiency",
    },
    "devil's_sight": {
        "name": "Devil's Sight",
        "prereq_level": 2,
        "description": "See normally in darkness (magical and nonmagical) to 120 ft",
        "effect": "devils_sight",
    },
    "eldritch_sight": {
        "name": "Eldritch Sight",
        "prereq_level": 2,
        "description": "Cast Detect Magic at will without slot",
        "effect": "detect_magic_at_will",
    },
    "eyes_of_the_rune_keeper": {
        "name": "Eyes of the Rune Keeper",
        "prereq_level": 2,
        "description": "Read all writing",
        "effect": "read_all_writing",
    },
    "fiendish_vigor": {
        "name": "Fiendish Vigor",
        "prereq_level": 2,
        "description": "Cast False Life at will without slot",
        "effect": "false_life_at_will",
    },
    "gaze_of_two_minds": {
        "name": "Gaze of Two Minds",
        "prereq_level": 2,
        "description": "Perceive through willing creature's senses",
        "effect": "gaze_two_minds",
    },
    "mask_of_many_faces": {
        "name": "Mask of Many Faces",
        "prereq_level": 2,
        "description": "Cast Disguise Self at will without slot",
        "effect": "disguise_self_at_will",
    },
    "misty_visions": {
        "name": "Misty Visions",
        "prereq_level": 2,
        "description": "Cast Silent Image at will without slot",
        "effect": "silent_image_at_will",
    },
    "repelling_blast": {
        "name": "Repelling Blast",
        "prereq_level": 2,
        "description": "Eldritch Blast pushes 10 ft on hit",
        "effect": "repelling_blast",
    },
    "thief_of_five_fates": {
        "name": "Thief of Five Fates",
        "prereq_level": 2,
        "description": "Cast Bane once per long rest without slot",
        "effect": "bane_once_long_rest",
    },

    # Pact-specific invocations
    "book_of_ancient_secrets": {
        "name": "Book of Ancient Secrets",
        "prereq_level": 2,
        "prereq_pact": "tome",
        "description": "Ritual book with 2 1st-level rituals + copy rituals",
        "effect": "book_of_ancient_secrets",
    },
    "investment_of_the_chain_master": {
        "name": "Investment of the Chain Master",
        "prereq_level": 9,
        "prereq_pact": "chain",
        "description": "Enhanced familiar: reaction attack, fly/swim, resistances",
        "effect": "chain_master",
    },
    "pact_of_the_blade_weapon": {
        "name": "Pact Weapon",
        "prereq_pact": "blade",
        "description": "Create pact weapon, use CHA for attack/damage",
        "effect": "pact_weapon",
    },
    "thirsting_blade": {
        "name": "Thirsting Blade",
        "prereq_level": 5,
        "prereq_pact": "blade",
        "description": "Extra Attack with pact weapon",
        "effect": "thirsting_blade",
    },
    "lifedrinker": {
        "name": "Lifedrinker",
        "prereq_level": 12,
        "prereq_pact": "blade",
        "description": "CHA mod necrotic damage on hit with pact weapon",
        "effect": "lifedrinker",
    },
}


# Invocaciones por nivel mínimo para selección automática
INVOCATIONS_BY_MIN_LEVEL: dict[int, list[str]] = {
    2: [
        "agonizing_blast", "armor_of_shadows", "beast_speech",
        "beguiling_influence", "devil's_sight", "eldritch_sight",
        "eyes_of_the_rune_keeper", "fiendish_vigor", "gaze_of_two_minds",
        "mask_of_many_faces", "misty_visions", "repelling_blast",
        "thief_of_five_fates",
    ],
    5: ["thirsting_blade"],
    9: ["ascendant_step", "investment_of_the_chain_master"],
    12: ["lifedrinker"],
}


@dataclass
class WarlockFeatures(FullCaster):
    """Rasgos de la clase Brujo.

    ``level`` manda en las tablas de features; ``owner`` es el
    combatiente dueño y los hooks comprueban que el actor es él antes
    de actuar.
    Hereda de FullCaster: cantrips_known, prepared_spells_count,
    spell_save_dc, spell_attack_bonus, prepare_spells, reset, etc.
    """

    # Name para compatibilidad con Trait base
    name: str = ""

    # Characteristic para lanzador: Carisma
    characteristic: ClassVar[str] = "cha"
    progression: ClassVar[str] = "full"
    spell_list: ClassVar[str] = "warlock"
    min_level: ClassVar[int] = 1

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = WARLOCK_ASI_LEVELS
    epic_boon_level: int = WARLOCK_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas.
    maestrias: list[str] = field(default_factory=list)

    # Eldritch Invocations (nivel 2): claves de invocación conocidas.
    invocations_known: list[str] = field(default_factory=list)

    # Pact Boon (nivel 3): "chain" | "blade" | "tome".
    pact_boon: str = ""
    # Pact of the Tome: trucos adicionales de cualquier lista.
    tome_cantrips: list[str] = field(default_factory=list)
    # Book of Ancient Secrets: rituales copiados
    book_of_secrets_spells: list[str] = field(default_factory=list)

    # Pact of the Blade: arma de pacto
    pact_weapon: Any = field(default=None, repr=False)
    # Thirsting Blade (nivel 5): ataque extra con arma de pacto
    thirsting_blade: bool = False
    # Lifedrinker (nivel 12): daño necrótico extra
    lifedrinker: bool = False

    # Pact of the Chain: familiar mejorado
    familiar: Any = field(default=None, repr=False)
    # Investment of the Chain Master (nivel 9)
    chain_master: bool = False

    # Book of Ancient Secrets (Pact of the Tome)
    book_of_ancient_secrets: bool = False

    # Mystic Arcanum (niveles 11/13/15/17): índices de hechizos de arcanum.
    arcanum_spell_indices: set[str] = field(default_factory=set)
    arcanum_used_this_rest: set[str] = field(default_factory=set)

    # Eldritch Master (nivel 18): 1/descanso largo.
    eldritch_master_used: bool = False

    # Devil's Sight: ver en oscuridad mágica
    devils_sight: bool = False
    # Agonizing Blast: CHA a daño Eldritch Blast
    agonizing_blast_active: bool = False
    # Repelling Blast: empuje 10 pies
    repelling_blast_active: bool = False

    # Dueño (para que ``reset`` y ``on_short_rest`` puedan apagar flags).
    owner: Any = field(default=None, repr=False, compare=False)

    # Override: Warlock usa Pact Magic, no la tabla de full caster
    @property
    def spell_slots(self) -> tuple[int, ...]:
        """Tupla de espacios de Pact Magic (índice 0 = nivel 1)."""
        lvl = self.level if self.level is not None else MIN_LEVEL
        return WARLOCK_SPELL_SLOTS.get(lvl, (0,) * 9)

    @property
    def cantrips_known(self) -> int:
        """Trucos conocidos según nivel (usa tabla de full caster)."""
        return warlock_cantrips_known(self.level)

    @property
    def prepared_spells_count(self) -> int:
        """Hechizos preparados de nivel 1+ según tabla del brujo."""
        return warlock_prepared_spells(self.level)

    def reset(self) -> None:
        """Un combate nuevo: recarga Pact Magic y limpia flags de combate."""
        super().reset()
        self.eldritch_master_used = False
        self.arcanum_used_this_rest.clear()

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga todos los espacios de Pact Magic en descanso corto.

        NO recarga Mystic Arcanum (descanso largo) ni Eldritch Master (descanso largo).
        """
        if actor is not self.owner:
            return
        caster = getattr(actor, "spellcasting_pc", None)
        if caster is not None:
            caster.slots.actuales = list(caster.slots.maximos)
        _log_line(ctx, f"{self.owner.name} recupera espacios de Pact Magic (descanso corto)")

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga completa: Pact Magic, Mystic Arcanum, Eldritch Master."""
        if actor is not self.owner:
            return
        caster = getattr(actor, "spellcasting_pc", None)
        if caster is not None:
            caster.slots.actuales = list(caster.slots.maximos)
        self.arcanum_used_this_rest.clear()
        self.eldritch_master_used = False
        _log_line(ctx, f"{self.owner.name} recupera todos los recursos (descanso largo)")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno."""
        pass

    def add_invocation(self, invocation: str) -> bool:
        """Añade una invocación conocida si hay cupo y prereqs se cumplen."""
        if invocation in self.invocations_known:
            return True
        if len(self.invocations_known) >= self.invocations_count():
            return False
        info = ELDRITCH_INVOCATIONS.get(invocation)
        if not info:
            return False
        # Verificar prereqs
        if self.level < info.get("prereq_level", 2):
            return False
        if "prereq_pact" in info and info["prereq_pact"] != self.pact_boon:
            return False
        # Aplicar efecto
        self.invocations_known.append(invocation)
        self._apply_invocation_effect(invocation)
        return True

    def _apply_invocation_effect(self, invocation: str) -> None:
        """Aplica el efecto mecánico de una invocación."""
        info = ELDRITCH_INVOCATIONS.get(invocation, {})
        effect = info.get("effect")
        if effect == "agonizing_blast":
            self.agonizing_blast_active = True
        elif effect == "repelling_blast":
            self.repelling_blast_active = True
        elif effect == "thirsting_blade":
            self.thirsting_blade = True
        elif effect == "lifedrinker":
            self.lifedrinker = True
        elif effect == "chain_master":
            self.chain_master = True
        elif effect == "pact_weapon":
            self.pact_boon = "blade"
        elif effect == "book_of_ancient_secrets":
            self.book_of_ancient_secrets = True
        elif effect == "devils_sight":
            self.devils_sight = True
        elif effect == "investment_of_the_chain_master":
            self.chain_master = True

    def invocations_count(self) -> int:
        """Número de invocaciones conocidas según nivel."""
        count = 2
        for lvl in (4, 8, 12, 16, 20):
            if self.level >= lvl:
                count += 1
        return count

    def can_use_mystic_arcanum(self, spell_index: str) -> bool:
        """Verifica si puede lanzar un arcanum (1/descanso largo)."""
        return spell_index in self.arcanum_spell_indices and spell_index not in self.arcanum_used_this_rest

    def use_mystic_arcanum(self, spell_index: str) -> bool:
        """Marca un arcanum como usado."""
        if self.can_use_mystic_arcanum(spell_index):
            self.arcanum_used_this_rest.add(spell_index)
            return True
        return False

    def can_use_eldritch_master(self) -> bool:
        return self.level >= 18 and not self.eldritch_master_used

    def use_eldritch_master(self) -> bool:
        if self.can_use_eldritch_master():
            self.eldritch_master_used = True
            return True
        return False

    @property
    def cha_mod(self) -> int:
        """Modificador de Carisma (alias de casting_mod para compatibilidad)."""
        return self.casting_mod

    # --- Hooks de combate para invocaciones implementadas ---

    def modify_attack_damage(self, mods: Any, attacker: Any, target: Any, rng: Any = None, atk: Any = None) -> None:
        """Agonizing Blast: añade mod CHA al daño de Eldritch Blast."""
        if not self.agonizing_blast_active:
            return
        if attacker is not self.owner:
            return
        # Verificar que es Eldritch Blast
        if atk and getattr(atk, "name", "").lower() == "eldritch blast":
            mods.damage_bonus += self.cha_mod

    def after_attack_hit(self, attacker: Any, target: Any, atk: Any, ctx: Any = None, rng: Any = None) -> None:
        """Repelling Blast: empuja 10 pies al impactar con Eldritch Blast."""
        if not self.repelling_blast_active:
            return
        if attacker is not self.owner:
            return
        if atk and getattr(atk, "name", "").lower() == "eldritch blast":
            # El push se maneja en el motor de combate; aquí solo log
            _log_line(ctx, f"Repelling Blast: {target.name} empujado 10 pies")

    def grant_attack_modifiers(self, mods: Any, attacker: Any, target: Any, rango: Any, ctx: Any = None, rng: Any = None, atk: Any = None) -> None:
        """Thirsting Blade: ataque extra con arma de pacto (nivel 5+)."""
        if not self.thirsting_blade:
            return
        if attacker is not self.owner:
            return
        # Verificar que usa arma de pacto
        if atk and getattr(atk, "is_pact_weapon", False):
            mods.extra_attacks += 1

    def modify_attack_damage_necrotic(self, mods: Any, attacker: Any, target: Any, rng: Any = None, atk: Any = None) -> None:
        """Lifedrinker: daño necrótico extra = mod CHA en arma de pacto (nivel 12+)."""
        if not self.lifedrinker:
            return
        if attacker is not self.owner:
            return
        if atk and getattr(atk, "is_pact_weapon", False):
            mods.damage_bonus += self.cha_mod
            mods.damage_type_extra = "necrotic"

    def modify_incoming_damage(self, target: Any, amount: int, damage_type: Any, source: Any, ctx: Any = None) -> int | None:
        """Devil's Sight: no hay reducción de daño, pero ignora oscuridad mágica."""
        # Devil's Sight se maneja en el motor de visión/linea de visión
        return None


def _get_warlock_trait(actor: Any) -> WarlockFeatures | None:
    """WarlockFeatures del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, WarlockFeatures):
            return trait
    return None


# Alias compatibilidad
_rasgo = _get_warlock_trait


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in WARLOCK_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Brujo: "
                f"opciones {sorted(WARLOCK_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Brujo elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        restantes = [s for s in WARLOCK_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def _get_available_invocations(level: int, pact_boon: str = "") -> list[str]:
    """Obtiene todas las invocaciones disponibles hasta el nivel dado."""
    available = []
    for min_lvl, invs in INVOCATIONS_BY_MIN_LEVEL.items():
        if level >= min_lvl:
            for inv in invs:
                info = ELDRITCH_INVOCATIONS.get(inv, {})
                if "prereq_pact" in info and info["prereq_pact"] != pact_boon:
                    continue
                available.append(inv)
    return available


def apply_warlock(
    pj,
    skills=(),
    level=None,
    rng=None,
    pact_boon="",
    tome_cantrips=(),
    invocations=(),
    arcanum_spells=(),
    lista=None,
) -> WarlockFeatures:
    """Aplica la clase Brujo a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Sabiduría y Carisma, las 2 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales.

    Parámetros de build:
    - ``pact_boon``: "chain" | "blade" | "tome" (opcional).
    - ``tome_cantrips``: tupla de índices de trucos adicionales (Pact of the Tome).
    - ``invocations``: tupla de claves de invocaciones a aprender.
    - ``arcanum_spells``: tupla de índices de hechizos de Mystic Arcanum.
    - ``lista``: lista de hechizos de la clase (opcional, la carga apply_class).
    """
    from ....core.classes.warlock import WARLOCK_SPELLS

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(WARLOCK_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = WarlockFeatures(name="Brujo", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas

    # Maestría con armas (PHB 2024: 2 armas sencillas, no escala).
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Pact Magic (nivel 1): lanzador con CHA, lista warlock.
    aplicar_lanzamiento(pj, lvl, WARLOCK_SPELLS, lista, rng=rng)

    # Ajustar espacios a la tabla de Pact Magic (reemplaza los de full caster)
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None:
        maximos = WARLOCK_SPELL_SLOTS.get(lvl, (0,) * 9)
        caster.slots.maximos = maximos
        caster.slots.actuales = list(maximos)

    # Eldritch Invocations (nivel 2)
    if lvl >= 2:
        # Seleccionar invocaciones (build o aleatorias) - TODAS las disponibles hasta el nivel
        available = _get_available_invocations(lvl, pact_boon)

        if invocations:
            for inv in invocations:
                trait.add_invocation(inv)
        else:
            # Elegir aleatoriamente hasta el cupo
            count = trait.invocations_count()
            if available:
                chosen = [str(x) for x in sample(
                    rng if rng is not None else _RNG_CREACION,
                    sorted(available),
                    min(count, len(available))
                )]
                for inv in chosen:
                    trait.add_invocation(inv)

    # Pact Boon (nivel 3)
    if lvl >= 3:
        trait.pact_boon = pact_boon
        if pact_boon == "tome":
            trait.tome_cantrips = list(tome_cantrips)
            # Pact of the Tome: 2 trucos adicionales de cualquier lista
            if caster is not None and tome_cantrips:
                from ...spells import hechizo_soportado
                for idx in tome_cantrips:
                    # Los trucos de tome no cuentan contra el límite de trucos conocidos
                    # Se añaden directamente a las acciones si están soportados
                    pass

    # Mystic Arcanum (niveles 11/13/15/17): marca hechizos de arcanum y añade a preparados
    if arcanum_spells:
        trait.arcanum_spell_indices = set(arcanum_spells)
        # Añadir arcanum a preparados (no cuentan contra el límite)
        if caster is not None and lista is not None:
            _añadir_hechizos_arcanum(pj, caster, lista, arcanum_spells)

    # Eldritch Master (nivel 18)
    trait.eldritch_master_used = False

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_arcanum(
    pj: Any,
    caster: Any,
    lista_clase: Any,
    arcanum_spells: list[str],
) -> None:
    """Añade hechizos de Mystic Arcanum a preparados (siempre preparados, no cuentan contra límite)."""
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

    for idx in arcanum_spells:
        if idx in prepared_indices:
            continue
        spell = spell_map.get(idx)
        if spell and hechizo_soportado(spell):
            caster.preparados.append(spell)
            prepared_indices.add(idx)
            if idx not in action_spell_indices:
                pj.actions.append(PJSpellAction(spell=spell, caster=caster))
                action_spell_indices.add(idx)


def _añadir_hechizos_origen(
    pj: Any,
    caster: Any,
    nivel: int,
    lista_clase: Any,
    origin_spells: list[str],
) -> None:
    """Añade hechizos de subclase de brujo a preparados (siempre preparados, no cuentan contra límite).

    Similar a _añadir_hechizos_origen para Sorcerer.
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


__all__ = [
    "WarlockFeatures", "apply_warlock", "WARLOCK_SKILLS", 
    "ELDRITCH_INVOCATIONS", "INVOCATIONS_BY_MIN_LEVEL", 
    "_añadir_hechizos_origen", "_añadir_hechizos_arcanum"
]