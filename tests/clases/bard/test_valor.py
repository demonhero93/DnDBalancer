"""Tests para College of Valor (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.valor import apply_valor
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
    """Crea un bardo base nivel 3+ con College of Valor."""
    pj = PlayerCharacter(
        name="TestBard",
        max_hp=30,
        ac=13,
        level=level,
        proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Espada larga", "1d8", ability="dex", properties={"finesse"})],
    )
    apply_bard(pj, level=level)
    apply_valor(pj, level=level, rng=rng)
    return pj


def test_combat_inspiration_enabled_level_3():
    """Combat Inspiration activo desde nivel 3."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "ValorFeatures":
            trait = t
            break
    assert trait is not None
    assert trait.combat_inspiration


def test_combat_inspiration_damage():
    """Combat Inspiration añade daño gastando inspiración."""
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
    extra = rasgo_base.combat_inspiration_damage(pj, pj, _RNG([1, 4]), ctx)
    assert extra == 4
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_combat_inspiration_damage_50_percent():
    """Combat Inspiration daño 50% chance (pick no = 0)."""
    pj = _make_bard(level=3, rng=_RNG([0, 4]))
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
    extra = rasgo_base.combat_inspiration_damage(pj, pj, _RNG([0, 4]), ctx)
    assert extra == 0
    assert rasgo_base.bardic_inspiration_current == initial


def test_combat_inspiration_ac():
    """Combat Inspiration resta a CA tras ser atacado."""
    pj = _make_bard(level=3, rng=_RNG([1, 3]))  # pick "si", die=3
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Enemy:
        name = "Goblin"
        alive = True
        team = "B"

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]
        combat_inspiration_ac_reduction = 0

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    used = rasgo_base.combat_inspiration_ac(enemy, pj, _RNG([1, 3]), ctx)
    assert used is True
    assert ctx.combat_inspiration_ac_reduction == 3
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_combat_inspiration_ac_not_self():
    """Combat Inspiration CA no funciona si el atacante es uno mismo."""
    pj = _make_bard(level=3, rng=_RNG([1, 3]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ctx:
        combatants = []
        combat_inspiration_ac_reduction = 0

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    used = rasgo_base.combat_inspiration_ac(pj, pj, _RNG([1, 3]), ctx)
    assert used is False
    assert rasgo_base.bardic_inspiration_current == initial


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


def test_battle_magic_level_14():
    """Battle Magic (14): ataque extra tras hechizo bonus action."""
    pj = _make_bard(level=14, rng=_RNG([1]))  # pick "si"
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    valor_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "ValorFeatures":
            valor_trait = t

    assert valor_trait is not None
    assert valor_trait.battle_magic

    # Simular que lanzó hechizo con bonus action
    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    rasgo_base.on_spell_cast_bonus(pj, ctx)

    # Ahora intentar ataque extra
    can_attack = valor_trait.battle_magic_extra_attack(pj, ctx, _RNG([1]))
    assert can_attack is True
    assert valor_trait._spell_cast_this_bonus is False  # Se resetea tras usar


def test_battle_magic_50_percent():
    """Battle Magic 50% chance (pick no = 0)."""
    pj = _make_bard(level=14, rng=_RNG([0]))
    valor_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "ValorFeatures":
            valor_trait = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    rasgo_base.on_spell_cast_bonus(pj, ctx)
    can_attack = valor_trait.battle_magic_extra_attack(pj, ctx, _RNG([0]))
    assert can_attack is False


def test_on_turn_start_resets_battle_magic():
    """on_turn_start resetea flag de Battle Magic."""
    pj = _make_bard(level=14)
    valor_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "ValorFeatures":
            valor_trait = t
            break

    valor_trait._spell_cast_this_bonus = True

    class Ctx:
        def log(self, *args, **kwargs):
            pass

    valor_trait.on_turn_start(pj, Ctx())
    assert valor_trait._spell_cast_this_bonus is False


def test_reset_clears_battle_magic():
    """reset limpia estado de Battle Magic."""
    pj = _make_bard(level=14)
    valor_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "ValorFeatures":
            valor_trait = t
            break

    valor_trait._spell_cast_this_bonus = True
    valor_trait.reset()
    assert valor_trait._spell_cast_this_bonus is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
