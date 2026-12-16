"""Clase Druid (Druida, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del druida. Los rasgos de combate
(Wild Shape, Wild Companion, Timeless Body, Beast Spells, Archdruid...)
se implementan aquí; las subclases (Circle of the Land/Moon/Sea/Stars/Spores)
viven en :mod:`subclasses`. ``apply_druid`` es la puerta de entrada y
equivale a ``apply_class(pj, "druid")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (sencillas, armaduras ligeras/medias
  no metálicas, escudos no metálicos): el modelo de PJ no guarda
  competencias de arma/armadura; son dato sin efecto (mismo criterio que
  Cleric/Rogue).
- **Spellcasting** (nivel 1): lanzador completo con Sabiduría, lista
  ``druid``, 2 trucos (3 a nivel 4, 4 a nivel 10), hechizos preparados
  según tabla. Usa la infraestructura común de lanzador de PJ
  (``SpellcastingDef`` + ``aplicar_lanzamiento``).
- **Druidic** (nivel 1): lenguaje secreto, dato sin efecto en combate.
- **Druidcraft** (nivel 1): truco, dato sin efecto en combate (ya en lista).
- **Wild Shape** (nivel 2): 2 usos por descanso corto, acción bonus.
  Transforma en bestia (CR según nivel, nado nivel 5+, vuelo nivel 8+).
  HP pool = HP de la bestia; al llegar a 0 revierte (exceso de daño pasa).
  En forma: stats de la bestia, acciones de la bestia, no puede lanzar
  hechizos (salvo Beast Spells nivel 18+), mantiene alineación/personalidad,
  competencia en salvaciones de la bestia, puede usar rasgos de clase
  (Channel Nature no, pero sí rasgos de subclase que no requieran hechizos).
- **Wild Companion** (nivel 2, opcional): gasta 1 uso de Wild Shape →
  ``Find Familiar`` (spirit, no requiere componentes). Dura hasta descanso
  largo o hasta que se use Wild Shape otra vez.
- **Timeless Body** (nivel 18): envejece 1/10, no puede ser envejecido
  mágicamente. Dato sin efecto en combate.
- **Beast Spells** (nivel 18): puede lanzar hechizos en Wild Shape
  (somáticos/verbales, no materiales).
- **Archdruid** (nivel 20): Wild Shape ilimitado (usos no se agotan),
  ignora componentes verbales/somáticos en hechizos de druida, ventaja
  en salvaciones vs hechizos.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from dnd_sim.core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    DRUID_ASI_LEVELS,
    DRUID_EPIC_BOON_LEVEL,
    DRUID_SAVES,
    DRUID_SKILLS,
    DRUID_SUBCLASS_LEVEL,
    DRUID_SUBCLASS_FEATURE_LEVELS,
    druid_cantrips_known,
    druid_prepared_spells,
    wild_shape_uses,
    wild_shape_max_cr,
    wild_shape_swim_fly,
    spell_save_dc,
    spell_attack_bonus,
    WILD_SHAPE_FORMS_BY_CR,
    WILD_SHAPE_SWIM_FORMS,
    WILD_SHAPE_FLY_FORMS,
)
from dnd_sim.core.dice import roll_dice
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.core.randomness import pick, sample
from dnd_sim.core.spellcasting import SpellcastingDef
from dnd_sim.core.skills import normalize_skill
from dnd_sim.rules.spells import aplicar_lanzamiento, hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction
from dnd_sim.rules.traits.base import Trait
from dnd_sim.rules.classes.common import _de, _es_aliado_vivo, asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class DruidFeatures(Trait):
    """Rasgos de la clase Druida.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = DRUID_ASI_LEVELS
    epic_boon_level: int = DRUID_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas.
    maestrias: list[str] = field(default_factory=list)

    # Wild Shape (nivel 2).
    wild_shape_uses_max: int = 0
    wild_shape_uses_current: int = 0
    wild_shape_active: bool = False
    wild_shape_form: str | None = None  # índice API de la bestia (ej. "wolf")
    wild_shape_hp_pool: int = 0  # HP actuales de la forma
    wild_shape_max_hp: int = 0  # HP máximos de la forma

    # Wild Companion (nivel 2, opcional).
    has_wild_companion: bool = False
    wild_companion_active: bool = False

    # Circle (subclase) — se setea en apply_* de la subclase.
    circle: str | None = None  # "land", "moon", "sea", "stars", "spores"

    # Timeless Body / Beast Spells / Archdruid (niveles 18/20).
    timeless_body: bool = False
    beast_spells: bool = False
    archdruid: bool = False

    # Cache de valores calculados.
    _cached_spell_save_dc: int | None = None
    _cached_wis_mod: int | None = None

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga Wild Shape uses y limpia flags."""
        self.wild_shape_uses_current = self.wild_shape_uses_max
        self._cached_spell_save_dc = None
        self._cached_wis_mod = None

    def on_short_rest(self, actor: Any, ctx: Any = None, rng: Any = None) -> None:
        """Descanso corto: recarga Wild Shape (y Natural Recovery en Land)."""
        if actor is not self.owner:
            return
        self.wild_shape_uses_current = self.wild_shape_uses_max
        # Natural Recovery (Circle of the Land) se encadena desde la subclase

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicia flags de 'una vez por turno' al empezar el turno propio."""
        if actor is not self.owner:
            return
        # Las subclases pueden encadenar hooks para sus propias features

    @property
    def spell_save_dc(self) -> int:
        """CD de conjuros cacheada: 8 + mod SAB + competencia."""
        if self._cached_spell_save_dc is None and self.owner is not None:
            wis_mod = self.owner.abilities.mod("wis")
            self._cached_wis_mod = wis_mod
            self._cached_spell_save_dc = 8 + wis_mod + self._proficiency_bonus(self.level)
        return self._cached_spell_save_dc or 0

    def _proficiency_bonus(self, level: int) -> int:
        """Bono de competencia sin importar otro módulo de ``core``."""
        return 2 + (min(max(level, 1), 20) - 1) // 4

    # --- Wild Shape helpers ---

    def can_wild_shape(self, rng: Any) -> bool:
        """¿Puede usar Wild Shape? (nivel >= 2, usos > 0, rng disponible)."""
        return (
            self.level >= 2
            and self.wild_shape_uses_current > 0
            and rng is not None
            and not self.wild_shape_active
        )

    def _get_beast_statblock(self, form: str, rng: Any) -> dict[str, Any] | None:
        """Carga el stat block de una bestia desde la API (con caché simple)."""
        from ....data.loader import load_monster
        from ....data.api_client import MonsterNotFoundError, NetworkError

        try:
            monster = load_monster(form)
            return {
                "hp": monster.hp,
                "ac": monster.ac,
                "abilities": monster.abilities,
                "attacks": monster.attacks,
                "speed": monster.speed,
                "size": monster.size,
                "traits": monster.traits,
                "saves": getattr(monster, "save_proficiencies", set()),
                "skills": getattr(monster, "skill_proficiencies", set()),
            }
        except (MonsterNotFoundError, NetworkError, FileNotFoundError, KeyError):
            return None

    def assume_wild_shape(self, form: str, rng: Any, ctx: Any = None) -> bool:
        """Asume Forma Salvaje: gasta uso, carga bestia, setea HP pool."""
        if not self.can_wild_shape(rng):
            return False

        # Validar CR según nivel
        max_cr = wild_shape_max_cr(self.level)
        # TODO: verificar CR de la bestia contra max_cr (requiere load_monster)

        # Validar nado/vuelo
        can_swim, can_fly = wild_shape_swim_fly(self.level)
        if form in WILD_SHAPE_SWIM_FORMS and not can_swim:
            return False
        if form in WILD_SHAPE_FLY_FORMS and not can_fly:
            return False

        statblock = self._get_beast_statblock(form, rng)
        if statblock is None:
            return False

        self.wild_shape_uses_current -= 1
        self.wild_shape_active = True
        self.wild_shape_form = form
        self.wild_shape_max_hp = statblock["hp"]
        self.wild_shape_hp_pool = statblock["hp"]

        # Aplicar stats de la bestia al owner (guardar originales para revertir)
        owner = self.owner
        owner._wild_shape_backup = {
            "hp": owner.hp,
            "max_hp": owner.max_hp,
            "ac": owner.ac,
            "abilities": owner.abilities,
            "attacks": owner.attacks,
            "speed": getattr(owner, "speed", None),
            "size": owner.size,
            "traits": owner.traits,
            "save_proficiencies": owner.save_proficiencies,
            "skill_proficiencies": owner.skill_proficiencies,
        }

        owner.max_hp = statblock["hp"]
        owner.hp = statblock["hp"]
        owner.ac = statblock["ac"]
        owner.abilities = statblock["abilities"]
        owner.attacks = statblock["attacks"]
        owner.speed = statblock["speed"]
        owner.size = statblock["size"]
        # Traits: mantener rasgos de clase, añadir rasgos de bestia
        owner.traits = list(owner.traits) + statblock["traits"]
        owner.save_proficiencies = statblock["saves"]
        owner.skill_proficiencies = statblock["skills"]

        _log_line(ctx, f"{owner.name} asume Forma Salvaje: {form} (HP {owner.hp}/{owner.max_hp})")
        return True

    def revert_wild_shape(self, ctx: Any = None) -> None:
        """Revierte Forma Salvaje: restaura stats originales."""
        if not self.wild_shape_active:
            return

        owner = self.owner
        backup = getattr(owner, "_wild_shape_backup", None)
        if backup:
            owner.hp = min(backup["hp"], backup["max_hp"])
            owner.max_hp = backup["max_hp"]
            owner.ac = backup["ac"]
            owner.abilities = backup["abilities"]
            owner.attacks = backup["attacks"]
            owner.speed = backup["speed"]
            owner.size = backup["size"]
            owner.traits = backup["traits"]
            owner.save_proficiencies = backup["save_proficiencies"]
            owner.skill_proficiencies = backup["skill_proficiencies"]
            del owner._wild_shape_backup

        self.wild_shape_active = False
        self.wild_shape_form = None
        self.wild_shape_hp_pool = 0
        self.wild_shape_max_hp = 0

        _log_line(ctx, f"{owner.name} revierte Forma Salvaje")

    def take_wild_shape_damage(self, damage: int, ctx: Any = None) -> int:
        """Aplica daño al HP pool de Wild Shape. Retorna daño exceso (que pasa al PJ)."""
        if not self.wild_shape_active:
            return damage

        self.wild_shape_hp_pool -= damage
        if self.wild_shape_hp_pool <= 0:
            excess = -self.wild_shape_hp_pool
            self.revert_wild_shape(ctx)
            return excess
        return 0

    # --- Wild Companion ---

    def can_wild_companion(self, rng: Any) -> bool:
        """¿Puede invocar Wild Companion? (nivel >= 2, uso Wild Shape disponible)."""
        return (
            self.level >= 2
            and self.wild_shape_uses_current > 0
            and rng is not None
            and not self.wild_companion_active
        )

    def summon_wild_companion(self, rng: Any) -> bool:
        """Invoca Wild Companion (Find Familiar spirit). Gasta 1 uso Wild Shape."""
        if not self.can_wild_companion(rng):
            return False

        self.wild_shape_uses_current -= 1
        self.wild_companion_active = True
        # TODO: crear familiar como Combatant aliado (stat block spirit)
        _log_line(None, f"{self.owner.name} invoca Wild Companion (spirit)")
        return True

    # --- Beast Spells / Archdruid ---
    def can_cast_in_wild_shape(self) -> bool:
        """¿Puede lanzar hechizos en Forma Salvaje? (Beast Spells nivel 18+)."""
        return self.level >= 18 and self.beast_spells and self.wild_shape_active

    def archdruid_unlimited_wild_shape(self) -> bool:
        """Archdruid (nivel 20): Wild Shape ilimitado."""
        return self.level >= 20 and self.archdruid


