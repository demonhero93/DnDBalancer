"""Clase Rogue (Pícaro): registro, apply y tablas de nivel."""

from __future__ import annotations

import pytest
from dnd_sim import apply_class
from dnd_sim.core.classes import (
    ROGUE_ASI_LEVELS,
    ROGUE_EPIC_BOON_LEVEL,
    ROGUE_FEATURES,
    ROGUE_SKILLS,
    ROGUE_SUBCLASS_FEATURE_LEVELS,
    ROGUE_SUBCLASS_LEVEL,
    cunning_strike_max_effects,
    expertise_count,
    rogue_weapon_mastery_count,
    sneak_attack_dice,
    stroke_of_luck_uses,
)
from dnd_sim.rules.classes import CLASSES, apply_rogue
from dnd_sim.rules.classes.rogue import ROGUE_CLASS, RogueFeatures
from helpers import _firmas, pj_picaro


def test_clase_rogue_esta_registrada_con_sus_ocho_subclases():
    assert "rogue" in CLASSES
    assert CLASSES["rogue"] is ROGUE_CLASS
    assert set(CLASSES["rogue"].subclasses) == {
        "assassin",
        "inquisitive",
        "mastermind",
        "phantom",
        "scout",
        "soulknife",
        "swashbuckler",
        "thief",
        "arcane_trickster",
    }


def test_apply_class_rogue_sin_subclase_equivalente_a_apply_rogue(monkeypatch):
    import random

    import dnd_sim.rules.classes.rogue.features as rogue_mod

    a = pj_picaro()
    b = pj_picaro()
    monkeypatch.setattr(rogue_mod, "_RNG_CREACION", random.Random(0))
    apply_class(a, "rogue", skills=("stealth", "perception"))
    monkeypatch.setattr(rogue_mod, "_RNG_CREACION", random.Random(0))
    apply_rogue(b, skills=("stealth", "perception"))
    assert _firmas(a) == _firmas(b)


def test_apply_rogue_anade_el_rasgo_picaro():
    pj = pj_picaro(level=7)
    trait = apply_rogue(pj)
    assert isinstance(trait, RogueFeatures)
    assert trait.level == 7
    assert trait in pj.traits


def test_apply_rogue_asigna_salvaciones_de_destreza_e_inteligencia():
    pj = pj_picaro()
    apply_rogue(pj)
    assert pj.save_proficiencies == {"dex", "int"}


def test_apply_rogue_anade_herramientas_de_ladron():
    pj = pj_picaro()
    apply_rogue(pj)
    assert "thieves-tools" in pj.tool_proficiencies


def test_apply_rogue_acepta_las_habilidades_de_la_lista():
    pj = pj_picaro()
    apply_rogue(pj, skills=("Stealth", "sleight of hand", "perception"))
    assert {"stealth", "sleight-of-hand", "perception"} <= pj.skill_proficiencies


def test_apply_rogue_rechaza_habilidades_fuera_de_la_lista():
    with pytest.raises(ValueError, match="no es una habilidad"):
        apply_rogue(pj_picaro(), skills=("arcana",))


def test_apply_rogue_sin_subclase_es_valido_a_cualquier_nivel():
    for level in (1, 3, 11, 20):
        assert apply_rogue(pj_picaro(level=level)).level == level


def test_subclase_de_rogue_inexistente_da_value_error():
    with pytest.raises(ValueError, match="no es una subclase"):
        apply_class(pj_picaro(), "rogue", "unknown_subclass")


def test_sneak_attack_dados_por_nivel():
    assert [sneak_attack_dice(n) for n in (1, 2, 3, 4, 5, 20)] == [1, 1, 2, 2, 3, 10]


def test_expertise_cuenta_por_nivel():
    assert expertise_count(1) == 2
    assert expertise_count(5) == 2
    assert expertise_count(6) == 4


def test_maestria_de_armas_siempre_dos():
    assert [rogue_weapon_mastery_count(n) for n in (1, 10, 20)] == [2, 2, 2]


def test_cunning_strike_maximo_de_efectos_por_nivel():
    assert cunning_strike_max_effects(10) == 1
    assert cunning_strike_max_effects(11) == 2


def test_stroke_of_luck_solo_en_nivel_20():
    assert stroke_of_luck_uses(19) == 0
    assert stroke_of_luck_uses(20) == 1


def test_tablas_de_nivel_del_rogue():
    assert set(ROGUE_FEATURES) == set(range(1, 21))
    assert ROGUE_ASI_LEVELS == (4, 8, 10, 12, 16)
    assert ROGUE_EPIC_BOON_LEVEL == 19
    assert ROGUE_SUBCLASS_LEVEL == 3
    assert ROGUE_SUBCLASS_FEATURE_LEVELS == (3, 9, 13, 17)
    assert "stealth" in ROGUE_SKILLS and "sleight-of-hand" in ROGUE_SKILLS
    assert len(ROGUE_SKILLS) == 10


# --- O18b: competencias y datos -------------------------------------------


def test_apply_rogue_elige_dos_expertise_al_azar_entre_las_competentes():
    pj = pj_picaro(level=5)
    trait = apply_rogue(pj, skills=("stealth", "perception", "insight"))
    assert len(trait.expertise) == 2
    assert set(trait.expertise) <= {"stealth", "perception", "insight"}
    assert set(trait.expertise) == pj.skill_expertise


def test_apply_rogue_desde_nivel_6_permite_cuatro_expertise():
    pj = pj_picaro(level=6)
    trait = apply_rogue(
        pj,
        skills=("stealth", "perception", "insight", "deception"),
        expertise=("stealth", "perception", "insight", "deception"),
    )
    assert len(trait.expertise) == 4


def test_apply_rogue_rechaza_expertise_sin_competencia_previa():
    with pytest.raises(ValueError, match="requiere competencia previa"):
        apply_rogue(pj_picaro(), skills=("stealth",), expertise=("perception",))


def test_apply_rogue_rechaza_expertise_por_encima_del_cupo():
    with pytest.raises(ValueError, match="Expertise permite 2"):
        apply_rogue(
            pj_picaro(level=5),
            skills=("stealth", "perception", "insight"),
            expertise=("stealth", "perception", "insight"),
        )


def test_apply_rogue_asigna_maestria_a_dos_armas_o_menos():
    pj = pj_picaro()
    trait = apply_rogue(pj)
    assert trait.maestrias == ["Daga"]
    assert pj.attacks[0].mastery == "nick"


def test_reliable_talent_aplica_suelo_10_en_habilidades_competentes():
    from dnd_sim.rules.roll_modifiers import CheckModifiers

    pj = pj_picaro(level=7)
    trait = apply_rogue(pj, skills=("stealth",), expertise=("stealth",))
    mods = CheckModifiers()
    trait.modify_check_modifiers(mods, pj, "dex", "stealth")
    assert mods.minimum_total == 10 + pj.skill_bonus("stealth")


def test_reliable_talent_no_aplica_antes_del_nivel_7_ni_sin_competencia():
    from dnd_sim.rules.roll_modifiers import CheckModifiers

    pj = pj_picaro(level=6)
    trait = apply_rogue(pj, skills=("stealth",))
    mods = CheckModifiers()
    trait.modify_check_modifiers(mods, pj, "dex", "stealth")
    assert mods.minimum_total is None

    pj2 = pj_picaro(level=7)
    trait2 = apply_rogue(pj2, skills=("stealth",))
    mods2 = CheckModifiers()
    trait2.modify_check_modifiers(mods2, pj2, "dex", "arcana")
    assert mods2.minimum_total is None


def test_slippery_mind_anade_salvaciones_de_sabiduria_y_carisma():
    pj = pj_picaro(level=14)
    apply_rogue(pj)
    assert pj.save_proficiencies == {"dex", "int"}
    pj15 = pj_picaro(level=15)
    apply_rogue(pj15)
    assert pj15.save_proficiencies == {"dex", "int", "wis", "cha"}


def test_datos_sin_efecto_del_picaro_estan_congelados():
    from dnd_sim.core.classes import ROGUE_CUNNING_ACTIONS

    # Thieves' Cant, armadura ligera y competencias de arma no tienen
    # mecánica; Dash y Disengage se congelan como dato hasta que exista
    # movimiento (TODO.md).
    assert "dash" in ROGUE_CUNNING_ACTIONS
    assert "disengage" in ROGUE_CUNNING_ACTIONS
    assert "Thieves' Cant" in ROGUE_FEATURES[1]
    assert "Weapon Mastery" in ROGUE_FEATURES[1]
