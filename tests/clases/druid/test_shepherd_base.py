"""Tests de implementación para Circle of the Shepherd (XGE, adaptado PHB 2024)."""
from __future__ import annotations

import pytest

from dnd_sim import Abilities, Attack, PlayerCharacter
from dnd_sim.rules.classes.druid import apply_druid
from dnd_sim.rules.classes.druid.subclasses import ShepherdFeatures, apply_shepherd


def _make_base(level: int) -> PlayerCharacter:
    """Crea un druida sin subclase al nivel dado (patrón test_druid_subclasses)."""
    pj = PlayerCharacter(
        name="Test Shepherd",
        max_hp=45,
        ac=14,
        level=level,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=10, dex=12, con=14, int=10, wis=16, cha=10),
        attacks=[Attack("Bastón", "1d6", "wis", "melee")],
    )
    apply_druid(pj, skills=("medicine", "nature"), level=level)
    return pj


class _Criatura:
    """Bestia invocada de juguete para Mighty Summoner."""

    def __init__(self, creature_type: str = "beast", hit_dice: int = 4):
        self.name = "Lobo invocado"
        self.creature_type = creature_type
        self.hit_dice = hit_dice
        self.max_hp = 10
        self.hp = 10
        self.attacks = [Attack("Mordida", "1d6", "str", "melee")]