def _rasgo(actor: Any) -> DruidFeatures | None:
    """Primer ``DruidFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, DruidFeatures):
            return trait
    return None


def _dominio_druid(pj: Any, nombre: str) -> DruidFeatures:
    """Trait base de druida para ``apply_<nombre>`` (requiere nivel >= 3).

    Unifica los guards que cada apply_* repetía a mano; los mensajes son
    idénticos a los antiguos porque los tests hacen match con ellos.
    """
    trait = _de(pj, DruidFeatures)
    if trait is None:
        raise ValueError(f"apply_{nombre} requiere DruidFeatures base (apply_druid primero).")
    if trait.level < 3:
        raise ValueError(f"apply_{nombre} requiere nivel >= 3")
    return trait


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in DRUID_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Druida: "
                f"opciones {sorted(DRUID_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Druida elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        restantes = [s for s in DRUID_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def apply_druid(pj, skills=(), level=None, rng=None,
              wild_companion: bool = False,
              circle: str | None = None,
              lista=None) -> DruidFeatures:
    """Aplica la clase Druida a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Inteligencia y Sabiduría, las 2 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales.

    Parámetros de build:
    - ``wild_companion``: si True, habilita Wild Companion (nivel 2+).
    - ``circle``: clave de subclase ("land", "moon", "sea", "stars", "spores").
      Se aplica en apply_* de la subclase; aquí solo se guarda.
    - ``lista``: lista de hechizos de la clase (opcional, la carga apply_class).
    """
    from .actions import WildShapeAction, WildCompanionAction
    from ...spells import aplicar_lanzamiento
    from . import DRUID_SPELLS

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(DRUID_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = DruidFeatures(name="Druida", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas
    trait.wild_shape_uses_max = wild_shape_uses(lvl)
    trait.wild_shape_uses_current = trait.wild_shape_uses_max
    trait.has_wild_companion = wild_companion
    trait.circle = circle

    # Timeless Body / Beast Spells / Archdruid (niveles 18/20)
    if lvl >= 18:
        trait.timeless_body = True
        trait.beast_spells = True
    if lvl >= 20:
        trait.archdruid = True

    # Maestría con armas (PHB 2024: 2 armas sencillas, no escala).
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Spellcasting (nivel 1): lanzador completo con SAB, lista druid.
    if lista is None:
        from ....data.class_spells import load_class_spell_list
        lista = load_class_spell_list("druid", nivel_lanzador=lvl)
    aplicar_lanzamiento(pj, lvl, DRUID_SPELLS, lista, rng=rng)

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 2:
        # Wild Shape (acción Bonus)
        acciones.append(WildShapeAction())
        if wild_companion:
            # Wild Companion (acción)
            acciones.append(WildCompanionAction())

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


__all__ = ["DruidFeatures", "apply_druid"]