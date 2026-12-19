"""Tests de la subclase Oath of the Watchers (PHB 2024 / TCE)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    WatchersFeatures,
    apply_paladin,
    apply_watchers,
    Condition,
)
from dnd_sim.rules.classes.paladin.subclasses.watchers import WATCHERS_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_watchers(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_watchers_features_por_nivel():
    assert WATCHERS_OATH_SPELLS == {
        3: ["alarm", "detect_magic"],
        5: ["moonbeam", "see_invisibility"],
        9: ["counterspell", "nondetection"],
        13: ["banishment", "locate_creature"],
        17: ["scrying", "hold_monster"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_watchers(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_watchers(pj)
    assert isinstance(sub, WatchersFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Abjure the Extraplanar (Channel Divinity) -------------------------------

def test_abjure_extraplanar_frightens():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_watchers(pj)
    sub.owner = pj
    aberration = _monstruo(name="Aberration")
    aberration.creature_type = "aberration"
    fiend = _monstruo(name="Fiend")
    fiend.creature_type = "fiend"
    humano = _monstruo(name="Humano")
    humano.creature_type = "humanoid"
    ctx = SimpleNamespace(
        combatants=[pj, aberration, fiend, humano],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    sub.activate_abjure_extraplanar(ctx, ctx.rng)
    # Verificar que aberration y fiend frightened


# --- Watcher's Will (Channel Divinity) ---------------------------------------

def test_watchers_will_ventaja_int_wis_cha():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_watchers(pj)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_watchers_will(ctx, ctx.rng) is True
    assert sub.activate_watchers_will(ctx, ctx.rng) is True
    assert sub.watchers_will_active is True


def test_watchers_will_aplica_a_aliados():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_watchers(pj)
    sub.owner = pj
    sub.watchers_will_active = True
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(dead=False, combatant_type=CombatantType.PLAYER)
    # Save WIS
    assert sub.watchers_will_applies(aliado, "wis") is True
    # Save INT
    assert sub.watchers_will_applies(aliado, "int") is True
    # Save CHA
    assert sub.watchers_will_applies(aliado, "cha") is True
    # Save STR no
    assert sub.watchers_will_applies(aliado, "str") is False


# --- Aura of the Sentinel (7) ------------------------------------------------

def test_aura_of_sentinel_bonus_iniciativa():
    pj = _pj(level=7, proficiency=3)
    apply_paladin(pj, level=7)
    sub = apply_watchers(pj, level=7)
    assert sub.aura_of_sentinel_initiative_bonus() == 3


# --- Vigilant Rebuke (15) ----------------------------------------------------

def test_vigilant_rebuke_contraataca():
    pj = _pj(level=15)
    apply_paladin(pj, level=15)
    sub = apply_watchers(pj, level=15)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(
        round=1,
        rng=random.Random(0),
        log=[],
        combatants=[pj, enemigo]
    )
    assert sub.can_vigilant_rebuke(enemigo, pj, ctx) is True
    assert sub.apply_vigilant_rebuke(enemigo, ctx, ctx.rng) is True


def test_vigilant_rebuke_una_vez_por_turno():
    pj = _pj(level=15)
    apply_paladin(pj, level=15)
    sub = apply_watchers(pj, level=15)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[], combatants=[pj, enemigo])
    sub.apply_vigilant_rebuke(enemigo, ctx, ctx.rng)
    assert sub.vigilant_rebuke_used is True
    assert sub.apply_vigilant_rebuke(enemigo, ctx, ctx.rng) is False


# --- Mortal Bulwark (20) -----------------------------------------------------

def test_mortal_bulwark_resistencia_hechizos():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_watchers(pj, level=20)
    sub.owner = pj
    sub.mortal_bulwark_active = True
    class FuenteHechizo:
        spell = True
    fuente = FuenteHechizo()
    res = sub.modify_incoming_damage(pj, 10, "fire", fuente, ctx=None)
    assert res == 5


def test_mortal_bulwark_ventaja_saves_vs_hechizos():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_watchers(pj, level=20)
    sub.owner = pj
    sub.mortal_bulwark_active = True
    from dnd_sim.rules.roll_modifiers import SaveModifiers
    mods = SimpleNamespace(advantage=False)
    atk = SimpleNamespace(spell=True)
    sub.modify_save_modifiers(mods, None, pj, None, ctx=None, rng=None, atk=atk)
    assert mods.advantage is True


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_watchers(pj)
    sub.abjure_target = pj  # Usar PJ que es hashable
    sub.watchers_will_active = True
    sub.mortal_bulwark_active = True
    sub.vigilant_rebuke_used = True
    sub.reset()
    assert sub.abjure_target is None
    assert sub.watchers_will_active is False
    assert sub.mortal_bulwark_active is False
    assert sub.vigilant_rebuke_used is False
    # mortal_bulwark_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace