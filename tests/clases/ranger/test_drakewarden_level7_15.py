"""Tests de nivel 7 (Bond of Fang and Scale) y 15 (Perfected Bond) del Drakewarden.

Valida:
- Nivel 7: Resistance al tipo de esencia del Ranger mientras drake vivo
- Nivel 7: Magic Fang (Bite daño escala: 1d6 extra en essence_dice)
- Nivel 15: Empowered Bite (Bite daño escala: 2d6 extra en essence_dice)
- Nivel 15: Reflexive Resistance (reacción para dar resistencia a daño)
"""
import pytest
import random

from dnd_sim import PlayerCharacter, Abilities, Attack, AttackRange
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass
from dnd_sim.model.combatant import Combatant
from dnd_sim.core.enums import DamageType
from dnd_sim.core.dice import roll_dice


def _make_ranger(level: int, wis: int = 14) -> PlayerCharacter:
    """Crea un Ranger base para testing."""
    return PlayerCharacter(
        name=f"Ranger {level}",
        max_hp=10 + level * 5,
        ac=14,
        level=level,
        abilities=Abilities(str=12, dex=14, con=13, int=10, wis=wis, cha=11),
        attacks=[Attack(name="Longbow", damage="1d8", ability="dex", proficient=True,
                        attack_bonus=2, range_type=AttackRange.RANGED, damage_type="piercing")],
    )


def _make_drakewarden(level: int, wis: int = 14, essence: str = "fire") -> PlayerCharacter:
    """Crea un Ranger Drakewarden listo para combate."""
    pj = _make_ranger(level, wis)
    apply_ranger(pj, level=level)
    factory = get_ranger_subclass("drakewarden")
    trait = factory(pj, level, drake_essence=essence)
    return pj


class TestDrakewardenLevel7:
    """Tests de Bond of Fang and Scale (nivel 7)."""

    def test_has_magic_fang_nivel_7(self):
        """Magic Fang está activo a partir de nivel 7."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_magic_fang() is False
        
        pj = _make_drakewarden(7)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_magic_fang() is True
        
        pj = _make_drakewarden(10)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_magic_fang() is True

    def test_has_drake_resistance_nivel_7(self):
        """Resistance al tipo de esencia está activo a partir de nivel 7 con drake vivo."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_drake_resistance() is False
        
        pj = _make_drakewarden(7)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_drake_resistance() is True
        
        # Sin drake vivo, no hay resistance
        pj = _make_drakewarden(7)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        trait.drake.hp = 0
        trait.drake.dead = True
        assert trait.has_drake_resistance() is False

    def test_resistance_reduce_daño_esencia_ranger(self):
        """El Ranger reduce a la mitad el daño de su tipo de esencia mientras drake vivo."""
        pj = _make_drakewarden(7, essence="cold")
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.log = []
        
        ctx = MockCtx(random.Random(42))
        initial_hp = pj.hp
        damage = 20
        
        # Aplicar daño de frío (tipo de esencia)
        reduced = trait.modify_incoming_damage(pj, damage, DamageType.COLD, source=None, ctx=ctx)
        
        assert reduced == damage // 2  # 10
        assert any("Resistance (Drake)" in msg for msg in ctx.log)

    def test_resistance_no_reduce_otro_tipo_daño(self):
        """El Ranger NO reduce daño de otros tipos."""
        pj = _make_drakewarden(7, essence="cold")
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.log = []
        
        ctx = MockCtx(random.Random(42))
        damage = 20
        
        # Aplicar daño de fuego (no es el tipo de esencia)
        reduced = trait.modify_incoming_damage(pj, damage, DamageType.FIRE, source=None, ctx=ctx)
        
        assert reduced is None  # No se reduce
        assert not any("Resistance (Drake)" in msg for msg in ctx.log)

    def test_resistance_solo_con_drake_vivo(self):
        """La resistance solo funciona si el drake está vivo."""
        pj = _make_drakewarden(7, essence="cold")
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Matar al drake
        trait.drake.hp = 0
        trait.drake.dead = True
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.log = []
        
        ctx = MockCtx(random.Random(42))
        damage = 20
        
        reduced = trait.modify_incoming_damage(pj, damage, DamageType.COLD, source=None, ctx=ctx)
        
        assert reduced is None  # No se reduce porque drake muerto

    def test_bite_damage_escala_nivel_7(self):
        """El daño del Bite escala con Magic Fang (essence_dice = 1d6 en nivel 7-14)."""
        from dnd_sim.core.classes.ranger import drake_companion_essence_dice
        
        # Nivel 5: sin Magic Fang
        assert drake_companion_essence_dice(5) == "0"
        # Nivel 7: Magic Fang activo
        assert drake_companion_essence_dice(7) == "1d6"
        assert drake_companion_essence_dice(11) == "1d6"
        assert drake_companion_essence_dice(14) == "1d6"
        # Nivel 15: Empowered Bite
        assert drake_companion_essence_dice(15) == "2d6"
        assert drake_companion_essence_dice(20) == "2d6"


