"""Eye for Weakness (Inquisitive 17): +3d6 aparte del pool de Sneak."""
from __future__ import annotations

from unittest.mock import patch

from dnd_sim import Monster, apply_rogue
from dnd_sim.rules.classes.rogue.subclasses import apply_inquisitive
import dnd_sim.rules.classes.rogue.features as rogue_features

from helpers import RngMax, contexto, pj_picaro


def _preparar(level=17, *, marcar=True):
    pj = pj_picaro(level=level)
    apply_rogue(pj, level=level)
    trait = apply_inquisitive(pj, level=level)
    objetivo = Monster(name="Enemigo", max_hp=500, ac=10)
    otro = Monster(name="Otro", max_hp=500, ac=10)
    ctx = contexto(pj, [pj, objetivo, otro], seed=0)
    if marcar:
        trait.marcar(objetivo, ctx)
    rogue = next(t for t in pj.traits if hasattr(t, "extra_attack_damage"))
    return pj, rogue, trait, objetivo, otro, ctx


def _dano(pj, rogue, objetivo, ctx, *, crit=False, eleccion=()):
    with patch.object(rogue_features, "pick",
                      lambda rng, opciones: eleccion):
        return rogue.extra_attack_damage(
            pj, objetivo, pj.attacks[0], crit=crit, ctx=ctx, rng=RngMax(),
            atk=pj.attacks[0])


def test_eye_for_weakness_suma_3d6_al_sneak_marcado():
    pj, rogue, _, objetivo, _, ctx = _preparar()
    # 9d6 de Sneak + 3d6 de Eye for Weakness.
    assert _dano(pj, rogue, objetivo, ctx) == 72


def test_eye_for_weakness_no_aplica_sin_marca():
    pj, rogue, _, objetivo, _, ctx = _preparar(marcar=False)
    ctx.ataque_con_ventaja = True
    assert _dano(pj, rogue, objetivo, ctx) == 54


def test_eye_for_weakness_no_aplica_a_nivel_16():
    pj, rogue, trait, objetivo, _, ctx = _preparar(level=16)
    trait.marcar(objetivo, ctx)
    assert _dano(pj, rogue, objetivo, ctx) == 48


def test_eye_for_weakness_no_aplica_a_otro_objetivo():
    pj, rogue, trait, objetivo, otro, ctx = _preparar()
    ctx.ataque_con_ventaja = True
    assert _dano(pj, rogue, otro, ctx) == 54


def test_eye_for_weakness_no_apila_si_falta_el_sneak():
    pj, rogue, _, objetivo, _, ctx = _preparar(marcar=False)
    assert _dano(pj, rogue, objetivo, ctx) == 0


def test_eye_for_weakness_se_duplica_en_critico():
    pj, rogue, _, objetivo, _, ctx = _preparar()
    assert _dano(pj, rogue, objetivo, ctx, crit=True) == 144


def test_eye_for_weakness_sobrevive_a_cunning_strike_que_agota_el_pool():
    pj, rogue, trait, objetivo, _, ctx = _preparar()
    # Knock Out (6) + Obscure (3) gastan los 9d6: queda solo el 3d6 aparte.
    assert _dano(pj, rogue, objetivo, ctx,
                 eleccion=("obscure", "knock_out")) == 18
    assert rogue._cunning_pendiente == ("obscure", "knock_out")


def test_eye_for_weakness_no_es_sacrificable_ni_cuenta_para_el_limite():
    pj, rogue, _, objetivo, _, ctx = _preparar()
    vistos = []

    def _pick(rng, opciones):
        vistos.append(opciones)
        return ("obscure", "knock_out")

    with patch.object(rogue_features, "pick", _pick):
        rogue.extra_attack_damage(
            pj, objetivo, pj.attacks[0], crit=False, ctx=ctx, rng=RngMax(),
            atk=pj.attacks[0])
    assert all(len(opcion) <= 2 for opcion in vistos[0])
    assert ("obscure", "knock_out") in vistos[0]
    # El 3d6 extra no aparece como coste: el maximo sigue siendo 9d6.
    assert all(sum({"poison": 1, "trip": 1, "withdraw": 1, "daze": 2,
                    "obscure": 3, "knock_out": 6}[e] for e in opcion) <= 9
               for opcion in vistos[0])
