"""Punto de sustitución del ataque: duck-typing ``sustituir_ataque``.

El motor consulta a los rasgos del atacante (patrón ``resolver_maestria``,
sin hook en HOOK_NAMES). Sin rasgos o con ``None`` el flujo es idéntico y
no consume RNG; un resultado no-None se devuelve sin tirar d20.
"""
from __future__ import annotations

import random

from dnd_sim import Abilities, Monster
from dnd_sim.core.enums import AttackRange
from dnd_sim.engine.combat import attack_roll
from dnd_sim.engine.combat.attack import _sustituir_ataque
from dnd_sim.rules.traits.base import AtaqueSustituido, Trait


from functools import partial

from helpers import abilities_3 as _abilities, pj as _pj_factory
from helpers import RngExplota as _RngExplota

_pj = partial(_pj_factory, "legolas_ranged")


def _blanco() -> Monster:
    return Monster("Blanco", max_hp=50, ac=15, abilities=_abilities())


class _RasgoSinSustitucion(Trait):
    """Define el método pero devuelve None: flujo normal."""

    def sustituir_ataque(self, attacker, target, atk, rango, *,
                         ctx=None, rng=None):
        return None


class _RasgoQueSustituye(Trait):
    def __init__(self, motivo: str = "Prueba"):
        self.motivo = motivo

    def sustituir_ataque(self, attacker, target, atk, rango, *,
                         ctx=None, rng=None):
        return AtaqueSustituido(self.motivo)


def test_sin_rasgo_que_sustituya_devuelve_none_sin_rng():
    pj = _pj()
    assert not any(hasattr(t, "sustituir_ataque") for t in pj.traits)
    resultado = _sustituir_ataque(pj, _blanco(), pj.attacks[0],
                                  AttackRange.RANGED, None, _RngExplota())
    assert resultado is None


def test_rasgo_que_devuelve_none_conserva_el_flujo_y_las_semillas():
    """Sin sustitución real: mismo PV y mismo log con la misma semilla."""
    log_a: list[str] = []
    log_b: list[str] = []
    a = _pj()
    b = _pj()
    b.traits.append(_RasgoSinSustitucion())
    blanco_a, blanco_b = _blanco(), _blanco()

    attack_roll(a, blanco_a, a.attacks[0], random.Random(7), log=log_a)
    attack_roll(b, blanco_b, b.attacks[0], random.Random(7), log=log_b)

    assert blanco_a.hp == blanco_b.hp
    assert log_a == log_b


def test_resultado_sustituido_se_devuelve_sin_tirar_d20():
    pj = _pj()
    pj.traits.append(_RasgoQueSustituye("Piercing Arrow"))
    # RNG que revienta: la sustitución ocurre antes de tocar el d20.
    resultado = attack_roll(pj, _blanco(), pj.attacks[0], _RngExplota())
    assert isinstance(resultado, AtaqueSustituido)
    assert resultado.motivo == "Piercing Arrow"
