"""Tests de la subclase Oath of Vengeance (PHB 2024)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    VengeanceFeatures,
    apply_paladin,
    apply_vengeance,
)
from dnd_sim.rules.classes.paladin.subclasses.vengeance import VENGEANCE_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_vengeance(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_vengeance_features_por_nivel():
    assert VENGEANCE_OATH_SPELLS == {
        3: ["bane", "hunter's_mark"],
        5: ["hold_person", "misty_step"],
        9: ["haste", "protection_from_energy"],
        13: ["banishment", "dimension_door"],
        17: ["hold_monster", "scrying"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_vengeance(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_vengeance(pj)
    assert isinstance(sub, VengeanceFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Vow of Enmity (Channel Divinity) ----------------------------------------

def test_vow_of_enmity_ventaja():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_vengeance(pj)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_vow_of_enmity(ctx, ctx.rng) is True
    assert sub.activate_vow_of_enmity(ctx, ctx.rng, enemigo) is True
    assert sub.vow_of_enmity_target is enemigo
    assert sub.vow_of_enmity_advantage(pj, enemigo) is True
    assert sub.vow_of_enmity_advantage(pj, _monstruo()) is False


# --- Abjure Enemy (Channel Divinity) -----------------------------------------

def test_abjure_enemy_frightened():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_vengeance(pj)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(round=1, rng=random.Random(1), log=[])
    assert sub.can_abjure_enemy(ctx, ctx.rng) is True
    assert sub.activate_abjure_enemy(ctx, ctx.rng, enemigo) is True
    assert sub.abjure_enemy_target is enemigo


# --- Relentless Avenger (7) --------------------------------------------------

def test_relentless_avenger_contraataca():
    pj = _pj(level=7)
    apply_paladin(pj, level=7)
    sub = apply_vengeance(pj, level=7)
    sub.owner = pj
    enemigo = _monstruo()
    # last_attack debe tener range="melee" para que Relentless Avenger funcione
    last_attack = SimpleNamespace(range="melee")
    ctx = SimpleNamespace(
        round=1,
        rng=random.Random(0),
        log=[],
        last_attack=last_attack,
        combatants=[pj, enemigo]
    )
    # Verificar que puede contraatacar
    assert sub.can_relentless_avenger(enemigo, ctx) is True


# --- Soul of Vengeance (15) --------------------------------------------------

def test_soul_of_vengeance_contraataca_si_falla():
    pj = _pj(level=15)
    apply_paladin(pj, level=15)
    sub = apply_vengeance(pj, level=15)
    sub.owner = pj
    enemigo = _monstruo()
    sub.vow_of_enmity_target = enemigo
    ctx = SimpleNamespace(
        round=1,
        rng=random.Random(0),
        log=[],
        last_attack_hit=False,
        combatants=[pj, enemigo]
    )
    assert sub.can_soul_of_vengeance(enemigo, ctx) is True


# --- Avenging Angel (20) -----------------------------------------------------

def test_avenging_angel_aura_miedo():
    pj = _pj(level=20, abilities=abilities(cha=16))
    apply_paladin(pj, level=20)
    sub = apply_vengeance(pj, level=20)
    sub.owner = pj
    ctx = SimpleNamespace(
        combatants=[pj, _monstruo(name="Enemigo")],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    assert sub.can_avenging_angel(ctx, ctx.rng) is True
    assert sub.activate_avenging_angel(ctx, ctx.rng) is True
    assert sub.avenging_angel_active is True


def test_avenging_angel_alcance_mas_10():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_vengeance(pj, level=20)
    sub.owner = pj
    sub.avenging_angel_active = True
    assert sub.avenging_angel_reach_bonus() == 10


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_vengeance(pj)
    sub.vow_of_enmity_target = pj  # Usar PJ que es hashable
    sub.abjure_enemy_target = pj
    sub.avenging_angel_active = True
    sub.reset()
    assert sub.vow_of_enmity_target is None
    assert sub.abjure_enemy_target is None
    assert sub.avenging_angel_active is False
    # avenging_angel_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace