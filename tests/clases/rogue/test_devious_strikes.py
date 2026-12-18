"""Devious Strikes (Daze, Knock Out, Obscure) y Stroke of Luck."""

from __future__ import annotations

from types import SimpleNamespace

import dnd_sim.rules.classes.rogue.features as rogue_features
from dnd_sim import CheckResult, Condition, Monster, SaveResult, inflict_damage
from dnd_sim.rules.classes.rogue import apply_rogue
from helpers import contexto, pj_picaro, stub_salvacion


def _preparar(level=14, *, kit=False):
    pj = pj_picaro(level=level)
    trait = apply_rogue(pj, poisoner_kit=kit)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo], seed=0)
    ctx.ataque_con_ventaja = True
    return pj, trait, objetivo, ctx


def _opciones(monkeypatch, objetivo, trait):
    vistos = []

    def _pick(rng, opciones):
        vistos.append(opciones)
        return opciones[0]

    monkeypatch.setattr(rogue_features, "pick", _pick)
    trait._elegir_cunning_strike(objetivo, object())
    return vistos[0]


def test_devious_strikes_solo_desde_nivel_14(monkeypatch):
    _, trait13, objetivo, _ = _preparar(level=13)
    assert all("daze" not in o for o in _opciones(monkeypatch, objetivo, trait13))
    _, trait14, objetivo14, _ = _preparar(level=14)
    opciones = _opciones(monkeypatch, objetivo14, trait14)
    assert ("daze",) in opciones
    assert ("obscure",) in opciones
    assert ("knock_out",) in opciones


def test_knock_out_aplica_inconsciente_con_repeticion_y_fin_al_dano(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=14)
    trait._cunning_pendiente = ("knock_out",)
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(False))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert objetivo.conditions.has(Condition.UNCONSCIOUS)
    instancia = next(
        i for i in objetivo.conditions.instances if i.condition is Condition.UNCONSCIOUS
    )
    assert instancia.ends_on_damage is True
    assert instancia.repeat_save.ability == "con"
    assert instancia.remaining_rounds == 10

    inflict_damage(objetivo, 5, source=pj, ctx=ctx)
    assert not objetivo.conditions.has(Condition.UNCONSCIOUS)


def test_obscure_cega_hasta_el_final_de_su_siguiente_turno(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=14)
    trait._cunning_pendiente = ("obscure",)
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(False))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert objetivo.conditions.has(Condition.BLINDED)
    instancia = next(i for i in objetivo.conditions.instances if i.condition is Condition.BLINDED)
    assert instancia.remaining_rounds == 1


def test_daze_limita_el_siguiente_turno_del_objetivo(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=14)
    trait._cunning_pendiente = ("daze",)
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(False))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert objetivo in trait._daze_targets

    monkeypatch.setattr(rogue_features, "pick", lambda *a: "accion")
    ctx.resources = SimpleNamespace(action_used=False, bonus_action_used=False, movement_used=False)
    trait.on_any_turn_start(objetivo, ctx)
    assert ctx.resources.action_used is False
    assert ctx.resources.bonus_action_used is True
    assert ctx.resources.movement_used is True
    assert objetivo not in trait._daze_targets


def test_daze_no_limita_si_supera_la_salvacion(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=14)
    trait._cunning_pendiente = ("daze",)
    monkeypatch.setattr(rogue_features, "saving_throw", stub_salvacion(True))
    trait.after_dealing_hit(objetivo, pj, None, ctx=ctx, damage=10)
    assert objetivo not in trait._daze_targets


def test_costes_de_devious_strikes():
    from dnd_sim.core.classes import ROGUE_CUNNING_STRIKES

    assert ROGUE_CUNNING_STRIKES["daze"] == 2
    assert ROGUE_CUNNING_STRIKES["obscure"] == 3
    assert ROGUE_CUNNING_STRIKES["knock_out"] == 6


# --- Stroke of Luck --------------------------------------------------------


def test_golpe_de_suerte_convierte_un_ataque_fallido_en_critico(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=20)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    resultado = trait.golpe_de_suerte(
        pj, objetivo, pj.attacks[0], None, roll=2, total=12, ca=15, hit=False, ctx=ctx, rng=ctx.rng
    )
    assert resultado == (True, 30, True)
    assert trait.stroke_used is True


def test_golpe_de_suerte_solo_desde_nivel_20_y_una_vez(monkeypatch):
    pj, trait, objetivo, ctx = _preparar(level=19)
    assert (
        trait.golpe_de_suerte(
            pj,
            objetivo,
            pj.attacks[0],
            None,
            roll=2,
            total=12,
            ca=15,
            hit=False,
            ctx=ctx,
            rng=ctx.rng,
        )
        is None
    )

    pj20, trait20, objetivo20, ctx20 = _preparar(level=20)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    assert (
        trait20.golpe_de_suerte(
            pj20,
            objetivo20,
            pj20.attacks[0],
            None,
            roll=2,
            total=12,
            ca=15,
            hit=False,
            ctx=ctx20,
            rng=ctx20.rng,
        )
        is not None
    )
    assert (
        trait20.golpe_de_suerte(
            pj20,
            objetivo20,
            pj20.attacks[0],
            None,
            roll=2,
            total=12,
            ca=15,
            hit=False,
            ctx=ctx20,
            rng=ctx20.rng,
        )
        is None
    )


def test_golpe_de_suerte_en_prueba_de_caracteristica(monkeypatch):
    pj, trait, _, ctx = _preparar(level=20)
    resultado = CheckResult(
        ability="dex",
        dc=15,
        rolls=[3],
        bonus=4,
        total=7,
        success=False,
        mode="normal",
        skill="stealth",
    )
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    nuevo = trait.after_failed_check(pj, "dex", resultado, ctx)
    assert nuevo.rolls == [20]
    assert nuevo.total == 24
    assert nuevo.success is True


def test_golpe_de_suerte_en_salvacion(monkeypatch):
    pj, trait, _, ctx = _preparar(level=20)
    resultado = SaveResult(
        ability="dex", dc=15, rolls=[2], bonus=3, total=5, success=False, mode="normal"
    )
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    nuevo = trait.after_failed_save(pj, "dex", resultado, ctx)
    assert nuevo.rolls == [20]
    assert nuevo.total == 23
    assert nuevo.success is True


def test_golpe_de_suerte_se_restablece_en_reset(monkeypatch):
    pj, trait, _, ctx = _preparar(level=20)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    trait.golpe_de_suerte(
        pj,
        Monster(name="M", max_hp=10, ac=10),
        pj.attacks[0],
        None,
        roll=1,
        total=5,
        ca=10,
        hit=False,
        ctx=ctx,
        rng=ctx.rng,
    )
    assert trait.stroke_used is True
    trait.reset()
    assert trait.stroke_used is False


def test_golpe_de_suerte_se_integra_en_la_tirada_de_ataque(monkeypatch):
    import dnd_sim.engine.combat.attack as attack_mod
    from dnd_sim.engine.combat.attack import attack_roll

    pj = pj_picaro(level=20)
    apply_rogue(pj)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=15)
    ctx = contexto(pj, [pj, objetivo], seed=0, verbose=True)
    monkeypatch.setattr(rogue_features, "pick", lambda *a: "si")
    monkeypatch.setattr(attack_mod, "roll_d20", lambda *a, **k: SimpleNamespace(value=1, rolls=[1]))
    hp_antes = objetivo.hp
    attack_roll(pj, objetivo, pj.attacks[0], ctx.rng, ctx.log, ctx=ctx)
    assert objetivo.hp < hp_antes
    assert any("Golpe de Suerte" in linea for linea in ctx.log)
