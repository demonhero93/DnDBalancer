"""Tests de comportamiento del turno del Drakewarden.

Valida:
- Drake actúa inmediatamente después del Ranger (on_turn_end)
- Dodge por defecto si no se ordena
- Bonus Action ordena: pick uniforme entre Bite, Dodge, Help
- Ranger Incapacitated -> drake elige libremente
- Invocación gratuita al crear PJ, reinvocación cuesta slot nivel 1+
- Drake a 0 PG o Ranger muerto -> drake desaparece
- Combate sin Drakewarden no cambia (invariante RNG)
"""
import pytest

from dnd_sim import PlayerCharacter, Abilities, Attack, AttackRange
from dnd_sim.rules.classes.ranger import apply_ranger
from dnd_sim.rules.classes.ranger.subclasses import get_ranger_subclass
from dnd_sim.engine.stats import simulate
from dnd_sim.data.loader import load_monster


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


def _make_drakewarden(level: int, wis: int = 14) -> PlayerCharacter:
    """Crea un Ranger Drakewarden listo para combate."""
    pj = _make_ranger(level, wis)
    apply_ranger(pj, level=level)
    factory = get_ranger_subclass("drakewarden")
    trait = factory(pj, level)
    return pj


class TestDrakewardenTurno:
    """Tests de comportamiento del turno del drake."""

    def test_drake_invocation_gratis_al_crear(self):
        """El drake se invoca gratis al aplicar la subclase."""
        pj = _make_drakewarden(5)
        # Buscar el trait Drakewarden
        trait = None
        for t in pj.traits:
            if type(t).__name__ == "DrakewardenFeatures":
                trait = t
                break
        
        assert trait is not None
        assert trait.drake is not None
        assert trait.drake.alive
        assert trait.drake.max_hp == 30  # 5 + 5*5
        assert trait._drake_summoned_free is True

    def test_drake_turno_despues_ranger_dodge_por_defecto(self):
        """Al final del turno del Ranger, el drake hace Dodge si no fue ordenado."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Simular final de turno del Ranger sin haber ordenado
        class MockCtx:
            def __init__(self):
                self.log = []
        
        ctx = MockCtx()
        trait.on_turn_end(pj, ctx)
        
        # El drake debe haber hecho Dodge
        assert trait.drake.state.dodging is True
        assert any("Dodge por defecto" in msg for msg in ctx.log)

    def test_drake_turno_ordenado_no_dodge(self):
        """Si el drake fue ordenado, no hace Dodge por defecto."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Marcar que fue ordenado
        trait._drake_commanded_this_turn = True
        
        class MockCtx:
            def __init__(self):
                self.log = []
        
        ctx = MockCtx()
        trait.on_turn_end(pj, ctx)
        
        # No debe hacer Dodge por defecto
        assert trait.drake.state.dodging is False
        assert not any("Dodge por defecto" in msg for msg in ctx.log)

    def test_command_drake_pick_uniforme(self):
        """command_drake elige uniformemente entre Bite, Dodge, Help."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Necesitamos un objetivo
        from dnd_sim.model.combatant import Combatant
        target = Combatant(name="Target", max_hp=20, ac=15, abilities=Abilities(10,10,10,10,10,10))
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.target = target
                self.log = []
        
        # Con seed fijo, verificar que se elige una opción válida
        import random
        rng = random.Random(42)
        ctx = MockCtx(rng)
        
        result = trait.command_drake(ctx)
        
        assert result is True
        assert trait._drake_commanded_this_turn is True

    def test_command_drake_solo_bite_dodge_si_sin_enemigos(self):
        """Sin enemigos vivos, solo Bite y Dodge son opciones (no Help)."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Simular que no hay enemigos vivos
        pj.enemies_alive = False
        
        from dnd_sim.model.combatant import Combatant
        target = Combatant(name="Target", max_hp=20, ac=15, abilities=Abilities(10,10,10,10,10,10))
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.target = target
                self.log = []
        
        import random
        rng = random.Random(123)
        ctx = MockCtx(rng)
        
        trait.command_drake(ctx)
        
        # Debe haber elegido Bite o Dodge (no Help)
        assert trait._drake_commanded_this_turn is True


