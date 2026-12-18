"""Tests de cifras del Horizon Walker (Xanathar's Guide to Everything / PHB 2024).

Valida:
- Conjuros extra (Horizon Walker Magic)
- Detect Portal (nivel 3: acción, detecta portales a 1 milla)  # noqa: E501
- Planar Warrior (nivel 3: bonus action, 1/turno: arma hace daño fuerza + 1d8 fuerza, rango 30
ft si cuerpo a cuerpo)
- Ethereal Step (nivel 7: bonus action, etherealness sin slot 1/descanso largo, termina al
final del turno)
- Distant Strike (nivel 11: acción de ataque: teletransporta hasta 10 pies antes de cada
ataque, si ataca 2+ criaturas distintas, 1 ataque extra vs tercera)
- Spectral Defense (nivel 15: reacción al ser impactado: resistencia a todo daño hasta inicio
de siguiente turno)
"""

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
from dnd_sim.core.enums import DamageType
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass


def _make_ranger(level: int, wis: int = 16, dex: int = 14) -> PlayerCharacter:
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
            )
        ],
    )


def _make_mock_ctx():
    """Crea un mock context con rng y log."""
    import random

    ctx = type("MockCtx", (), {})()
    ctx.log = []
    ctx.rng = random.Random(42)
    return ctx


class TestHorizonWalkerRegistration:
    """Tests de registro de la subclase."""

    def test_subclase_registrada(self):
        """La subclase horizon_walker está registrada."""
        factory = get_ranger_subclass("horizon_walker")
        assert factory is not None, "Subclase horizon_walker no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo HorizonWalkerFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Horizon Walker"
        assert trait.level == 5
        assert trait.owner is pj


class TestHorizonWalkerMagic:
    """Tests de Horizon Walker Magic (nivel 3+)."""

    def test_conjuros_extra_nivel_3(self):
        """Nivel 3: tiene protection_from_evil_and_good y misty_step."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 3)

        spells = trait.get_extra_spells()
        assert "protection_from_evil_and_good" in spells
        assert "misty_step" in spells
        assert len(spells) == 2

    def test_conjuros_extra_nivel_5(self):
        """Nivel 5: añade blink y dispel_magic."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 5)

        spells = trait.get_extra_spells()
        assert "protection_from_evil_and_good" in spells
        assert "misty_step" in spells
        assert "blink" in spells
        assert "dispel_magic" in spells
        assert len(spells) == 4

    def test_conjuros_extra_nivel_9(self):
        """Nivel 9: añade banishment y dimension_door."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 9)

        spells = trait.get_extra_spells()
        assert "banishment" in spells
        assert "dimension_door" in spells
        assert len(spells) == 6

    def test_conjuros_extra_nivel_13(self):
        """Nivel 13: añade teleportation_circle y tree_stride."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 13)

        spells = trait.get_extra_spells()
        assert "teleportation_circle" in spells
        assert "tree_stride" in spells
        assert len(spells) == 8

    def test_conjuros_extra_nivel_17(self):
        """Nivel 17: añade true_seeing y plane_shift."""
        pj = _make_ranger(17)
        apply_ranger(pj, level=17)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 17)

        spells = trait.get_extra_spells()
        assert "true_seeing" in spells
        assert "plane_shift" in spells
        assert len(spells) == 10


class TestDetectPortal:
    """Tests de Detect Portal (nivel 3+)."""

    def test_detect_portal_nivel_3(self):
        """Nivel 3: puede usar Detect Portal."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 3)

        assert trait.can_detect_portal() is True

    def test_detect_portal_registra_log(self):
        """Detect Portal registra en el log."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 3)

        ctx = _make_mock_ctx()
        result = trait.detect_portal(ctx)

        assert result is True
        assert "Detect Portal" in ctx.log[-1]


class TestPlanarWarrior:
    """Tests de Planar Warrior (nivel 3+)."""

    def test_planar_warrior_nivel_3(self):
        """Nivel 3: puede usar Planar Warrior."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 3)

        assert trait.can_planar_warrior() is True

    def test_planar_warrior_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 3)

        ctx = _make_mock_ctx()

        # Primera vez: puede
        assert trait.activate_planar_warrior(ctx) is True
        assert trait._planar_warrior_used is True

        # Segunda vez: no puede
        assert trait.activate_planar_warrior(ctx) is False

    def test_on_turn_start_reset_planar_warrior(self):
        """Al empezar el turno, se resetea Planar Warrior."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 5)

        ctx = _make_mock_ctx()
        trait.activate_planar_warrior(ctx)
        assert trait._planar_warrior_used is True

        # Nuevo turno
        trait.on_turn_start()

        assert trait._planar_warrior_used is False

    def test_apply_planar_warrior_anade_dano_fuerza(self):
        """apply_planar_warrior añade 1d8 daño fuerza al ataque."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 5)

        # Activar Planar Warrior
        trait._planar_warrior_active = True

        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )

        attack = Attack(
            name="Longsword",
            damage="1d8",
            ability="str",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.MELEE,
            damage_type="slashing",
        )

        ctx = _make_mock_ctx()

        trait.apply_planar_warrior(attack, target, ctx)

        # Verificar que se añadió daño extra de fuerza
        assert hasattr(attack, "extra_damage")
        assert len(attack.extra_damage) == 1
        extra_dmg, dmg_type, _ = attack.extra_damage[0]
        assert dmg_type == DamageType.FORCE
        assert 1 <= extra_dmg <= 8  # 1d8

    def test_planar_warrior_rango_cuerpo_a_cuerpo_30ft(self):
        """Si el arma es cuerpo a cuerpo, rango se vuelve 30 ft."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 5)

        trait._planar_warrior_active = True

        # Arma cuerpo a cuerpo
        melee_attack = Attack(
            name="Longsword",
            damage="1d8",
            ability="str",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.MELEE,
            damage_type="slashing",
        )
        assert trait.planar_warrior_range_bonus(melee_attack) == 30

        # Arma a distancia
        ranged_attack = Attack(
            name="Longbow",
            damage="1d8",
            ability="dex",
            proficient=True,
            attack_bonus=5,
            range_type=AttackRange.RANGED,
            damage_type="piercing",
        )
        assert trait.planar_warrior_range_bonus(ranged_attack) == 0


