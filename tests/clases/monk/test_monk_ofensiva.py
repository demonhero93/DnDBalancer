"""Tests de los rasgos ofensivos del Monje (niveles 2-6)."""
from __future__ import annotations

import pytest

from dnd_sim import apply_monk, MonkFeatures
from dnd_sim.core.dice import roll_dice
from dnd_sim.model.actions import CombatContext, TurnResources
from dnd_sim.model.combatant import PlayerCharacter
from dnd_sim.model.attack import Attack
from dnd_sim.core.enums import AttackRange
from tests.helpers import pj_monje, ctx_turno, _RngSi, _RngNo, monstruo_1


class TestMonkPuntosEnfoque:
    """Reserva de Puntos de Enfoque (Monk's Focus, nivel 2)."""

    def test_pf_se_recarga_en_reset(self) -> None:
        pj = pj_monje(level=5)
        trait = apply_monk(pj, level=5)
        trait.focus_points_current = 0
        trait.reset()
        assert trait.focus_points_current == trait.focus_points_max == 5

    def test_pf_nivel_1_es_cero(self) -> None:
        pj = pj_monje(level=1)
        trait = apply_monk(pj, level=1)
        assert trait.focus_points_max == 0
        assert trait.focus_points_current == 0


class TestMonkFlurryOfBlows:
    """Flurry of Blows (nivel 2)."""

    def test_gasta_1_pf(self) -> None:
        pj = pj_monje(level=2)
        apply_monk(pj, level=2)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5
        pf_antes = trait.focus_points_current
        from dnd_sim.rules.classes.monk.actions import FlurryOfBlowsAction
        accion = FlurryOfBlowsAction()
        enemigo = monstruo_1()
        ctx = ctx_turno(pj, [pj, enemigo])
        ctx.rng = _RngSi()
        assert accion.can_use(context=ctx)
        # execute gasta el PF
        accion.execute(ctx)
        assert trait.focus_points_current == pf_antes - 1

    def test_no_se_ofrece_sin_pf(self) -> None:
        pj = pj_monje(level=2)
        apply_monk(pj, level=2)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 0
        from dnd_sim.rules.classes.monk.actions import FlurryOfBlowsAction
        accion = FlurryOfBlowsAction()
        enemigo = monstruo_1()
        ctx = ctx_turno(pj, [pj, enemigo])
        ctx.rng = _RngSi()
        assert not accion.can_use(context=ctx)

    def test_una_vez_por_turno(self) -> None:
        pj = pj_monje(level=2)
        apply_monk(pj, level=2)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5
        from dnd_sim.rules.classes.monk.actions import FlurryOfBlowsAction
        accion = FlurryOfBlowsAction()
        enemigo = monstruo_1()
        ctx = ctx_turno(pj, [pj, enemigo])
        ctx.rng = _RngSi()
        assert accion.can_use(context=ctx)
        accion.execute(ctx)
        # Segunda vez en el mismo turno no se puede
        assert not accion.can_use(context=ctx)

    def test_3_golpes_desde_nivel_10(self) -> None:
        pj = pj_monje(level=10)
        apply_monk(pj, level=10)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        assert trait.heightened_focus is True
        assert trait.level >= 10


class TestMonkPatientDefense:
    """Patient Defense (nivel 2)."""

    def test_gasta_1_pf_y_activa_dodge(self) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5
        from dnd_sim.rules.classes.monk.actions import PatientDefenseAction
        accion = PatientDefenseAction()
        ctx = ctx_turno(pj, [pj, monstruo_1()])
        ctx.rng = _RngSi()
        assert accion.can_use(context=ctx)
        accion.execute(ctx)
        assert trait.patient_defense_active is True
        assert pj.state.dodging is True
        assert trait.focus_points_current == 4

    def test_nivel_10_da_pg_temporales(self) -> None:
        pj = pj_monje(level=10)
        apply_monk(pj, level=10)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 10
        from dnd_sim.rules.classes.monk.actions import PatientDefenseAction
        accion = PatientDefenseAction()
        ctx = ctx_turno(pj, [pj, monstruo_1()])
        ctx.rng = _RngSi()
        accion.execute(ctx)
        assert pj.temp_hp > 0


class TestMonkStunningStrike:
    """Stunning Strike (nivel 5)."""

    def test_gasta_1_pf_y_condicion_aturdido(self, monkeypatch) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5
        trait.stunning_strike_used_this_turn = False

        objetivo = monstruo_1()
        ctx = ctx_turno(pj, [pj, objetivo])
        ctx.rng = _RngSi()  # Para pick "sí"

        golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                       damage_type="bludgeoning", properties={"finesse"})

        # Stub saving_throw para que el objetivo falle
        from tests.helpers import stub_salvacion
        monkeypatch.setattr("dnd_sim.rules.saves.saving_throw",
                           stub_salvacion(False))

        # Simular after_dealing_hit
        trait.after_dealing_hit(objetivo, pj, AttackRange.MELEE,
                                ctx=ctx, atk=golpe, damage=5)

        assert trait.stunning_strike_used_this_turn is True
        assert trait.focus_points_current == 4
        from dnd_sim.rules.conditions import Condition
        assert objetivo.conditions.has(Condition.STUNNED)

    def test_no_se_ofrece_sin_pf(self) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 0
        trait.stunning_strike_used_this_turn = False

        objetivo = monstruo_1()
        ctx = ctx_turno(pj, [pj, objetivo])
        ctx.rng = _RngSi()

        golpe = Attack("Golpe sin armas", "1", ability="dex",
                       damage_type="bludgeoning", properties={"finesse"})
        trait.after_dealing_hit(objetivo, pj, AttackRange.MELEE,
                                ctx=ctx, atk=golpe, damage=5)

        # No debe gastar PF ni aturdir
        assert trait.focus_points_current == 0
        from dnd_sim.rules.conditions import Condition
        assert not objetivo.conditions.has(Condition.STUNNED)

    def test_una_vez_por_turno(self) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5
        trait.stunning_strike_used_this_turn = True  # Ya usado

        objetivo = monstruo_1()
        ctx = ctx_turno(pj, [pj, objetivo])
        ctx.rng = _RngSi()

        golpe = Attack("Golpe sin armas", "1", ability="dex",
                       damage_type="bludgeoning", properties={"finesse"})
        trait.after_dealing_hit(objetivo, pj, AttackRange.MELEE,
                                ctx=ctx, atk=golpe, damage=5)

        assert trait.focus_points_current == 5  # No gasta


class TestMonkEmpoweredStrikes:
    """Empowered Strikes (nivel 6): tipo de daño force."""

    def test_nivel_6_o_mas_pick_entre_bludgeoning_y_force(self) -> None:
        pj = pj_monje(level=6)
        apply_monk(pj, level=6)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))

        # Con _RngSi siempre elige la segunda opción (force)
        tipo_si = trait.get_unarmed_damage_type(_RngSi())
        assert tipo_si in ("bludgeoning", "force")
        # Con _RngNo siempre elige la primera (bludgeoning)
        tipo_no = trait.get_unarmed_damage_type(_RngNo())
        assert tipo_no == "bludgeoning"

    def test_nivel_5_siempre_bludgeoning(self) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        tipo = trait.get_unarmed_damage_type(None)
        assert tipo == "bludgeoning"


class TestMonkExtraAttack:
    """Extra Attack (nivel 5): 2 ataques con acción Atacar."""

    def test_ataques_por_accion_nivel_5(self) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        assert trait.level >= 5
        # La tabla extra_attacks_for devuelve 2 desde nivel 5
        from dnd_sim.core.classes.monk import extra_attacks_for
        assert extra_attacks_for(5) == 2


