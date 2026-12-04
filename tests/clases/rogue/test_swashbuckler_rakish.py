"""Tests de Rakish Audacity (Swashbuckler 3)."""
from __future__ import annotations

import random

import pytest

from dnd_sim import Monster
from dnd_sim.core.enums import AttackRange
from dnd_sim.engine.combat.encounter import roll_initiative
from dnd_sim.model.attack import Attack
from dnd_sim.rules.classes.rogue import apply_rogue
import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.swashbuckler as swash_mod
from dnd_sim.rules.classes.rogue.subclasses.swashbuckler import (
    apply_swashbuckler)

from helpers import RngExplota, abilities, aliado, contexto, pj_picaro


def _preparar(level=3, *, cha=16, extra=()):
    pj = pj_picaro(level=level)
    pj.abilities = abilities("fisico14", cha=cha)
    rogue = apply_rogue(pj, level=level)
    trait = apply_swashbuckler(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo, *extra], seed=0)
    ctx.ataque_con_ventaja = False
    ctx.ataque_con_desventaja = False
    ctx.sneak_atk = pj.attacks[0]
    ctx.sneak_rango = AttackRange.MELEE
    return pj, rogue, trait, objetivo, ctx


def _daga():
    return Attack("Daga", "1d4", ability="dex", properties={"finesse"})


def test_rakish_audacity_suma_carisma_a_la_iniciativa():
    pj = pj_picaro(level=5)
    pj.abilities = abilities("fisico14", cha=16)
    apply_rogue(pj, level=5)
    apply_swashbuckler(pj, level=5)
    resultado = roll_initiative([pj], random.Random(0))[0]
    base = pj_picaro(level=5)
    base.abilities = abilities("fisico14", cha=16)
    apply_rogue(base, level=5)
    esperado = roll_initiative([base], random.Random(0))[0]
    assert resultado.initiative == esperado.initiative + 3


def test_rakish_audacity_no_resta_con_carisma_negativo():
    pj = pj_picaro(level=5)
    pj.abilities = abilities("fisico14", cha=8)
    apply_rogue(pj, level=5)
    trait = apply_swashbuckler(pj, level=5)
    assert trait.bonus_iniciativa(rng=RngExplota()) == 0


def test_rakish_audacity_no_existe_antes_del_nivel_3():
    pj = pj_picaro(level=2)
    pj.abilities = abilities("fisico14", cha=16)
    apply_rogue(pj, level=2)
    trait = swash_mod.SwashbucklerFeatures(name="Swashbuckler", level=2)
    trait.owner = pj
    assert trait.bonus_iniciativa() == 0


def test_a_solas_sin_otras_criaturas_no_consume_rng(monkeypatch):
    _, _, trait, objetivo, ctx = _preparar()
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))

    assert trait.marca_permite_sneak(objetivo, ctx)


def test_a_solas_con_criaturas_pick_incluye_a_solas(monkeypatch):
    _, _, trait, objetivo, ctx = _preparar(extra=[aliado("Aliado")])
    vistas = []

    def _pick(rng, opciones):
        vistas.append(tuple(opciones))
        return "a solas"

    monkeypatch.setattr(swash_mod, "pick", _pick)

    assert trait.marca_permite_sneak(objetivo, ctx)
    assert vistas == [("a solas", ctx.combatants[2])]


def test_a_solas_falla_si_el_pick_elige_una_criatura(monkeypatch):
    _, _, trait, objetivo, ctx = _preparar(extra=[aliado("Aliado")])
    monkeypatch.setattr(swash_mod, "pick", lambda rng, opciones: opciones[1])

    assert not trait.marca_permite_sneak(objetivo, ctx)


def test_rakish_no_permite_sneak_con_desventaja(monkeypatch):
    _, _, trait, objetivo, ctx = _preparar()
    ctx.ataque_con_desventaja = True
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))

    assert not trait.marca_permite_sneak(objetivo, ctx)


def test_rakish_solo_permite_sneak_cuerpo_a_cuerpo(monkeypatch):
    _, _, trait, objetivo, ctx = _preparar()
    ctx.sneak_rango = AttackRange.RANGED
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))

    assert not trait.marca_permite_sneak(objetivo, ctx)


def test_rakish_solo_permite_sneak_con_arma_finesse(monkeypatch):
    _, _, trait, objetivo, ctx = _preparar()
    ctx.sneak_atk = Attack("Espada", "1d8", ability="str")
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))

    assert not trait.marca_permite_sneak(objetivo, ctx)


def test_rakish_no_permite_sneak_si_ya_se_uso_este_turno(monkeypatch):
    _, rogue, trait, objetivo, ctx = _preparar()
    rogue.sneak_used_this_turn = True
    monkeypatch.setattr(swash_mod, "pick", lambda *a: pytest.fail("RNG"))

    assert not trait.marca_permite_sneak(objetivo, ctx)


def test_rakish_activa_sneak_a_solas_en_el_ataque():
    pj, rogue, trait, objetivo, ctx = _preparar(level=5)

    dano = rogue.extra_attack_damage(
        pj, objetivo, AttackRange.MELEE, ctx=ctx, rng=random.Random(0),
        atk=pj.attacks[0])

    assert dano > 0
    assert ctx.sneak_en_este_ataque
    assert rogue.sneak_aplicado


def test_con_ventaja_no_se_evalua_rakish(monkeypatch):
    pj, rogue, trait, objetivo, ctx = _preparar(level=5)
    ctx.ataque_con_ventaja = True
    monkeypatch.setattr(trait, "marca_permite_sneak",
                        lambda *a: pytest.fail("no debe consultarse"))

    dano = rogue.extra_attack_damage(
        pj, objetivo, AttackRange.MELEE, ctx=ctx, rng=random.Random(0),
        atk=pj.attacks[0])

    assert dano > 0


def test_con_aliado_capaz_no_se_evalua_rakish(monkeypatch):
    pj, rogue, trait, objetivo, ctx = _preparar(
        level=5, extra=[aliado("Aliado")])
    monkeypatch.setattr(rogue_features, "_condicion_posicional",
                        lambda *a: True)
    monkeypatch.setattr(trait, "marca_permite_sneak",
                        lambda *a: pytest.fail("no debe consultarse"))

    dano = rogue.extra_attack_damage(
        pj, objetivo, AttackRange.MELEE, ctx=ctx, rng=random.Random(0),
        atk=pj.attacks[0])

    assert dano > 0


def test_rakish_no_da_sneak_a_distancia():
    pj, rogue, _, objetivo, ctx = _preparar(level=5)
    daga = _daga()

    dano = rogue.extra_attack_damage(
        pj, objetivo, AttackRange.RANGED, ctx=ctx, rng=RngExplota(),
        atk=daga)

    assert dano == 0


def test_un_picaro_sin_swashbuckler_no_recibe_el_sneak_a_solas():
    pj = pj_picaro(level=5)
    pj.abilities = abilities("fisico14", cha=16)
    rogue = apply_rogue(pj, level=5)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    ctx.ataque_con_ventaja = False
    ctx.ataque_con_desventaja = False

    dano = rogue.extra_attack_damage(
        pj, objetivo, AttackRange.MELEE, ctx=ctx, rng=RngExplota(),
        atk=pj.attacks[0])

    assert dano == 0
