"""Tests de implementación base para Circle of the Dreams."""
from __future__ import annotations

import random
import pytest

from dnd_sim import PlayerCharacter, Abilities, Attack
from dnd_sim.rules.classes.druid import apply_druid
from dnd_sim.rules.classes.druid.subclasses import apply_dreams, DreamsFeatures
from dnd_sim.model.actions import CombatContext, TurnResources, ActionType
from dnd_sim.core.classes import balm_max_dice_spent, balm_dice_pool
from dnd_sim.rules.classes.druid.subclasses.actions import BalmOfSummerCourtAction


def _pj_base(level: int = 3, wis: int = 16) -> PlayerCharacter:
    """Crea un PJ druida base con stats típicas."""
    return PlayerCharacter(
        name="DruidaDreams",
        level=level,
        max_hp=30,
        ac=14,
        proficiency=2 + (level - 1) // 4,
        abilities=Abilities(str=10, dex=14, con=14, int=12, wis=wis, cha=11),
        attacks=[Attack("Baston", "1d6", "str", "melee")],
    )


def _apply_druid_dreams(pj: PlayerCharacter, level: int = 3, wis: int = 16, rng=None) -> DreamsFeatures:
    """Aplica druida + Circle of Dreams y retorna el trait de Dreams."""
    apply_druid(pj, level=level, rng=rng)
    return apply_dreams(pj, rng=rng)


class TestApplyDreams:
    """Tests de apply_dreams."""

    def test_apply_dreams_requiere_nivel_3(self):
        pj = _pj_base(level=2)
        apply_druid(pj, level=2)
        with pytest.raises(ValueError, match="nivel >= 3"):
            apply_dreams(pj)

    def test_apply_dreams_requiere_druid_features(self):
        pj = _pj_base(level=3)
        # No aplicar druida base
        with pytest.raises(ValueError, match="DruidFeatures base"):
            apply_dreams(pj)

    def test_apply_dreams_agrega_trait_y_accion_balm(self):
        pj = _pj_base(level=3)
        domain = _apply_druid_dreams(pj, level=3)

        assert isinstance(domain, DreamsFeatures)
        assert domain.name == "Circle of the Dreams"
        assert domain.level == 3
        assert domain.circle == "dreams"
        assert domain.owner is pj

        # Pool de dados = nivel
        assert domain.balm_dice_max == balm_dice_pool(3)  # 3
        assert domain.balm_dice_current == 3

        # Acción Balm of the Summer Court registrada
        action_names = [a.name for a in pj.actions]
        assert "Balm of the Summer Court" in action_names

    def test_apply_dreams_nivel_6_hearth(self):
        pj = _pj_base(level=6)
        domain = _apply_druid_dreams(pj, level=6)

        assert domain.hearth_active is True

    def test_apply_dreams_nivel_10_hidden_paths(self):
        pj = _pj_base(level=10, wis=16)  # WIS mod +3
        domain = _apply_druid_dreams(pj, level=10)

        assert domain.hidden_paths_max == 3  # max(1, +3)
        assert domain.hidden_paths_uses == 3

    def test_apply_dreams_nivel_10_hidden_paths_wis_mod_negativo(self):
        pj = _pj_base(level=10, wis=8)  # WIS mod -1
        domain = _apply_druid_dreams(pj, level=10)

        assert domain.hidden_paths_max == 1  # max(1, -1) = 1
        assert domain.hidden_paths_uses == 1

    def test_apply_dreams_nivel_14_walker(self):
        pj = _pj_base(level=14)
        domain = _apply_druid_dreams(pj, level=14)

        assert domain.walker_in_dreams_used is False


class TestBalmOfSummerCourt:
    """Tests de la acción Balm of the Summer Court."""

    def test_balm_action_bonus_action(self):
        pj = _pj_base(level=3)
        _apply_druid_dreams(pj, level=3)

        # Buscar la acción
        balm_action = None
        for a in pj.actions:
            if a.name == "Balm of the Summer Court":
                balm_action = a
                break
        assert balm_action is not None
        assert balm_action.type == ActionType.BONUS_ACTION

    def test_balm_action_gasta_dados_y_cura(self):
        pj = _pj_base(level=5, wis=16)  # nivel 5 -> pool 5, max spend 2
        domain = _apply_druid_dreams(pj, level=5)

        initial_pool = domain.balm_dice_current
        assert initial_pool == 5

        # Ejecutar acción con rng determinista
        rng = random.Random(42)  # seed fija
        ctx = CombatContext(
            rng=rng,
            actor=pj,
            combatants=[pj],
            round=1,
            resources=TurnResources(),
        )

        action = BalmOfSummerCourtAction()
        assert action.is_usable(pj, ctx)

        action.execute(ctx)

        # Verificar: gastó 2 dados (max spend = 5//2 = 2)
        assert domain.balm_dice_current == 3  # 5 - 2
        # HP curado (no sobrepasa max_hp)
        assert pj.hp <= pj.max_hp
        # Temp HP: 1 por dado gastado = 2
        assert pj.temp_hp == 2

    def test_balm_action_no_disponible_sin_pool(self):
        pj = _pj_base(level=3)
        domain = _apply_druid_dreams(pj, level=3)
        domain.balm_dice_current = 0

        rng = random.Random(1)
        ctx = CombatContext(
            rng=rng,
            actor=pj,
            combatants=[pj],
            round=1,
            resources=TurnResources(),
        )
        action = BalmOfSummerCourtAction()
        assert not action.is_usable(pj, ctx)

    def test_balm_action_pool_recarga_long_rest(self):
        pj = _pj_base(level=5)
        domain = _apply_druid_dreams(pj, level=5)
        domain.balm_dice_current = 0  # agotado

        # Simular long rest: recargar pool manualmente
        domain.balm_dice_current = domain.balm_dice_max
        assert domain.balm_dice_current == 5


class TestHiddenPaths:
    """Tests de Hidden Paths (dato only)."""

    def test_hidden_paths_usos_igual_wis_mod(self):
        for wis, expected in [(8, 1), (10, 1), (12, 1), (14, 2), (16, 3), (18, 4), (20, 5)]:
            pj = _pj_base(level=10, wis=wis)
            domain = _apply_druid_dreams(pj, level=10)
            assert domain.hidden_paths_max == expected
            assert domain.hidden_paths_uses == expected


class TestWalkerInDreams:
    """Tests de Walker in Dreams (dato only)."""

    def test_walker_flag_inicialmente_false(self):
        pj = _pj_base(level=14)
        domain = _apply_druid_dreams(pj, level=14)
        assert domain.walker_in_dreams_used is False


class TestLongRestDreams:
    """on_long_rest de DreamsFeatures (antes: closures nunca registrados)."""

    def test_on_long_rest_recarga_todo(self):
        pj = _pj_base(level=14)
        domain = _apply_druid_dreams(pj, level=14)
        domain.balm_dice_current = 0
        domain.hidden_paths_uses = 0
        domain.walker_in_dreams_used = True

        domain.on_long_rest(pj, ctx=None, rng=None)

        assert domain.balm_dice_current == domain.balm_dice_max
        assert domain.hidden_paths_uses == domain.hidden_paths_max
        assert domain.walker_in_dreams_used is False

    def test_on_long_rest_ignora_a_otro_actor(self):
        pj = _pj_base(level=14)
        domain = _apply_druid_dreams(pj, level=14)
        domain.balm_dice_current = 0
        domain.on_long_rest(object(), ctx=None, rng=None)
        assert domain.balm_dice_current == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])