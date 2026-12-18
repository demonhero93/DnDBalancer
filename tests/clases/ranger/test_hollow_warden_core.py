"""Tests de cifras del Hollow Warden (Homebrew – Ravenloft/Horror Theme).

Valida:
- Conjuros extra (Hollow Magic)
- Warden's Gaze (ventaja Percepción/Investigación, detecta invisibles 30 ft)
- Spectral Armor (CA 13+DES, resistencia necrótica, opcional fuerza)
- Echoes of the Void (nivel 7: +1d6 necrótico, teletransporte 15 ft 1/turno)
- Hollow Stride (nivel 11: fase, no OA, 2d6 fuerza a atravesados 1/turno)  # noqa: E501
- Void Warden (nivel 15: aura 10 ft, enemigos desventaja salvaciones, aliados ventaja vs
miedo/encanto)
- Reset de estado por combate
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


class TestHollowWardenRegistration:
    """Tests de registro de la subclase."""

    def test_subclase_registrada(self):
        """La subclase hollow_warden está registrada."""
        factory = get_ranger_subclass("hollow_warden")
        assert factory is not None, "Subclase hollow_warden no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo HollowWardenFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Hollow Warden"
        assert trait.level == 5
        assert trait.owner is pj


class TestHollowMagic:
    """Tests de Hollow Magic (nivel 3+)."""

    def test_conjuros_extra_nivel_3(self):
        """Nivel 3: tiene detect_evil_and_good y protection_from_evil_and_good."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 3)

        spells = trait.get_extra_spells()
        assert "detect_evil_and_good" in spells
        assert "protection_from_evil_and_good" in spells
        assert len(spells) == 2

    def test_conjuros_extra_nivel_5(self):
        """Nivel 5: añade see_invisibility y silence."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        spells = trait.get_extra_spells()
        assert "detect_evil_and_good" in spells
        assert "protection_from_evil_and_good" in spells
        assert "see_invisibility" in spells
        assert "silence" in spells
        assert len(spells) == 4

    def test_conjuros_extra_nivel_9(self):
        """Nivel 9: añade speak_with_dead y vampiric_touch."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 9)

        spells = trait.get_extra_spells()
        assert "speak_with_dead" in spells
        assert "vampiric_touch" in spells
        assert len(spells) == 6

    def test_conjuros_extra_nivel_13(self):
        """Nivel 13: añade death_ward y dimension_door."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 13)

        spells = trait.get_extra_spells()
        assert "death_ward" in spells
        assert "dimension_door" in spells
        assert len(spells) == 8

    def test_conjuros_extra_nivel_17(self):
        """Nivel 17: añade circle_of_power y scrying."""
        pj = _make_ranger(17)
        apply_ranger(pj, level=17)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 17)

        spells = trait.get_extra_spells()
        assert "circle_of_power" in spells
        assert "scrying" in spells
        assert len(spells) == 10


class TestWardensGaze:
    """Tests de Warden's Gaze (nivel 3+)."""

    def test_wardens_gaze_bonus_pb(self):
        """Bonificador a Percepción/Investigación = bono de competencia."""
        for level, expected_pb in [(3, 2), (5, 3), (9, 4), (13, 5), (17, 6)]:
            pj = _make_ranger(level)
            apply_ranger(pj, level=level)
            factory = get_ranger_subclass("hollow_warden")
            trait = factory(pj, level)

            assert trait.wardens_gaze_perception_bonus() == expected_pb, f"Nivel {level}"

    def test_wardens_gaze_detect_invisible_30ft(self):
        """Detecta invisibles/etéreas a 30 ft."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        assert trait.wardens_gaze_detect_invisible_range() == 30

    def test_wardens_gaze_nivel_2_no(self):
        """Nivel 2: no tiene Warden's Gaze (la subclase se clampa a 3)."""
        pj = _make_ranger(2)
        apply_ranger(pj, level=2)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 2)

        assert trait.level == 3
        assert trait.wardens_gaze_perception_bonus() == 2
        assert trait.wardens_gaze_detect_invisible_range() == 30


