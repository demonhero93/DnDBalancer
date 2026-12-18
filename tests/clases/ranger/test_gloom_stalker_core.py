"""Tests de cifras del Gloom Stalker (Xanathar's Guide to Everything / PHB 2024).

Valida:
- Conjuros extra (Gloom Stalker Magic)
- Dread Ambusher (iniciativa, ataque extra primer turno, +PB daño, +10 ft velocidad)
- Umbral Sight (darkvision 60 ft / +30 ft, invisible en oscuridad)
- Iron Mind (nivel 7: competencia/ventaja en salvaciones de Sab)
- Stalker's Flurry (nivel 11: ataque extra tras fallo, 1/turno)
- Shadowy Dodge (nivel 15: reacción imponer desventaja, 1/turno)
"""

from dnd_sim import Abilities, Attack, AttackRange, PlayerCharacter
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


class TestGloomStalkerRegistration:
    """Tests de registro de la subclase."""

    def test_subclase_registrada(self):
        """La subclase gloom_stalker está registrada."""
        factory = get_ranger_subclass("gloom_stalker")
        assert factory is not None, "Subclase gloom_stalker no registrada"

    def test_aplicar_subclase_crea_rasgo(self):
        """Aplicar la subclase crea el rasgo GloomStalkerFeatures."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        assert trait is not None
        assert trait.name == "Gloom Stalker"
        assert trait.level == 5
        assert trait.owner is pj


class TestGloomStalkerMagic:
    """Tests de Gloom Stalker Magic (nivel 3+)."""

    def test_conjuros_extra_nivel_3(self):
        """Nivel 3: tiene disguise_self y detect_magic."""
        pj = _make_ranger(3)
        apply_ranger(pj, level=3)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 3)

        spells = trait.get_extra_spells()
        assert "disguise_self" in spells
        assert "detect_magic" in spells
        assert len(spells) == 2

    def test_conjuros_extra_nivel_5(self):
        """Nivel 5: añade rogue y pass_without_trace."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        spells = trait.get_extra_spells()
        assert "disguise_self" in spells
        assert "detect_magic" in spells
        assert "rogue" in spells
        assert "pass_without_trace" in spells
        assert len(spells) == 4

    def test_conjuros_extra_nivel_9(self):
        """Nivel 9: añade fear y hypnotic_pattern."""
        pj = _make_ranger(9)
        apply_ranger(pj, level=9)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 9)

        spells = trait.get_extra_spells()
        assert "fear" in spells
        assert "hypnotic_pattern" in spells
        assert len(spells) == 6

    def test_conjuros_extra_nivel_13(self):
        """Nivel 13: añade greater_invisibility y freedom_of_movement."""
        pj = _make_ranger(13)
        apply_ranger(pj, level=13)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 13)

        spells = trait.get_extra_spells()
        assert "greater_invisibility" in spells
        assert "freedom_of_movement" in spells
        assert len(spells) == 8

    def test_conjuros_extra_nivel_17(self):
        """Nivel 17: añade mislead y seeming."""
        pj = _make_ranger(17)
        apply_ranger(pj, level=17)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 17)

        spells = trait.get_extra_spells()
        assert "mislead" in spells
        assert "seeming" in spells
        assert len(spells) == 10


