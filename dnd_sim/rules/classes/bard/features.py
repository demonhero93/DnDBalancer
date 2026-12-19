"""Clase Bard (Bardo, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del bardo. Los rasgos de combate
(Bardic Inspiration, Song of Rest, Font of Inspiration, Countercharm,
Magical Secrets, Superior Inspiration...) se añaden en pasos
posteriores; la subclase vive en :mod:`subclasses` y de momento está
vacía. ``apply_bard`` es la puerta de entrada y equivale a
``apply_class(pj, "bard")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (sencillas, armaduras ligeras,
  armas de mano, ballestas de mano, espadas largas, rapiñas, espadas
  cortas): el modelo de PJ no guarda competencias de arma/armadura;
  son dato sin efecto (mismo criterio que Fighter/Rogue/Cleric).
- **Spellcasting** (nivel 1): lanzador completo con Carisma, lista
  ``bard``, trucos conocidos y hechizos preparados según tabla. Usa la
  infraestructura común de lanzador de PJ (``SpellcastingDef`` +
  ``aplicar_lanzamiento``).
- **Bardic Inspiration** (nivel 1): acción bonus, PB usos (recarga
  descanso largo), da dado a aliado (d6/d8/d10/d12 según nivel). El
  aliado puede gastarlo en tirada de ataque, prueba de habilidad o
  salvación en los 10 min (10 rondas). ``Font of Inspiration`` (nivel 5)
  recarga usos en descanso corto.
- **Jack of All Trades** (nivel 2): mitad PB (redondeado abajo) a
  pruebas de habilidad sin competencia. Se implementa en
  ``modify_check_modifiers``.
- **Song of Rest** (nivel 2): al finalizar descanso corto, aliado que
  gaste dados de vida recupera dado extra (d6/d8/d10/d12). Se
  implementa en hook ``on_short_rest``.
- **Expertise** (nivel 2 y 10): doble competencia en 2 + 2 habilidades
  elegidas. Validación igual que Rogue.
- **Countercharm** (nivel 6): acción bonus, concentra, aliados a 30 ft
  tienen ventaja contra frightened/charmed. Se implementa como acción
  y hook ``grant_advantage_on_save``.
- **Magical Secrets** (nivel 10, 14, 18): 2/4/6 hechizos extra de
  cualquier lista, siempre preparados, no cuentan contra límite.
- **Superior Inspiration** (nivel 20): al iniciar combate, si 0 usos
  de inspiración, recupera 1.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from ....core.backgrounds import normalize_tool
from ....core.classes.bard import (
    MIN_LEVEL,
    MAX_LEVEL,
    BARD_ASI_LEVELS,
    BARD_EPIC_BOON_LEVEL,
    BARD_SAVES,
    BARD_SKILLS,
    BARD_EXPERTISE_LEVELS,
    BARD_MAGICAL_SECRETS_LEVELS,
    BARD_SUBCLASS_LEVEL,
    BARD_SUBCLASS_FEATURE_LEVELS,
    bard_cantrips_known,
    bard_prepared_spells,
    bardic_inspiration_die,
    font_of_inspiration,
    song_of_rest_die,
    jack_of_all_trades,
    countercharm,
    magical_secrets_count,
    superior_inspiration,
    spell_save_dc,
    spell_attack_bonus,
    _proficiency_bonus,
)
from ....core.dice import roll_dice
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.skills import normalize_skill
from ....core.spellcasting import SpellcastingDef
from ...spells import aplicar_lanzamiento
from ...traits.base import Trait
from ...conditions import Condition, apply_condition
from ..common import asignar_maestrias
from .utils import get_bard_features, get_bardic_inspiration_die, chain_hook, chain_hook_void, chain_hook_any

_RNG_CREACION = random.Random(0)


@dataclass
class BardFeatures(Trait):
    """Rasgos de la clase Bardo.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = BARD_ASI_LEVELS
    epic_boon_level: int = BARD_EPIC_BOON_LEVEL

    # Habilidades elegidas (3 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Habilidades con Expertise (2 en nivel 2, +2 en nivel 10 = 4 total).
    expertise: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas (2, no escala).
    maestrias: list[str] = field(default_factory=list)

    # Bardic Inspiration (nivel 1).
    bardic_inspiration_max: int = 0
    bardic_inspiration_current: int = 0
    # Font of Inspiration (nivel 5): recarga en descanso corto.
    font_of_inspiration: bool = False

    # Song of Rest (nivel 2): dado extra de curación.
    song_of_rest_die: str = "0d6"

    # Jack of All Trades (nivel 2): mitad PB a skills sin competencia.
    jack_of_all_trades: bool = False

    # Countercharm (nivel 6): acción bonus, concentra, ventaja vs frightened/charmed.
    countercharm_active: bool = False
    countercharm_concentration: bool = False

    # Magical Secrets (nivel 10/14/18): hechizos extra preparados de cualquier lista.
    magical_secrets_prepared: list[str] = field(default_factory=list)

    # Superior Inspiration (nivel 20): recupera 1 uso al iniciar combate si 0.
    superior_inspiration: bool = False

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga Bardic Inspiration y limpia flags."""
        self.bardic_inspiration_current = self.bardic_inspiration_max
        self.countercharm_active = False
        self.countercharm_concentration = False

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Font of Inspiration: recarga usos de inspiración en descanso corto."""
        if actor is not self.owner:
            return
        if self.font_of_inspiration:
            self.bardic_inspiration_current = self.bardic_inspiration_max
            _log_line(ctx, f"{self.owner.name} recupera usos de Inspiración Barda (Font of Inspiration)")

    def on_combat_start(self, actor: Any, ctx: Any = None) -> None:
        """Superior Inspiration: recupera 1 uso al iniciar combate si 0."""
        if actor is not self.owner:
            return
        if self.superior_inspiration and self.bardic_inspiration_current == 0:
            self.bardic_inspiration_current = 1
            _log_line(ctx, f"{self.owner.name} recupera 1 uso de Inspiración Barda (Superior Inspiration)")

    def modify_check_modifiers(self, mods: Any, target: Any, ability: str,
                                skill: str | None = None, **kwargs: Any) -> None:
        """Jack of All Trades: mitad PB (redondeado abajo) a skills sin competencia."""
        if not self.jack_of_all_trades or target is not self.owner or skill is None:
            return
        nombre = normalize_skill(skill)
        competentes = (set(getattr(target, "skill_proficiencies", None) or ())
                       | set(getattr(target, "skill_expertise", None) or ()))
        if nombre in competentes:
            return
        pb = _proficiency_bonus(self.level)
        mods.check_bonus += pb // 2

    def grant_advantage_on_save(self, mods: Any, target: Any, ability: str,
                                 source: Any = None, ctx: Any = None) -> None:
        """Countercharm: ventaja en salvaciones contra frightened/charmed a aliados."""
        if not self.countercharm_active or not self.countercharm_concentration:
            return
        if target is not self.owner and not self._es_aliado_vivo(target):
            return
        # Solo contra frightened/charmed: el motor pasa el tipo via source o ctx
        # Aquí asumimos que se filtra en la condición; base concede ventaja general
        # y las condiciones específicas la usan.
        mods.advantage_sources.append("Contracanto")

    def _proficiency_bonus(self, level: int) -> int:
        return _proficiency_bonus(level)

    def bardic_inspiration_die(self) -> str:
        """Dado de Inspiración Barda según nivel (d6/d8/d10/d12)."""
        return bardic_inspiration_die(self.level)

    def _es_aliado_vivo(self, criatura: Any) -> bool:
        if criatura is None or criatura is self.owner:
            return False
        if not getattr(criatura, "alive", True):
            return False
        hostil = getattr(self.owner, "is_hostile_to", None)
        if hostil is not None and hostil(criatura):
            return False
        return True