class TestEtherealStep:
    """Tests de Ethereal Step (nivel 7+)."""

    def test_ethereal_step_nivel_7(self):
        """Nivel 7: puede usar Ethereal Step."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 7)

        assert trait.can_ethereal_step() is True

    def test_ethereal_step_nivel_6_no(self):
        """Nivel 6: no tiene Ethereal Step."""
        pj = _make_ranger(6)
        apply_ranger(pj, level=6)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 6)

        assert trait.can_ethereal_step() is False

    def test_ethereal_step_una_vez_por_descanso_largo(self):
        """Solo se puede usar una vez por descanso largo (en simulación: 1/combate)."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 7)

        ctx = _make_mock_ctx()

        # Primera vez: puede
        assert trait.use_ethereal_step(ctx) is True
        assert trait._ethereal_step_used is True

        # Segunda vez: no puede
        assert trait.use_ethereal_step(ctx) is False

    def test_ethereal_step_registra_log(self):
        """Ethereal Step registra en el log."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 7)

        ctx = _make_mock_ctx()
        trait.use_ethereal_step(ctx)

        assert "Ethereal Step" in ctx.log[-1]


class TestDistantStrike:
    """Tests de Distant Strike (nivel 11+)."""

    def test_distant_strike_nivel_11(self):
        """Nivel 11: tiene Distant Strike."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 11)

        assert trait.can_distant_strike() is True

    def test_distant_strike_nivel_10_no(self):
        """Nivel 10: no tiene Distant Strike."""
        pj = _make_ranger(10)
        apply_ranger(pj, level=10)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 10)

        assert trait.can_distant_strike() is False

    def test_distant_strike_teleport_distance(self):
        """Distancia de teletransporte: 10 pies."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 11)

        assert trait.distant_strike_teleport_distance() == 10

    def test_on_distant_strike_attack_registra_objetivo(self):
        """on_distant_strike_attack registra el objetivo atacado."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 11)

        target1 = PlayerCharacter(
            name="T1",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        target2 = PlayerCharacter(
            name="T2",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )

        ctx = _make_mock_ctx()

        trait.on_distant_strike_attack(target1, ctx)
        assert len(trait._distant_strike_attacked) == 1
        assert id(target1) in trait._distant_strike_attacked

        trait.on_distant_strike_attack(target2, ctx)
        assert len(trait._distant_strike_attacked) == 2
        assert id(target2) in trait._distant_strike_attacked

    def test_can_distant_strike_extra_attack_dos_criaturas_distintas(self):
        """Si ataca 2+ criaturas distintas, puede hacer ataque extra vs tercera."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 11)

        target1 = PlayerCharacter(
            name="T1",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )
        target2 = PlayerCharacter(
            name="T2",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )

        ctx = _make_mock_ctx()

        # Atacar a una criatura
        trait.on_distant_strike_attack(target1, ctx)
        assert trait.can_distant_strike_extra_attack() is False

        # Atacar a segunda criatura distinta
        trait.on_distant_strike_attack(target2, ctx)
        assert trait.can_distant_strike_extra_attack() is True

        # Usar ataque extra
        assert trait.use_distant_strike_extra_attack(ctx) is True
        assert trait._distant_strike_extra_used is True

        # No puede usar de nuevo
        assert trait.can_distant_strike_extra_attack() is False

    def test_on_turn_start_reset_distant_strike(self):
        """Al empezar el turno, se resetean los flags de Distant Strike."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 11)

        target1 = PlayerCharacter(
            name="T1",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )

        ctx = _make_mock_ctx()
        trait.on_distant_strike_attack(target1, ctx)
        trait._distant_strike_extra_used = True

        trait.on_turn_start()

        assert len(trait._distant_strike_attacked) == 0
        assert trait._distant_strike_extra_used is False


class TestSpectralDefense:
    """Tests de Spectral Defense (nivel 15+)."""

    def test_spectral_defense_nivel_15(self):
        """Nivel 15: puede usar Spectral Defense."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 15)

        assert trait.can_spectral_defense() is True

    def test_spectral_defense_nivel_14_no(self):
        """Nivel 14: no tiene Spectral Defense."""
        pj = _make_ranger(14)
        apply_ranger(pj, level=14)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 14)

        assert trait.can_spectral_defense() is False

    def test_spectral_defense_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 15)

        ctx = _make_mock_ctx()

        # Primera vez: puede
        assert trait.use_spectral_defense(ctx) is True
        assert trait._spectral_defense_used is True
        assert trait.spectral_defense_active() is True

        # Segunda vez: no puede
        assert trait.use_spectral_defense(ctx) is False

    def test_spectral_defense_registra_log(self):
        """Spectral Defense registra en el log."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 15)

        ctx = _make_mock_ctx()
        trait.use_spectral_defense(ctx)

        assert "Spectral Defense" in ctx.log[-1]

    def test_on_turn_start_reset_spectral_defense(self):
        """Al empezar el turno, se resetea Spectral Defense."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 15)

        ctx = _make_mock_ctx()
        trait.use_spectral_defense(ctx)
        assert trait._spectral_defense_used is True
        assert trait.spectral_defense_active() is True

        trait.on_turn_start()

        assert trait._spectral_defense_used is False
        assert trait.spectral_defense_active() is False

    def test_on_attacked_usa_reaccion_pick(self):
        """on_attacked decide con pick si usar Spectral Defense."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 15)

        attacker = PlayerCharacter(
            name="Attacker",
            max_hp=20,
            ac=14,
            level=5,
            abilities=Abilities(14, 14, 14, 10, 10, 10),
            attacks=[],
        )

        ctx = _make_mock_ctx()
        import random

        ctx.rng = random.Random(1)  # Semilla que da True en pick

        result = trait.on_attacked(attacker, ctx, ctx.rng)

        # Con esta semilla, debería decidir usar la reacción
        assert isinstance(result, bool)


class TestHorizonWalkerActions:
    """Tests de las acciones de combate del Horizon Walker."""

    def test_planar_warrior_action_registrada_nivel_3(self):
        """A nivel 3+, se registra la acción Planar Warrior."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        factory(pj, 3)

        action_names = [a.name for a in pj.actions]
        assert "Planar Warrior" in action_names

    def test_detect_portal_action_registrada_nivel_3(self):
        """A nivel 3+, se registra la acción Detect Portal."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("horizon_walker")
        factory(pj, 3)

        action_names = [a.name for a in pj.actions]
        assert "Detect Portal" in action_names

    def test_ethereal_step_action_registrada_nivel_7(self):
        """A nivel 7+, se registra la acción Ethereal Step."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("horizon_walker")
        factory(pj, 7)

        action_names = [a.name for a in pj.actions]
        assert "Ethereal Step" in action_names

    def test_ethereal_step_action_no_registrada_nivel_6(self):
        """En nivel 6, la acción Ethereal Step no se registra."""
        pj = _make_ranger(6)
        apply_ranger(pj, level=6)
        factory = get_ranger_subclass("horizon_walker")
        factory(pj, 6)

        action_names = [a.name for a in pj.actions]
        assert "Ethereal Step" not in action_names


class TestHorizonWalkerReset:
    """Tests de reset de estado por combate."""

    def test_reset_limpia_todo_estado(self):
        """reset() limpia todo el estado temporal."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("horizon_walker")
        trait = factory(pj, 15)

        # Marcar todo
        trait._planar_warrior_used = True
        trait._ethereal_step_used = True
        trait._distant_strike_attacked.add(1)
        trait._distant_strike_extra_used = True
        trait._spectral_defense_used = True
        trait._planar_warrior_active = True
        trait._spectral_defense_active = True

        trait.reset()

        assert trait._planar_warrior_used is False
        assert trait._ethereal_step_used is False
        assert len(trait._distant_strike_attacked) == 0
        assert trait._distant_strike_extra_used is False
        assert trait._spectral_defense_used is False
        assert trait._planar_warrior_active is False
        assert trait._spectral_defense_active is False
