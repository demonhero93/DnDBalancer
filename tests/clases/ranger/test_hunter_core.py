"""Tests de cifras del Hunter (PHB 2024).

Valida:
- Hunter's Prey (nivel 3): Horde Breaker, Giant Killer, Colossus Slayer
- Defensive Tactics (nivel 7): Escape the Horde, Multiattack Defense, Steel Will
- Multiattack (nivel 11): Volley, Whirlwind Attack
- Superior Hunter's Defense (nivel 15): Evasion, Stand Against the Tide, Uncanny Dodge
"""

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
from dnd_sim.core.enums import DamageType
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass
from dnd_sim.rules.classes.ranger.subclasses.hunter import (
    DefensiveTactic,
    HunterPrey,
    SuperiorDefense,
)


def _make_ranger(level: int, dex: int = 14, wis: int = 14) -> PlayerCharacter:
    """Crea un Ranger base para testing."""
    return PlayerCharacter(
        name=f"Ranger {level}",
        max_hp=10 + level * 5,
        ac=14,
        level=level,
        abilities=Abilities(str=12, dex=dex, con=13, int=10, wis=wis, cha=11),
        attacks=[
            Attack(
                name="Longbow",
                damage="1d8",
                ability="dex",
                proficient=True,
                attack_bonus=2,
                range_type=AttackRange.RANGED,
                damage_type="piercing",
            ),
            Attack(
                name="Longsword",
                damage="1d8",
                ability="str",
                proficient=True,
                attack_bonus=2,
                range_type=AttackRange.MELEE,
                damage_type="slashing",
            ),
        ],
    )


def _make_mock_ctx():
    """Crea un mock context con rng y log."""
    import random

    ctx = type("MockCtx", (), {})()
    ctx.log = []
    ctx.rng = random.Random(42)
    # Mock all_combatants
    ctx.all_combatants = lambda: []
    return ctx


class TestHunterRegistration:
    """Tests de registro de la subclase."""

    def test_subclase_registrada(self):
        """La subclase hunter está registrada."""
        factory = get_ranger_subclass("hunter")
        assert factory is not None, "Subclase hunter no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo HunterFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Hunter"
        assert trait.level == 5
        assert trait.owner is pj


class TestHuntersPrey:
    """Tests de Hunter's Prey (nivel 3)."""

    def test_colossus_slayer_dano_extra(self):
        """Colossus Slayer: +1d8 vs criatura bajo máx PG, 1/turno."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 3)
        trait.prey = HunterPrey.COLOSSUS_SLAYER

        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        target.hp = 15  # Bajo máx PG

        attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )

        ctx = _make_mock_ctx()
        trait.apply_hunters_prey(attack, target, ctx)

        assert hasattr(attack, "extra_damage")
        assert len(attack.extra_damage) == 1
        extra_dmg, dmg_type, _ = attack.extra_damage[0]
        assert dmg_type == DamageType.PIERCING
        assert 1 <= extra_dmg <= 8

    def test_colossus_slayer_solo_si_bajo_max_pg(self):
        """Colossus Slayer no aplica si objetivo está a máx PG."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 3)
        trait.prey = HunterPrey.COLOSSUS_SLAYER

        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        target.hp = 20  # A máx PG

        attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )

        ctx = _make_mock_ctx()
        trait.apply_hunters_prey(attack, target, ctx)

        assert not hasattr(attack, "extra_damage") or len(attack.extra_damage) == 0

    def test_colossus_slayer_una_vez_por_turno(self):
        """Colossus Slayer solo se usa una vez por turno."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 3)
        trait.prey = HunterPrey.COLOSSUS_SLAYER

        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        target.hp = 15

        attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )

        ctx = _make_mock_ctx()
        trait.apply_hunters_prey(attack, target, ctx)
        assert trait._colossus_slayer_used is True

        # Segundo ataque: no debe añadir daño
        attack2 = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )
        trait.apply_hunters_prey(attack2, target, ctx)
        assert not hasattr(attack2, "extra_damage") or len(attack2.extra_damage) == 0

    def test_on_turn_start_reset_colossus_slayer(self):
        """Al empezar el turno, se resetea Colossus Slayer."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 5)
        trait.prey = HunterPrey.COLOSSUS_SLAYER

        trait._colossus_slayer_used = True

        trait.on_turn_start()

        assert trait._colossus_slayer_used is False

    def test_horde_breaker_detecta_criatura_distinta(self):
        """Horde Breaker: detecta si hay criatura distinta a 5 pies."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 3)
        trait.prey = HunterPrey.HORDE_BREAKER

        attacker = _make_ranger(3)
        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        other = PlayerCharacter(
            name="Other",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        other.combatant_type = "ENEMY"

        class MockCtx:
            def __init__(self):
                self.log = []
                self._combatants = [attacker, target, other]

            def all_combatants(self):
                return self._combatants

        ctx = MockCtx()

        assert trait.can_horde_breaker(attacker, target, ctx) is True
        assert trait.horde_breaker_target(attacker, target, ctx) is other

    def test_giant_killer_trigger_grande_enorme(self):
        """Giant Killer: se activa contra Grande/Enorme."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 3)
        trait.prey = HunterPrey.GIANT_KILLER

        large_attacker = PlayerCharacter(
            name="Large",
            max_hp=50,
            ac=14,
            level=5,
            abilities=Abilities(18, 14, 16, 10, 12, 11),
            attacks=[],
        )
        large_attacker.size = "large"

        huge_attacker = PlayerCharacter(
            name="Huge",
            max_hp=80,
            ac=15,
            level=10,
            abilities=Abilities(20, 12, 18, 10, 14, 13),
            attacks=[],
        )
        huge_attacker.size = "huge"

        medium_attacker = _make_ranger(3)
        medium_attacker.size = "medium"

        ctx = _make_mock_ctx()

        assert trait.giant_killer_trigger(large_attacker, pj, ctx) is True
        assert trait.giant_killer_trigger(huge_attacker, pj, ctx) is True
        assert trait.giant_killer_trigger(medium_attacker, pj, ctx) is False


class TestDefensiveTactics:
    """Tests de Defensive Tactics (nivel 7)."""

    def test_escape_the_horde(self):
        """Escape the Horde: movimiento no provoca oportunidades."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 7)
        trait.defensive_tactic = DefensiveTactic.ESCAPE_THE_HORDE

        assert trait.escape_the_horde() is True

    def test_multiattack_defense_bonus(self):
        """Multiattack Defense: +4 AC vs 2º+ ataque del mismo atacante."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 7)
        trait.defensive_tactic = DefensiveTactic.MULTIATTACK_DEFENSE

        # Primer ataque: sin bono
        assert trait.multiattack_defense_bonus() == 0

        # Simular ser atacado
        attacker = _make_ranger(3)
        ctx = _make_mock_ctx()
        trait.on_attacked(attacker, ctx)

        # Segundo ataque: +4 AC
        assert trait.multiattack_defense_bonus() == 4

    def test_on_turn_start_reset_multiattack_defense(self):
        """Al empezar el turno, se resetea Multiattack Defense."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 7)
        trait.defensive_tactic = DefensiveTactic.MULTIATTACK_DEFENSE

        attacker = _make_ranger(3)
        ctx = _make_mock_ctx()
        trait.on_attacked(attacker, ctx)
        assert trait._multiattack_defense_count == 1

        trait.on_turn_start()

        assert trait._multiattack_defense_count == 0

    def test_steel_will(self):
        """Steel Will: ventaja en salvaciones vs miedo."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 7)
        trait.defensive_tactic = DefensiveTactic.STEEL_WILL

        assert trait.steel_will() is True


class TestMultiattack:
    """Tests de Multiattack (nivel 11)."""

    def test_volley_devuelve_objetivos(self):
        """Volley devuelve lista de objetivos enemigos."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 11)

        enemy1 = PlayerCharacter(
            name="E1",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        enemy1.combatant_type = "ENEMY"
        enemy2 = PlayerCharacter(
            name="E2",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        enemy2.combatant_type = "ENEMY"

        class MockCtx:
            def __init__(self, combatants):
                self.log = []
                self._combatants = combatants

            def all_combatants(self):
                return self._combatants

        ctx = MockCtx([pj, enemy1, enemy2])
        targets = trait.volley(pj, ctx)

        assert len(targets) == 2
        assert enemy1 in targets
        assert enemy2 in targets

    def test_whirlwind_attack_devuelve_objetivos(self):
        """Whirlwind Attack devuelve lista de objetivos enemigos adyacentes."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 11)

        enemy1 = PlayerCharacter(
            name="E1",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        enemy1.combatant_type = "ENEMY"

        class MockCtx:
            def __init__(self, combatants):
                self.log = []
                self._combatants = combatants

            def all_combatants(self):
                return self._combatants

        ctx = MockCtx([pj, enemy1])
        targets = trait.whirlwind_attack(pj, ctx)

        assert len(targets) == 1
        assert enemy1 in targets


class TestSuperiorDefense:
    """Tests de Superior Hunter's Defense (nivel 15)."""

    def test_evasion_save(self):
        """Evasion: éxito = 0 daño, fallo = mitad."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 15)
        trait.superior_defense = SuperiorDefense.EVASION

        assert trait.evasion_save(True, 20) == 0
        assert trait.evasion_save(False, 20) == 10

    def test_stand_against_tide(self):
        """Stand Against the Tide: reacción para forzar ataque a otro."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 15)
        trait.superior_defense = SuperiorDefense.STAND_AGAINST_TIDE

        attacker = _make_ranger(5)
        ctx = _make_mock_ctx()
        ctx.log = []

        result = trait.stand_against_tide(attacker, ctx)

        assert result is True
        assert "Stand Against the Tide" in ctx.log[-1]

    def test_uncanny_dodge(self):
        """Uncanny Dodge: reacción, mitad daño de un ataque, 1/turno."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 15)
        trait.superior_defense = SuperiorDefense.UNCANNY_DODGE

        # Primer uso
        assert trait.uncanny_dodge(20) == 10
        assert trait._uncanny_dodge_used is True

        # Segundo uso: no aplica
        assert trait.uncanny_dodge(20) == 20

    def test_on_turn_start_reset_uncanny_dodge(self):
        """Al empezar el turno, se resetea Uncanny Dodge."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 15)
        trait.superior_defense = SuperiorDefense.UNCANNY_DODGE

        trait.uncanny_dodge(20)
        assert trait._uncanny_dodge_used is True

        trait.on_turn_start()

        assert trait._uncanny_dodge_used is False


class TestHunterActions:
    """Tests de las acciones de combate del Hunter."""

    def test_volley_action_registrada_nivel_11(self):
        """A nivel 11+, se registra la acción Volley."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hunter")
        factory(pj, 11)

        action_names = [a.name for a in pj.actions]
        assert "Volley" in action_names

    def test_whirlwind_attack_action_registrada_nivel_11(self):
        """A nivel 11+, se registra la acción Whirlwind Attack."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hunter")
        factory(pj, 11)

        action_names = [a.name for a in pj.actions]
        assert "Whirlwind Attack" in action_names

    def test_stand_against_tide_action_registrada_nivel_15(self):
        """A nivel 15+ con la elección correcta, se registra Stand Against the Tide."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 15)
        trait.superior_defense = SuperiorDefense.STAND_AGAINST_TIDE

        action_names = [a.name for a in pj.actions]
        assert "Stand Against the Tide" in action_names


class TestHunterReset:
    """Tests de reset de estado por combate."""

    def test_reset_limpia_todo_estado(self):
        """reset() limpia todo el estado temporal."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hunter")
        trait = factory(pj, 15)

        trait._colossus_slayer_used = True
        trait._multiattack_defense_count = 5
        trait._uncanny_dodge_used = True

        trait.reset()

        assert trait._colossus_slayer_used is False
        assert trait._multiattack_defense_count == 0
        assert trait._uncanny_dodge_used is False