class TestShepherdBase:
    """Tests de la implementación de Circle of the Shepherd."""

    def _make_druid(self, level: int = 3) -> PlayerCharacter:
        """Crea un druida con subclase Shepherd al nivel dado."""
        pj = _make_base(level)
        apply_shepherd(pj, level=level)
        return pj

    @staticmethod
    def _shepherd(pj) -> ShepherdFeatures:
        return next(t for t in pj.traits if isinstance(t, ShepherdFeatures))

    # =========================================================================
    # Speech of the Woods (nivel 3) - solo dato/log
    # =========================================================================

    def test_speech_of_the_woods_nivel_3(self):
        pj = self._make_druid(3)
        assert self._shepherd(pj).speech_of_the_woods is True

    def test_speech_of_the_woods_no_nivel_2(self):
        """Nivel 2 no tiene subclase (PHB 2024: subclase en 3)."""
        pj = _make_base(2)
        with pytest.raises(ValueError, match="nivel >= 3"):
            apply_shepherd(pj, level=2)

    # =========================================================================
    # Spirit Totem (nivel 3)
    # =========================================================================

    def test_spirit_totem_nivel_3_action_exists(self):
        pj = self._make_druid(3)
        from dnd_sim.model.actions import ActionType
        totem_actions = [a for a in pj.actions if a.name == "Spirit Totem"]
        assert len(totem_actions) == 1
        assert totem_actions[0].type == ActionType.BONUS_ACTION

    def test_spirit_totem_usable_nivel_3(self):
        pj = self._make_druid(3)
        from dnd_sim.model.actions import CombatContext
        import random
        ctx = CombatContext(actor=pj, rng=random.Random(42))
        totem_action = next(a for a in pj.actions if a.name == "Spirit Totem")
        assert totem_action.is_usable(pj, ctx) is True

    def test_spirit_totem_not_usable_sin_usos(self):
        pj = self._make_druid(3)
        self._shepherd(pj).spirit_totem_uses = 0
        from dnd_sim.model.actions import CombatContext
        import random
        ctx = CombatContext(actor=pj, rng=random.Random(42))
        totem_action = next(a for a in pj.actions if a.name == "Spirit Totem")
        assert totem_action.is_usable(pj, ctx) is False

    def test_spirit_totem_not_usable_ya_activo(self):
        pj = self._make_druid(3)
        self._shepherd(pj).spirit_totem_active = True
        from dnd_sim.model.actions import CombatContext
        import random
        ctx = CombatContext(actor=pj, rng=random.Random(42))
        totem_action = next(a for a in pj.actions if a.name == "Spirit Totem")
        assert totem_action.is_usable(pj, ctx) is False

    def test_spirit_totem_execute_activa_totem(self):
        pj = self._make_druid(3)
        from dnd_sim.model.actions import CombatContext
        import random
        ctx = CombatContext(actor=pj, rng=random.Random(42))
        totem_action = next(a for a in pj.actions if a.name == "Spirit Totem")
        totem_action.execute(ctx)
        shepherd = self._shepherd(pj)
        assert shepherd.spirit_totem_active is True
        assert shepherd.spirit_totem_type in ("bear", "hawk", "unicorn")
        assert shepherd.spirit_totem_rounds_remaining == 10
        assert shepherd.spirit_totem_uses == 0

    def test_spirit_totem_reset_en_short_rest(self):
        pj = self._make_druid(3)
        shepherd = self._shepherd(pj)
        shepherd.spirit_totem_active = True
        shepherd.spirit_totem_type = "bear"
        shepherd.spirit_totem_uses = 0
        shepherd.spirit_totem_rounds_remaining = 5
        # Simular short rest via hook
        shepherd.on_short_rest(pj, ctx=None, rng=None)
        assert shepherd.spirit_totem_uses == 1
        assert shepherd.spirit_totem_active is False
        assert shepherd.spirit_totem_type is None
        assert shepherd.spirit_totem_rounds_remaining == 0

    def test_bear_totem_otorga_temp_hp(self):
        """Bear Spirit: 5 + nivel de druida de PG temporales al invocar."""
        pj = self._make_druid(3)
        shepherd = self._shepherd(pj)
        shepherd.spirit_totem_type = "bear"
        shepherd.aplicar_aura(ctx=None)
        assert pj.temp_hp == 5 + 3

    def test_totem_dura_10_rondas_y_se_disipa(self):
        """on_turn_end del dominio consume la duración del tótem."""
        pj = self._make_druid(3)
        shepherd = self._shepherd(pj)
        shepherd.spirit_totem_active = True
        shepherd.spirit_totem_type = "bear"
        shepherd.spirit_totem_rounds_remaining = 2
        shepherd.on_turn_end(pj, ctx=None)
        assert shepherd.spirit_totem_rounds_remaining == 1
        assert shepherd.spirit_totem_active is True
        shepherd.on_turn_end(pj, ctx=None)
        assert shepherd.spirit_totem_active is False
        assert shepherd.spirit_totem_type is None
        assert shepherd.spirit_totem_rounds_remaining == 0

    def test_on_turn_end_ignora_a_otro_actor(self):
        pj = self._make_druid(3)
        shepherd = self._shepherd(pj)
        shepherd.spirit_totem_active = True
        shepherd.spirit_totem_rounds_remaining = 5
        shepherd.on_turn_end(object(), ctx=None)
        assert shepherd.spirit_totem_rounds_remaining == 5

    # =========================================================================
    # Mighty Summoner (nivel 6)
    # =========================================================================

    def test_mighty_summoner_nivel_6(self):
        pj = self._make_druid(6)
        assert self._shepherd(pj).mighty_summoner is True

    def test_mighty_summoner_no_nivel_5(self):
        pj = self._make_druid(5)
        assert self._shepherd(pj).mighty_summoner is False

    def test_boost_summoner_bestia(self):
        pj = self._make_druid(6)
        c = _Criatura()
        assert self._shepherd(pj).boost_summoned(c) is True
        assert c.max_hp == 10 + 4 * 2
        assert c.hp == 10 + 4 * 2
        assert all(a.magical for a in c.attacks)

    def test_boost_summoner_ignora_tipo_no_cubierto(self):
        pj = self._make_druid(6)
        c = _Criatura(creature_type="dragon")
        assert self._shepherd(pj).boost_summoned(c) is False
        assert c.max_hp == 10
        assert not c.attacks[0].magical

    def test_boost_summoner_no_nivel_6(self):
        pj = self._make_druid(5)
        c = _Criatura()
        assert self._shepherd(pj).boost_summoned(c) is False
        assert c.max_hp == 10

    # =========================================================================
    # Guardian Spirit (nivel 10)
    # =========================================================================

    def test_guardian_spirit_nivel_10(self):
        pj = self._make_druid(10)
        assert self._shepherd(pj).guardian_spirit is True

    def test_guardian_spirit_no_nivel_9(self):
        pj = self._make_druid(9)
        assert self._shepherd(pj).guardian_spirit is False

    # =========================================================================
    # Faithful Summons (nivel 14)
    # =========================================================================

    def test_faithful_summons_nivel_14(self):
        pj = self._make_druid(14)
        assert self._shepherd(pj).faithful_summons_used is False

    def test_faithful_summons_no_nivel_13(self):
        pj = self._make_druid(13)
        assert hasattr(self._shepherd(pj), "faithful_summons_used")

    def test_faithful_summons_reset_en_long_rest(self):
        pj = self._make_druid(14)
        shepherd = self._shepherd(pj)
        shepherd.faithful_summons_used = True
        shepherd.on_long_rest(pj, ctx=None, rng=None)
        assert shepherd.faithful_summons_used is False

    def test_faithful_summons_trigger_a_cero_pv(self):
        """on_reduced_to_zero_hp gasta el uso y devuelve None (el PJ muere)."""
        pj = self._make_druid(14)
        shepherd = self._shepherd(pj)
        resultado = shepherd.on_reduced_to_zero_hp(
            pj, 12, "fire", None, False, ctx=None, rng=None)
        assert resultado is None
        assert shepherd.faithful_summons_used is True

    def test_faithful_summons_no_trigger_nivel_13(self):
        pj = self._make_druid(13)
        shepherd = self._shepherd(pj)
        shepherd.on_reduced_to_zero_hp(
            pj, 12, "fire", None, False, ctx=None, rng=None)
        assert shepherd.faithful_summons_used is False

    def test_faithful_summons_solo_una_vez(self):
        pj = self._make_druid(14)
        shepherd = self._shepherd(pj)
        ctx = type("Ctx", (), {"log": []})()
        shepherd.on_reduced_to_zero_hp(pj, 12, "fire", None, False, ctx=ctx, rng=None)
        shepherd.on_reduced_to_zero_hp(pj, 12, "fire", None, False, ctx=ctx, rng=None)
        assert len(ctx.log) == 1

    # =========================================================================
    # Registro en DRUID_CLASS
    # =========================================================================

    def test_shepherd_registrado_en_druid_class(self):
        from dnd_sim.rules.classes.druid import DRUID_CLASS
        assert "shepherd" in DRUID_CLASS.subclasses
        sub = DRUID_CLASS.subclasses["shepherd"]
        assert sub.name == "Circle of the Shepherd"
        assert sub.min_level == 3
        assert sub.apply is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