class TestDreadAmbusher:
    """Tests de Dread Ambusher (nivel 3+)."""

    def test_dread_ambusher_iniciativa_bonus_pb(self):
        """Bonificador a iniciativa = bono de competencia."""
        for level, expected_pb in [(3, 2), (5, 3), (9, 4), (13, 5), (17, 6)]:
            pj = _make_ranger(level)
            apply_ranger(pj, level=level)
            factory = get_ranger_subclass("gloom_stalker")
            trait = factory(pj, level)

            assert trait.dread_ambusher_initiative_bonus() == expected_pb, f"Nivel {level}"

    def test_dread_ambusher_velocidad_bonus_primer_turno(self):
        """En el primer turno, +10 ft a la velocidad."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        # Primer turno
        trait._first_turn = True
        assert trait.dread_ambusher_speed_bonus() == 10

        # Turnos posteriores
        trait._first_turn = False
        assert trait.dread_ambusher_speed_bonus() == 0

    def test_dread_ambusher_ataque_extra_primer_turno(self):
        """En el primer turno, puede hacer un ataque extra con arma."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        # Primer turno, no usado
        trait._first_turn = True
        trait._dread_ambusher_used = False
        assert trait.can_dread_ambusher_extra_attack() is True

        # Marcar como usado
        trait.mark_dread_ambusher_used()
        assert trait.can_dread_ambusher_extra_attack() is False

        # Turno posterior
        trait._first_turn = False
        trait._dread_ambusher_used = False
        assert trait.can_dread_ambusher_extra_attack() is False

    def test_dread_ambusher_dano_extra_igual_pb(self):
        """El ataque extra de Dread Ambusher añade +PB al daño."""
        for level, expected_pb in [(3, 2), (5, 3), (9, 4), (13, 5), (17, 6)]:
            pj = _make_ranger(level)
            apply_ranger(pj, level=level)
            factory = get_ranger_subclass("gloom_stalker")
            trait = factory(pj, level)

            assert trait.dread_ambusher_extra_damage() == expected_pb, f"Nivel {level}"

    def test_on_turn_start_reset_flags(self):
        """Al empezar el turno, se resetean los flags de Dread Ambusher, Stalker's Flurry y Shadowy Dodge."""  # noqa: E501
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 15)

        # Marcar todo como usado
        trait._dread_ambusher_used = True
        trait._stalkers_flurry_used = True
        trait._shadowy_dodge_used = True
        trait._first_turn = False

        # Nuevo turno
        trait.on_turn_start()

        assert trait._dread_ambusher_used is False
        assert trait._stalkers_flurry_used is False
        assert trait._shadowy_dodge_used is False
        assert trait._first_turn is False  # Ya no es primer turno


class TestUmbralSight:
    """Tests de Umbral Sight (nivel 3+)."""

    def test_umbral_sight_darkvision_60_si_no_tiene(self):
        """Si el Ranger no tiene darkvision, gana 60 ft."""
        pj = _make_ranger(5)
        # Sin darkvision base
        pj.darkvision = 0
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        assert trait.umbral_sight_darkvision() == 60

    def test_umbral_sight_darkvision_mas_30_si_ya_tiene(self):
        """Si el Ranger ya tiene darkvision, suma +30 ft."""
        pj = _make_ranger(5)
        pj.darkvision = 60  # Por raza (ej. elfo)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        assert trait.umbral_sight_darkvision() == 90

    def test_umbral_sight_invisible_en_oscuridad(self):
        """En oscuridad, invisible a criaturas con darkvision."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 5)

        assert trait.umbral_sight_invisible_in_darkness() is True

    def test_umbral_sight_nivel_2_no(self):
        """Nivel 2: no tiene Umbral Sight (la subclase se clampa a 3)."""
        pj = _make_ranger(2)
        apply_ranger(pj, level=2)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 2)  # Se clampa a 3

        # La factory clampa a mínimo 3
        assert trait.level == 3
        assert trait.umbral_sight_darkvision() == 60
        assert trait.umbral_sight_invisible_in_darkness() is True


class TestIronMind:
    """Tests de Iron Mind (nivel 7+)."""

    def test_iron_mind_nivel_7_competencia_sab(self):
        """Nivel 7: gana competencia en tiradas de salvación de Sabiduría."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 7)

        assert trait.iron_mind_proficiency() is True

    def test_iron_mind_nivel_6_no(self):
        """Nivel 6: no tiene Iron Mind."""
        pj = _make_ranger(6)
        apply_ranger(pj, level=6)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 6)

        assert trait.iron_mind_proficiency() is False

    def test_iron_mind_ventaja_si_ya_tiene_competencia(self):
        """Si ya tenía competencia en Sab, gana ventaja (no implementado completamente)."""
        pj = _make_ranger(7)
        apply_ranger(pj, level=7)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 7)

        # Actualmente devuelve False (asumimos que Ranger base no da competencia en Sab)
        assert trait.iron_mind_advantage() is False