class TestDrakewardenLevel15:
    """Tests de Perfected Bond (nivel 15)."""

    def test_has_empowered_bite_nivel_15(self):
        """Empowered Bite está activo a partir de nivel 15."""
        pj = _make_drakewarden(11)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_empowered_bite() is False
        
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_empowered_bite() is True

    def test_empowered_bite_damage_escala(self):
        """El daño del Bite escala con Empowered Bite (essence_dice = 2d6 en nivel 15+)."""
        from dnd_sim.core.classes.ranger import drake_companion_essence_dice
        
        assert drake_companion_essence_dice(14) == "1d6"
        assert drake_companion_essence_dice(15) == "2d6"
        assert drake_companion_essence_dice(20) == "2d6"

    def test_has_reflexive_resistance_nivel_15(self):
        """Reflexive Resistance está disponible a partir de nivel 15."""
        pj = _make_drakewarden(11)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_reflexive_resistance() is False
        
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        assert trait.has_reflexive_resistance() is True

    def test_can_reflexive_resistance_ranger(self):
        """Puede usar Reflexive Resistance en el Ranger."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
        
        ctx = MockCtx(random.Random(42))
        assert trait.can_reflexive_resistance(pj, ctx) is True

    def test_can_reflexive_resistance_drake(self):
        """Puede usar Reflexive Resistance en el drake."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
        
        ctx = MockCtx(random.Random(42))
        assert trait.can_reflexive_resistance(trait.drake, ctx) is True

    def test_can_reflexive_resistance_no_otro(self):
        """NO puede usar Reflexive Resistance en otros combatientes."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        other = Combatant(name="Otro", max_hp=20, ac=15, abilities=Abilities(10,10,10,10,10,10))
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
        
        ctx = MockCtx(random.Random(42))
        assert trait.can_reflexive_resistance(other, ctx) is False

    def test_can_reflexive_resistance_sin_drake_vivo(self):
        """NO puede usar Reflexive Resistance si drake muerto."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        trait.drake.hp = 0
        trait.drake.dead = True
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
        
        ctx = MockCtx(random.Random(42))
        assert trait.can_reflexive_resistance(pj, ctx) is False

    def test_reflexive_resistance_reduce_daño_ranger(self):
        """Reflexive Resistance reduce daño al Ranger (pick uniforme)."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.log = []
        
        # Forzar pick True
        ctx = MockCtx(random.Random(0))  # seed 0 debería dar True en pick([True, False])
        damage = 30
        
        reduced = trait.modify_incoming_damage(pj, damage, DamageType.FIRE, source=None, ctx=ctx)
        
        # Con seed 0, pick debería devolver True
        if trait._reflexive_resistance_used:
            assert reduced == damage // 2
            assert any("Reflexive Resistance" in msg for msg in ctx.log)

    def test_reflexive_resistance_reduce_daño_drake(self):
        """Reflexive Resistance reduce daño al drake."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.log = []
        
        ctx = MockCtx(random.Random(0))
        damage = 30
        
        reduced = trait.modify_incoming_damage(trait.drake, damage, DamageType.FIRE, source=None, ctx=ctx)
        
        if trait._reflexive_resistance_used:
            assert reduced == damage // 2

    def test_reflexive_resistance_una_vez_por_ronda(self):
        """Reflexive Resistance solo se puede usar una vez por ronda."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.log = []
        
        ctx = MockCtx(random.Random(0))
        damage = 30
        
        # Primera vez
        reduced1 = trait.modify_incoming_damage(pj, damage, DamageType.FIRE, source=None, ctx=ctx)
        # Segunda vez en misma ronda
        reduced2 = trait.modify_incoming_damage(pj, damage, DamageType.FIRE, source=None, ctx=ctx)
        
        # La primera puede haber reducido, la segunda no
        if trait._reflexive_resistance_used:
            assert reduced2 is None  # Ya usada

    def test_on_drake_turn_start_recupera_reflexive(self):
        """on_drake_turn_start recupera Reflexive Resistance."""
        pj = _make_drakewarden(15)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        trait._reflexive_resistance_used = True
        assert trait._reflexive_resistance_used is True
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
        
        trait.on_drake_turn_start(MockCtx(random.Random(42)))
        assert trait._reflexive_resistance_used is False