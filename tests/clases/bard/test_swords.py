"""Tests para College of Swords (XGE 2017 / TCE 2020)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.swords import apply_swords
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


def _make_bard(level=3, rng=None, fighting_style="dueling"):
    """Crea un bardo base nivel 3+ con College of Swords."""
    pj = PlayerCharacter(
        name="TestBard",
        max_hp=30,
        ac=13,
        level=level,
        proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Cimitarra", "1d6", ability="dex", properties={"finesse"})],
    )
    apply_bard(pj, level=level)
    apply_swords(pj, level=level, rng=rng, fighting_style=fighting_style)
    return pj


def test_bonus_proficiencies_data_only():
    """Bonus Proficiencies: medium armor, scimitars, performance (dato)."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "SwordsFeatures":
            trait = t
            break
    assert trait is not None
    assert trait.bonus_armor_prof is True
    assert trait.bonus_weapon_prof is True
    assert trait.bonus_skill_prof is True


def test_fighting_style_dueling():
    """Fighting Style Dueling: +2 daño con arma 1 mano."""
    pj = _make_bard(level=3, fighting_style="dueling")
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break
    # Arma 1 mano (no two-handed, no heavy)
    bonus = rasgo_base.get_fighting_style_bonus({"finesse"})
    assert bonus == 2
    # Arma two-handed: sin bonus
    bonus = rasgo_base.get_fighting_style_bonus({"two_handed", "heavy"})
    assert bonus == 0


def test_fighting_style_two_weapon():
    """Fighting Style Two-Weapon Fighting: aplica a off-hand."""
    pj = _make_bard(level=3, fighting_style="two_weapon")
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break
    assert rasgo_base.applies_two_weapon_fighting() is True
    # Bonus de daño se maneja en motor (añade mod habilidad), aquí solo indica que aplica


def test_blade_flourish_defensive():
    """Blade Flourish Defensive: +dado AC hasta siguiente turno."""
    pj = _make_bard(level=3, rng=_RNG([4]))  # die roll = 4
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ctx:
        combatants = [pj]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial_insp = rasgo_base.bardic_inspiration_current
    result = rasgo_base.blade_flourish_attack(
        pj, pj, ctx, _RNG([4]), "defensive", spend_inspiration=True
    )
    assert result["applied"] is True
    assert result["flourish"] == "defensive"
    assert result["die"] == 4
    assert rasgo_base.bardic_inspiration_current == initial_insp - 1
    assert getattr(pj, "blade_flourish_ac_bonus", 0) == 4


def test_blade_flourish_slashing():
    """Blade Flourish Slashing: +dado daño a objetivo + splash a otro."""
    pj = _make_bard(level=3, rng=_RNG([5]))  # die roll = 5
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    # Crear enemigo para splash
    class Enemy:
        def __init__(self, name, hp=20):
            self.name = name
            self.hp = hp
            self.hp_max = hp
            self.alive = True
            self.team = "B"

    enemy1 = Enemy("Goblin1", 20)
    enemy2 = Enemy("Goblin2", 20)

    class Ctx:
        combatants = [pj, enemy1, enemy2]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial_insp = rasgo_base.bardic_inspiration_current
    result = rasgo_base.blade_flourish_attack(
        pj, enemy1, ctx, _RNG([5]), "slashing", spend_inspiration=True
    )
    assert result["applied"] is True
    assert result["flourish"] == "slashing"
    assert result["die"] == 5
    assert rasgo_base.bardic_inspiration_current == initial_insp - 1
    assert enemy1.hp == 15  # 20 - 5
    assert enemy2.hp == 15  # splash 5


def test_blade_flourish_mobile():
    """Blade Flourish Mobile: push 5ft + movimiento gratis sin OA (dato)."""
    pj = _make_bard(level=3, rng=_RNG([3]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Enemy:
        def __init__(self):
            self.name = "Goblin"
            self.hp = 20
            self.hp_max = 20
            self.alive = True
            self.team = "B"

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial_insp = rasgo_base.bardic_inspiration_current
    result = rasgo_base.blade_flourish_attack(
        pj, enemy, ctx, _RNG([3]), "mobile", spend_inspiration=True
    )
    assert result["applied"] is True
    assert result["flourish"] == "mobile"
    assert result["die"] == 3
    assert rasgo_base.bardic_inspiration_current == initial_insp - 1
    assert "push 5ft" in result["effects"][0]


def test_extra_attack_level_6():
    """Extra Attack (nivel 6): ataca dos veces."""
    pj = _make_bard(level=6)
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break
    assert rasgo_base.extra_attack is True


def test_masters_flourish_level_14():
    """Master's Flourish (14): Blade Flourish con d6 sin gastar inspiración."""
    pj = _make_bard(level=14, rng=_RNG([2]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    swords_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "SwordsFeatures":
            swords_trait = t

    assert swords_trait is not None
    assert swords_trait.can_use_masters_flourish()

    class Enemy:
        def __init__(self):
            self.name = "Goblin"
            self.hp = 20
            self.hp_max = 20
            self.alive = True
            self.team = "B"

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial_insp = rasgo_base.bardic_inspiration_current
    result = rasgo_base.masters_flourish_attack(pj, enemy, ctx, _RNG([2]), "defensive")
    assert result["applied"] is True
    assert result["flourish"] == "defensive"
    assert result["die"] == 2  # d6 roll
    assert rasgo_base.bardic_inspiration_current == initial_insp  # No gasta


def test_invalid_fighting_style_raises():
    """Fighting Style inválido lanza ValueError."""
    pj = PlayerCharacter(
        name="TestBard",
        max_hp=30,
        ac=13,
        level=3,
        proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Cimitarra", "1d6", ability="dex")],
    )
    apply_bard(pj, level=3)
    with pytest.raises(ValueError, match="Fighting Style inválido"):
        apply_swords(pj, level=3, fighting_style="invalid")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
