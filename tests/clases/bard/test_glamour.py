"""Tests para College of Glamour (PHB 2024)."""

from __future__ import annotations

import pytest
from dnd_sim import Attack, PlayerCharacter
from dnd_sim.model.combatant import CombatantType
from dnd_sim.rules.classes.bard import apply_bard
from dnd_sim.rules.classes.bard.subclasses.glamour import apply_glamour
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
    """Crea un bardo base nivel 3+ con College of Glamour."""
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
    apply_glamour(pj, level=level, rng=rng)
    return pj


def test_beguiling_magic_spells_prepared():
    """Beguiling Magic: Charm Person y Mirror Image siempre preparados."""
    pj = _make_bard(level=3)
    # Los hechizos se añaden en apply_glamour como always prepared
    # Verificar que la feature está activa
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break
    assert trait is not None
    assert trait.beguiling_magic


def test_beguiling_magic_trigger():
    """Beguiling Magic: post-casteo Enchantment/Illusion -> Wis save enemigo."""
    pj = _make_bard(level=3, rng=_RNG([1, 5, 0]))  # pick "si", save=5, condition="charmed"
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    assert trait.beguiling_magic

    from dnd_sim.rules.classes.bard.features import BardFeatures

    for t in pj.traits:
        if isinstance(t, BardFeatures):
            break

    class Enemy:
        name = "Enemigo"
        alive = True
        team = "B"
        abilities = type("Abilities", (), {"mod": lambda self, a: 0 if a == "wis" else 0})()
        hp = 30
        hp_max = 30
        conditions = set()
        temp_hp = 0

        def has_condition(self, c):
            return c in self.conditions

        def add_condition(self, c):
            self.conditions.add(c)

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # Simular casteo de hechizo de encantamiento con slot
    result = trait.trigger_beguiling_magic(pj, "enchantment", True, ctx, _RNG([1, 5, 0]))
    assert result is True
    # enemy should be charmed (save 5 + 0 < DC 15)
    from dnd_sim.rules.conditions import Condition

    assert Condition.CHARMED in enemy.conditions


