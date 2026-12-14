"""Tests para College of Creation (TCE 2021)."""
from __future__ import annotations

import pytest

from dnd_sim import PlayerCharacter, Attack
from dnd_sim.model.combatant import CombatantType
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.creation import apply_creation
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

    def random(self):
        return self.randint(0, 1000) / 1000.0


class _Ctx:
    """Contexto de combate mock para tests."""
    def __init__(self, rng=None, combatants=None, round_num=1):
        self.rng = rng
        self.combatants = combatants or []
        self.round = round_num

    def log(self, *args, **kwargs):
        pass


def _make_bard(level=3, rng=None):
    """Crea un bardo base nivel 3+ con College of Creation."""
    pj = PlayerCharacter(
        name="TestBard", max_hp=30, ac=13, level=level, proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Daga", "1d4", ability="dex", properties={"finesse"})])
    apply_bard(pj, level=level, rng=rng)
    apply_creation(pj, level=level, rng=rng)
    return pj


class _Target:
    def __init__(self, name="Aliado", team="A"):
        self.name = name
        self.alive = True
        self.team = team
        self.combatant_type = CombatantType.PLAYER
        self.mote_of_potential = None
        self.bardic_inspiration_die = None
        self.bardic_inspiration_expires = 0
        self.conditions = type('Conditions', (), {
            'has': lambda self, c: False,
            'add': lambda self, c: None
        })()


def test_mote_of_potential_added_to_bardic_inspiration():
    """Mote of Potential: al usar inspiración, marca Mote en objetivo."""
    pj = _make_bard(level=3, rng=_RNG([1, 4]))  # pick "si", die=4
    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    target = _Target("Aliado", "A")

    ctx = _Ctx(rng=_RNG([1, 4]), combatants=[pj, target], round_num=1)
    initial = rasgo_base.bardic_inspiration_current

    # Ejecutar BardicInspirationAction (que tiene Mote of Potential encadenado)
    for action in pj.actions:
        if action.__class__.__name__ == "BardicInspirationAction":
            action.execute(pj, target, ctx)
            break

    assert target.mote_of_potential is not None
    assert target.mote_of_potential["source"] is pj
    assert target.mote_of_potential["die"] == "1d6"
    assert target.mote_of_potential["used"] is False
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_performance_of_creation_level_3():
    """Performance of Creation (nivel 3): acción, 1/LR."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    assert trait is not None
    assert trait.can_performance_of_creation()

    # Verificar que tiene la acción
    has_action = any(a.__class__.__name__ == "PerformanceOfCreationAction" for a in pj.actions)
    assert has_action


def test_performance_of_creation_once_per_long_rest():
    """Performance of Creation solo 1/descanso largo."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    trait.use_performance_of_creation()
    assert not trait.can_performance_of_creation()

    trait.reset()  # reset no recarga PoC (es long rest)
    assert not trait.can_performance_of_creation()

    # Simular long rest manual
    trait.performance_of_creation_used = False
    assert trait.can_performance_of_creation()


def test_animating_performance_level_6():
    """Animating Performance (nivel 6): bonus action, gasta inspiración, spawnea objeto."""
    pj = _make_bard(level=6, rng=_RNG([1, 4, 4]))  # pick "si", hp=20, ac=15, atk=+7
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    assert trait is not None
    assert not trait.animating_performance_active

    # Verificar que tiene la acción
    has_action = any(a.__class__.__name__ == "AnimateObjectAction" for a in pj.actions)
    assert has_action

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    ctx = _Ctx(rng=_RNG([1, 4, 4, 4]), combatants=[pj])
    initial = rasgo_base.bardic_inspiration_current

    # Ejecutar AnimateObjectAction
    for action in pj.actions:
        if action.__class__.__name__ == "AnimateObjectAction":
            action.execute(pj, pj, ctx)
            break

    assert trait.animating_performance_active
    assert trait.animated_object is not None
    assert trait.animated_object.name == "Objeto Animado de TestBard"
    assert rasgo_base.bardic_inspiration_current == initial - 1
    assert len(ctx.combatants) == 2  # pj + objeto animado


def test_animated_object_stats():
    """Animating Performance: stats del objeto animado según nivel."""
    pj = _make_bard(level=6, rng=_RNG([1, 4, 4]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    ctx = _Ctx(rng=_RNG([1, 4, 4, 4]), combatants=[pj])
    for action in pj.actions:
        if action.__class__.__name__ == "AnimateObjectAction":
            action.execute(pj, pj, ctx)
            break

    obj = trait.animated_object
    # HP = 5 * nivel = 30
    assert obj.max_hp == 30
    assert obj.current_hp == 30
    # AC = 13 + PB (6: PB=3) = 16
    assert obj.ac == 16
    # Attack bonus = spell_mod (CHA=16 -> +3) + PB (3) = 6
    assert obj.attacks[0].attack_bonus == 6
    # Damage = 1d6 + spell_mod (3)
    assert "1d6+3" in obj.attacks[0].damage


def test_creative_crescendo_level_14():
    """Creative Crescendo (14): mejora Performance of Creation."""
    pj = _make_bard(level=14)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    assert trait.creative_crescendo


def test_creative_crescendo_max_items():
    """Creative Crescendo: items máximos escala con nivel."""
    from dnd_sim.core.classes.bard import creative_crescendo_max_items
    assert creative_crescendo_max_items(13) == 0
    assert creative_crescendo_max_items(14) == 1
    assert creative_crescendo_max_items(15) == 2
    assert creative_crescendo_max_items(16) == 3
    assert creative_crescendo_max_items(17) == 4
    assert creative_crescendo_max_items(18) == 5
    assert creative_crescendo_max_items(19) == 6
    assert creative_crescendo_max_items(20) == 7


def test_animating_performance_no_inspiration():
    """Animating Performance no funciona sin inspiración."""
    pj = _make_bard(level=6, rng=_RNG([1, 4]))
    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break
    rasgo_base.bardic_inspiration_current = 0

    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    ctx = _Ctx(rng=_RNG([1, 4, 4]), combatants=[pj])
    for action in pj.actions:
        if action.__class__.__name__ == "AnimateObjectAction":
            action.execute(pj, pj, ctx)
            break

    assert not trait.animating_performance_active
    assert trait.animated_object is None


def test_reset_despawns_animated_object():
    """reset despawn el objeto animado."""
    pj = _make_bard(level=6, rng=_RNG([1, 4, 4]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "CreationFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    ctx = _Ctx(rng=_RNG([1, 4, 4, 4]), combatants=[pj])
    for action in pj.actions:
        if action.__class__.__name__ == "AnimateObjectAction":
            action.execute(pj, pj, ctx)
            break

    assert trait.animating_performance_active
    trait.reset()
    assert not trait.animating_performance_active
    assert trait.animated_object is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])