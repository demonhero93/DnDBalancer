"""Tests para College of Whispers (XGE 2017)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.whispers import apply_whispers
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
    """Crea un bardo base nivel 3+ con College of Whispers."""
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
    apply_whispers(pj, level=level, rng=rng)
    return pj


def test_psychic_blades_adds_damage():
    """Psychic Blades añade daño psíquico tras impactar (gasta inspiración)."""
    pj = _make_bard(level=3, rng=_RNG([1]))  # pick "si" = 1
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    whispers_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "WhispersFeatures":
            whispers_trait = t

    assert rasgo_base is not None
    assert whispers_trait is not None
    assert whispers_trait.psychic_blades

    initial = rasgo_base.bardic_inspiration_current

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # Simular uso: attacker = pj, target = enemigo
    extra = rasgo_base.psychic_blades_damage(pj, pj, _RNG([1, 4]), ctx)  # d6 = 4
    assert extra > 0
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_psychic_blades_50_percent():
    """Psychic Blades 50% chance (pick no = 0)."""
    pj = _make_bard(level=3, rng=_RNG([0]))  # pick "no" = 0
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t

    initial = rasgo_base.bardic_inspiration_current

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    extra = rasgo_base.psychic_blades_damage(pj, pj, _RNG([0, 4]), ctx)
    assert extra == 0
    assert rasgo_base.bardic_inspiration_current == initial


def test_psychic_blades_no_inspiration():
    """Psychic Blades no funciona sin inspiración."""
    pj = _make_bard(level=3, rng=_RNG([1]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t

    rasgo_base.bardic_inspiration_current = 0

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    extra = rasgo_base.psychic_blades_damage(pj, pj, _RNG([1, 4]), ctx)
    assert extra == 0


def test_words_of_terror_dato():
    """Words of Terror es dato sin efecto en combate."""
    pj = _make_bard(level=3)
    whispers_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "WhispersFeatures":
            whispers_trait = t

    assert whispers_trait.words_of_terror
    # No hay método de combate asociado


def test_mantle_of_whispers_dato():
    """Mantle of Whispers es dato sin efecto en combate."""
    pj = _make_bard(level=6)
    whispers_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "WhispersFeatures":
            whispers_trait = t

    assert whispers_trait.mantle_of_whispers
    # No hay método de combate asociado


def test_shadow_lore_level_14():
    """Shadow Lore (14): action, gasta inspiración, Wis save -> charmed 8h."""
    pj = _make_bard(level=14, rng=_RNG([10, 5]))  # save roll 10 + wis mod = fail vs DC
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    whispers_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "WhispersFeatures":
            whispers_trait = t

    assert whispers_trait.shadow_lore
    assert whispers_trait.can_use_shadow_lore()

    initial = rasgo_base.bardic_inspiration_current

    # Target with low WIS - use a proper PlayerCharacter from helpers
    from tests.helpers import abilities
    from tests.helpers import pj as make_pj

    target = make_pj(name="Target", max_hp=30, ac=13, level=1, abilities=abilities(wis=8, cha=8))

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # save_throw uses d20 + save_mod vs DC
    # DC = 8 + proficiency(5) + cha_mod(3) = 16
    # target wis save = -1 (wis 8), so needs 17+ to pass
    # rng gives 10 -> total 9 < 16 -> fail
    result = rasgo_base.shadow_lore_charm(pj, target, ctx, _RNG([10, 5, 5]))
    assert result is True
    assert rasgo_base.bardic_inspiration_current == initial - 1
    assert whispers_trait.shadow_lore_used
    # Check condition was applied
    from dnd_sim.rules.conditions import Condition

    assert target.conditions.has(Condition.CHARMED)


def test_shadow_lore_save_success():
    """Shadow Lore: target succeeds on save."""
    pj = _make_bard(level=14, rng=_RNG([18, 5]))  # high save roll
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    whispers_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "WhispersFeatures":
            whispers_trait = t

    initial = rasgo_base.bardic_inspiration_current

    class Target:
        name = "Target"
        abilities = type("Abilities", (), {"mod": lambda self, a: 2 if a == "wis" else 0})()
        hp = 30
        hp_max = 30
        saves = {"wis": 2}
        alive = True
        team = "B"
        temp_hp = 0
        conditions = set()

    target = Target()

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # DC = 16, target wis save = +2, roll 18 -> total 20 >= 16 -> pass
    result = rasgo_base.shadow_lore_charm(pj, target, ctx, _RNG([18, 5, 5]))
    assert result is False
    assert rasgo_base.bardic_inspiration_current == initial  # no gasta si falla
    assert not whispers_trait.shadow_lore_used


def test_shadow_lore_once_per_long_rest():
    """Shadow Lore solo 1/long rest."""
    pj = _make_bard(level=14, rng=_RNG([10, 5]))
    whispers_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "WhispersFeatures":
            whispers_trait = t

    whispers_trait.shadow_lore_used = True
    assert not whispers_trait.can_use_shadow_lore()

    whispers_trait.reset_long_rest()
    assert whispers_trait.can_use_shadow_lore()


def test_psychic_blades_die_scaling():
    """Psychic Blades die escala con nivel."""
    from dnd_sim.core.classes.bard import bardic_inspiration_die, psychic_blades_die

    for lvl in range(1, 21):
        assert psychic_blades_die(lvl) == bardic_inspiration_die(lvl)


def test_shadow_lore_save_dc():
    """Shadow Lore save DC = spell_save_dc."""
    from dnd_sim.core.classes.bard import shadow_lore_save_dc, spell_save_dc

    for lvl in range(1, 21):
        for cha in range(-1, 6):
            assert shadow_lore_save_dc(lvl, cha) == spell_save_dc(lvl, cha)


def test_shadow_lore_duration():
    """Shadow Lore duration = 480 rounds (8 hours)."""
    from dnd_sim.core.classes.bard import SHADOW_LORE_DURATION_ROUNDS

    assert SHADOW_LORE_DURATION_ROUNDS == 480


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