class TestSpectralArmor:
    """Tests de Spectral Armor (nivel 3+)."""

    def test_spectral_armor_ac_base(self):
        """CA base 13 + DES (sin armadura pesada)."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        assert trait.spectral_armor_ac() == 13

    def test_spectral_armor_activate_deactivate(self):
        """Activar/desactivar Spectral Armor."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        assert trait.spectral_armor_active() is False

        trait.activate_spectral_armor()
        assert trait.spectral_armor_active() is True

        trait.deactivate_spectral_armor()
        assert trait.spectral_armor_active() is False

    def test_spectral_armor_resistencia_necrotica(self):
        """Resistencia a daño necrótico cuando está activa."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        trait.activate_spectral_armor()
        res = trait.spectral_armor_resistances()
        assert DamageType.NECROTIC in res
        assert DamageType.FORCE not in res

        trait.deactivate_spectral_armor()
        assert trait.spectral_armor_resistances() == []

    def test_spectral_armor_resistencia_fuerza_con_slot(self):
        """Gastar slot nivel 1+ añade resistencia a fuerza."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 5)

        trait.activate_spectral_armor(use_force=True)
        res = trait.spectral_armor_resistances()
        assert DamageType.NECROTIC in res
        assert DamageType.FORCE in res


class TestEchoesOfTheVoid:
    """Tests de Echoes of the Void (nivel 7+)."""

    def test_echoes_nivel_7_disponible(self):
        """Nivel 7: Echoes of the Void disponible."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 7)

        assert trait.can_echoes() is True

    def test_echoes_nivel_6_no(self):
        """Nivel 6: no tiene Echoes of the Void."""
        pj = _make_ranger(6)
        apply_ranger(pj, level=6)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 6)

        assert trait.can_echoes() is False

    def test_echoes_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 7)

        # Primera vez: puede
        assert trait.can_echoes() is True

        # Simular uso vía on_attack_hit
        ctx = _make_mock_ctx()
        result = trait.on_attack_hit(ctx)
        assert result is not None
        assert result["extra_damage"] == "1d6"
        assert result["damage_type"] == DamageType.NECROTIC
        assert result["teleport_distance"] == 15
        assert trait._echoes_used is True

        # Segunda vez: no puede
        assert trait.can_echoes() is False
        result2 = trait.on_attack_hit(ctx)
        assert result2 is None

    def test_on_attack_hit_activa_echoes(self):
        """on_attack_hit activa Echoes of the Void y devuelve dict con daño/teletransporte."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 7)

        ctx = _make_mock_ctx()
        result = trait.on_attack_hit(ctx)

        assert result is not None
        assert result["extra_damage"] == "1d6"
        assert result["damage_type"] == DamageType.NECROTIC
        assert result["teleport_distance"] == 15
        assert trait._echoes_used is True
        assert "Echoes of the Void" in ctx.log[-1]

    def test_on_attack_hit_no_nivel_7(self):
        """En nivel < 7, on_attack_hit no hace nada."""
        pj = _make_ranger(6)
        apply_ranger(pj, level=6)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 6)

        ctx = _make_mock_ctx()
        result = trait.on_attack_hit(ctx)

        assert result is None
        assert trait._echoes_used is False

    def test_on_turn_start_reset_echoes(self):
        """Al empezar el turno, se resetea Echoes of the Void."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 7)

        # Usar Echoes
        ctx = _make_mock_ctx()
        trait.on_attack_hit(ctx)
        assert trait._echoes_used is True

        # Nuevo turno
        trait.on_turn_start()
        assert trait._echoes_used is False


class TestHollowStride:
    """Tests de Hollow Stride (nivel 11+)."""

    def test_hollow_stride_nivel_11_disponible(self):
        """Nivel 11: Hollow Stride disponible."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 11)

        assert trait.hollow_stride_can_phase() is True

    def test_hollow_stride_nivel_10_no(self):
        """Nivel 10: no tiene Hollow Stride."""
        pj = _make_ranger(10)
        apply_ranger(pj, level=10)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 10)

        assert trait.hollow_stride_can_phase() is False

    def test_hollow_stride_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 11)

        # Primera vez: puede
        assert trait.hollow_stride_can_phase() is True

        # Usar
        trait.use_hollow_stride()
        assert trait._hollow_stride_used is True

        # Segunda vez: no puede
        assert trait.hollow_stride_can_phase() is False

    def test_hollow_stride_dano_fuerza(self):
        """Daño a criaturas atravesadas: 2d6 fuerza."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 11)

        assert trait.hollow_stride_damage() == "2d6"
        assert trait.hollow_stride_damage_type() == DamageType.FORCE

    def test_on_turn_start_reset_hollow_stride(self):
        """Al empezar el turno, se resetea Hollow Stride."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 11)

        # Usar Hollow Stride
        trait.use_hollow_stride()
        assert trait._hollow_stride_used is True

        # Nuevo turno
        trait.on_turn_start()
        assert trait._hollow_stride_used is False


