"""Tests de cifras del Fey Wanderer (Tasha's Cauldron of Everything / PHB 2024).

Valida:
- Conjuros extra (Fey Wanderer Magic)
- Dreadful Strikes (daño psíquico 1/turno)
- Otherworldly Glamour (mod SAB a Carisma)
- Beguiling Twist (nivel 7: ventaja vs encantado/asustado, reacción)
- Fey Reinforcements (nivel 11: invocar espíritu feérico)
- Misty Wanderer (nivel 15: misty step bonus action, usos = mod SAB)
"""

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass
from dnd_sim.rules.conditions import Condition


def _make_ranger(level: int, wis: int = 16, cha: int = 10) -> PlayerCharacter:
    """Crea un Ranger base para testing."""
    return PlayerCharacter(
        name=f"Ranger {level}",
        max_hp=10 + level * 5,
        ac=14,
        level=level,
        abilities=Abilities(str=12, dex=14, con=13, int=10, wis=wis, cha=cha),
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


class TestFeyWandererCore:
    """Tests básicos del Fey Wanderer."""

    def test_subclase_registrada(self):
        """La subclase fey_wanderer está registrada."""
        factory = get_ranger_subclass("fey_wanderer")
        assert factory is not None, "Subclase fey_wanderer no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo FeyWandererFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Fey Wanderer"
        assert trait.level == 5
        assert trait.owner is pj

    def test_conjuros_extra_nivel_3(self):
        """Nivel 3: tiene charm_person y detect_magic."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 3)

        spells = trait.get_extra_spells()
        assert "charm_person" in spells
        assert "detect_magic" in spells
        assert len(spells) == 2

    def test_conjuros_extra_nivel_5(self):
        """Nivel 5: añade misty_step y calm_emotions."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        spells = trait.get_extra_spells()
        assert "charm_person" in spells
        assert "detect_magic" in spells
        assert "misty_step" in spells
        assert "calm_emotions" in spells
        assert len(spells) == 4

    def test_conjuros_extra_nivel_9(self):
        """Nivel 9: añade dispel_magic y plant_growth."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 9)

        spells = trait.get_extra_spells()
        assert "dispel_magic" in spells
        assert "plant_growth" in spells
        assert len(spells) == 6

    def test_conjuros_extra_nivel_13(self):
        """Nivel 13: añade dimension_door y greater_invisibility."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 13)

        spells = trait.get_extra_spells()
        assert "dimension_door" in spells
        assert "greater_invisibility" in spells
        assert len(spells) == 8

    def test_conjuros_extra_nivel_17(self):
        """Nivel 17: añade modify_memory y mislead."""
        pj = _make_ranger(17)
        apply_ranger(pj, level=17)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 17)

        spells = trait.get_extra_spells()
        assert "modify_memory" in spells
        assert "mislead" in spells
        assert len(spells) == 10


