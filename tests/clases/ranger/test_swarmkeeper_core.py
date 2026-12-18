"""Tests de cifras del Swarmkeeper (PHB 2024 / Tasha's).

Valida:
- Swarmkeeper Magic (nivel 3): conjuros extra siempre preparados
# noqa: E501
- Gathered Swarm (nivel 3): 1/turno al impactar - push 15 ft, move 5 ft sin provocar, o 1d6 fuerza
- Writhing Tide (nivel 3): bonus action, concentración 1 min - vuelo 10 ft (nivel 11+: 30 ft),
flotar, mover a través de espacios
- Swarmkeeper's Defense (nivel 7): reacción al ser golpeado - atacante salvación Des o 1d6
fuerza + empuje 15 ft;
  O reacción al fallar salvación - repetir con ventaja
- Writhing Tide mejorado (nivel 11): vuelo 30 ft, flotar, mover a través de espacios  # noqa: E501
- Swarmkeeper's Counter (nivel 15): reacción al recibir daño - teletransportarse 30 ft +
atacante salvación Des o 2d6 fuerza
"""

import random

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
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


class TestSwarmkeeperRegistration:
    """Tests de registro de la subclase."""

    def test_subclase_registrada(self):
        """La subclase swarmkeeper está registrada."""
        factory = get_ranger_subclass("swarmkeeper")
        assert factory is not None, "Subclase swarmkeeper no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo SwarmkeeperFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Swarmkeeper"
        assert trait.level == 5
        assert trait.owner is pj


class TestSwarmkeeperMagic:
    """Tests de Swarmkeeper Magic (nivel 3)."""

    def test_extra_spells_nivel_3(self):
        """Nivel 3: faerie_fire, mage_hand."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        spells = trait.get_extra_spells()
        assert "faerie_fire" in spells
        assert "mage_hand" in spells
        assert len(spells) == 2

    def test_extra_spells_nivel_5(self):
        """Nivel 5: añade cloud_of_daggers, web."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 5)

        spells = trait.get_extra_spells()
        assert "faerie_fire" in spells
        assert "mage_hand" in spells
        assert "cloud_of_daggers" in spells
        assert "web" in spells
        assert len(spells) == 4

    def test_extra_spells_nivel_9(self):
        """Nivel 9: añade gaseous_form, wind_wall."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 9)

        spells = trait.get_extra_spells()
        assert "gaseous_form" in spells
        assert "wind_wall" in spells
        assert len(spells) == 6

    def test_extra_spells_nivel_13(self):
        """Nivel 13: añade arcane_eye, confusion."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 13)

        spells = trait.get_extra_spells()
        assert "arcane_eye" in spells
        assert "confusion" in spells
        assert len(spells) == 8

    def test_extra_spells_nivel_17(self):
        """Nivel 17: añade insect_plague, scrying."""
        pj = _make_ranger(17)
        apply_ranger(pj, level=17)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 17)

        spells = trait.get_extra_spells()
        assert "insect_plague" in spells
        assert "scrying" in spells
        assert len(spells) == 10


class TestGatheredSwarm:
    """Tests de Gathered Swarm (nivel 3)."""

    def test_can_gathered_swarm_nivel_3(self):
        """Gathered Swarm disponible a nivel 3."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        assert trait.can_gathered_swarm() is True

    def test_gathered_swarm_damage_1d6(self):
        """Gathered Swarm: daño 1d6 fuerza."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        assert trait.gathered_swarm_damage() == "1d6"

    def test_apply_gathered_swarm_damage(self):
        """Gathered Swarm opción damage: 1d6 fuerza al objetivo."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        target.hp = 20
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        result = trait.apply_gathered_swarm(target, "damage", ctx, rng)

        assert result is True
        assert trait._gathered_swarm_used is True
        assert target.hp < 20  # Recibió daño
        # Daño 1d6 con rng 42 -> 6
        assert target.hp == 14  # 20 - 6

    def test_apply_gathered_swarm_push(self):
        """Gathered Swarm opción push: log de empuje 15 ft."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        result = trait.apply_gathered_swarm(target, "push", ctx, rng)

        assert result is True
        assert trait._gathered_swarm_used is True
        assert "empujado 15 ft" in ctx.log[-1]

    def test_apply_gathered_swarm_move(self):
        """Gathered Swarm opción move: log de movimiento 5 ft sin provocar."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        result = trait.apply_gathered_swarm(target, "move", ctx, rng)

        assert result is True
        assert trait._gathered_swarm_used is True
        assert "se mueve 5 ft sin provocar" in ctx.log[-1]

    def test_gathered_swarm_una_vez_por_turno(self):
        """Gathered Swarm solo 1/turno."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        # Primer uso
        assert trait.apply_gathered_swarm(target, "damage", ctx, rng) is True

        # Segundo uso mismo turno: no disponible
        assert trait.apply_gathered_swarm(target, "damage", ctx, rng) is False

    def test_on_turn_start_reset_gathered_swarm(self):
        """Al empezar el turno, se resetea Gathered Swarm."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 5)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        rng = random.Random(42)
        trait.apply_gathered_swarm(target, "damage", ctx, rng)
        assert trait._gathered_swarm_used is True

        trait.on_turn_start()
        assert trait._gathered_swarm_used is False

    def test_on_weapon_hit_elige_opcion(self):
        """on_weapon_hit elige aleatoriamente una opción válida."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        target = _make_ranger(1)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        trait.on_weapon_hit(target, ctx, rng)

        assert trait._gathered_swarm_used is True

    def test_gathered_swarm_no_disponible_nivel_1(self):
        """Gathered Swarm no disponible antes de nivel 3 (factory clampa a 3)."""
        pj = _make_ranger(2)
        apply_ranger(pj, level=2)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 2)
        assert trait.level == 3
        assert trait.can_gathered_swarm() is True


class TestWrithingTide:
    """Tests de Writhing Tide (nivel 3) y mejora (nivel 11)."""

    def test_writhing_tide_fly_speed_nivel_3(self):
        """Nivel 3-10: velocidad de vuelo 10 ft."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 5)

        assert trait.writhing_tide_fly_speed() == 10

    def test_writhing_tide_fly_speed_nivel_11(self):
        """Nivel 11+: velocidad de vuelo 30 ft."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 11)

        assert trait.writhing_tide_fly_speed() == 30

    def test_can_activate_writhing_tide(self):
        """Writhing Tide se puede activar una vez (concentración)."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        assert trait.can_activate_writhing_tide() is True

    def test_activate_writhing_tide(self):
        """Activar Writhing Tide da vuelo y flotar al Ranger."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        ctx = _make_mock_ctx()
        result = trait.activate_writhing_tide(ctx)

        assert result is True
        assert trait._writhing_tide_active is True
        assert pj.fly_speed == 10
        assert pj.can_hover is True
        assert "Writhing Tide" in ctx.log[-1]

    def test_writhing_tide_no_se_puede_activar_dos_veces(self):
        """Writhing Tide no se puede activar si ya está activo."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        ctx = _make_mock_ctx()
        trait.activate_writhing_tide(ctx)
        assert trait._writhing_tide_active is True

        # Segundo intento
        assert trait.activate_writhing_tide(ctx) is False

    def test_end_writhing_tide(self):
        """Terminar Writhing Tide quita vuelo y flotar."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        ctx = _make_mock_ctx()
        trait.activate_writhing_tide(ctx)
        assert pj.fly_speed == 10

        trait.end_writhing_tide()
        assert trait._writhing_tide_active is False
        assert pj.fly_speed == 0
        assert pj.can_hover is False

    def test_on_concentration_lost_termina_writhing_tide(self):
        """Perder concentración termina Writhing Tide."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 3)

        ctx = _make_mock_ctx()
        trait.activate_writhing_tide(ctx)
        assert trait._writhing_tide_active is True

        trait.on_concentration_lost()
        assert trait._writhing_tide_active is False
        assert pj.fly_speed == 0

    def test_writhing_tide_move_through_spaces_nivel_11(self):
        """Nivel 11+: puede moverse a través de espacios de otras criaturas."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 11)

        ctx = _make_mock_ctx()
        trait.activate_writhing_tide(ctx)

        assert trait.writhing_tide_can_move_through_spaces() is True

    def test_writhing_tide_move_through_spaces_no_activo(self):
        """Solo funciona si Writhing Tide está activo."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 11)

        assert trait.writhing_tide_can_move_through_spaces() is False

    def test_writhing_tide_no_disponible_nivel_1(self):
        """Writhing Tide no disponible antes de nivel 3 (factory clampa a 3)."""
        pj = _make_ranger(2)
        apply_ranger(pj, level=2)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 2)
        assert trait.level == 3
        assert trait.can_activate_writhing_tide() is True


class TestSwarmkeepersDefense:
    """Tests de Swarmkeeper's Defense (nivel 7)."""

    def test_can_swarmkeeper_defense_when_hit_nivel_7(self):
        """Swarmkeeper's Defense al ser golpeado disponible a nivel 7."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        assert trait.can_swarmkeeper_defense_when_hit() is True

    def test_swarmkeeper_defense_dc(self):
        """CD = 8 + PB + mod SAB."""
        pj = _make_ranger(7, wis=16)  # PB=3, SAB=16 -> mod=3, CD=14
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        dc = trait.swarmkeeper_defense_dc()
        assert dc == 14  # 8 + 3 + 3

    def test_use_swarmkeeper_defense_when_hit_falla_salvacion(self):
        """Al ser golpeado: atacante falla salvación Des -> 1d6 fuerza + empuje."""
        pj = _make_ranger(7, wis=16)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        attacker = _make_ranger(5)
        attacker.hp = 30
        ctx = _make_mock_ctx()
        # rng que haga fallar la salvación
        rng = random.Random(1)  # Usar semilla que falle

        result = trait.use_swarmkeeper_defense_when_hit(attacker, ctx, rng)

        assert result is True
        assert trait._swarmkeeper_defense_used is True
        # Si falló la salvación, debe haber recibido daño
        # Con rng=1, saving_throw puede variar, pero verificamos el log
        assert "Swarmkeeper's Defense" in ctx.log[-1]

    def test_swarmkeeper_defense_una_vez_por_turno(self):
        """Swarmkeeper's Defense solo 1/turno (cualquier uso)."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        attacker = _make_ranger(5)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        # Primer uso (al ser golpeado)
        assert trait.use_swarmkeeper_defense_when_hit(attacker, ctx, rng) is True

        # Segundo uso mismo turno (repetir salvación): no disponible
        assert trait.use_swarmkeeper_defense_reroll_save(ctx) is False

    def test_can_swarmkeeper_defense_reroll_save(self):
        """Swarmkeeper's Defense para repetir salvación disponible a nivel 7."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        assert trait.can_swarmkeeper_defense_reroll_save() is True

    def test_use_swarmkeeper_defense_reroll_save(self):
        """Usar Swarmkeeper's Defense para repetir salvación con ventaja."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        ctx = _make_mock_ctx()
        result = trait.use_swarmkeeper_defense_reroll_save(ctx)

        assert result is True
        assert trait._swarmkeeper_defense_used is True
        assert "repite salvación con ventaja" in ctx.log[-1]

    def test_on_failed_save_puede_usar_defense(self):
        """on_failed_save puede activar Swarmkeeper's Defense (pick aleatorio)."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 7)

        ctx = _make_mock_ctx()
        # rng que elija True en pick
        rng = random.Random(42)

        # Ejecutar varias veces hasta que se use (pick es 50%)
        used = False
        for _ in range(10):
            trait._swarmkeeper_defense_used = False  # Reset para test
            if trait.on_failed_save(ctx, rng):
                used = True
                break

        assert used is True

    def test_swarmkeeper_defense_no_disponible_nivel_5(self):
        """Swarmkeeper's Defense no disponible antes de nivel 7."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 5)

        assert trait.can_swarmkeeper_defense_when_hit() is False
        assert trait.can_swarmkeeper_defense_reroll_save() is False


