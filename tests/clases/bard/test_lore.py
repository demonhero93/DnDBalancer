"""Tests para College of Lore (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.lore import apply_lore
from tests.helpers import abilities


class _RNG:
    """RNG determinístico para tests."""

    def __init__(self, sequence):
        self.sequence = sequence
        self.idx = 0

    def randint(self, a, b):
        val = self.sequence[self.idx % len(self.sequence)]
        self.idx += 1
        return val

    def randrange(self, n):
        val = self.sequence[self.idx % len(self.sequence)]
        self.idx += 1
        return val % n

    def choice(self, seq):
        return self.randint(0, len(seq) - 1)


def _make_bard(level=3, rng=None):
    """Crea un bardo base nivel 3+ con College of Lore."""
    pj = PlayerCharacter(
        name="TestBard",
        max_hp=30,
        ac=13,
        level=level,
        proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Daga", "1d4", ability="dex", properties={"finesse"})],
    )
    apply_bard(pj, level=level)
    apply_lore(pj, level=level, rng=rng)
    return pj


def test_bonus_proficiencies_three_skills():
    """Bonus Proficiencies: 3 skills añadidas (pueden solaparse con base)."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "LoreFeatures":
            trait = t
            break
    assert trait is not None
    assert len(trait.bonus_skills) == 3
    # Las 3 skills de Lore se añaden a las proficiencias (pueden solaparse)
    assert len(pj.skill_proficiencies) >= 3


def test_bonus_proficiencies_custom_skills():
    """Bonus Proficiencies: skills personalizadas válidas."""
    pj = _make_bard(level=3, rng=_RNG([0]))
    apply_lore(pj, level=3, bonus_skills=("acrobatics", "athletics"))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "LoreFeatures":
            trait = t
            break
    assert "acrobatics" in trait.bonus_skills
    assert "athletics" in trait.bonus_skills


def test_cutting_words_reduces_roll():
    """Cutting Words reduce el d20 enemigo gastando inspiración."""
    pj = _make_bard(level=3, rng=_RNG([1, 4]))  # pick "si", die=4
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    # roll_type puede ser "attack", "damage", "skill"
    result = rasgo_base.cutting_words_reduce(pj, pj, 15, ctx, _RNG([1, 4]), "attack")
    assert result is not None
    assert result == 11  # 15 - 4
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_cutting_words_50_percent():
    """Cutting Words 50% chance (pick no = 0)."""
    pj = _make_bard(level=3, rng=_RNG([0, 4]))  # pick "no"
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    result = rasgo_base.cutting_words_reduce(pj, pj, 15, ctx, _RNG([0, 4]), "attack")
    assert result is None
    assert rasgo_base.bardic_inspiration_current == initial


def test_cutting_words_no_inspiration():
    """Cutting Words no funciona sin inspiración."""
    pj = _make_bard(level=3, rng=_RNG([1, 4]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break
    rasgo_base.bardic_inspiration_current = 0

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = rasgo_base.cutting_words_reduce(pj, pj, 15, ctx, _RNG([1, 4]), "attack")
    assert result is None


def test_peerless_skill_boost():
    """Peerless Skill (14): suma inspiración a tirada propia."""
    pj = _make_bard(level=14, rng=_RNG([1, 5]))  # pick "si", die=5
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    lore_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "LoreFeatures":
            lore_trait = t

    assert lore_trait is not None
    assert lore_trait.peerless_skill

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    result = rasgo_base.peerless_skill_boost(pj, 10, ctx, _RNG([1, 5]), "skill")
    assert result is not None
    assert result == 15  # 10 + 5
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_peerless_skill_50_percent():
    """Peerless Skill 50% chance (pick no = 0)."""
    pj = _make_bard(level=14, rng=_RNG([0, 5]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    result = rasgo_base.peerless_skill_boost(pj, 10, ctx, _RNG([0, 5]), "skill")
    assert result is None
    assert rasgo_base.bardic_inspiration_current == initial


def test_peerless_skill_not_before_level_14():
    """Peerless Skill solo disponible nivel 14+."""
    pj = _make_bard(level=10, rng=_RNG([1, 5]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = rasgo_base.peerless_skill_boost(pj, 10, ctx, _RNG([1, 5]), "skill")
    assert result is None


def test_additional_magical_secrets_stored():
    """Additional Magical Secrets (6): hechizos extra guardados."""
    # Crear bardo sin subclase y luego aplicar Lore con secrets
    pj = PlayerCharacter(
        name="TestBard",
        max_hp=30,
        ac=13,
        level=6,
        proficiency=3,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Daga", "1d4", ability="dex", properties={"finesse"})],
    )
    apply_bard(pj, level=6)
    apply_lore(pj, level=6, additional_secrets=("fireball", "counterspell"))

    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "LoreFeatures":
            trait = t
            break
    assert "fireball" in trait.additional_secrets
    assert "counterspell" in trait.additional_secrets


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