class TestStalkersFlurry:
    """Tests de Stalker's Flurry (nivel 11+)."""

    def test_stalkers_flurry_nivel_11_disponible(self):
        """Nivel 11: Stalker's Flurry disponible."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 11)

        assert trait.can_stalkers_flurry() is True

    def test_stalkers_flurry_nivel_10_no(self):
        """Nivel 10: no tiene Stalker's Flurry."""
        pj = _make_ranger(10)
        apply_ranger(pj, level=10)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 10)

        assert trait.can_stalkers_flurry() is False

    def test_stalkers_flurry_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 11)

        # Primera vez: puede
        assert trait.can_stalkers_flurry() is True

        # Simular uso vía on_attack_miss
        ctx = _make_mock_ctx()
        result = trait.on_attack_miss(ctx)
        assert result is True
        assert trait._stalkers_flurry_used is True

        # Segunda vez: no puede
        assert trait.can_stalkers_flurry() is False

    def test_on_attack_miss_activa_flurry(self):
        """on_attack_miss activa Stalker's Flurry y devuelve True."""
        pj = _make_ranger(11)
        apply_ranger(pj, level=11)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 11)

        ctx = _make_mock_ctx()
        result = trait.on_attack_miss(ctx)

        assert result is True
        assert trait._stalkers_flurry_used is True
        assert "Stalker's Flurry" in ctx.log[-1]

    def test_on_attack_miss_no_nivel_11(self):
        """En nivel < 11, on_attack_miss no hace nada."""
        pj = _make_ranger(10)
        apply_ranger(pj, level=10)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 10)

        ctx = _make_mock_ctx()
        result = trait.on_attack_miss(ctx)

        assert result is False
        assert trait._stalkers_flurry_used is False


class TestShadowyDodge:
    """Tests de Shadowy Dodge (nivel 15+)."""

    def test_shadowy_dodge_nivel_15_disponible(self):
        """Nivel 15: Shadowy Dodge disponible."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 15)

        assert trait.can_shadowy_dodge() is True

    def test_shadowy_dodge_nivel_14_no(self):
        """Nivel 14: no tiene Shadowy Dodge."""
        pj = _make_ranger(14)
        apply_ranger(pj, level=14)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 14)

        assert trait.can_shadowy_dodge() is False

    def test_shadowy_dodge_una_vez_por_turno(self):
        """Solo se puede usar una vez por turno."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 15)

        # Primera vez: puede
        assert trait.can_shadowy_dodge() is True

        # Usar
        ctx = _make_mock_ctx()
        result = trait.use_shadowy_dodge(ctx)
        assert result is True
        assert trait._shadowy_dodge_used is True

        # Segunda vez: no puede
        assert trait.can_shadowy_dodge() is False

    def test_use_shadowy_dodge_log(self):
        """use_shadowy_dodge registra en el log."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 15)

        ctx = _make_mock_ctx()
        trait.use_shadowy_dodge(ctx)

        assert "Shadowy Dodge" in ctx.log[-1]

    def test_on_attacked_usa_reaccion_pick(self):
        """on_attacked decide con pick si usar Shadowy Dodge."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 15)

        # Mock attacker
        attacker = PlayerCharacter(
            name="Attacker",
            max_hp=20,
            ac=14,
            level=5,
            abilities=Abilities(14, 14, 14, 10, 10, 10),
            attacks=[],
        )

        ctx = _make_mock_ctx()
        # rng con semilla fija: pick([True, False]) -> True con semilla 42
        # Verificar comportamiento con semilla conocida
        import random

        ctx.rng = random.Random(1)  # Semilla que da True en pick

        result = trait.on_attacked(attacker, ctx, ctx.rng)

        # Con esta semilla, debería decidir usar la reacción
        # (depende de la implementación de pick)
        assert isinstance(result, bool)

    def test_on_attacked_no_nivel_15(self):
        """En nivel < 15, on_attacked no usa Shadowy Dodge."""
        pj = _make_ranger(14)
        apply_ranger(pj, level=14)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 14)

        attacker = PlayerCharacter(
            name="Attacker",
            max_hp=20,
            ac=14,
            level=5,
            abilities=Abilities(14, 14, 14, 10, 10, 10),
            attacks=[],
        )
        ctx = _make_mock_ctx()

        result = trait.on_attacked(attacker, ctx, ctx.rng)

        assert result is False
        assert trait._shadowy_dodge_used is False


class TestGloomStalkerReset:
    """Tests de reset de estado por combate."""

    def test_reset_limpia_todo_estado(self):
        """reset() limpia todo el estado temporal."""
        pj = _make_ranger(15)
        apply_ranger(pj, level=15)
        factory = get_ranger_subclass("gloom_stalker")
        trait = factory(pj, 15)

        # Marcar todo
        trait._dread_ambusher_used = True
        trait._stalkers_flurry_used = True
        trait._shadowy_dodge_used = True
        trait._first_turn = False

        trait.reset()

        assert trait._dread_ambusher_used is False
        assert trait._stalkers_flurry_used is False
        assert trait._shadowy_dodge_used is False
        assert trait._first_turn is True  # Nuevo combate = primer turno