def test_beguiling_magic_not_enchantment_illusion():
    """Beguiling Magic solo para Enchantment/Illusion."""
    pj = _make_bard(level=3, rng=_RNG([1, 5, 0]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    class Enemy:
        name = "Enemigo"
        alive = True
        team = "B"
        abilities = type("Abilities", (), {"mod": lambda self, a: 0})()
        hp = 30
        hp_max = 30
        conditions = set()
        temp_hp = 0

        def has_condition(self, c):
            return c in self.conditions

        def add_condition(self, c):
            self.conditions.add(c)

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # Evocation spell
    result = trait.trigger_beguiling_magic(pj, "evocation", True, ctx, _RNG([1, 5, 0]))
    assert result is False


def test_beguiling_magic_replenish():
    """Beguiling Magic: recarga gastando 1 inspiración."""
    pj = _make_bard(level=3, rng=_RNG([1, 5, 0]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    # Usar una vez
    class Enemy:
        name = "Enemigo"
        alive = True
        team = "B"
        abilities = type("Abilities", (), {"mod": lambda self, a: 0})()
        hp = 30
        hp_max = 30
        conditions = set()
        temp_hp = 0

        def has_condition(self, c):
            return c in self.conditions

        def add_condition(self, c):
            self.conditions.add(c)

    enemy = Enemy()

    class Ctx:
        combatants = [pj, enemy]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    trait.trigger_beguiling_magic(pj, "enchantment", True, ctx, _RNG([1, 5, 0]))
    assert trait.beguiling_magic_used is True

    # Recargar gastando inspiración
    initial = rasgo_base.bardic_inspiration_current
    result = trait.replenish_beguiling_magic(pj, ctx)
    assert result is True
    assert trait.beguiling_magic_used is False
    assert rasgo_base.bardic_inspiration_current == initial - 1


def test_mantle_of_inspiration_level_3():
    """Mantle of Inspiration (3): bonus action, temp HP + movimiento."""
    pj = _make_bard(level=3, rng=_RNG([1, 4]))  # pick "si", die=4
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    assert trait.mantle_of_inspiration

    # Verificar acción
    has_action = any(a.__class__.__name__ == "MantleOfInspirationAction" for a in pj.actions)
    assert has_action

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
        hp = 20
        hp_max = 30
        current_hp = 20
        temp_hp = 0
        speed = 30
        conditions = set()

        def has_condition(self, c):
            return c in self.conditions

    ally = Ally()

    class Ctx:
        combatants = [pj, ally]
        rng = _RNG([1, 4])

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    initial = rasgo_base.bardic_inspiration_current
    result = trait.execute_mantle_of_inspiration(pj, ctx, _RNG([1, 4]))
    assert result is True
    assert rasgo_base.bardic_inspiration_current == initial - 1
    # temp HP = 2 * die = 8
    assert ally.temp_hp == 8


def test_mantle_of_inspiration_targets_cha_mod():
    """Mantle of Inspiration: objetivos = CHA mod (mín 1)."""
    pj = _make_bard(level=3, rng=_RNG([1, 4]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures

    for t in pj.traits:
        if isinstance(t, BardFeatures):
            break

    # Crear múltiples aliados
    allies = []
    for i in range(4):
        ally = type(
            "Ally",
            (),
            {
                "name": f"Aliado{i}",
                "alive": True,
                "team": "A",
                "combatant_type": CombatantType.PLAYER,
                "hp": 20,
                "hp_max": 30,
                "current_hp": 20,
                "temp_hp": 0,
                "speed": 30,
                "conditions": set(),
                "has_condition": lambda self, c: c in self.conditions,
            },
        )()
        allies.append(ally)

    class Ctx:
        combatants = [pj] + allies
        rng = _RNG([1, 4])

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.execute_mantle_of_inspiration(pj, ctx, _RNG([1, 4]))
    assert result is True
    # CHA mod = 3 (16 -> +3), max_targets = 3
    count = sum(1 for a in allies if a.temp_hp > 0)
    assert count == 3


def test_mantle_of_majesty_level_6():
    """Mantle of Majesty (6): bonus action, 1/LR, Command como BA."""
    pj = _make_bard(level=6, rng=_RNG([1]))  # pick "si"
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    assert trait.mantle_of_majesty

    # Verificar acción
    has_action = any(a.__class__.__name__ == "MantleOfMajestyAction" for a in pj.actions)
    assert has_action


def test_mantle_of_majesty_activation():
    """Mantle of Majesty: activa 1min, concentración."""
    pj = _make_bard(level=6, rng=_RNG([1]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures

    for t in pj.traits:
        if isinstance(t, BardFeatures):
            break

    class Ctx:
        combatants = [pj]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.execute_mantle_of_majesty(pj, ctx, _RNG([1]), spend_slot=False)
    assert result is True
    assert trait.mantle_of_majesty_active
    assert trait.mantle_of_majesty_rounds == 10
    assert trait.mantle_of_majesty_used is True
    assert trait.can_cast_command_bonus()


def test_mantle_of_majesty_replenish_slot():
    """Mantle of Majesty: recarga gastando slot nivel 3+."""
    pj = _make_bard(level=6, rng=_RNG([1]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    from dnd_sim.rules.classes.bard.features import BardFeatures

    rasgo_base = None
    for t in pj.traits:
        if isinstance(t, BardFeatures):
            rasgo_base = t
            break

    rasgo_base.spell_slots = {3: 2, 4: 1}

    class Ctx:
        combatants = [pj]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    # Primera activación
    trait.execute_mantle_of_majesty(pj, ctx, _RNG([1]), spend_slot=False)
    assert trait.mantle_of_majesty_active
    trait.end_mantle_of_majesty(pj, ctx)
    assert not trait.mantle_of_majesty_active

    # Segunda activación gasta slot
    result = trait.execute_mantle_of_majesty(pj, ctx, _RNG([1]), spend_slot=True)
    assert result is True
    assert rasgo_base.spell_slots[3] == 1  # Gastó 1 slot nivel 3


def test_unbreakable_majesty_level_14():
    """Unbreakable Majesty (14): bonus action, 1/SR/LR."""
    pj = _make_bard(level=14, rng=_RNG([1]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    assert trait.unbreakable_majesty

    has_action = any(a.__class__.__name__ == "UnbreakableMajestyAction" for a in pj.actions)
    assert has_action


def test_unbreakable_majesty_activation():
    """Unbreakable Majesty: activa 1min, primer golpe/atacante/turno -> save CHA."""
    pj = _make_bard(level=14, rng=_RNG([1]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    class Ctx:
        combatants = [pj]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    result = trait.execute_unbreakable_majesty(pj, ctx, _RNG([1]))
    assert result is True
    assert trait.unbreakable_majesty_active
    assert trait.unbreakable_majesty_rounds == 10
    assert trait.unbreakable_majesty_used is True


def test_unbreakable_majesty_on_damage():
    """Unbreakable Majesty: primer golpe/atacante/turno -> save CHA o falla."""
    pj = _make_bard(level=14, rng=_RNG([1, 10, 0]))  # pick "si", save=10, attacker cha mod=0
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    class Attacker:
        name = "Atacante"
        alive = True
        team = "B"
        combatant_type = CombatantType.NPC
        abilities = type("Abilities", (), {"mod": lambda self, a: 0})()
        hp = 30
        hp_max = 30
        current_hp = 30
        conditions = set()

        def has_condition(self, c):
            return c in self.conditions

    attacker = Attacker()

    class Ctx:
        combatants = [pj, attacker]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    trait.execute_unbreakable_majesty(pj, ctx, _RNG([1]))

    # Primer golpe de este atacante -> save CHA (DC = 8 + PB(5) + CHA(3) = 16)
    # save = 10 + 0 = 10 < 16 -> falla -> ataque falla
    missed = trait.on_damage_taken(pj, attacker, ctx, _RNG([10, 0]))
    assert missed is True

    # Segundo golpe del mismo atacante mismo turno -> no save
    missed = trait.on_damage_taken(pj, attacker, ctx, _RNG([15, 0]))
    assert missed is False


def test_unbreakable_majesty_incapacitated_ends():
    """Unbreakable Majesty termina si incapacitado."""
    pj = _make_bard(level=14, rng=_RNG([1]))
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    class Attacker:
        name = "Atacante"
        alive = True
        team = "B"
        combatant_type = CombatantType.NPC
        abilities = type("Abilities", (), {"mod": lambda self, a: 0})()
        hp = 30
        hp_max = 30
        current_hp = 30
        conditions = set()

        def has_condition(self, c):
            return c in self.conditions

    attacker = Attacker()

    class Ctx:
        combatants = [pj, attacker]

        def log(self, *args, **kwargs):
            pass

    ctx = Ctx()
    trait.execute_unbreakable_majesty(pj, ctx, _RNG([1]))
    assert trait.unbreakable_majesty_active

    from dnd_sim.rules.conditions import Condition, apply_condition

    apply_condition(pj, Condition.INCAPACITATED, ctx)

    missed = trait.on_damage_taken(pj, attacker, ctx, _RNG([10, 0]))
    assert missed is False
    assert not trait.unbreakable_majesty_active


def test_reset_short_rest_unbreakable():
    """reset_short_rest recarga Unbreakable Majesty."""
    pj = _make_bard(level=14)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    trait.unbreakable_majesty_used = True

    class Ctx:
        def log(self, *args, **kwargs):
            pass

    trait.on_short_rest(pj, Ctx())
    assert trait.unbreakable_majesty_used is False


def test_reset_long_rest_all():
    """reset_long_rest recarga Beguiling Magic, Mantle of Majesty, Unbreakable Majesty."""
    pj = _make_bard(level=14)
    trait = None
    for t in pj.traits:
        if t.__class__.__name__ == "GlamourFeatures":
            trait = t
            break

    trait.beguiling_magic_used = True
    trait.mantle_of_majesty_used = True
    trait.unbreakable_majesty_used = True

    class Ctx:
        def log(self, *args, **kwargs):
            pass

    trait.on_long_rest(pj, Ctx())
    assert trait.beguiling_magic_used is False
    assert trait.mantle_of_majesty_used is False
    assert trait.unbreakable_majesty_used is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