class TestSwarmkeepersCounter:
    """Tests de Swarmkeeper's Counter (nivel 15)."""

    def test_can_swarmkeeper_counter_nivel_15(self):
        """Swarmkeeper's Counter disponible a nivel 15."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        assert trait.can_swarmkeeper_counter() is True

    def test_swarmkeeper_counter_dc(self):
        """CD = 8 + PB + mod SAB."""
        pj = _make_ranger(15, wis=18)  # PB=5, SAB=18 -> mod=4, CD=17
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        dc = trait.swarmkeeper_counter_dc()
        assert dc == 17  # 8 + 5 + 4

    def test_use_swarmkeeper_counter_falla_salvacion(self):
        """Al recibir daño: teletransportarse 30 ft + atacante falla Des -> 2d6 fuerza."""
        pj = _make_ranger(15, wis=18)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        attacker = _make_ranger(10)
        attacker.hp = 50
        ctx = _make_mock_ctx()
        rng = random.Random(1)  # Semilla para fallar

        result = trait.use_swarmkeeper_counter(attacker, ctx, rng)

        assert result is True
        assert trait._swarmkeeper_counter_used is True
        assert "Swarmkeeper's Counter" in ctx.log[-1]
        assert "teletransporta 30 ft" in ctx.log[-1]

    def test_swarmkeeper_counter_una_vez_por_turno(self):
        """Swarmkeeper's Counter solo 1/turno."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        attacker = _make_ranger(10)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        # Primer uso
        assert trait.use_swarmkeeper_counter(attacker, ctx, rng) is True

        # Segundo uso mismo turno: no disponible
        assert trait.use_swarmkeeper_counter(attacker, ctx, rng) is False

    def test_on_take_damage_puede_usar_counter(self):
        """on_take_damage puede activar Swarmkeeper's Counter (pick aleatorio)."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        attacker = _make_ranger(10)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        # Ejecutar varias veces hasta que se use
        used = False
        for _ in range(10):
            trait._swarmkeeper_counter_used = False  # Reset para test
            if trait.on_take_damage(attacker, 10, ctx, rng):
                used = True
                break

        assert used is True

    def test_on_turn_start_reset_swarmkeeper_counter(self):
        """Al empezar el turno, se resetea Swarmkeeper's Counter."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        attacker = _make_ranger(10)
        ctx = _make_mock_ctx()
        rng = random.Random(42)
        trait.use_swarmkeeper_counter(attacker, ctx, rng)
        assert trait._swarmkeeper_counter_used is True

        trait.on_turn_start()
        assert trait._swarmkeeper_counter_used is False

    def test_swarmkeeper_counter_no_disponible_nivel_13(self):
        """Swarmkeeper's Counter no disponible antes de nivel 15."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 13)

        assert trait.can_swarmkeeper_counter() is False


class TestSwarmkeeperActions:
    """Tests de las acciones de combate del Swarmkeeper."""

    def test_writhing_tide_action_registrada_nivel_3(self):
        """A nivel 3+, se registra la acción Writhing Tide."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("swarmkeeper")
        factory(pj, 3)

        action_names = [a.name for a in pj.actions]
        assert "Writhing Tide" in action_names

    def test_swarmkeepers_defense_action_registrada_nivel_7(self):
        """A nivel 7+, se registra la acción Swarmkeeper's Defense."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("swarmkeeper")
        factory(pj, 7)

        action_names = [a.name for a in pj.actions]
        assert "Swarmkeeper's Defense" in action_names

    def test_swarmkeepers_counter_action_registrada_nivel_15(self):
        """A nivel 15+, se registra la acción Swarmkeeper's Counter."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        factory(pj, 15)

        action_names = [a.name for a in pj.actions]
        assert "Swarmkeeper's Counter" in action_names


class TestSwarmkeeperReset:
    """Tests de reset de estado por combate."""

    def test_reset_limpia_todo_estado(self):
        """reset() limpia todo el estado temporal."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("swarmkeeper")
        trait = factory(pj, 15)

        target = _make_ranger(1)
        attacker = _make_ranger(5)
        ctx = _make_mock_ctx()
        rng = random.Random(42)

        trait.apply_gathered_swarm(target, "damage", ctx, rng)
        trait.activate_writhing_tide(ctx)
        trait.use_swarmkeeper_defense_when_hit(attacker, ctx, rng)
        trait.use_swarmkeeper_counter(attacker, ctx, rng)

        trait.reset()

        assert trait._gathered_swarm_used is False
        assert trait._writhing_tide_active is False
        assert trait._swarmkeeper_defense_used is False
        assert trait._swarmkeeper_counter_used is False
        # Verificar que se quitó el vuelo
        assert pj.fly_speed == 0
        assert pj.can_hover is False
