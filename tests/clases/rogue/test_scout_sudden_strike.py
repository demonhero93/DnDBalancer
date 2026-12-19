"""Sudden Strike (Scout 17): ataque adicional y segundo Sneak Attack."""
from __future__ import annotations

from unittest.mock import patch

import pytest

from dnd_sim import Monster, apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_scout
import dnd_sim.model.actions as actions_mod
import dnd_sim.rules.classes.rogue.features as rogue_features

from helpers import RngMax, contexto, pj_picaro


def _preparar(level=17, enemigos=2, *, scout=True):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    if scout:
        apply_scout(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=12)
               for i in range(enemigos)]
    ctx = contexto(pj, [pj, *rivales], seed=3)
    rogue = next(t for t in pj.traits if hasattr(t, "extra_attack_damage"))
    return pj, rogue, rivales, ctx


def _accion(pj):
    return next(a for a in pj.actions
                if type(a).__name__ == "SuddenStrikeAction")


def _sneak(rogue, pj, objetivo, ctx, *, eleccion=()):
    with patch.object(rogue_features, "pick",
                      lambda rng, opciones: eleccion):
        return rogue.extra_attack_damage(
            pj, objetivo, pj.attacks[0], ctx=ctx, rng=RngMax(),
            atk=pj.attacks[0])


def test_golpe_repentino_no_existe_antes_del_nivel_17():
    pj, _, _, _ = _preparar(level=16)
    assert not any(type(a).__name__ == "SuddenStrikeAction"
                   for a in pj.actions)


def test_golpe_repentino_es_accion_adicional():
    pj, _, _, _ = _preparar()
    accion = _accion(pj)
    assert accion.action_type is actions_mod.ActionType.BONUS_ACTION


def test_golpe_repentino_no_se_ofrece_sin_haber_atacado():
    pj, _, rivales, ctx = _preparar()
    ctx.attacked_this_turn = False
    assert _accion(pj).can_use(ctx) is False


def test_golpe_repentino_no_se_ofrece_sin_accion_adicional():
    pj, _, rivales, ctx = _preparar()
    ctx.attacked_this_turn = True
    ctx.resources.bonus_action_used = True
    assert _accion(pj).can_use(ctx) is False


def test_golpe_repentino_no_se_ofrece_sin_enemigo_vivo():
    pj, _, rivales, ctx = _preparar()
    ctx.attacked_this_turn = True
    for rival in rivales:
        rival.hp = 0
    assert _accion(pj).can_use(ctx) is False


def test_golpe_repentino_se_ofrece_tras_atacar_sin_gastar_rng():
    pj, _, rivales, ctx = _preparar()
    ctx.attacked_this_turn = True
    ctx.rng = RngMax()
    assert _accion(pj).can_use(ctx) is True


def test_golpe_repentino_ejecuta_un_ataque_con_la_marca_transitoria():
    pj, _, rivales, ctx = _preparar()
    ctx.attacked_this_turn = True
    vistos = []

    def _falso(self, context):
        vistos.append(getattr(context, "sudden_strike_attack", False))

    with patch.object(actions_mod.WeaponAttackAction, "execute", _falso):
        _accion(pj).execute(ctx)

    assert vistos == [True]
    assert getattr(ctx, "sudden_strike_attack", False) is False


def test_sudden_strike_permite_segundo_sneak_contra_otro_objetivo():
    pj, rogue, rivales, ctx = _preparar()
    ctx.ataque_con_ventaja = True
    ctx.sudden_strike_attack = True
    rogue.sneak_used_this_turn = True

    assert _sneak(rogue, pj, rivales[1], ctx) > 0
    assert rivales[1] in rogue.sneak_targets_this_turn


def test_sudden_strike_no_repite_sneak_contra_el_mismo_objetivo():
    pj, rogue, rivales, ctx = _preparar()
    ctx.ataque_con_ventaja = True
    ctx.sudden_strike_attack = True
    rogue.sneak_used_this_turn = True
    rogue.sneak_targets_this_turn = [rivales[0]]

    assert _sneak(rogue, pj, rivales[0], ctx) == 0


def test_sudden_strike_exige_las_condiciones_normales_de_sneak():
    pj, rogue, rivales, ctx = _preparar()
    ctx.sudden_strike_attack = True
    rogue.sneak_used_this_turn = True
    with patch.object(rogue_features, "_condicion_posicional",
                      lambda *a, **k: False):
        assert _sneak(rogue, pj, rivales[1], ctx) == 0


def test_sudden_strike_permite_cunning_strike_en_el_segundo_sneak():
    pj, rogue, rivales, ctx = _preparar()
    ctx.ataque_con_ventaja = True
    ctx.sudden_strike_attack = True
    rogue.sneak_used_this_turn = True

    assert _sneak(rogue, pj, rivales[1], ctx, eleccion=("trip",)) > 0
    assert rogue._cunning_pendiente == ("trip",)


def test_picaro_sin_scout_no_gana_el_segundo_sneak():
    pj, rogue, rivales, ctx = _preparar(scout=False)
    ctx.ataque_con_ventaja = True
    ctx.sudden_strike_attack = True
    rogue.sneak_used_this_turn = True

    assert _sneak(rogue, pj, rivales[1], ctx) == 0


@pytest.mark.parametrize("nivel", [16, 17])
def test_permite_sneak_extra_solo_desde_nivel_17(nivel):
    pj, _, rivales, ctx = _preparar(level=nivel)
    trait = next(t for t in pj.traits if type(t).__name__ == "ScoutFeatures")
    ctx.sudden_strike_attack = True
    assert trait.permite_sneak_extra(rivales[1], ctx) is (nivel >= 17)


def test_permite_sneak_extra_solo_en_el_ataque_de_sudden_strike():
    pj, _, rivales, ctx = _preparar()
    trait = next(t for t in pj.traits if type(t).__name__ == "ScoutFeatures")
    assert trait.permite_sneak_extra(rivales[1], ctx) is False
