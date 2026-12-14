"""Tests para College of Eloquence (PHB 2024 / TCE 2021)."""
from __future__ import annotations

import pytest

from dnd_sim import PlayerCharacter, Attack
from dnd_sim.model.combatant import CombatantType
from dnd_sim.rules.conditions import ConditionTracker
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.eloquence import apply_eloquence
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
    """Crea un bardo base nivel 3+ con College of Eloquence."""
    pj = PlayerCharacter(
        name="TestBard", max_hp=30, ac=13, level=level, proficiency=2,
        abilities=abilities(cha=16, dex=14, con=14),
        attacks=[Attack("Daga", "1d4", ability="dex", properties={"finesse"})])
    apply_bard(pj, level=level)
    apply_eloquence(pj, level=level, rng=rng)
    return pj


def test_silver_tongue_advantage():
    """Silver Tongue: ventaja en checks CHA Persuasion/Deception."""
    pj = _make_bard(level=3)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    assert trait.silver_tongue
    assert trait.silver_tongue_advantage(pj, "persuasion") is True
    assert trait.silver_tongue_advantage(pj, "deception") is True
    assert trait.silver_tongue_advantage(pj, "intimidation") is False
    assert trait.silver_tongue_advantage(pj, "athletics") is False


def test_silver_tongue_reroll():
    """Silver Tongue: reroll + inspiración si falla Persuasion/Deception."""
    pj = _make_bard(level=3, rng=_RNG([1, 15, 4]))  # pick "si", new d20=15, die=4
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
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
    initial = rasgo_base.bardic_inspiration_current
    # roll=8 (fallo), skill=persuasion
    result = trait.silver_tongue_reroll(pj, 8, "persuasion", ctx, _RNG([1, 15, 4]))
    assert result is not None
    assert result == 19  # 15 + 4
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_silver_tongue_reroll_50_percent():
    """Silver Tongue reroll 50% chance (pick no = 0)."""
    pj = _make_bard(level=3, rng=_RNG([0, 15, 4]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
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
    initial = rasgo_base.bardic_inspiration_current
    result = trait.silver_tongue_reroll(pj, 8, "persuasion", ctx, _RNG([0, 15, 4]))
    assert result is None
    assert rasgo_base.bardic_inspiration_current == initial


def test_silver_tongue_reroll_not_persuasion_deception():
    """Silver Tongue reroll solo para Persuasion/Deception."""
    pj = _make_bard(level=3, rng=_RNG([1, 15, 4]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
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
    result = trait.silver_tongue_reroll(pj, 8, "athletics", ctx, _RNG([1, 15, 4]))
    assert result is None


def test_unsettling_words_penalty():
    """Unsettling Words: reacción, gasta inspiración, penaliza save enemigo."""
    pj = _make_bard(level=3, rng=_RNG([1, 3]))  # pick "si", die=3
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    assert trait.unsettling_words

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Enemy:
        name = "Enemigo"
        alive = True
        team = "B"

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]
        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    penalty = trait.unsettling_words_penalty(pj, enemy, ctx, _RNG([1, 3]))
    assert penalty == 3
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_unsettling_words_50_percent():
    """Unsettling Words 50% chance (pick no = 0)."""
    pj = _make_bard(level=3, rng=_RNG([0, 3]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Enemy:
        name = "Enemigo"
        alive = True
        team = "B"

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]
        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    penalty = trait.unsettling_words_penalty(pj, enemy, ctx, _RNG([0, 3]))
    assert penalty is None
    assert rasgo_base.bardic_inspiration_current == initial


def test_unfailing_inspiration_level_6():
    """Unfailing Inspiration (6): inspiración fallida no gasta uso."""
    pj = _make_bard(level=6)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    assert trait.unfailing_inspiration


def test_unfailing_inspiration_check():
    """Unfailing Inspiration devuelve uso si tirada falla."""
    pj = _make_bard(level=6)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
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
    rasgo_base.bardic_inspiration_current = rasgo_base.bardic_inspiration_max - 1
    initial = rasgo_base.bardic_inspiration_current
    result = trait.unfailing_inspiration_check(pj, 10, "attack", ctx, _RNG([1]))
    assert result is True
    assert rasgo_base.bardic_inspiration_current == initial + 1


def test_unfailing_inspiration_max_cap():
    """Unfailing Inspiration no supera máximo de inspiración."""
    pj = _make_bard(level=6)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    rasgo_base.bardic_inspiration_current = rasgo_base.bardic_inspiration_max
    initial = rasgo_base.bardic_inspiration_current

    class Ctx:
        combatants = []
        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.unfailing_inspiration_check(pj, 10, "attack", ctx, _RNG([1]))
    assert result is True
    assert rasgo_base.bardic_inspiration_current == rasgo_base.bardic_inspiration_max  # No supera max


def test_infectious_inspiration_level_14():
    """Infectious Inspiration (14): propaga inspiración en éxito ajeno."""
    pj = _make_bard(level=14, rng=_RNG([1]))  # pick "si"
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    assert trait.infectious_inspiration

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ally:
        name = "Aliado"
        alive = True
        team = "A"
        combatant_type = CombatantType.PLAYER
        conditions = ConditionTracker()
        temp_hp = 0

    # Target que usó la inspiración con éxito
    target = Ally()
    target.name = "Target"
    # Recipiente potencial
    recipient = Ally()
    recipient.name = "Recipient"

    class Ctx:
        combatants = [pj, target, recipient]
        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    # El target usó inspiración con éxito, el recipient debería recibir la infecciosa
    result = trait.infectious_inspiration_trigger(pj, target, ctx, _RNG([1]))
    assert result is True
    assert rasgo_base.bardic_inspiration_current == initial  # Sin gasto
    assert recipient.infectious_inspiration is not None
    assert recipient.infectious_inspiration["source"] is pj
    assert trait._infectious_used_this_turn is True


def test_infectious_inspiration_once_per_turn():
    """Infectious Inspiration solo 1/turno."""
    pj = _make_bard(level=14, rng=_RNG([1]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures
    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    class Ally:
        name = "Aliado"
        alive = True
        team = "A"
        combatant_type = CombatantType.PLAYER
        conditions = ConditionTracker()
        temp_hp = 0

    target = Ally()
    target.name = "Target"
    recipient = Ally()
    recipient.name = "Recipient"

    class Ctx:
        combatants = [pj, target, recipient]
        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # Primera vez
    result1 = trait.infectious_inspiration_trigger(pj, target, ctx, _RNG([1]))
    assert result1 is True
    # Segunda vez en mismo turno
    result2 = trait.infectious_inspiration_trigger(pj, target, ctx, _RNG([1]))
    assert result2 is False


def test_on_turn_start_resets_infectious():
    """on_turn_start resetea Infectious Inspiration."""
    pj = _make_bard(level=14)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    trait._infectious_used_this_turn = True
    class Ctx:
        def log(self, *args, **kwargs):
            pass

    trait.on_turn_start(pj, Ctx())
    assert trait._infectious_used_this_turn is False


def test_universal_speech_dato():
    """Universal Speech: dato sin efecto."""
    pj = _make_bard(level=6)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "EloquenceFeatures":
            trait = t
            break

    assert trait.universal_speech
    # No hay método de combate asociado


if __name__ == "__main__":
    pytest.main([__file__, "-v"])