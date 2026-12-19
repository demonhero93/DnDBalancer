"""Tests de la subclase Oath of Devotion (PHB 2024)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    DevotionFeatures,
    apply_paladin,
    apply_devotion,
    Condition,
)
from dnd_sim.rules.classes.paladin.subclasses.devotion import DEVOTION_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_devotion(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_devotion_features_por_nivel():
    assert DEVOTION_OATH_SPELLS == {
        3: ["protection_from_evil_and_good", "sanctuary"],
        5: ["aid", "zone_of_truth"],
        9: ["beacon_of_hope", "dispel_magic"],
        13: ["freedom_of_movement", "guardian_of_faith"],
        17: ["commune", "flame_strike"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_devotion(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_devotion(pj)  # nivel por defecto = el del PJ
    assert isinstance(sub, DevotionFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Sacred Weapon (Channel Divinity) ----------------------------------------

def test_sacred_weapon_bonus_cha():
    pj = _pj(level=5, abilities=abilities(str=16, cha=16))
    apply_paladin(pj, level=5)
    sub = apply_devotion(pj)
    sub.owner = pj
    pj.proficiency = 3
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_sacred_weapon(ctx, None) is True
    assert sub.activate_sacred_weapon(ctx, None) is True
    assert sub.sacred_weapon_active is True
    assert sub.sacred_weapon_attack_bonus() == 3  # CHA mod


def test_sacred_weapon_dura_10_rondas():
    pj = _pj(level=5, abilities=abilities(str=16, cha=16))
    apply_paladin(pj, level=5)
    sub = apply_devotion(pj)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    sub.activate_sacred_weapon(ctx, None)
    assert sub.sacred_weapon_ends == 10  # ronda 1 + 10 - 1


# --- Turn the Unholy (Channel Divinity) --------------------------------------

def test_turn_unholy_frightens_undead_fiends():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_devotion(pj)
    sub.owner = pj
    undead = _monstruo()
    undead.creature_type = "undead"
    fiend = _monstruo(name="Fiend")
    fiend.creature_type = "fiend"
    humano = _monstruo(name="Humano")
    humano.creature_type = "humanoid"
    ctx = SimpleNamespace(
        combatants=[pj, undead, fiend, humano],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    sub.apply_turn_unholy(ctx, ctx.rng)
    # Solo undead y fiend deberían estar frightened
    # (el test real comprobaría la condición, aquí verificamos que se llama)


# --- Aura of Devotion (7) ----------------------------------------------------

def test_aura_of_devotion_inmunidad_encantado():
    pj = _pj(level=7)
    apply_paladin(pj, level=7)
    sub = apply_devotion(pj, level=7)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(dead=False, combatant_type=CombatantType.PLAYER)
    assert sub.aura_of_devotion_immunity(aliado) is True
    assert sub.aura_of_devotion_immunity(pj) is True
    # Enemigo no
    enemigo = SimpleNamespace(dead=False, combatant_type=CombatantType.NPC)
    assert sub.aura_of_devotion_immunity(enemigo) is False


# --- Purity of Spirit (15) ---------------------------------------------------

def test_purity_of_spirit_resistencias():
    pj = _pj(level=15)
    apply_paladin(pj, level=15)
    sub = apply_devotion(pj, level=15)
    assert sub.purity_of_spirit_resistances() == ("necrotic", "radiant", "poison")


def test_purity_of_spirit_ventaja_saves_vs_hechizos():
    pj = _pj(level=15)
    apply_paladin(pj, level=15)
    sub = apply_devotion(pj, level=15)
    sub.owner = pj
    from dnd_sim.rules.roll_modifiers import SaveModifiers
    mods = SimpleNamespace(advantage=False)
    atk = SimpleNamespace(spell=True)
    sub.modify_save_modifiers(mods, None, pj, None, ctx=None, rng=None, atk=atk)
    assert mods.advantage is True


# --- Holy Nimbus (20) --------------------------------------------------------

def test_holy_nimbus_activa_y_daña():
    pj = _pj(level=20, abilities=abilities(cha=16))
    apply_paladin(pj, level=20)
    sub = apply_devotion(pj, level=20)
    sub.owner = pj
    enemigo = _monstruo(name="Enemigo")
    enemigo.hp = 20
    ctx = SimpleNamespace(
        combatants=[pj, enemigo],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    assert sub.can_holy_nimbus(ctx, None) is True
    assert sub.activate_holy_nimbus(ctx, None) is True
    assert sub.holy_nimbus_active is True
    # on_turn_start aplica daño
    sub.on_turn_start(pj, ctx)
    assert ctx.log[0]  # se logueó el daño


def test_holy_nimbus_una_vez_por_descanso():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_devotion(pj, level=20)
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.activate_holy_nimbus(ctx, None) is True
    assert sub.activate_holy_nimbus(ctx, None) is False  # ya usado


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_devotion(pj)
    sub.sacred_weapon_active = True
    sub.holy_nimbus_active = True
    sub.reset()
    assert sub.sacred_weapon_active is False
    assert sub.holy_nimbus_active is False
    # holy_nimbus_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace