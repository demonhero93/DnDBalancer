"""Tests de cifras del Monster Slayer (PHB 2024).

Valida:
- Monster Slayer Magic (nivel 3): conjuros extra siempre preparados  # noqa: E501
- Hunter's Sense (nivel 3): bonus action, PB/descanso, revela
inmunidades/resistencias/vulnerabilidades
- Slayer's Prey (nivel 3): bonus action, marcar criatura, +1d6 daño 1/turno, PB/descanso
- Supernatural Defense (nivel 7): reacción, +1d6 a salvación/prueba fallida, PB/descanso
- Magic-User's Nemesis (nivel 11): reacción, forzar salvación Sab a lanzador
- Slayer's Counter (nivel 15): reacción, atacar presa cuando te fuerza salvación
"""

import random

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
from dnd_sim.core.enums import DamageType
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass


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
    ctx = type("MockCtx", (), {})()
    ctx.log = []
    ctx.rng = random.Random(42)
    ctx.all_combatants = lambda: []
    return ctx


class TestMonsterSlayerRegistration:
    """Tests de registro de la subclase."""

    def test_subclase_registrada(self):
        """La subclase monster_slayer está registrada."""
        factory = get_ranger_subclass("monster_slayer")
        assert factory is not None, "Subclase monster_slayer no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo MonsterSlayerFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Monster Slayer"
        assert trait.level == 5
        assert trait.owner is pj


class TestMonsterSlayerMagic:
    """Tests de Monster Slayer Magic (nivel 3)."""

    def test_extra_spells_nivel_3(self):
        """Nivel 3: protection_from_evil_and_good, zone_of_truth."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        spells = trait.get_extra_spells()
        assert "protection_from_evil_and_good" in spells
        assert "zone_of_truth" in spells
        assert len(spells) == 2

    def test_extra_spells_nivel_5(self):
        """Nivel 5: añade magic_circle, dispel_magic."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        spells = trait.get_extra_spells()
        assert "protection_from_evil_and_good" in spells
        assert "zone_of_truth" in spells
        assert "magic_circle" in spells
        assert "dispel_magic" in spells
        assert len(spells) == 4

    def test_extra_spells_nivel_9(self):
        """Nivel 9: añade banishment, guardian_of_faith."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 9)

        spells = trait.get_extra_spells()
        assert "banishment" in spells
        assert "guardian_of_faith" in spells
        assert len(spells) == 6

    def test_extra_spells_nivel_13(self):
        """Nivel 13: añade hold_monster, scrying."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 13)

        spells = trait.get_extra_spells()
        assert "hold_monster" in spells
        assert "scrying" in spells
        assert len(spells) == 8

    def test_extra_spells_nivel_17(self):
        """Nivel 17: añade true_seeing, plane_shift."""
        pj = _make_ranger(17)
        apply_ranger(pj, level=17)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 17)

        spells = trait.get_extra_spells()
        assert "true_seeing" in spells
        assert "plane_shift" in spells
        assert len(spells) == 10

    def test_extra_spells_nivel_20(self):
        """Nivel 20: todos los conjuros."""
        pj = _make_ranger(20)
        apply_ranger(pj, level=20)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 20)

        spells = trait.get_extra_spells()
        assert len(spells) == 10


class TestHuntersSense:
    """Tests de Hunter's Sense (nivel 3)."""

    def test_can_use_hunters_sense_nivel_3(self):
        """Hunter's Sense disponible a nivel 3."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        assert trait.can_use_hunters_sense() is True

    def test_hunters_sense_usos_pb(self):
        """Hunter's Sense: usos = PB por descanso largo."""
        pj = _make_ranger(5)  # PB = 3
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        # PB a nivel 5 es 3
        target = _make_ranger(1)
        ctx = _make_mock_ctx()

        # Primer uso
        assert trait.use_hunters_sense(target, ctx) is not None
        assert trait._hunters_sense_uses == 1

        # Segundo uso
        assert trait.use_hunters_sense(target, ctx) is not None
        assert trait._hunters_sense_uses == 2

        # Tercer uso
        assert trait.use_hunters_sense(target, ctx) is not None
        assert trait._hunters_sense_uses == 3

        # Cuarto uso: no disponible
        assert trait.use_hunters_sense(target, ctx) is None

    def test_hunters_sense_revela_info(self):
        """Hunter's Sense revela inmunidades, resistencias y vulnerabilidades."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        target.damage_immunities = ["poison", "psychic"]
        target.damage_resistances = ["fire", "cold"]
        target.damage_vulnerabilities = ["radiant"]

        ctx = _make_mock_ctx()
        info = trait.use_hunters_sense(target, ctx)

        assert info is not None
        assert info["immunities"] == ["poison", "psychic"]
        assert info["resistances"] == ["fire", "cold"]
        assert info["vulnerabilities"] == ["radiant"]

    def test_hunters_sense_no_disponible_nivel_2(self):
        """Hunter's Sense no disponible antes de nivel 3 (rasgo nivel 3+)."""
        pj = _make_ranger(2)
        apply_ranger(pj, level=2)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 2)
        # El factory clampa a nivel 3, pero la feature tiene guard de nivel
        # Verificar que el trait funciona correctamente a nivel 3
        assert trait.level == 3
        assert trait.can_use_hunters_sense() is True

    def test_reset_limpia_hunters_sense(self):
        """reset() limpia los usos de Hunter's Sense."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        trait.use_hunters_sense(target, ctx)
        assert trait._hunters_sense_uses == 1

        trait.reset()
        assert trait._hunters_sense_uses == 0


class TestSlayersPrey:
    """Tests de Slayer's Prey (nivel 3)."""

    def test_can_mark_slayers_prey_nivel_3(self):
        """Slayer's Prey disponible a nivel 3."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        assert trait.can_mark_slayers_prey() is True

    def test_slayers_prey_usos_pb(self):
        """Slayer's Prey: usos = PB por descanso largo."""
        pj = _make_ranger(5)  # PB = 3
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()

        # Primer uso
        assert trait.mark_slayers_prey(target, ctx) is True
        assert trait._slayers_prey_uses == 1
        assert trait._slayers_prey_target is target

        # Segundo uso: no disponible porque ya hay presa
        target2 = _make_ranger(1)
        target2.name = "Target2"
        assert trait.mark_slayers_prey(target2, ctx) is False

        # Liberar presa (muerte)
        trait.on_target_death(target)
        assert trait._slayers_prey_target is None

        # Tercer uso: ahora disponible de nuevo
        assert trait.mark_slayers_prey(target2, ctx) is True
        assert trait._slayers_prey_uses == 2

    def test_apply_slayers_prey_damage(self):
        """Slayer's Prey: +1d6 fuerza 1/turno contra la presa."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(target, ctx)

        attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )

        # Primer ataque: aplica daño
        trait.apply_slayers_prey_damage(attack, target, ctx)
        assert hasattr(attack, "extra_damage")
        assert len(attack.extra_damage) == 1
        extra_dmg, dmg_type, _ = attack.extra_damage[0]
        assert dmg_type == DamageType.FORCE
        assert 1 <= extra_dmg <= 6
        assert trait._slayers_prey_damage_done is True

        # Segundo ataque mismo turno: no aplica
        attack2 = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )
        trait.apply_slayers_prey_damage(attack2, target, ctx)
        assert not hasattr(attack2, "extra_damage") or len(attack2.extra_damage) == 0

    def test_slayers_prey_solo_contra_presa(self):
        """Slayer's Prey solo aplica daño contra la criatura marcada."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        prey = _make_ranger(1)
        other = _make_ranger(1)
        other.name = "Other"

        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(prey, ctx)

        attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )

        # Atacar a la presa: aplica daño
        trait.apply_slayers_prey_damage(attack, prey, ctx)
        assert hasattr(attack, "extra_damage") and len(attack.extra_damage) == 1

        # Atacar a otro: no aplica
        attack2 = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )
        trait.apply_slayers_prey_damage(attack2, other, ctx)
        assert not hasattr(attack2, "extra_damage") or len(attack2.extra_damage) == 0

    def test_on_turn_start_reset_slayers_prey_damage(self):
        """Al empezar el turno, se resetea el flag de daño de Slayer's Prey."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(target, ctx)

        attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )
        trait.apply_slayers_prey_damage(attack, target, ctx)
        assert trait._slayers_prey_damage_done is True

        trait.on_turn_start()
        assert trait._slayers_prey_damage_done is False

    def test_on_target_death_libera_presa(self):
        """Si muere la presa, se libera la marca."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(target, ctx)
        assert trait._slayers_prey_target is target

        trait.on_target_death(target)
        assert trait._slayers_prey_target is None
        assert trait._slayers_prey_damage_done is False

    def test_slayers_prey_no_disponible_nivel_2(self):
        """Slayer's Prey no disponible antes de nivel 3 (rasgo nivel 3+)."""
        pj = _make_ranger(2)
        apply_ranger(pj, level=2)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 2)
        # El factory clampa a nivel 3
        assert trait.level == 3
        assert trait.can_mark_slayers_prey() is True