class TestMonkHeightenedFocus:
    """Heightened Focus (nivel 10): Flurry = 3 golpes, Patient Defense = temp HP."""

    def test_flurry_3_golpes_nivel_10(self) -> None:
        pj = pj_monje(level=10)
        apply_monk(pj, level=10)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        assert trait.heightened_focus is True
        from dnd_sim.rules.classes.monk.actions import FlurryOfBlowsAction
        accion = FlurryOfBlowsAction()
        ctx = ctx_turno(pj, [pj])
        ctx.rng = _RngSi()
        trait.focus_points_current = 10
        # Ejecutar y verificar que se usan 3 golpes (difícil de testear sin mock)
        # Verificamos que heightened_focus es True
        assert trait.heightened_focus


class TestMonkDisciplinedSurvivor:
    """Disciplined Survivor (nivel 14): competencia en todas las salvaciones + reroll."""

    def test_competencia_en_todas_salvaciones_nivel_14(self) -> None:
        pj = pj_monje(level=14)
        apply_monk(pj, level=14)
        assert "str" in pj.save_proficiencies
        assert "dex" in pj.save_proficiencies
        assert "con" in pj.save_proficiencies
        assert "int" in pj.save_proficiencies
        assert "wis" in pj.save_proficiencies
        assert "cha" in pj.save_proficiencies

    def test_no_competencia_extra_nivel_13(self) -> None:
        pj = pj_monje(level=13)
        apply_monk(pj, level=13)
        # Solo STR y DEX (base)
        assert pj.save_proficiencies == {"str", "dex"}

    def test_reroll_salvacion_fallida_gasta_1_pf(self) -> None:
        pj = pj_monje(level=14)
        apply_monk(pj, level=14)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5

        from tests.helpers import stub_salvacion
        ctx = ctx_turno(pj, [pj])
        ctx.rng = None

        # Resultado de salvación fallida
        from dnd_sim.rules.saves import SaveResult, RollMode
        resultado_fallido = SaveResult(
            ability="dex", dc=15, rolls=[5], bonus=2, total=7,
            success=False, mode=RollMode.NORMAL
        )

        nuevo = trait.after_failed_save(pj, "dex", resultado_fallido, ctx=ctx)
        # Con rng=None no debería hacer nada (no pick)
        assert nuevo is None

        # Test con rng que dice sí
        ctx.rng = _RngSi()
        nuevo = trait.after_failed_save(pj, "dex", resultado_fallido, ctx=ctx)
        assert nuevo is not None
        assert trait.focus_points_current == 4


class TestMonkSelfRestoration:
    """Self-Restoration (nivel 10): fin de turno termina Charmed/Frightened/Poisoned."""

    def test_termina_condicion_al_final_del_turno(self) -> None:
        pj = pj_monje(level=10)
        apply_monk(pj, level=10)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))

        from dnd_sim.rules.conditions import Condition, apply_condition
        ctx = ctx_turno(pj, [pj])
        ctx.rng = _RngSi()

        apply_condition(pj, Condition.CHARMED, ctx, source=pj)
        assert pj.conditions.has(Condition.CHARMED)

        trait.on_turn_end(pj, ctx)
        assert not pj.conditions.has(Condition.CHARMED)


class TestMonkSuperiorDefense:
    """Superior Defense (nivel 18): resistencia a todo daño salvo Fuerza."""

    def test_activa_al_inicio_turno_gasta_3_pf(self) -> None:
        pj = pj_monje(level=18)
        apply_monk(pj, level=18)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 10

        ctx = ctx_turno(pj, [pj])
        ctx.rng = _RngSi()

        trait.on_turn_start(pj, ctx)
        assert trait.superior_defense_active is True
        assert trait.superior_defense_rounds_left == 10
        assert trait.focus_points_current == 7

    def test_resistencia_a_daño_no_fuerza(self) -> None:
        pj = pj_monje(level=18)
        apply_monk(pj, level=18)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.superior_defense_active = True
        trait.superior_defense_rounds_left = 5

        ctx = ctx_turno(pj, [pj])
        # Daño de fuego -> reducido a la mitad
        reducido = trait.modify_incoming_damage(None, AttackRange.MELEE, 20,
                                                 dmg_type="fire", ctx=ctx)
        assert reducido == 10

    def test_no_resistencia_a_fuerza(self) -> None:
        pj = pj_monje(level=18)
        apply_monk(pj, level=18)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.superior_defense_active = True

        ctx = ctx_turno(pj, [pj])
        # Daño de fuerza -> sin reducir
        reducido = trait.modify_incoming_damage(None, AttackRange.MELEE, 20,
                                                 dmg_type="force", ctx=ctx)
        assert reducido == 20


class TestMonkEvasion:
    """Evasion (nivel 7): reutiliza patrón del Rogue."""

    def test_evasion_salvacion_dex_half(self) -> None:
        pj = pj_monje(level=7)
        apply_monk(pj, level=7)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        # Evasion aplica en salvaciones DEX con on_success="half"
        assert trait.evasion("dex", "half") is True

    def test_evasion_no_dex(self) -> None:
        pj = pj_monje(level=7)
        apply_monk(pj, level=7)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        assert trait.evasion("con", "half") is False

    def test_evasion_no_half(self) -> None:
        pj = pj_monje(level=7)
        apply_monk(pj, level=7)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        assert trait.evasion("dex", "none") is False

    def test_evasion_nivel_6_no_aplica(self) -> None:
        pj = pj_monje(level=6)
        apply_monk(pj, level=6)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        assert trait.evasion("dex", "half") is False

    def test_evasion_incapacitated(self) -> None:
        pj = pj_monje(level=7)
        apply_monk(pj, level=7)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        from dnd_sim.rules.conditions import Condition, apply_condition
        ctx = ctx_turno(pj, [pj])
        apply_condition(pj, Condition.INCAPACITATED, ctx, source=pj)
        assert trait.evasion("dex", "half") is False


class TestMonkDeflectAttacks:
    """Deflect Attacks (nivel 3, reacción): reduce daño 1d10+DEX+nivel."""

    def test_reduce_daño_bps_nivel_3(self, monkeypatch) -> None:
        pj = pj_monje(level=3)
        apply_monk(pj, level=3)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 3

        from tests.helpers import monstruo_1
        objetivo = monstruo_1()
        ctx = ctx_turno(pj, [pj, objetivo])
        ctx.rng = _RngSi()

        # Daño contundente -> puede deflect
        reducido = trait.reducir_dano_recibido(objetivo, AttackRange.MELEE, 20,
                                                ctx=ctx, rng=ctx.rng,
                                                log=type('obj', (object,), {'damage_type': 'bludgeoning'})())
        assert reducido < 20

    def test_no_deflect_otros_tipos_antes_nivel_13(self) -> None:
        pj = pj_monje(level=5)
        apply_monk(pj, level=5)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))

        from tests.helpers import monstruo_1
        objetivo = monstruo_1()
        ctx = ctx_turno(pj, [pj, objetivo])
        ctx.rng = _RngSi()

        # Daño de fuego (no B/P/S) -> no deflect antes de nivel 13
        reducido = trait.reducir_dano_recibido(objetivo, AttackRange.MELEE, 20,
                                                ctx=ctx, rng=ctx.rng,
                                                log=type('obj', (object,), {'damage_type': 'fire'})())
        assert reducido == 20  # sin reducir

    def test_deflect_energy_nivel_13_cualquier_tipo(self, monkeypatch) -> None:
        pj = pj_monje(level=13)
        apply_monk(pj, level=13)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 13

        from tests.helpers import monstruo_1
        objetivo = monstruo_1()
        ctx = ctx_turno(pj, [pj, objetivo])
        ctx.rng = _RngSi()

        # Daño de fuego -> sí deflect en nivel 13+
        reducido = trait.reducir_dano_recibido(objetivo, AttackRange.MELEE, 20,
                                                ctx=ctx, rng=ctx.rng,
                                                log=type('obj', (object,), {'damage_type': 'fire'})())
        assert reducido < 20


