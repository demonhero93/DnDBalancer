"""Tests para College of Spirits (TCE 2020)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.spirits import apply_spirits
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
    """Crea un bardo base nivel 3+ con College of Spirits."""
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
    apply_spirits(pj, level=level, rng=rng)
    return pj


def test_guiding_whispers_adds_guidance():
    """Guiding Whispers añade guidance cantrip extra (no cuenta contra límite)."""
    pj = _make_bard(level=3)
    assert "guidance" in pj.extra_cantrips


def test_spiritual_focus_item_stored():
    """Spiritual Focus: item se guarda como dato."""
    pj = _make_bard(level=3, rng=_RNG([0]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "SpiritsFeatures":
            trait = t
            break
    assert trait is not None
    assert trait.spiritual_focus_item == "objeto espiritual"


def test_tales_from_beyond_consumes_inspiration():
    """Tales from Beyond gasta 1 uso de inspiración."""
    pj = _make_bard(level=3, rng=_RNG([0]))  # idx 0 = Beast
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break
    assert rasgo_base is not None
    initial = rasgo_base.bardic_inspiration_current

    # Simular uso (necesita ctx mock)
    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = rasgo_base.tales_from_beyond(pj, ctx, _RNG([0, 0]), spend_inspiration=True)
    assert result is not None
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_tales_from_beyond_twice_at_level_6():
    """Nivel 6+: Tales from Beyond tira 2 veces y elige."""
    pj = _make_bard(level=6, rng=_RNG([0, 1]))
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
    # Con rng que fuerza primera tirada 0, segunda 1, pick elige "first"
    result = rasgo_base.tales_from_beyond(pj, ctx, _RNG([0, 1, 0]), spend_inspiration=True)
    assert result is not None
    assert result["index"] in (0, 1)  # Beast o Traveler


def test_mystical_connection_level_14():
    """Mystical Connection (14): 1/short rest Tales sin gastar inspiración."""
    pj = _make_bard(level=14, rng=_RNG([0]))
    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    spirits_trait = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
        if t.__class__.__name__ == "SpiritsFeatures":
            spirits_trait = t

    assert spirits_trait is not None
    assert spirits_trait.can_use_mystical_connection()

    class Ctx:
        combatants = []

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    result = rasgo_base.use_mystical_connection(pj, ctx, _RNG([0, 0]))
    assert result is not None
    assert rasgo_base.bardic_inspiration_current == initial  # No gasta
    assert spirits_trait.mystical_connection_used == 1


def test_mystical_connection_resets_on_short_rest():
    """Mystical Connection se resetea en short rest."""
    pj = _make_bard(level=14, rng=_RNG([0]))
    spirits_trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "SpiritsFeatures":
            spirits_trait = t

    spirits_trait.mystical_connection_used = 1
    spirits_trait.reset_short_rest()
    assert spirits_trait.mystical_connection_used == 0


def test_spiritual_focus_bonus_die_scaling():
    """Spiritual Focus bonus die escala con nivel."""
    from dnd_sim.core.classes.bard import spiritual_focus_bonus_die

    assert spiritual_focus_bonus_die(5) == "0d6"
    assert spiritual_focus_bonus_die(6) == "1d6"
    assert spiritual_focus_bonus_die(10) == "1d6"
    assert spiritual_focus_bonus_die(11) == "1d8"
    assert spiritual_focus_bonus_die(15) == "1d8"
    assert spiritual_focus_bonus_die(16) == "1d10"
    assert spiritual_focus_bonus_die(20) == "1d10"


def test_tales_from_beyond_table_has_12_entries():
    """Tabla Tales from Beyond tiene 12 entradas."""
    from dnd_sim.core.classes.bard import TALES_FROM_BEYOND_TABLE

    assert len(TALES_FROM_BEYOND_TABLE) == 12
    for name, tale_type, desc in TALES_FROM_BEYOND_TABLE:
        assert name.startswith("Tale of the")
        assert tale_type in ("damage", "movement", "heal", "buff", "debuff", "utility")
        assert len(desc) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
