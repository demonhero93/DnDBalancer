"""Tests de la clase Paladín (PHB 2024, sin subclases)."""
from __future__ import annotations

import json
import random
from functools import partial
from pathlib import Path
from types import SimpleNamespace

import pytest

from dnd_sim import (
    Attack, PaladinFeatures, apply_paladin, DivineSmiteAction,
    ChannelDivinityAction, LayOnHandsAction,
)
from dnd_sim.core.classes import (
    PALADIN_FEATURES, paladin_extra_attacks_for,
    paladin_prepared_spells, channel_divinity_uses,
)
from dnd_sim.rules.classes.paladin import features as pal_mod

FIXTURES = Path(__file__).parents[2] / "fixtures"

from helpers import abilities_2 as _abilities, ctx_min as _ctx, pj

_pj = partial(pj, "gallardo", level=None)


def _trait(pj, level: int) -> PaladinFeatures:
    trait = PaladinFeatures(name="Paladín", level=level)
    trait.owner = pj
    pj.traits.append(trait)
    return trait


# --- Tablas de clase ---------------------------------------------------------

def test_paladin_asi_levels():
    from dnd_sim.core.classes.paladin import PALADIN_ASI_LEVELS
    assert PALADIN_ASI_LEVELS == (4, 8, 12, 16)


def test_paladin_subclass_levels():
    from dnd_sim.core.classes.paladin import PALADIN_SUBCLASS_LEVEL, PALADIN_SUBCLASS_FEATURE_LEVELS
    assert PALADIN_SUBCLASS_LEVEL == 3
    assert PALADIN_SUBCLASS_FEATURE_LEVELS == (3, 6, 10, 14)


def test_channel_divinity_uses_tabla_phb():
    casos = {1: 0, 2: 2, 3: 2, 4: 2, 5: 2, 6: 3, 17: 3, 18: 4, 20: 4}
    for nivel, esperado in casos.items():
        assert channel_divinity_uses(nivel) == esperado


def test_paladin_extra_attacks_tabla():
    casos = {1: 1, 4: 1, 5: 2, 10: 2, 11: 3, 19: 3, 20: 4}
    for nivel, esperado in casos.items():
        assert paladin_extra_attacks_for(nivel) == esperado


def test_paladin_prepared_spells_tabla():
    casos = {1: 0, 2: 2, 3: 3, 4: 3, 5: 4, 9: 6, 10: 6, 17: 10, 20: 11}
    for nivel, esperado in casos.items():
        assert paladin_prepared_spells(nivel) == esperado


def test_features_de_clase_coinciden_con_la_api():
    datos = json.loads(
        (FIXTURES / "paladin_levels.json").read_text(encoding="utf-8-sig")
    )
    for entrada in datos:
        nivel = int(entrada["level"])
        esperadas = tuple(f["name"] for f in entrada["features"])
        assert PALADIN_FEATURES[nivel] == esperadas, f"nivel {nivel}"


# --- apply_paladin -----------------------------------------------------------

def test_apply_salvaciones_y_habilidades():
    pj = _pj(level=5)
    apply_paladin(pj, skills=("athletics", "insight"))
    assert pj.save_proficiencies == {"str", "cha"}
    assert {"athletics", "insight"} <= pj.skill_proficiencies


def test_apply_habilidad_fuera_de_lista_lanza_error():
    pj = _pj(level=5)
    with pytest.raises(ValueError):
        apply_paladin(pj, skills=("stealth",))


def test_apply_fighting_style():
    pj = _pj(level=1)
    apply_paladin(pj, style="Defense")
    assert pj.fighting_style == "Defense"
    pj2 = _pj(level=1)
    apply_paladin(pj2, style="Dueling")
    assert pj2.fighting_style == "Dueling"


def test_apply_anade_trait_y_acciones():
    pj = _pj(level=3)
    apply_paladin(pj)
    assert any(isinstance(t, PaladinFeatures) for t in pj.traits)
    assert any(isinstance(a, LayOnHandsAction) for a in pj.actions)
    assert any(isinstance(a, ChannelDivinityAction) for a in pj.actions)
    assert any(isinstance(a, DivineSmiteAction) for a in pj.actions)


def test_apply_extra_attack_sustituye_ataques():
    from dnd_sim import AttackAction, MultiattackAction
    pj = _pj(level=5)
    assert any(isinstance(a, AttackAction) for a in pj.actions)
    apply_paladin(pj)
    multis = [a for a in pj.actions if isinstance(a, MultiattackAction)]
    assert len(multis) == 1
    assert sum(e.count for e in multis[0].options[0]) == 2


def test_apply_divine_sense_lay_on_hands_nivel_1():
    pj = _pj(level=1)
    trait = apply_paladin(pj)
    assert trait.level == 1
    assert trait.divine_sense_used == 0
    assert trait.lay_on_hands_pool == 5


def test_apply_spellcasting_nivel_2():
    pj = _pj(level=2)
    apply_paladin(pj)
    assert pj.spellcasting_pc is not None
    assert pj.spellcasting_pc.slots.maximos == (2,)