class TestDreadfulStrikes:
    """Tests de Dreadful Strikes (nivel 3+)."""

    def test_dreadful_strikes_damage_nivel_3_10(self):
        """Nivel 3-10: 1d4 psíquico."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        assert trait.dreadful_strikes_damage() == "1d4"

    def test_dreadful_strikes_damage_nivel_11_mas(self):
        """Nivel 11+: 1d6 psíquico."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 11)

        assert trait.dreadful_strikes_damage() == "1d6"

    def test_dreadful_strikes_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        # Primera vez: puede
        assert trait.can_dreadful_strikes() is True

        # Simular uso
        trait._dreadful_strikes_used = True
        assert trait.can_dreadful_strikes() is False

    def test_on_weapon_hit_aplica_dano(self):
        """on_weapon_hit aplica daño psíquico al objetivo."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        # Crear objetivo
        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )

        ctx = _make_mock_ctx()

        # Llamar hook
        trait.on_weapon_hit(target, ctx=ctx)

        # Verificar que se marcó como usado
        assert trait._dreadful_strikes_used is True


class TestOtherworldlyGlamour:
    """Tests de Otherworldly Glamour (nivel 3+)."""

    def test_otherworldly_glamour_bonus_igual_a_mod_sab(self):
        """El bonificador es igual al modificador de Sabiduría."""
        pj = _make_ranger(5, wis=16)  # mod SAB = +3
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        assert trait.otherworldly_glamour_bonus() == 3

    def test_otherworldly_glamour_con_sab_bajo(self):
        """Con SAB 8 (mod -1), bonificador es -1."""
        pj = _make_ranger(5, wis=8)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 5)

        assert trait.otherworldly_glamour_bonus() == -1

    def test_otherworldly_glamour_solo_nivel_3_mas(self):
        """Solo funciona a partir de nivel 3 (la subclase no se aplica en nivel < 3)."""
        # La factory clampa el nivel a mínimo 3, así que probar nivel 2 no es realista.
        # Verificamos que el rasgo tiene level >= 3 y que el bonificador funciona.
        pj = _make_ranger(3, wis=16)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 3)

        # En nivel 3, el bonificador es el mod SAB
        assert trait.otherworldly_glamour_bonus() == 3
        assert trait.level >= 3


class TestBeguilingTwist:
    """Tests de Beguiling Twist (nivel 7+)."""

    def test_beguiling_twist_nivel_7(self):
        """Nivel 7: tiene Beguiling Twist."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 7)

        assert trait.has_beguiling_twist() is True
        assert trait.beguiling_twist_advantage() is True

    def test_beguiling_twist_nivel_6_no(self):
        """Nivel 6: no tiene Beguiling Twist."""
        pj = _make_ranger(6)
        apply_ranger(pj, level=6)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 6)

        assert trait.has_beguiling_twist() is False
        assert trait.beguiling_twist_advantage() is False

    def test_beguiling_twist_reaction_una_vez_por_ronda(self):
        """La reacción solo se puede usar una vez por ronda."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 7)

        target = PlayerCharacter(
            name="Target",
            max_hp=20,
            ac=12,
            level=1,
            abilities=Abilities(10, 10, 10, 10, 10, 10),
            attacks=[],
        )

        class MockCtx:
            def __init__(self):
                self.log = []

        ctx = MockCtx()

        # Primera vez: puede
        assert trait.can_beguiling_twist_reaction(target, ctx) is True

        # Marcar como usado
        trait._beguiling_twist_used = True
        assert trait.can_beguiling_twist_reaction(target, ctx) is False

    def test_on_turn_start_recupera_reaccion(self):
        """Al empezar el turno, recupera la reacción de Beguiling Twist y Dreadful Strikes."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 7)

        trait._beguiling_twist_used = True
        trait._dreadful_strikes_used = True

        trait.on_turn_start()

        assert trait._beguiling_twist_used is False
        assert trait._dreadful_strikes_used is False


class TestFeyReinforcements:
    """Tests de Fey Reinforcements (nivel 11+)."""

    def test_fey_reinforcements_nivel_11(self):
        """Nivel 11: puede invocar espíritu feérico."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 11)

        assert trait.can_fey_reinforcements() is True

    def test_fey_reinforcements_nivel_10_no(self):
        """Nivel 10: no puede invocar espíritu feérico."""
        pj = _make_ranger(10)
        apply_ranger(pj, level=10)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 10)

        assert trait.can_fey_reinforcements() is False

    def test_summon_fey_spirit_gratis_crea_combatant(self):
        """Invocación gratuita crea un Combatant con stats correctos."""
        pj = _make_ranger(11, wis=16)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 11)

        class MockCtx:
            def __init__(self):
                self.log = []

        ctx = MockCtx()

        result = trait.summon_fey_spirit(ctx, free=True)
        assert result is True
        assert trait._fey_spirit is not None
        assert trait._fey_spirit.alive

        spirit = trait._fey_spirit
        # PG: 5 × nivel = 55
        assert spirit.max_hp == 55
        assert spirit.hp == 55
        # CA: 14 + PB (nivel 11 = +4) = 18
        assert spirit.ac == 18
        # Tipo fey
        assert spirit.creature_type == "fey"
        # Tamaño medium
        assert spirit.size == "medium"
        # Velocidad 30, volar 30
        assert spirit.speed == 30
        assert spirit.fly_speed == 30
        # Inmunidades
        assert Condition.CHARMED in spirit.condition_immunities
        assert Condition.FRIGHTENED in spirit.condition_immunities
        # Ataque Fey Touch
        assert len(spirit.attacks) == 1
        assert spirit.attacks[0].name == "Fey Touch"
        # Bono de ataque = 3 + PB = 7
        assert spirit.attacks[0].attack_bonus == 7

    def test_summon_fey_spirit_una_vez_gratis(self):
        """Solo una invocación gratuita por descanso largo."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 11)

        class MockCtx:
            def __init__(self):
                self.log = []

        ctx = MockCtx()

        # Primera invocación gratis: éxito
        assert trait.summon_fey_spirit(ctx, free=True) is True
        # Segunda invocación gratis: fallo
        assert trait.summon_fey_spirit(ctx, free=True) is False

    def test_command_fey_spirit_bonus_action(self):
        """Command Fey Spirit usa bonus action para ordenar al espíritu."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 11)

        ctx = _make_mock_ctx()

        # Invocar espíritu
        trait.summon_fey_spirit(ctx, free=True)
        assert trait._fey_spirit is not None

        # Ordenar espíritu
        result = trait.command_fey_spirit(ctx)
        assert result is True

    def test_on_creature_death_ranger_muerto_espíritu_desaparece(self):
        """Si el Ranger muere, el espíritu desaparece."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 11)

        class MockCtx:
            def __init__(self):
                self.log = []

        ctx = MockCtx()

        trait.summon_fey_spirit(ctx, free=True)
        assert trait._fey_spirit is not None

        # Ranger muere
        trait.on_creature_death(pj, ctx=ctx)

        assert trait._fey_spirit is None or not trait._fey_spirit.alive