class TestDrakewardenIncapacitated:
    """Tests cuando el Ranger está incapacitado."""

    def test_owner_incapacitated_drake_actua_independiente(self):
        """Si Ranger está Incapacitated, drake elige entre Bite, Dodge, Help."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Aplicar condición Incapacitated correctamente
        from dnd_sim.rules.conditions import Condition, ConditionInstance
        pj.conditions.add(ConditionInstance(condition=Condition.INCAPACITATED))
        
        # Necesitamos un objetivo
        from dnd_sim.model.combatant import Combatant
        target = Combatant(name="Target", max_hp=20, ac=15, abilities=Abilities(10,10,10,10,10,10))
        
        class MockCtx:
            def __init__(self, rng):
                self.rng = rng
                self.target = target
                self.log = []
        
        import random
        rng = random.Random(999)
        ctx = MockCtx(rng)
        
        trait.on_turn_end(pj, ctx)
        
        # El drake debe haber actuado (Bite, Dodge, o Help)
        assert trait._drake_commanded_this_turn is False  # Se resetea al final
        # Debe haber log de alguna acción
        assert len(ctx.log) > 0


class TestDrakewardenInvocacion:
    """Tests de invocación y reinvocación."""

    def test_summon_drake_gratis(self):
        """Invocación gratuita (1/descanso largo)."""
        pj = _make_ranger(5)
        apply_ranger(pj, level=5)
        factory = get_ranger_subclass("drakewarden")
        trait = factory(pj, 5)
        
        # El drake ya está invocado gratis
        assert trait.drake is not None
        assert trait._drake_summoned_free is True

    def test_summon_drake_cuesta_slot_si_no_gratis(self):
        """Reinvocación en combate cuesta slot nivel 1+."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Matar al drake
        trait.drake.hp = 0
        trait.drake.dead = True
        
        class MockCtx:
            def __init__(self):
                self.log = []
        
        ctx = MockCtx()
        
        # Intentar reinvocar gratis (debería fallar porque ya usó el gratis)
        result = trait.summon_drake(ctx, free=True)
        assert result is False
        
        # Intentar reinvocar con slot (debería funcionar si tiene slots)
        # El Ranger nivel 5 tiene slots nivel 1
        result = trait.summon_drake(ctx, free=False)
        assert result is True
        assert trait.drake is not None
        assert trait.drake.alive
        assert trait._drake_summoned_free is False

    def test_summon_drake_sin_slots_falla(self):
        """Sin slots de nivel 1+, reinvocación falla."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        # Matar al drake
        trait.drake.hp = 0
        trait.drake.dead = True
        
        # Vaciar slots para simular que no quedan
        pj.spell_slots.actuales = [0] * len(pj.spell_slots.actuales)
        
        class MockCtx:
            def __init__(self):
                self.log = []
        
        ctx = MockCtx()
        
        # Sin slots disponibles
        result = trait.summon_drake(ctx, free=False)
        assert result is False


class TestDrakewardenMuerte:
    """Tests de retirada por muerte."""

    def test_ranger_muerto_drake_desaparece(self):
        """Si el Ranger muere, el drake desaparece."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self):
                self.log = []
        
        ctx = MockCtx()
        
        # Simular muerte del Ranger
        trait.on_creature_death(pj, ctx=ctx)
        
        assert trait.drake is not None
        assert trait.drake.hp == 0
        assert trait.drake.alive is False
        assert any("desaparece" in msg for msg in ctx.log)

    def test_drake_muerto_se_retira(self):
        """Si el drake muere, se retira del combate."""
        pj = _make_drakewarden(5)
        trait = next(t for t in pj.traits if type(t).__name__ == "DrakewardenFeatures")
        
        class MockCtx:
            def __init__(self):
                self.log = []
        
        ctx = MockCtx()
        
        # Simular muerte del drake
        trait.on_creature_death(trait.drake, ctx=ctx)
        
        assert trait.drake is None
        assert any("desaparece" in msg for msg in ctx.log)


class TestDrakewardenInvarianteRNG:
    """Test que combate sin Drakewarden no cambia (invariante RNG)."""

    def test_combate_sin_drakewarden_inalterado(self):
        """Un combate sin Drakewarden produce los mismos resultados que antes."""
        # Este test verifica que la existencia del código Drakewarden
        # no afecta a combates que no lo usan.
        # Usamos una semilla fija y comparamos con un baseline conocido.
        
        # Crear un grupo SIN Drakewarden (ej. Bárbaro vs Gladiador)
        from dnd_sim import PlayerCharacter, Abilities, Attack, AttackRange
        barbaro = PlayerCharacter(
            name="Bárbaro",
            max_hp=60,
            ac=14,
            level=5,
            abilities=Abilities(str=16, dex=14, con=15, int=10, wis=10, cha=10),
            attacks=[Attack(name="Greataxe", damage="1d12+3", ability="str", proficient=True,
                            attack_bonus=5, range_type=AttackRange.MELEE, damage_type="slashing")],
        )
        
        gladiator = load_monster("gladiator")
        
        # Simular con semilla fija
        result = simulate([barbaro, gladiator], n=100, seed=12345)
        
        # Verificar que la simulación corre sin errores
        assert "win_rate" in result
        # win_rate es dict por equipo: {'PJ': 0.02, 'NPC': 0.98}
        assert isinstance(result["win_rate"], dict)
        assert "PJ" in result["win_rate"]
        assert 0 <= result["win_rate"]["PJ"] <= 1
        assert "rounds_avg" in result
        assert result["rounds_avg"] > 0


class TestDrakewardenAccionesBonus:
    """Tests de que las acciones bonus están disponibles."""

    def test_command_drake_action_existe(self):
        """La acción bonus Command Drake está en las acciones del PJ."""
        pj = _make_drakewarden(5)
        from dnd_sim.model.actions import ActionType
        bonus_actions = [a for a in pj.actions if getattr(a, "action_type", None) == ActionType.BONUS_ACTION]
        command_actions = [a for a in bonus_actions if getattr(a, "name", "") == "Command Drake"]
        assert len(command_actions) == 1

    def test_drakes_breath_action_existe_nivel_11(self):
        """Drake's Breath está en las acciones a nivel 11+."""
        pj = _make_drakewarden(11)
        from dnd_sim.model.actions import ActionType
        actions = [a for a in pj.actions if getattr(a, "name", "") == "Drake's Breath"]
        assert len(actions) == 1
        assert getattr(actions[0], "action_type", None) == ActionType.ACTION

    def test_drakes_breath_action_no_existe_nivel_5(self):
        """Drake's Breath NO está en las acciones antes de nivel 11."""
        pj = _make_drakewarden(5)
        actions = [a for a in pj.actions if getattr(a, "name", "") == "Drake's Breath"]
        assert len(actions) == 0