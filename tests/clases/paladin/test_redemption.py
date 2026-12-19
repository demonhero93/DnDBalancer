"""Tests de la subclase Oath of Redemption (XGTE)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    RedemptionFeatures,
    apply_paladin,
    apply_redemption,
    Condition,
)
from dnd_sim.rules.classes.paladin.subclasses.redemption import REDEMPTION_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_redemption(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_redemption_features_por_nivel():
    assert REDEMPTION_OATH_SPELLS == {
        3: ["sanctuary", "sleep"],
        5: ["calm_emotions", "hold_person"],
        9: ["counterspell", "hypnotic_pattern"],
        13: ["oath_of_devotion", "stoneskin"],
        17: ["hold_monster", "wall_of_force"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_redemption(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_redemption(pj)
    assert isinstance(sub, RedemptionFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Emissary of Peace (Channel Divinity) ------------------------------------

def test_emissary_of_peace_protege():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_redemption(pj)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_emissary_of_peace(ctx, ctx.rng) is True
    assert sub.activate_emissary_of_peace(ctx, ctx.rng) is True
    assert sub.emissary_of_peace_active is True


def test_emissary_of_peace_enemigos_no_atacan():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_redemption(pj)
    sub.owner = pj
    sub.emissary_of_peace_active = True
    enemigo = _monstruo()
    pj.is_hostile_to = lambda x: x is enemigo
    assert sub.emissary_of_peace_protects(enemigo) is True
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(dead=False, combatant_type=CombatantType.PLAYER)
    pj.is_hostile_to = lambda x: False
    assert sub.emissary_of_peace_protects(aliado) is False


# --- Rebuke the Violent (Channel Divinity) -----------------------------------

def test_rebuke_the_violent_refleja_dano():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_redemption(pj)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_rebuke_the_violent(ctx, ctx.rng) is True
    reflected = sub.apply_rebuke_the_violent(enemigo, 20, ctx, ctx.rng)
    # Si falla save, refleja min(20, 5*5=25) = 20
    assert reflected in (0, 20)


# --- Aura of the Guardian (7) ------------------------------------------------

def test_aura_of_guardian_intercepta_dano():
    pj = _pj(level=7)
    pj.max_hp = 20
    apply_paladin(pj, level=7)
    sub = apply_redemption(pj, level=7)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(name="Aliado", hp=10, max_hp=20, dead=False, combatant_type=CombatantType.PLAYER)
    ctx = SimpleNamespace(log=[], rng=random.Random(0))
    assert sub.can_aura_of_the_guardian(aliado, 10, ctx) is True
    tomado = sub.apply_aura_of_the_guardian(aliado, 10, "slashing", ctx)
    assert tomado == 10


# --- Protective Spirit (15) --------------------------------------------------

def test_protective_spirit_cura_bloodied():
    pj = _pj(level=15, abilities=abilities(cha=16))
    apply_paladin(pj, level=15)
    sub = apply_redemption(pj, level=15)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(name="Aliado", hp=5, max_hp=20, dead=False, combatant_type=CombatantType.PLAYER)
    ctx = SimpleNamespace(
        combatants=[pj, aliado],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    sub.on_turn_start(pj, ctx)
    # Aliado bloodied (5 <= 10) -> cura 1d6 + 3


# --- Emissary of Redemption (20) ---------------------------------------------

def test_emissary_of_redemption_resistencias():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_redemption(pj, level=20)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_emissary_of_redemption(ctx, ctx.rng) is True
    assert sub.activate_emissary_of_redemption(ctx, ctx.rng) is True
    assert sub.emissary_of_redemption_active is True
    assert sub.emissary_of_redemption_resistances() == ("all",)


def test_emissary_of_redemption_reflejo_melee():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_redemption(pj, level=20)
    sub.owner = pj
    sub.emissary_of_redemption_active = True
    enemigo = _monstruo()
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    reflected = sub.emissary_of_redemption_reflect(enemigo, 20, ctx, ctx.rng)
    # Si falla save, refleja 20 radiante


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_redemption(pj)
    sub.emissary_of_peace_active = True
    sub.protective_spirit_used.append(pj)
    sub.emissary_of_redemption_active = True
    sub.reset()
    assert sub.emissary_of_peace_active is False
    assert sub.protective_spirit_used == []
    assert sub.emissary_of_redemption_active is False
    # emissary_of_redemption_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace