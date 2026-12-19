"""Tokens of the Departed (Phantom 9): trinkets y ventaja en CON."""
from __future__ import annotations

from unittest.mock import patch

from dnd_sim import Monster, apply_rogue
from dnd_sim.core.classes.rogue import tokens_of_the_departed_max
from dnd_sim.core.enums import DamageType
from dnd_sim.rules.classes.rogue.subclasses import apply_phantom
from dnd_sim.rules.damage import inflict_damage
from dnd_sim.rules.roll_modifiers import save_modifiers

import dnd_sim.rules.classes.rogue.subclasses.phantom as phantom_mod

from helpers import RngExplota, RngMax, contexto, pj_picaro


def _preparar(level=9, enemigos=2):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_phantom(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=12)
               for i in range(enemigos)]
    ctx = contexto(pj, [pj, *rivales], seed=7)
    return pj, trait, rivales, ctx


def test_tokens_no_crea_trinkets_antes_del_nivel_9():
    pj, trait, rivales, ctx = _preparar(level=8)
    ctx.rng = RngExplota()
    trait.on_creature_death(rivales[0], ctx=ctx, rng=ctx.rng)
    assert trait.trinkets == 0


def test_tokens_no_crea_trinket_con_la_reaccion_gastada():
    pj, trait, rivales, ctx = _preparar()
    pj.state.reaction_used = True
    ctx.rng = RngExplota()
    trait.on_creature_death(rivales[0], ctx=ctx, rng=ctx.rng)
    assert trait.trinkets == 0


def test_tokens_no_crea_trinket_al_morir_el_propio_phantom():
    pj, trait, _, ctx = _preparar()
    ctx.rng = RngExplota()
    trait.on_creature_death(pj, ctx=ctx, rng=ctx.rng)
    assert trait.trinkets == 0


def test_tokens_no_crea_trinket_con_el_maximo_alcanzado():
    pj, trait, rivales, ctx = _preparar()
    trait.trinkets = tokens_of_the_departed_max(9)
    ctx.rng = RngExplota()
    trait.on_creature_death(rivales[0], ctx=ctx, rng=ctx.rng)
    assert trait.trinkets == tokens_of_the_departed_max(9)


def test_tokens_usa_la_reaccion_y_crea_un_trinket():
    pj, trait, rivales, ctx = _preparar()
    with patch.object(phantom_mod, "pick", lambda rng, opciones: "si"):
        trait.on_creature_death(rivales[0], ctx=ctx, rng=RngMax())
    assert trait.trinkets == 1
    assert pj.state.reaction_used is True


def test_tokens_puede_rechazar_el_trinket_sin_gastar_la_reaccion():
    pj, trait, rivales, ctx = _preparar()
    with patch.object(phantom_mod, "pick", lambda rng, opciones: "no"):
        trait.on_creature_death(rivales[0], ctx=ctx, rng=RngMax())
    assert trait.trinkets == 0
    assert pj.state.reaction_used is False


def test_tokens_se_crea_al_morir_otra_criatura_por_dano():
    pj, trait, rivales, ctx = _preparar()
    caido = rivales[0]
    with patch.object(phantom_mod, "pick", lambda rng, opciones: "si"):
        inflict_damage(caido, caido.hp, DamageType.SLASHING,
                       source=pj, ctx=ctx, rng=ctx.rng)
    assert caido.alive is False
    assert trait.trinkets == 1


def test_tokens_reset_borra_los_trinkets():
    pj, trait, _, _ = _preparar()
    trait.trinkets = 2
    trait.reset()
    assert trait.trinkets == 0


def test_tokens_da_ventaja_en_salvaciones_de_constitucion():
    pj, trait, _, ctx = _preparar()
    trait.trinkets = 1
    mods = save_modifiers(pj, "con", ctx=ctx)
    assert "Tokens of the Departed" in mods.advantage_sources


def test_tokens_no_da_ventaja_en_otras_salvaciones_ni_sin_trinket():
    pj, trait, _, ctx = _preparar()
    trait.trinkets = 1
    assert "Tokens of the Departed" not in save_modifiers(
        pj, "dex", ctx=ctx).advantage_sources
    trait.trinkets = 0
    assert "Tokens of the Departed" not in save_modifiers(
        pj, "con", ctx=ctx).advantage_sources


def test_tokens_ventaja_en_salvaciones_de_muerte_es_dato_sin_efecto():
    pj, _, _, _ = _preparar()
    assert not hasattr(pj, "death_saves")