class TestVoidWarden:
    """Tests de Void Warden (nivel 15+)."""

    def test_void_warden_nivel_15_disponible(self):
        """Nivel 15: Void Warden disponible."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 15)

        assert trait.void_warden_aura_radius() == 10

    def test_void_warden_nivel_14_no(self):
        """Nivel 14: no tiene Void Warden."""
        pj = _make_ranger(14)
        apply_ranger(pj, level=14)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 14)

        assert trait.void_warden_aura_radius() == 0

    def test_void_warden_activate_deactivate(self):
        """Activar/desactivar aura Void Warden."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 15)

        assert trait.void_warden_active() is False

        trait.activate_void_warden()
        assert trait.void_warden_active() is True

        trait.deactivate_void_warden()
        assert trait.void_warden_active() is False

    def test_void_warden_enemigos_desventaja_salvaciones(self):
        """Enemigos en aura tienen desventaja en tiradas de salvación."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 15)

        assert trait.void_warden_enemy_save_disadvantage() is False

        trait.activate_void_warden()
        assert trait.void_warden_enemy_save_disadvantage() is True

    def test_void_warden_aliados_ventaja_miedo_encanto(self):
        """Aliados en aura tienen ventaja vs miedo/encanto."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 15)

        assert trait.void_warden_ally_advantage_fear_charm() is False

        trait.activate_void_warden()
        assert trait.void_warden_ally_advantage_fear_charm() is True


class TestHollowWardenReset:
    """Tests de reset de estado por combate."""

    def test_reset_limpia_todo_estado(self):
        """reset() limpia todo el estado temporal."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 15)

        # Marcar todo
        trait._spectral_armor_active = True
        trait._spectral_armor_force = True
        trait._echoes_used = True
        trait._hollow_stride_used = True
        trait._void_warden_active = True

        trait.reset()

        assert trait._spectral_armor_active is False
        assert trait._spectral_armor_force is False
        assert trait._echoes_used is False
        assert trait._hollow_stride_used is False
        assert trait._void_warden_active is False

    def test_on_turn_start_reset_flags_turno(self):
        """on_turn_start resetea flags de uso único por turno (no Spectral Armor ni Void Warden)."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("hollow_warden")
        trait = factory(pj, 15)

        # Activar cosas persistentes
        trait._spectral_armor_active = True
        trait._void_warden_active = True
        # Marcar cosas de turno
        trait._echoes_used = True
        trait._hollow_stride_used = True

        trait.on_turn_start()

        # Persistentes se mantienen
        assert trait._spectral_armor_active is True
        assert trait._void_warden_active is True
        # De turno se resetean
        assert trait._echoes_used is False
        assert trait._hollow_stride_used is False


class TestHollowWardenIntegration:
    """Tests de integración con apply_ranger."""

    def test_apply_ranger_con_subclase_hollow_warden(self):
        """apply_ranger con subclass='hollow_warden' funciona."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5, subclass="hollow_warden")

        # Verificar que se creó el rasgo
        hollow_traits = [t for t in pj.traits if t.name == "Hollow Warden"]
        assert len(hollow_traits) == 1
        trait = hollow_traits[0]
        assert trait.level == 5

    def test_apply_ranger_sin_subclase_no_crea_hollow_warden(self):
        """apply_ranger sin subclase no crea Hollow Warden."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)  # Sin subclass

        hollow_traits = [t for t in pj.traits if t.name == "Hollow Warden"]
        assert len(hollow_traits) == 0
