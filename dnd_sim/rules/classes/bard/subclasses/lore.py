"""College of Lore (Colegio del Conocimiento) - PHB 2024.

Rasgos:
- Nivel 3: Bonus Proficiencies (3 skills), Cutting Words (reacción,
  gasta inspiración, resta dado a ataque/daño/skill check enemigo)
- Nivel 6: Additional Magical Secrets (2 hechizos extra de cualquier
  clase, siempre preparados, no cuentan contra límite)
- Nivel 14: Peerless Skill (gasta inspiración para sumar a skill
  check/attack roll propio)
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....traits.base import Trait
from ....conditions import Condition
from ...common import _de
from ....saves import saving_throw
from ....roll_modifiers import CheckModifiers
from ..utils import get_bardic_inspiration_die, chain_hook
from ..features import BardFeatures


@dataclass
class LoreFeatures(Trait):
    """Rasgos del College of Lore."""

    level: int = 3
    # Bonus Proficiencies: 3 skills (elegidas en apply_lore)
    bonus_skills: list[str] = field(default_factory=list)
    # Additional Magical Secrets (nivel 6): 2 hechizos extra
    additional_secrets: list[str] = field(default_factory=list)
    # Peerless Skill (nivel 14): usa inspiración en tiradas propias
    peerless_skill: bool = False

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass

    # --- Cutting Words (nivel 3) ---
    def cutting_words_reduce(self, attacker: Any, target: Any, roll: int,
                              ctx: Any, rng: Any, roll_type: str) -> int | None:
        """Intenta reducir un d20 enemigo (ataque, daño, skill check) gastando inspiración.

        Args:
            attacker: el enemigo que hace la tirada
            target: objetivo (para ataque/daño)
            roll: valor del d20 (antes de bonificadores)
            ctx: contexto
            rng: generador aleatorio
            roll_type: "attack" | "damage" | "skill"

        Returns:
            Nuevo valor del d20 si se aplica, None si no.
        """
        rasgo = _de(self.owner, BardFeatures)
        if rasgo is None or rasgo.bardic_inspiration_current <= 0:
            return None
        if self.level < 3:
            return None
        if rng is None:
            return None
        # Decisión aleatoria: 50% usa Cutting Words
        if pick(rng, ("no", "si")) == "no":
            return None

        die = get_bardic_inspiration_die(rasgo)
        from .....core.dice import roll_dice
        reduccion = roll_dice(die, rng)
        nuevo_roll = roll - reduccion
        rasgo.bardic_inspiration_current -= 1
        _log_line(ctx, f"{self.owner.name} usa Cutting Words ({roll_type}): "
                       f"{roll} -> {nuevo_roll} (gasta inspiración, -{reduccion})")
        return nuevo_roll

    # --- Additional Magical Secrets (nivel 6) ---
    # Se resuelve en apply_lore añadiendo hechizos al caster

    # --- Peerless Skill (nivel 14) ---
    def peerless_skill_boost(self, actor: Any, roll: int, ctx: Any,
                              rng: Any, roll_type: str) -> int | None:
        """Suma inspiración a tirada propia (skill check o attack roll).

        Args:
            actor: el bardo (dueño)
            roll: valor del d20 (antes de bonificadores)
            ctx: contexto
            rng: generador aleatorio
            roll_type: "skill" | "attack"

        Returns:
            Nuevo valor del d20 si se aplica, None si no.
        """
        if not self.peerless_skill:
            return None
        rasgo = _de(self.owner, BardFeatures)
        if rasgo is None or rasgo.bardic_inspiration_current <= 0:
            return None
        if rng is None:
            return None
        # Decisión aleatoria: 50% usa Peerless Skill
        if pick(rng, ("no", "si")) == "no":
            return None

        die = get_bardic_inspiration_die(rasgo)
        from .....core.dice import roll_dice
        bonus = roll_dice(die, rng)
        nuevo_roll = roll + bonus
        rasgo.bardic_inspiration_current -= 1
        _log_line(ctx, f"{self.owner.name} usa Peerless Skill ({roll_type}): "
                       f"{roll} -> {nuevo_roll} (gasta inspiración, +{bonus})")
        return nuevo_roll


def _rasgo(actor: Any) -> LoreFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, LoreFeatures):
            return trait
    return None


def apply_lore(pj, level=None, rng=None, bonus_skills=(),
               additional_secrets=()) -> LoreFeatures:
    """Aplica College of Lore al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, BardFeatures)
    if rasgo_base is None:
        raise ValueError("College of Lore requiere BardFeatures base.")

    # Validar bonus_skills (3 skills cualesquiera)
    from .....core.skills import normalize_skill
    habilidades = set()
    for s in bonus_skills:
        nombre = normalize_skill(s)
        if nombre in habilidades:
            continue
        habilidades.add(nombre)
    if len(habilidades) > 3:
        raise ValueError(f"College of Lore da 3 skills: {len(habilidades)} indicadas.")
    # Rellenar al azar si faltan
    from .....core.classes.bard import BARD_SKILLS
    from .....core.randomness import sample
    azar = rng if rng is not None else random.Random(0)
    if len(habilidades) < 3:
        restantes = [s for s in BARD_SKILLS if s not in habilidades]
        habilidades.update(sample(azar, sorted(restantes), 3 - len(habilidades)))

    trait = LoreFeatures(name="Colegio del Conocimiento", level=lvl)
    trait.owner = pj
    trait.bonus_skills = list(habilidades)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | habilidades
    )
    trait.additional_secrets = list(additional_secrets) if additional_secrets else []
    trait.peerless_skill = lvl >= 14

    # Encadenar hooks en BardFeatures base
    chain_hook(rasgo_base, "cutting_words_reduce", trait.cutting_words_reduce)
    chain_hook(rasgo_base, "peerless_skill_boost", trait.peerless_skill_boost)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["LoreFeatures", "apply_lore"]