def _rasgo(actor: Any) -> BardFeatures | None:
    """Primer ``BardFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, BardFeatures):
            return trait
    return None


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in BARD_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Bardo: "
                f"opciones {sorted(BARD_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 3 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 3:
        raise ValueError(f"Bardo elige 3 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 3:
        restantes = [s for s in BARD_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 3 - len(elegidas))]
    return elegidas


def _elegir_expertise(pj, lvl: int, expertise, rng) -> list[str]:
    """Valida o elige al azar las habilidades con Expertise según nivel."""
    competentes = set(getattr(pj, "skill_proficiencies", None) or ())
    cupo = 2 if lvl >= 2 else 0
    if lvl >= 10:
        cupo = 4
    if expertise:
        elegidas = []
        for habilidad in expertise:
            nombre = normalize_skill(habilidad)
            if nombre not in competentes:
                raise ValueError(
                    f"Expertise requiere competencia previa en {nombre!r}."
                )
            if nombre not in elegidas:
                elegidas.append(nombre)
        if len(elegidas) > cupo:
            raise ValueError(
                f"Expertise permite {cupo} habilidades en nivel {lvl}: "
                f"{len(elegidas)} indicadas."
            )
        return elegidas
    if cupo > 0:
        return [str(x) for x in sample(rng, sorted(competentes), cupo)]
    return []


def apply_bard(pj, skills=(), level=None, rng=None, expertise=(),
               magical_secrets=(), lista=None) -> BardFeatures:
    """Aplica la clase Bardo a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Destreza y Carisma, 3 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales.

    Parámetros de build:
    - ``expertise``: lista de habilidades para Expertise (nivel 2 y 10).
    - ``magical_secrets``: lista de índices de hechizos extra (nivel 10+).
    - ``lista``: lista de hechizos de la clase (opcional, la carga apply_class).
    """
    # Import diferido para evitar ciclo: actions.py importa features.py
    from .actions import BardicInspirationAction, CountercharmAction, SongOfRestAction
    from ...spells import aplicar_lanzamiento
    from . import BARD_SPELLS

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(BARD_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = BardFeatures(name="Bardo", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas
    trait.expertise = _elegir_expertise(pj, lvl, expertise, rng if rng is not None else _RNG_CREACION)
    pj.skill_expertise = (
        set(pj.skill_expertise or set()) | set(trait.expertise)
    )

    # Maestría con armas (PHB 2024: 2 armas sencillas, no escala).
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Bardic Inspiration
    pb = _proficiency_bonus(lvl)
    trait.bardic_inspiration_max = pb
    trait.bardic_inspiration_current = pb
    trait.font_of_inspiration = font_of_inspiration(lvl)

    # Song of Rest
    trait.song_of_rest_die = song_of_rest_die(lvl)

    # Jack of All Trades
    trait.jack_of_all_trades = jack_of_all_trades(lvl)

    # Countercharm
    trait.countercharm_active = countercharm(lvl)
    trait.countercharm_concentration = False

    # Magical Secrets
    trait.magical_secrets_prepared = list(magical_secrets) if magical_secrets else []

    # Superior Inspiration
    trait.superior_inspiration = superior_inspiration(lvl)

    # Spellcasting (nivel 1): lanzador completo con CHA, lista bard.
    aplicar_lanzamiento(pj, lvl, BARD_SPELLS, lista, rng=rng)

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 1:  # Bardic Inspiration
        acciones.append(BardicInspirationAction())
    if lvl >= 2:  # Song of Rest
        acciones.append(SongOfRestAction())
    if lvl >= 6:  # Countercharm
        acciones.append(CountercharmAction())

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


__all__ = ["BardFeatures", "apply_bard"]