def test_apply_aura_of_protection_nivel_6():
    pj = _pj(level=6, abilities=_abilities(cha=16))
    apply_paladin(pj)
    trait = [t for t in pj.traits if isinstance(t, PaladinFeatures)][0]
    assert trait.aura_of_protection_bonus() == 3  # CHA mod


def test_apply_aura_of_courage_nivel_10():
    pj = _pj(level=10)
    apply_paladin(pj)
    trait = [t for t in pj.traits if isinstance(t, PaladinFeatures)][0]
    assert trait.aura_of_courage_radius() == 10


def test_apply_cleansing_touch_nivel_14():
    pj = _pj(level=14, abilities=_abilities(cha=16))
    apply_paladin(pj)
    trait = [t for t in pj.traits if isinstance(t, PaladinFeatures)][0]
    assert trait.can_cleansing_touch() is True


def test_apply_improved_divine_smite_nivel_11():
    pj = _pj(level=11)
    apply_paladin(pj)
    # El rasgo existe en la tabla
    assert "Improved Divine Smite" in PALADIN_FEATURES[11]


# --- Lay on Hands ------------------------------------------------------------

def test_lay_on_hands_cura_y_gasta_pool():
    pj = _pj(level=5)
    trait = apply_paladin(pj)
    pool_inicial = trait.lay_on_hands_pool
    assert trait.can_lay_on_hands(10) is True
    assert trait.use_lay_on_hands(10) is True
    assert trait.lay_on_hands_pool == pool_inicial - 10
    assert trait.use_lay_on_hands(pool_inicial + 1) is False


def test_lay_on_hands_reset():
    pj = _pj(level=5)
    trait = apply_paladin(pj)
    trait.use_lay_on_hands(10)
    trait.reset()
    assert trait.lay_on_hands_pool == 5 * 5


# --- Divine Smite ------------------------------------------------------------

def test_divine_smite_gasta_slot_y_aplica_dano():
    pj = _pj(level=5)
    apply_paladin(pj)
    smite = [a for a in pj.actions if isinstance(a, DivineSmiteAction)][0]
    ctx = SimpleNamespace(actor=pj, log=[])
    pj.spell_slots.actuales = [4, 3, 0, 0, 0]
    assert smite.can_use(ctx) is True
    smite.execute(ctx)
    assert pj.spell_slots.actuales[0] == 3  # gastó slot nivel 1


# --- Channel Divinity --------------------------------------------------------

def test_channel_divinity_gasta_uso():
    pj = _pj(level=3)
    apply_paladin(pj)
    trait = [t for t in pj.traits if isinstance(t, PaladinFeatures)][0]
    assert trait.channel_divinity_current == channel_divinity_uses(3)
    trait.channel_divinity_current -= 1
    assert trait.channel_divinity_current == 1


# --- Divine Sense ------------------------------------------------------------

def test_divine_sense_uso_limitado():
    pj = _pj(level=1)
    trait = apply_paladin(pj)
    assert trait.can_divine_sense() is True
    ctx = SimpleNamespace(log=[])
    assert trait.use_divine_sense(ctx) is True
    assert trait.divine_sense_used == 1
    assert trait.use_divine_sense(ctx) is True
    assert trait.divine_sense_used == 2
    assert trait.can_divine_sense() is False


# --- Reset -------------------------------------------------------------------

def test_reset_limpia_estado():
    pj = _pj(level=5)
    trait = apply_paladin(pj)
    trait.divine_sense_used = 1
    trait.lay_on_hands_pool = 0
    trait.channel_divinity_current = 0
    trait.divine_sense_active = True
    trait.reset()
    assert trait.divine_sense_used == 0
    assert trait.lay_on_hands_pool == 5 * 5
    assert trait.channel_divinity_current == channel_divinity_uses(5)
    assert trait.divine_sense_active is False


# --- Spellcasting: slots y preparados ----------------------------------------

def test_spell_slots_tabla_phb():
    from dnd_sim.core.classes.paladin import PALADIN_SPELL_SLOTS
    assert PALADIN_SPELL_SLOTS[1] == (0, 0, 0, 0, 0)
    assert PALADIN_SPELL_SLOTS[2] == (2, 0, 0, 0, 0)
    assert PALADIN_SPELL_SLOTS[5] == (4, 2, 0, 0, 0)
    assert PALADIN_SPELL_SLOTS[9] == (4, 3, 2, 0, 0)
    assert PALADIN_SPELL_SLOTS[17] == (4, 3, 3, 3, 1)


# --- Fighting Styles disponibles ---------------------------------------------

def test_fighting_styles_validos():
    from dnd_sim.core.classes.paladin import PALADIN_STYLES
    assert set(PALADIN_STYLES) == {
        "Blessed Warrior", "Defense", "Dueling", "Great Weapon Fighting",
        "Interception", "Protection", "Two-Weapon Fighting"
    }


# --- Helpers -----------------------------------------------------------------

from functools import partial
from types import SimpleNamespace
_pj = partial(pj, "gallardo", level=None)


def _ctx(actor, combatants=None, round_=1):
    return SimpleNamespace(
        actor=actor,
        combatants=combatants or [actor],
        round=round_,
        rng=random.Random(0),
        log=[],
    )


from typing import Any
from types import SimpleNamespace
from functools import partial