class TestMistyWanderer:
    """Tests de Misty Wanderer (nivel 15+)."""

    def test_misty_wanderer_nivel_15(self):
        """Nivel 15: puede usar Misty Wanderer."""
        pj = _make_ranger(15, wis=16)  # mod SAB = +3
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 15)

        assert trait.misty_wanderer_max_uses() == 3
        assert trait.can_misty_wanderer() is True

    def test_misty_wanderer_usos_igual_mod_sab_min_1(self):
        """Usos = mod SAB (mínimo 1)."""
        # SAB 8 (mod -1) -> mínimo 1
        pj = _make_ranger(15, wis=8)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 15)

        assert trait.misty_wanderer_max_uses() == 1

        # SAB 14 (mod +2) -> 2 usos
        pj2 = _make_ranger(15, wis=14)
        apply_ranger(pj2, level=15)
        factory2 = get_ranger_subclass("fey_wanderer")
        trait2 = factory2(pj2, 15)

        assert trait2.misty_wanderer_max_uses() == 2

    def test_misty_wanderer_nivel_14_no(self):
        """Nivel 14: no tiene Misty Wanderer."""
        pj = _make_ranger(14, wis=16)
        apply_ranger(pj, level=14)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 14)

        assert trait.misty_wanderer_max_uses() == 0
        assert trait.can_misty_wanderer() is False

    def test_use_misty_wanderer_gasta_uso(self):
        """use_misty_wanderer gasta un uso."""
        pj = _make_ranger(15, wis=16)  # 3 usos
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("fey_wanderer")
        trait = factory(pj, 15)

        class MockCtx:
            def __init__(self):
                self.log = []

        ctx = MockCtx()

        # Primer uso
        assert trait.use_misty_wanderer(ctx) is True
        assert trait._misty_wanderer_used == 1

        # Segundo uso
        assert trait.use_misty_wanderer(ctx) is True
        assert trait._misty_wanderer_used == 2

        # Tercer uso
        assert trait.use_misty_wanderer(ctx) is True
        assert trait._misty_wanderer_used == 3

        # Cuarto uso: falla
        assert trait.use_misty_wanderer(ctx) is False
        assert trait._misty_wanderer_used == 3


class TestFeyWandererActions:
    """Tests de las acciones de combate del Fey Wanderer."""

    def test_command_fey_spirit_action_registrada_nivel_11(self):
        """A nivel 11+, se registra la acción Command Fey Spirit."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        factory(pj, 11)

        action_names = [a.name for a in pj.actions]
        assert "Command Fey Spirit" in action_names

    def test_fey_reinforcements_action_registrada_nivel_11(self):
        """A nivel 11+, se registra la acción Fey Reinforcements."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("fey_wanderer")
        factory(pj, 11)

        action_names = [a.name for a in pj.actions]
        assert "Fey Reinforcements" in action_names

    def test_misty_wanderer_action_registrada_nivel_15(self):
        """A nivel 15+, se registra la acción Misty Wanderer."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("fey_wanderer")
        factory(pj, 15)

        action_names = [a.name for a in pj.actions]
        assert "Misty Wanderer" in action_names

    def test_acciones_no_registradas_en_niveles_bajos(self):
        """En niveles bajos, las acciones no se registran."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("fey_wanderer")
        factory(pj, 5)

        action_names = [a.name for a in pj.actions]
        assert "Command Fey Spirit" not in action_names
        assert "Fey Reinforcements" not in action_names
        assert "Misty Wanderer" not in action_names
