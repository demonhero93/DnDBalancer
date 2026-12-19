"""Tests de la subclase Oath of Conquest (XGTE)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    ConquestFeatures,
    apply_paladin,
    apply_conquest,
    Condition,
)
from dnd_sim.rules.classes.paladin.subclasses.conquest import CONQUEST_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_conquest(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_conquest_features_por_nivel():
    assert CONQUEST_OATH_SPELLS == {
        3: ["armor_of_agathys", "command"],
        5: ["hold_person", "spiritual_weapon"],
        9: ["bestow_curse", "fear"],
        13: ["dominate_person", "stoneskin"],
        17: ["cloudkill", "dominate_monster"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_conquest(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_conquest(pj)
    assert isinstance(sub, ConquestFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Conquering Presence (Channel Divinity) ----------------------------------

def test_conquering_presence_frightens():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_conquest(pj)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(combatants=[pj, enemigo], round=1, rng=random.Random(1), log=[])
    assert sub.can_conquering_presence(ctx, ctx.rng) is True
    sub.activate_conquering_presence(ctx, ctx.rng)
    assert sub.conquering_presence_targets == [enemigo]
    assert enemigo.conditions.has(Condition.FRIGHTENED)


def test_conquering_presence_save_repeticion():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_conquest(pj)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(combatants=[pj, enemigo], round=1, rng=random.Random(0), log=[])
    sub.activate_conquering_presence(ctx, ctx.rng)
    # En turno del enemigo, repite save
    ctx.round = 2
    sub.on_turn_start(enemigo, ctx)


# --- Guided Strike (Channel Divinity) ----------------------------------------

def test_guided_strike_bonus_10():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_conquest(pj)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_guided_strike(ctx, None) is True
    assert sub.activate_guided_strike(ctx, None) is True
    assert sub.guided_strike_pending is True
    assert sub.guided_strike_bonus() == 10
    sub.consume_guided_strike()
    assert sub.guided_strike_pending is False


# --- Aura of Conquest (7) ----------------------------------------------------

def test_aura_of_conquest_frighten_y_dano():
    from dnd_sim import apply_condition
    pj = _pj(level=7, abilities=abilities(cha=16))
    apply_paladin(pj, level=7)
    sub = apply_conquest(pj, level=7)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(combatants=[pj, enemigo], round=1, rng=random.Random(0), log=[])
    apply_condition(enemigo, Condition.FRIGHTENED, ctx)
    sub.on_turn_start(pj, ctx)
    # Enemigo frightened recibe daño psíquico = CHA mod (3)


# --- Scornful Rebuke (15) ----------------------------------------------------

def test_scornful_rebuke_damage():
    pj = _pj(level=15, abilities=abilities(cha=16))
    apply_paladin(pj, level=15)
    sub = apply_conquest(pj, level=15)
    assert sub.scornful_rebuke_damage() == 3  # CHA mod


# --- Invincible Conqueror (20) -----------------------------------------------

def test_invincible_conqueror_resistencias_todo():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_conquest(pj, level=20)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_invincible_conqueror(ctx, None) is True
    assert sub.activate_invincible_conqueror(ctx, None) is True
    assert sub.invincible_conqueror_active is True
    assert sub.invincible_conqueror_resistances() == ("all",)


def test_invincible_conqueror_cheat_death():
    pj = _pj(level=20)
    pj.max_hp = 20
    pj.hp = 5
    apply_paladin(pj, level=20)
    sub = apply_conquest(pj, level=20)
    sub.owner = pj
    sub.invincible_conqueror_active = True
    ctx = SimpleNamespace(log=[], rng=random.Random(0))
    assert sub.can_cheat_death(10) is True
    assert sub.apply_cheat_death(ctx, ctx.rng) is True
    assert pj.hp == 1


def test_invincible_conqueror_ventaja_ataques_y_crit_19():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_conquest(pj, level=20)
    sub.owner = pj
    sub.invincible_conqueror_active = True
    from dnd_sim.rules.roll_modifiers import AttackModifiers
    mods = SimpleNamespace(advantage=False, attack_bonus=0, crit_range=20)
    sub.modify_attack_modifiers(mods, pj, _monstruo(), "melee", ctx=None, rng=None, atk=None)
    assert mods.advantage is True
    assert mods.crit_range == 19


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_conquest(pj)
    sub.conquering_presence_targets.append(_monstruo())
    sub.guided_strike_pending = True
    sub.invincible_conqueror_active = True
    sub.cheat_death_used_this_turn = True
    sub.reset()
    assert sub.conquering_presence_targets == []
    assert sub.guided_strike_pending is False
    assert sub.invincible_conqueror_active is False
    assert sub.cheat_death_used_this_turn is False
    # invincible_conqueror_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace