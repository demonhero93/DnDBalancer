"""Reacciones del bando defensor (Warding, Runic Shield, Cloud Rune)."""
from __future__ import annotations

from types import SimpleNamespace
from typing import Any


def _bando_del(target: Any, ctx: Any) -> list:
    """``target`` más sus aliados vivos del contexto (sin RNG).

    Misma enumeración que ``reduce_damage_to_allies``: ``ctx.combatants``
    sin el propio objetivo, sin muertos y sin hostiles según
    ``is_hostile_to``. Sin ``target`` la lista queda vacía; sin
    ``combatants`` solo va el objetivo.
    """
    if target is None:
        return []
    candidatos = [target]
    hostil = getattr(target, "is_hostile_to", None)
    for otro in getattr(ctx, "combatants", None) or []:
        if otro is target or otro is None:
            continue
        if not getattr(otro, "alive", True):
            continue
        if hostil is not None and hostil(otro):
            continue
        candidatos.append(otro)
    return candidatos


def _repetir_d20_del_bando(target: Any, attacker: Any, rango: Any, *,
                           bonus: int, ctx: Any, rng: Any,
                           atk: Any = None, log: Any = None) -> Any:
    """Primera repetición de d20 que el bando del defensor fuerza.

    Runic Shield (Rune Knight): duck-typing SIN entrada en
    ``HOOK_NAMES`` (patrón ``_sustituir_ataque``) — el motor solo mira
    si el rasgo define ``repetir_d20``. Se consulta en el mismo punto
    que Warding Maneuver y solo si el golpe iba a entrar; el primer
    rasgo que acepta devuelve ``(roll, total, crit, fallo_natural)`` y
    se detiene (una sola repetición por ataque: sin reentrada). Sin
    rasgos que lo definan ni sin ``rng``: ni consulta ni RNG.
    """
    if target is None or rng is None:
        return None
    for criatura in _bando_del(target, ctx):
        for rasgo in getattr(criatura, "traits", None) or []:
            fn = getattr(rasgo, "repetir_d20", None)
            if not callable(fn):
                continue
            resultado = fn(target, attacker, rango, bonus=bonus,
                           ctx=ctx, rng=rng, atk=atk, log=log)
            if resultado is not None:
                return resultado
    return None


def _redirigir_del_bando(target: Any, attacker: Any, rango: Any, *,
                         ctx: Any, rng: Any, atk: Any = None,
                         log: Any = None) -> Any:
    """Redirección Cloud Rune: el bando del defensor cambia el objetivo.

    Duck-typing SIN entrada en ``HOOK_NAMES`` (patrón
    ``_repetir_d20_del_bando``): llama al ``redirigir_ataque`` de los
    rasgos de ``_bando_del(target, ctx)`` y devuelve el primer objetivo
    nuevo. Roll, total y crítico NO cambian: la CA se recalcula en el
    llamador contra el nuevo objetivo. Sin ``target`` ni ``rng``: ni
    consulta ni RNG.
    """
    if target is None or rng is None:
        return None
    for criatura in _bando_del(target, ctx):
        for rasgo in getattr(criatura, "traits", None) or []:
            fn = getattr(rasgo, "redirigir_ataque", None)
            if not callable(fn):
                continue
            nuevo = fn(target, attacker, rango, ctx=ctx, rng=rng,
                       atk=atk, log=log)
            if nuevo is not None:
                return nuevo
    return None
