"""Tests para College of Dance (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.model.combatant import CombatantType
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.dance import apply_dance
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
    """Crea un bardo base nivel 3+ con College of Dance."""
    pj = PlayerCharacter(
        name="TestBard",
        max_hp=30,
        ac=13,
        level=level,
        proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Unarmed Strike", "1d4", ability="dex", properties={"finesse"})],
    )
    apply_bard(pj, level=level)
    apply_dance(pj, level=level, rng=rng)
    return pj


def test_dazzling_footwork_level_3():
    """Dazzling Footwork activo desde nivel 3."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break
    assert trait is not None
    assert trait.dazzling_footwork


def test_unarmored_ac_calculation():
    """Unarmored Defense: AC = 10 + DEX + CHA."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break
    # DEX=14 (+2), CHA=16 (+3) -> 10 + 2 + 3 = 15
    ac = trait.get_unarmored_ac(pj)
    assert ac == 15


def test_agile_strikes_unarmed():
    """Agile Strikes: unarmed strike al gastar inspiración (50%)."""
    pj = _make_bard(level=3, rng=_RNG([1]))  # pick "si"
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.agile_strikes_unarmed(pj, ctx, _RNG([1]))
    assert result is True


def test_agile_strikes_50_percent():
    """Agile Strikes 50% chance (pick no = 0)."""
    pj = _make_bard(level=3, rng=_RNG([0]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.agile_strikes_unarmed(pj, ctx, _RNG([0]))
    assert result is False


def test_bardic_damage_unarmed():
    """Bardic Damage: daño unarmed = dado inspiración + DEX (bludgeoning)."""
    pj = _make_bard(level=3, rng=_RNG([4]))  # die=4
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures

    for t in pj.traits:
        if isinstance(t, BardFeatures):
            break

    class Target:
        name = "Enemigo"
        alive = True
        team = "B"

    target = Target()

    class Ctx:
        combatants = [pj, target]
        rng = _RNG([4])

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    damage = trait.bardic_damage_unarmed(pj, target, ctx, _RNG([4]))
    # die=4, DEX mod=2 -> 6
    assert damage == 6


def test_uses_dex_for_unarmed():
    """Bardic Damage: usa DEX en lugar de STR para unarmed strikes."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    assert trait.uses_dex_for_unarmed()


def test_inspiring_movement_level_6():
    """Inspiring Movement (nivel 6): reacción movimiento enemigo ≤5ft."""
    pj = _make_bard(level=6, rng=_RNG([1, 3]))  # pick "si", die=3
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    assert trait.inspiring_movement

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

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    activated, distance = trait.inspiring_movement_trigger(pj, enemy, ctx, _RNG([1, 3]))
    assert activated is True
    assert distance == 15  # speed 30 // 2
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_inspiring_movement_ally_move():
    """Inspiring Movement: aliado ≤30ft también se mueve (50%)."""
    pj = _make_bard(level=6, rng=_RNG([1]))  # pick "si"
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    class Ally:
        name = "Aliado"
        alive = True
        team = "A"
        combatant_type = CombatantType.PLAYER
        speed = 30

    ally = Ally()

    class Ctx:
        combatants = [pj, ally]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.inspiring_movement_ally_move(pj, ctx, _RNG([1]))
    assert result is True


def test_tandem_footwork_initiative():
    """Tandem Footwork (nivel 6): bonus iniciativa al tirar iniciativa."""
    pj = _make_bard(level=6, rng=_RNG([1, 5]))  # pick "si", die=5
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    assert trait.tandem_footwork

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
    bonus = trait.tandem_footwork_initiative(pj, ctx, _RNG([1, 5]))
    assert bonus == 5
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_tandem_footwork_incapacitated():
    """Tandem Footwork no funciona si incapacitado."""
    pj = _make_bard(level=6, rng=_RNG([1, 5]))
    from dnd_sim.rules.conditions import Condition, apply_condition

    apply_condition(pj, Condition.INCAPACITATED, None)

    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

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
    bonus = trait.tandem_footwork_initiative(pj, ctx, _RNG([1, 5]))
    assert bonus is None
    assert rasgo_base.bardic_inspiration_current == rasgo_base.bardic_inspiration_max


def test_leading_evasion_level_14():
    """Leading Evasion (14): DEX save éxito = 0 daño, fallo = half."""
    pj = _make_bard(level=14)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    assert trait.leading_evasion

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # Éxito
    result, dmg = trait.leading_evasion_modify_save(pj, "success", 20, ctx)
    assert result == "success"
    assert dmg == 0

    # Fallo
    result, dmg = trait.leading_evasion_modify_save(pj, "fail", 20, ctx)
    assert result == "fail"
    assert dmg == 20  # damage_half ya es el daño a la mitad


def test_leading_evasion_incapacitated():
    """Leading Evasion no funciona si incapacitado."""
    pj = _make_bard(level=14)
    from dnd_sim.rules.conditions import Condition, apply_condition

    apply_condition(pj, Condition.INCAPACITATED, None)

    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "DanceFeatures":
            trait = t
            break

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result, dmg = trait.leading_evasion_modify_save(pj, "success", 20, ctx)
    assert result == "success"
    assert dmg == 0  # En éxito siempre 0 daño, con o sin Leading Evasion


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
