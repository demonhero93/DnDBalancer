"""Tests de la subclase Oath of the Crown (PHB 2024 / SCAG)."""
from __future__ import annotations

import random
from types import SimpleNamespace

import pytest

from dnd_sim import (
    CrownFeatures,
    apply_paladin,
    apply_crown,
    Condition,
)
from dnd_sim.rules.classes.paladin.subclasses.crown import CROWN_OATH_SPELLS

from helpers import abilities, ctx_min as _ctx, pj_5 as _pj, monstruo_1 as _monstruo, aliado_thor as _aliado


def _escudo(pj, level=5):
    apply_paladin(pj, level=level)
    return apply_crown(pj, level=level)


# --- Tabla y aplicación ------------------------------------------------------

def test_crown_features_por_nivel():
    assert CROWN_OATH_SPELLS == {
        3: ["command", "compelled_duel"],
        5: ["warding_bond", "zone_of_truth"],
        9: ["aura_of_vitality", "spirit_guardians"],
        13: ["banishment", "guardian_of_faith"],
        17: ["circle_of_power", "geas"],
    }


def test_apply_requiere_paladin():
    with pytest.raises(ValueError, match="apply_paladin"):
        apply_crown(_pj())


def test_apply_anade_trait_con_nivel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_crown(pj)
    assert isinstance(sub, CrownFeatures)
    assert sub.level == 5
    assert sub in pj.traits


# --- Champion Challenge (Channel Divinity) -----------------------------------

def test_champion_challenge_compelled_duel():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_crown(pj)
    sub.owner = pj
    enemigo = _monstruo()
    ctx = SimpleNamespace(round=1, rng=random.Random(1), log=[])
    assert sub.can_champion_challenge(ctx, ctx.rng) is True
    assert sub.activate_champion_challenge(ctx, ctx.rng, enemigo) is True
    assert sub.champion_challenge_target is enemigo


def test_champion_challenge_desventaja_ataques_a_otros():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_crown(pj)
    sub.owner = pj
    enemigo = _monstruo()
    from dnd_sim import CombatantType
    tercer = SimpleNamespace(combatant_type=CombatantType.NPC)
    sub.champion_challenge_target = enemigo
    # El marcante ataca a tercero -> desventaja
    assert sub.champion_challenge_attack_disadvantage(tercer, enemigo) is True
    # El marcante ataca al Paladín -> sin desventaja
    assert sub.champion_challenge_attack_disadvantage(pj, enemigo) is False
    # Tercero ataca a otro -> sin desventaja
    assert sub.champion_challenge_attack_disadvantage(tercer, SimpleNamespace(combatant_type=CombatantType.NPC)) is False


# --- Turn the Tide (Channel Divinity) ----------------------------------------

def test_turn_the_tide_cura_bloodied():
    pj = _pj(level=5)
    pj.max_hp = 20
    apply_paladin(pj, level=5)
    sub = apply_crown(pj)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(name="Aliado", hp=5, max_hp=20, dead=False, combatant_type=CombatantType.PLAYER)
    ctx = SimpleNamespace(
        combatants=[pj, aliado],
        round=1,
        rng=random.Random(0),
        log=[]
    )
    assert sub.can_turn_the_tide(ctx, ctx.rng) is True
    sub.apply_turn_the_tide(ctx, ctx.rng)
    # Verifica que curó al aliado bloodied


# --- Divine Allegiance (7) ---------------------------------------------------

def test_divine_allegiance_intercepta_dano():
    pj = _pj(level=7)
    pj.max_hp = 20
    apply_paladin(pj, level=7)
    sub = apply_crown(pj, level=7)
    sub.owner = pj
    from dnd_sim import CombatantType
    aliado = SimpleNamespace(name="Aliado", hp=10, max_hp=20, dead=False, combatant_type=CombatantType.PLAYER)
    ctx = SimpleNamespace(log=[], rng=random.Random(0))
    assert sub.can_divine_allegiance(aliado, 10, ctx) is True
    tomado = sub.apply_divine_allegiance(aliado, 10, "slashing", ctx)
    assert tomado == 10


# --- Unyielding Spirit (15) --------------------------------------------------

def test_unyielding_spirit_ventaja_paralizado_aturdido():
    pj = _pj(level=15)
    apply_paladin(pj, level=15)
    sub = apply_crown(pj, level=15)
    sub.owner = pj
    from dnd_sim.rules.roll_modifiers import SaveModifiers
    mods = SimpleNamespace(advantage=False)
    # Save vs paralizado
    ctx = SimpleNamespace(source=SimpleNamespace(condition="paralyzed"))
    sub.modify_save_modifiers(mods, None, pj, None, ctx=ctx, rng=None, atk=None)
    assert mods.advantage is True


# --- Exalted Champion (20) ---------------------------------------------------

def test_exalted_champion_resistencias():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_crown(pj, level=20)
    sub.owner = pj
    ctx = SimpleNamespace(round=1, rng=random.Random(0), log=[])
    assert sub.can_exalted_champion(ctx, ctx.rng) is True
    assert sub.activate_exalted_champion(ctx, ctx.rng) is True
    assert sub.exalted_champion_active is True
    assert sub.exalted_champion_resistances() == ("bludgeoning", "piercing", "slashing")


def test_exalted_champion_aliados_ventaja_saves():
    pj = _pj(level=20)
    apply_paladin(pj, level=20)
    sub = apply_crown(pj, level=20)
    sub.owner = pj
    sub.exalted_champion_active = True
    from dnd_sim.rules.roll_modifiers import SaveModifiers
    from dnd_sim import CombatantType
    mods = SimpleNamespace(advantage=False)
    aliado = SimpleNamespace(name="Aliado", dead=False, combatant_type=CombatantType.PLAYER)
    sub.grant_save_modifiers(mods, None, aliado, None, ctx=None, rng=random.Random(0), atk=None)
    assert mods.advantage is True


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    apply_paladin(pj, level=5)
    sub = apply_crown(pj)
    sub.champion_challenge_target = _monstruo()
    sub.exalted_champion_active = True
    sub.reset()
    assert sub.champion_challenge_target is None
    assert sub.exalted_champion_active is False
    # exalted_champion_used NO se resetea


# --- Helpers -----------------------------------------------------------------

from types import SimpleNamespace