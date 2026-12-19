"""Psychic Blades (Soulknife 3): hoja psíquica y ataque adicional."""
from __future__ import annotations

import dnd_sim.rules.classes.rogue.features as rogue_features
import dnd_sim.rules.classes.rogue.subclasses.soulknife as soulknife_mod

from dnd_sim import Monster, apply_rogue
from dnd_sim.core.enums import AttackRange, DamageType

from dnd_sim.rules.classes.rogue.subclasses.soulknife import (
    PsychicBladeBonusAction, apply_soulknife, hoja_psiquica)

from helpers import RngExplota, RngMax, contexto, pj_picaro


def _preparar(level=3, *, enemigos=1):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_soulknife(pj, level=level)
    rivales = [Monster(name=f"Rival{i}", max_hp=100, ac=10)
               for i in range(enemigos)]
    ctx = contexto(pj, [pj, *rivales], seed=7)
    rogue = next(t for t in pj.traits if hasattr(t, "extra_attack_damage"))
    return pj, rogue, trait, rivales, ctx


def test_la_hoja_psiquica_es_un_arma_magica_finesse_arrojadiza():
    hoja = hoja_psiquica()
    assert hoja.name == "Hoja Psíquica"
    assert hoja.damage == "1d6"
    assert hoja.damage_type is DamageType.PSYCHIC
    assert hoja.magical
    assert hoja.range_type is AttackRange.MELEE_OR_RANGED
    assert {"finesse", "thrown"} <= hoja.properties


def test_soulknife_anade_una_sola_hoja_a_sus_armas_dinamicas():
    pj, _rogue, _trait, _rivales, _ctx = _preparar()
    hojas = [a for a in pj.dynamic_weapons if a.name == "Hoja Psíquica"]
    assert len(hojas) == 1


def test_un_picaro_sin_soulknife_no_ve_la_hoja():
    pj = pj_picaro(level=5)
    apply_rogue(pj, level=5)
    assert not [a for a in pj.dynamic_weapons if a.name == "Hoja Psíquica"]


def test_con_una_sola_arma_el_pick_no_consume_rng():
    pj, _rogue, _trait, _rivales, _ctx = _preparar()
    pj.weapons = []
    from dnd_sim.core.randomness import pick
    assert pick(RngExplota(), list(pj.dynamic_weapons)).name == "Hoja Psíquica"


def test_la_hoja_finesse_activa_sneak_attack(monkeypatch):
    pj, rogue, _trait, rivales, ctx = _preparar(level=3)
    hoja = next(a for a in pj.dynamic_weapons if a.name == "Hoja Psíquica")
    ctx.ataque_con_ventaja = True
    monkeypatch.setattr(rogue_features, "pick", lambda *a, **k: ())
    dano = rogue.extra_attack_damage(
        pj, rivales[0], hoja, ctx=ctx, rng=RngMax(), atk=hoja)
    assert dano > 0
    assert rogue.sneak_aplicado


def test_la_adicional_no_se_ofrece_sin_haber_atacado_con_la_hoja():
    pj, _rogue, _trait, _rivales, ctx = _preparar()
    accion = next(a for a in pj.actions
                  if isinstance(a, PsychicBladeBonusAction))
    assert not accion.can_use(ctx)


def test_la_adicional_no_se_ofrece_sin_accion_adicional_libre():
    pj, _rogue, trait, rivales, ctx = _preparar()
    hoja = next(a for a in pj.dynamic_weapons if a.name == "Hoja Psíquica")
    trait.after_attack_roll(pj, rivales[0], hoja, True, ctx=ctx)
    ctx.resources.bonus_action_used = True
    accion = next(a for a in pj.actions
                  if isinstance(a, PsychicBladeBonusAction))
    assert not accion.can_use(ctx)


def test_la_adicional_se_ofrece_tras_atacar_con_la_hoja():
    pj, _rogue, trait, rivales, ctx = _preparar()
    hoja = next(a for a in pj.dynamic_weapons if a.name == "Hoja Psíquica")
    trait.after_attack_roll(pj, rivales[0], hoja, True, ctx=ctx)
    accion = next(a for a in pj.actions
                  if isinstance(a, PsychicBladeBonusAction))
    assert accion.can_use(ctx)


def test_atacar_con_otra_arma_no_habilita_la_adicional():
    pj, _rogue, trait, rivales, ctx = _preparar()
    trait.after_attack_roll(pj, rivales[0], pj.attacks[0], True, ctx=ctx)
    accion = next(a for a in pj.actions
                  if isinstance(a, PsychicBladeBonusAction))
    assert not accion.can_use(ctx)


def test_la_adicional_ataca_con_1d4_y_elige_objetivo(monkeypatch):
    pj, _rogue, trait, rivales, ctx = _preparar()
    hoja = next(a for a in pj.dynamic_weapons if a.name == "Hoja Psíquica")
    trait.after_attack_roll(pj, rivales[0], hoja, True, ctx=ctx)
    usados = []

    def _roll(actor, target, atk, rng, log=None, **kwargs):
        usados.append((actor, target, atk))

    monkeypatch.setattr("dnd_sim.engine.combat.attack_roll", _roll)
    accion = next(a for a in pj.actions
                  if isinstance(a, PsychicBladeBonusAction))
    accion.execute(ctx)
    assert len(usados) == 1
    actor, target, atk = usados[0]
    assert actor is pj and target is rivales[0]
    assert atk.damage == "1d4"
    assert atk.damage_type is DamageType.PSYCHIC


def test_la_adicional_no_cambia_la_lista_del_picaro_base():
    base = pj_picaro(level=5)
    apply_rogue(base, level=5)
    soul = pj_picaro(level=5)
    apply_rogue(soul, level=5)
    apply_soulknife(soul, level=5)
    extra = [type(a).__name__ for a in soul.actions
             if type(a).__name__ not in
             {type(b).__name__ for b in base.actions}]
    assert extra == ["PsychicBladeBonusAction"]