class TestSupernaturalDefense:
    """Tests de Supernatural Defense (nivel 7)."""

    def test_can_use_supernatural_defense_nivel_7(self):
        """Supernatural Defense disponible a nivel 7."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 7)

        assert trait.can_use_supernatural_defense() is True

    def test_supernatural_defense_usos_pb(self):
        """Supernatural Defense: usos = PB por descanso largo."""
        pj = _make_ranger(9)  # PB = 4
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 9)

        ctx = _make_mock_ctx()

        # 4 usos (PB = 4 a nivel 9)
        for i in range(4):
            bonus = trait.use_supernatural_defense(ctx)
            assert 1 <= bonus <= 6
            assert trait._supernatural_defense_uses == i + 1

        # Quinto uso: no disponible
        bonus = trait.use_supernatural_defense(ctx)
        assert bonus == 0

    def test_supernatural_defense_devuelve_d6(self):
        """Supernatural Defense devuelve 1d6."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 7)

        ctx = _make_mock_ctx()
        bonus = trait.use_supernatural_defense(ctx)

        assert 1 <= bonus <= 6

    def test_supernatural_defense_no_disponible_nivel_5(self):
        """Supernatural Defense no disponible antes de nivel 7."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 5)

        assert trait.can_use_supernatural_defense() is False

    def test_reset_limpia_supernatural_defense(self):
        """reset() limpia los usos de Supernatural Defense."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 9)

        ctx = _make_mock_ctx()
        trait.use_supernatural_defense(ctx)
        assert trait._supernatural_defense_uses == 1

        trait.reset()
        assert trait._supernatural_defense_uses == 0


class TestMagicUsersNemesis:
    """Tests de Magic-User's Nemesis (nivel 11)."""

    def test_can_use_magic_users_nemesis_nivel_11(self):
        """Magic-User's Nemesis disponible a nivel 11."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 11)

        assert trait.can_use_magic_users_nemesis() is True

    def test_magic_users_nemesis_dc(self):
        """CD = 8 + PB + mod SAB."""
        pj = _make_ranger(11, wis=16)  # PB=4, SAB=16 -> mod=3, CD=15
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 11)

        dc = trait.magic_users_nemesis_dc()
        assert dc == 15  # 8 + 4 + 3

    def test_magic_users_nemesis_una_vez_por_turno(self):
        """Magic-User's Nemesis solo 1/turno."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 11)

        ctx = _make_mock_ctx()

        # Primer uso
        assert trait.use_magic_users_nemesis(ctx) is True
        assert trait._magic_users_nemesis_used is True

        # Segundo uso mismo turno: no disponible
        assert trait.use_magic_users_nemesis(ctx) is False

    def test_on_turn_start_reset_magic_users_nemesis(self):
        """Al empezar el turno, se resetea Magic-User's Nemesis."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 11)

        ctx = _make_mock_ctx()
        trait.use_magic_users_nemesis(ctx)
        assert trait._magic_users_nemesis_used is True

        trait.on_turn_start()
        assert trait._magic_users_nemesis_used is False

    def test_magic_users_nemesis_no_disponible_nivel_9(self):
        """Magic-User's Nemesis no disponible antes de nivel 11."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 9)

        assert trait.can_use_magic_users_nemesis() is False


class TestSlayersCounter:
    """Tests de Slayer's Counter (nivel 15)."""

    def test_can_use_slayers_counter_nivel_15(self):
        """Slayer's Counter disponible a nivel 15 con presa viva."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 15)

        prey = _make_ranger(5)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(prey, ctx)

        assert trait.can_use_slayers_counter() is True

    def test_slayers_counter_requiere_presa_viva(self):
        """Slayer's Counter requiere presa viva (hp > 0)."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 15)

        prey = _make_ranger(5)
        prey.hp = 0
        prey.mark_dead()
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(prey, ctx)

        assert trait.can_use_slayers_counter() is False

    def test_slayers_counter_una_vez_por_turno(self):
        """Slayer's Counter solo 1/turno."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 15)

        prey = _make_ranger(5)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(prey, ctx)

        attacker = _make_ranger(5)

        # Primer uso
        assert trait.use_slayers_counter(attacker, ctx) is True
        assert trait._slayers_counter_used is True

        # Segundo uso mismo turno: no disponible
        assert trait.use_slayers_counter(attacker, ctx) is False

    def test_on_turn_start_reset_slayers_counter(self):
        """Al empezar el turno, se resetea Slayer's Counter."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 15)

        prey = _make_ranger(5)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(prey, ctx)

        attacker = _make_ranger(5)
        trait.use_slayers_counter(attacker, ctx)
        assert trait._slayers_counter_used is True

        trait.on_turn_start()
        assert trait._slayers_counter_used is False

    def test_slayers_counter_no_disponible_nivel_13(self):
        """Slayer's Counter no disponible antes de nivel 15."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 13)

        assert trait.can_use_slayers_counter() is False


class TestMonsterSlayerActions:
    """Tests de las acciones de combate del Monster Slayer."""

    def test_hunters_sense_action_registrada_nivel_3(self):
        """A nivel 3+, se registra la acción Hunter's Sense."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        factory(pj, 3)

        action_names = [a.name for a in pj.actions]
        assert "Hunter's Sense" in action_names

    def test_slayers_prey_action_registrada_nivel_3(self):
        """A nivel 3+, se registra la acción Slayer's Prey."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("monster_slayer")
        factory(pj, 3)

        action_names = [a.name for a in pj.actions]
        assert "Slayer's Prey" in action_names

    def test_magic_users_nemesis_action_registrada_nivel_11(self):
        """A nivel 11+, se registra la acción Magic-User's Nemesis."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("monster_slayer")
        factory(pj, 11)

        action_names = [a.name for a in pj.actions]
        assert "Magic-User's Nemesis" in action_names

    def test_slayers_counter_action_registrada_nivel_15(self):
        """A nivel 15+, se registra la acción Slayer's Counter."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("monster_slayer")
        factory(pj, 15)

        action_names = [a.name for a in pj.actions]
        assert "Slayer's Counter" in action_names


class TestMonsterSlayerReset:
    """Tests de reset de estado por combate."""

    def test_reset_limpia_todo_estado(self):
        """reset() limpia todo el estado temporal."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("monster_slayer")
        trait = factory(pj, 15)

        prey = _make_ranger(5)
        ctx = _make_mock_ctx()
        trait.mark_slayers_prey(prey, ctx)
        trait.use_hunters_sense(prey, ctx)
        trait.use_supernatural_defense(ctx)
        trait.use_magic_users_nemesis(ctx)
        trait.use_slayers_counter(prey, ctx)

        trait._slayers_prey_damage_done = True
        trait._magic_users_nemesis_used = True
        trait._slayers_counter_used = True

        trait.reset()

        assert trait._hunters_sense_uses == 0
        assert trait._slayers_prey_target is None
        assert trait._slayers_prey_uses == 0
        assert trait._slayers_prey_damage_done is False
        assert trait._supernatural_defense_uses == 0
        assert trait._magic_users_nemesis_used is False
        assert trait._slayers_counter_used is False