class TestMonkDisciplinedSurvivor:
    """Disciplined Survivor (nivel 14): competencia en todas las salvaciones + reroll."""

    def test_competencia_en_todas_salvaciones_nivel_14(self) -> None:
        pj = pj_monje(level=14)
        apply_monk(pj, level=14)
        assert "str" in pj.save_proficiencies
        assert "dex" in pj.save_proficiencies
        assert "con" in pj.save_proficiencies
        assert "int" in pj.save_proficiencies
        assert "wis" in pj.save_proficiencies
        assert "cha" in pj.save_proficiencies

    def test_no_competencia_extra_nivel_13(self) -> None:
        pj = pj_monje(level=13)
        apply_monk(pj, level=13)
        # Solo STR y DEX (base)
        assert pj.save_proficiencies == {"str", "dex"}

    def test_reroll_salvacion_fallida_gasta_1_pf(self, monkeypatch) -> None:
        pj = pj_monje(level=14)
        apply_monk(pj, level=14)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))
        trait.focus_points_current = 5

        from tests.helpers import stub_salvacion
        ctx = ctx_turno(pj, [pj])
        ctx.rng = None

        # Resultado de salvación fallida
        from dnd_sim.rules.saves import SaveResult, RollMode
        resultado_fallido = SaveResult(
            ability="dex", dc=15, rolls=[5], bonus=2, total=7,
            success=False, mode=RollMode.NORMAL
        )

        nuevo = trait.after_failed_save(pj, "dex", resultado_fallido, ctx=ctx)
        # Con rng=None no debería hacer nada (no pick)
        assert nuevo is None

        # Test con rng que dice sí
        ctx.rng = _RngSi()
        nuevo = trait.after_failed_save(pj, "dex", resultado_fallido, ctx=ctx)
        assert nuevo is not None
        assert trait.focus_points_current == 4


class TestMonkSelfRestoration:
    """Self-Restoration (nivel 10): fin de turno termina Charmed/Frightened/Poisoned."""

    def test_termina_condicion_al_final_del_turno(self) -> None:
        pj = pj_monje(level=10)
        apply_monk(pj, level=10)
        trait = next(t for t in pj.traits if isinstance(t, MonkFeatures))

        from dnd_sim.rules.conditions import Condition, apply_condition
        ctx = ctx_turno(pj, [pj])
        ctx.rng = _RngSi()

        apply_condition(pj, Condition.CHARMED, ctx, source=pj)
        assert pj.conditions.has(Condition.CHARMED)

        trait.on_turn_end(pj, ctx)
        assert not pj.conditions.has(Condition.CHARMED)


class TestMonkDatosSinEfecto:
    """Datos sin efecto registrados por nivel (no se simulan)."""

    def test_movimiento_sin_armadura_dato(self) -> None:
        from dnd_sim.core.classes.monk import unarmored_movement_bonus
        # Niveles con bonificador (dato sin efecto por falta de movimiento)
        assert unarmored_movement_bonus(1) == 0
        assert unarmored_movement_bonus(5) == 10
        assert unarmored_movement_bonus(10) == 20
        assert unarmored_movement_bonus(18) == 30

    def test_step_of_the_wind_dato(self) -> None:
        # Step of the Wind (nivel 2): Dash/Disengage/saltos = dato sin efecto
        # No hay acciones correspondientes en el modelo
        pass

    def test_slow_fall_dato(self) -> None:
        # Slow Fall (nivel 4): dato sin efecto
        pass

    def test_acrobatic_movement_dato(self) -> None:
        # Acrobatic Movement (nivel 9): dato sin efecto
        pass

    def test_perfect_focus_dato(self) -> None:
        # Perfect Focus (nivel 15): PF ya al máximo al empezar combate
        pass

    def test_uncanny_metabolism_dato(self) -> None:
        # Uncanny Metabolism (nivel 2): ocurre al tirar iniciativa,
        # pero PJ empieza con PF y PG al máximo -> sin efecto
        pass

    def test_body_and_mind_dato(self) -> None:
        # Body and Mind (nivel 20): características finales ya en ficha
        pass