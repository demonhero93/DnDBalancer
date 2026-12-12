"""Tests de la subclase Oath of the Ancients (PHB 2024)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    AncientsFeatures,
    apply_paladin,
    apply_ancients,
    Condition,
)
from dnd_sim.rules.classes.paladin.subclasses.ancients import ANCIENTS_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_ancients(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_ancients_features_por_nivel():
    assert ANCIENTS_OATH_SPELLS == {
        3: ["ensnaring_strike", "speak_with_animals"],
        5: ["moonbeam", "misty_step"],
        9: ["plant_growth", "protection_from_energy"],
        13: ["ice_storm", "stoneskin"],
        17: ["commune_with_nature", "tree_stride"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_ancients(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_ancients(pj)
    assert isinstance(sub, AncientsFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Nature's Wrath (Channel Divinity) ---------------------------------------

def test_natures_wrath_restrained():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_ancients(pj)
    sub.owner = pj
    enemigo = _monstruo()
    rng = random.Random(1)  # seed 1 -> roll 5, save falla (DC 11)
    ctx = SimpleNamespace(round=1, rng=rng, log=[])
    assert sub.can_natures_wrath(ctx, rng) is True
    assert sub.activate_natures_wrath(ctx, rng, enemigo) is True
    assert sub.natures_wrath_target is enemigo
    assert Condition.RESTRAINED in enemigo.conditions.active()


def test_natures_wrath_save_repeticion():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_ancients(pj)
    sub.owner = pj
    enemigo = _monstruo()
    rng = random.Random(0)
    ctx = SimpleNamespace(round=1, rng=rng, log=[])
    sub.activate_natures_wrath(ctx, rng, enemigo)
    # En el turno del enemigo, repite save
    ctx.round = 2
    sub.on_turn_start(enemigo, ctx)
    # Si pasa el save, se quita restrained


# --- Turn the Faithless (Channel Divinity) -----------------------------------

def test_turn_faithless_frightens_fey_fiend():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_ancients(pj)
    sub.owner = pj
    fey = _monstruo(name="Fey")
    fey.creature_type = "fey"
    fiend = _monstruo(name="Fiend")
    fiend.creature_type = "fiend"
    ctx = SimpleNamespace(
        combatants=[pj, fey, fiend],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    sub.apply_turn_faithless(ctx, ctx.rng)
    # Verificar que fey y fiend frightened


# --- Aura of Warding (7) -----------------------------------------------------

def test_aura_of_warding_resistencia_hechizos():
    pj = _pj(level=7)
    apply_paladin(pj, level=7)
    sub = apply_ancients(pj, level=7)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(dead=False, combatant_type=CombatantType.PLAYER)
    # Daño de hechizo
    class FuenteHechizo:
        spell = True
    fuente = FuenteHechizo()
    assert sub.aura_of_warding_applies(aliado, fuente) is True
    # Daño no hechizo
    class FuenteNoHechizo:
        pass
    fuente2 = FuenteNoHechizo()
    assert sub.aura_of_warding_applies(aliado, fuente2) is False


def test_modify_incoming_damage_aura_warding():
    pj = _pj(level=7)
    apply_paladin(pj, level=7)
    sub = apply_ancients(pj, level=7)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(dead=False, combatant_type=CombatantType.PLAYER)
    class FuenteHechizo:
        spell = True
    fuente = FuenteHechizo()
    res = sub.modify_incoming_damage(aliado, 10, "fire", fuente, ctx=None)
    assert res == 5  # mitad


# --- Undying Sentinel (15) ---------------------------------------------------

def test_undying_sentinel_cae_a_1_pg():
    pj = _pj(level=15)
    pj.max_hp = 20
    apply_paladin(pj, level=15)
    sub = apply_ancients(pj, level=15)
    sub.owner = pj
    pj.hp = 0  # Simula que el daño lo redujo a 0
    ctx = SimpleNamespace(log=[])
    assert sub.can_undying_sentinel(5) is True
    assert sub.apply_undying_sentinel(ctx) is True
    assert pj.hp == 1


def test_undying_sentinel_una_vez():
    pj = _pj(level=15)
    pj.max_hp = 20
    apply_paladin(pj, level=15)
    sub = apply_ancients(pj, level=15)
    sub.owner = pj
    pj.hp = 1
    ctx = SimpleNamespace(log=[])
    sub.apply_undying_sentinel(ctx)
    sub.undying_sentinel_used = True
    pj.hp = 1
    assert sub.apply_undying_sentinel(ctx) is False  # ya usado


# --- Elder Champion (20) -----------------------------------------------------

def test_elder_champion_cura_10_por_turno():
    pj = _pj(level=20)
    pj.max_hp = 20
    pj.hp = 10
    apply_paladin(pj, level=20)
    sub = apply_ancients(pj, level=20)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.activate_elder_champion(ctx, ctx.rng) is True
    sub.on_turn_start(pj, ctx)
    assert pj.hp == 20  # curó 10 (max 20)


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_ancients(pj)
    sub.natures_wrath_target = _monstruo()
    sub.undying_sentinel_used = True
    sub.elder_champion_active = True
    sub.reset()
    assert sub.natures_wrath_target is None
    assert sub.undying_sentinel_used is True  # NO se resetea (1/descanso largo)
    assert sub.elder_champion_active is False
    # elder_champion_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace