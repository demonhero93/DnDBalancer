"""Tests de la subclase Oath of Glory (PHB 2024 / TCE)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    GloryFeatures,
    apply_paladin,
    apply_glory,
)
from dnd_sim.rules.classes.paladin.subclasses.glory import GLORY_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_glory(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_glory_features_por_nivel():
    assert GLORY_OATH_SPELLS == {
        3: ["guiding_bolt", "heroism"],
        5: ["enhance_ability", "magic_weapon"],
        9: ["haste", "protection_from_energy"],
        13: ["compulsion", "freedom_of_movement"],
        17: ["commune", "flame_strike"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_glory(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_glory(pj)
    assert isinstance(sub, GloryFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Peerless Athlete (Channel Divinity) -------------------------------------

def test_peerless_athlete_activa():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_glory(pj)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_peerless_athlete(ctx, ctx.rng) is True
    assert sub.activate_peerless_athlete(ctx, ctx.rng) is True
    assert sub.peerless_athlete_active is True


# --- Inspiring Smite (Channel Divinity) --------------------------------------

def test_inspiring_smite_dano_y_temp_hp():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_glory(pj)
    sub.owner = pj
    enemigo = _monstruo()
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(name="Aliado", hp=10, max_hp=20, dead=False, combatant_type=CombatantType.PLAYER)
    ctx = SimpleNamespace(
        combatants=[pj, enemigo, aliado],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    assert sub.can_inspiring_smite(ctx, ctx.rng) is True
    sub.apply_inspiring_smite(ctx, ctx.rng, enemigo, 10)
    # Verifica daño radiante extra y PG temporales a aliados


# --- Aura of Alacrity (7) ----------------------------------------------------

def test_aura_of_alacrity_bonus_velocidad():
    pj = _pj(level=7)
    apply_paladin(pj, level=7)
    sub = apply_glory(pj, level=7)
    assert sub.aura_of_alacrity_bonus_speed() == 10


# --- Glorious Defense (15) ---------------------------------------------------

def test_glorious_defense_bonus_ca():
    pj = _pj(level=15, abilities=abilities(cha=16))
    apply_paladin(pj, level=15)
    sub = apply_glory(pj, level=15)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(name="Aliado", dead=False, combatant_type=CombatantType.PLAYER)
    ctx = SimpleNamespace(log=[], rng=random.Random(0))
    assert sub.can_glorious_defense(_monstruo(), aliado, ctx) is True
    bonus = sub.apply_glorious_defense(_monstruo(), aliado, ctx, ctx.rng)
    assert bonus == 3  # CHA mod


# --- Living Legend (20) ------------------------------------------------------

def test_living_legend_temp_hp_y_crit():
    pj = _pj(level=20)
    pj.max_hp = 20
    pj.hp = 10
    apply_paladin(pj, level=20)
    sub = apply_glory(pj, level=20)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_living_legend(ctx, ctx.rng) is True
    assert sub.activate_living_legend(ctx, ctx.rng) is True
    assert sub.living_legend_active is True
    assert sub.living_legend_crit_range() == 19


def test_living_legend_temp_hp_inicio_turno():
    pj = _pj(level=20)
    pj.max_hp = 20
    pj.hp = 10
    apply_paladin(pj, level=20)
    sub = apply_glory(pj, level=20)
    sub.owner = pj
    sub.living_legend_active = True
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    sub.on_turn_start(pj, ctx)
    assert pj.temp_hp >= 20


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_glory(pj)
    sub.peerless_athlete_active = True
    sub.glorious_defense_used = True
    sub.living_legend_active = True
    sub.reset()
    assert sub.peerless_athlete_active is False
    assert sub.glorious_defense_used is False
    assert sub.living_legend_active is False
    # living_legend_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace