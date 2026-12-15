"""Utilidades puras compartidas por las clases y sus subclases.

Las clases importan aquí solo operaciones comunes sobre traits, contexto,
tamaño y combatientes; el módulo no depende de Barbarian ni de Fighter.
"""
from __future__ import annotations

from typing import Any

from ...core.randomness import sample
from ..mastery import maestria_de

_TAMANOS = ("tiny", "small", "medium", "large", "huge", "gargantuan")


def _de(actor: Any, clase: type) -> Any:
    """Primer trait de ``clase`` que lleve ``actor`` (o None)."""
    for trait in getattr(actor, "traits", None) or []:
        if isinstance(trait, clase):
            return trait
    return None


def _orden_tamano(valor: Any) -> int:
    """Orden PHB de un tamaño; acepta un combatiente o un nombre."""
    tamano = str(getattr(valor, "size", valor) or "medium").strip().lower()
    if tamano not in _TAMANOS:
        return _TAMANOS.index("medium")
    return _TAMANOS.index(tamano)


def _contexto(args: tuple, kwargs: dict) -> Any:
    ctx = kwargs.get("context") or kwargs.get("ctx")
    if ctx is None:
        for arg in args:
            if hasattr(arg, "actor") and hasattr(arg, "rng"):
                return arg
    return ctx


def _cobertura(rng: Any, probabilidad: float) -> bool:
    """Decide cobertura abstracta sin consumir RNG en los extremos."""
    if probabilidad <= 0.0:
        return False
    if probabilidad >= 1.0:
        return True
    if rng is None:
        return True
    return rng.random() < probabilidad


def _es_aliado_vivo(owner: Any, criatura: Any) -> bool:
    """Aliado vivo distinto del dueño y no hostil, sin cobertura."""
    if criatura is None or criatura is owner:
        return False
    if not getattr(criatura, "alive", True):
        return False
    hostil = getattr(owner, "is_hostile_to", None)
    if hostil is not None and hostil(criatura):
        return False
    return True


def _armas_propias(criatura: Any) -> tuple:
    """Armas propias: attacks, o weapons junto a dynamic_weapons."""
    ataques = list(getattr(criatura, "attacks", None) or []) or (
        list(getattr(criatura, "weapons", None) or [])
        + list(getattr(criatura, "dynamic_weapons", None) or []))
    return tuple(ataques)


def asignar_maestrias(pj: Any, rng: Any, cantidad: int) -> list[str]:
    """Elige ``cantidad`` armas del pool y marca su clave de maestría.

    El pool es ``weapons`` o, si el PJ no los usa, sus ``attacks``; la
    selección usa :func:`~dnd_sim.core.randomness.sample` (sin RNG si
    ``cantidad`` cubre el pool). Los ataques elegidos reciben en
    ``mastery`` la clave de la tabla; los no elegidos no se tocan y un
    nombre fuera de la tabla queda sin maestría y sin error. Devuelve los
    nombres elegidos (orden de la selección).
    """
    pool = (list(getattr(pj, "weapons", None) or [])
            or list(getattr(pj, "attacks", None) or []))
    if int(cantidad) <= 0 or not pool:
        return []
    elegidas = [atk.name for atk in sample(rng, pool, cantidad)]
    nombres = set(elegidas)
    for lista in (getattr(pj, "attacks", None),
                  getattr(pj, "weapons", None)):
        for atk in lista or ():
            clave = maestria_de(atk.name)
            if clave and atk.name in nombres:
                atk.mastery = clave
    return elegidas


def _encadenar_hook(base: Any, domain: Any, hook_name: str) -> None:
    """Encadena un hook del dominio tras el del rasgo base (modo 'chain': void-return).

    Args:
        base: Rasgo base (ej. ClericFeatures) que ya tiene el hook.
        domain: Rasgo de dominio (ej. LifeFeatures) con el hook a encadenar.
        hook_name: Nombre del método hook (ej. "after_spell_cast", "on_turn_start").
    """
    original = getattr(base, hook_name, None)
    domain_hook = getattr(domain, hook_name, None)

    if domain_hook is None:
        return

    def encadenado(*args: Any, **kwargs: Any) -> None:
        if original:
            original(*args, **kwargs)
        domain_hook(*args, **kwargs)

    setattr(base, hook_name, encadenado)


def _encadenar_hooks(
    base: Any,
    domain: Any,
    hooks_config: dict[str, str],
) -> None:
    """Encadena múltiples hooks del dominio al rasgo base según configuración.

    Args:
        base: Rasgo base (ej. ClericFeatures) que ya tiene los hooks.
        domain: Rasgo de dominio con los hooks a encadenar.
        hooks_config: Dict {hook_name: modo} donde modo ∈ {
            "chain": void-return, llama base luego domain (por defecto),
            "short_circuit": retorno valor, devuelve 1º no-None (defensa_ante_ataque),
            "accumulate": muta objeto pasado (grant_*_modifiers),
            "modify": valor de entrada/salida, pipea retorno (modify_incoming_damage),
        }
    """
    for hook_name, mode in hooks_config.items():
        original = getattr(base, hook_name, None)
        domain_hook = getattr(domain, hook_name, None)

        if domain_hook is None:
            continue

        def make_short_circuit(orig, dh=domain_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    res = orig(*args, **kwargs)
                    if res is not None:
                        return res
                return dh(*args, **kwargs)
            return encadenado

        def make_accumulate(orig, dh=domain_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    orig(*args, **kwargs)
                dh(*args, **kwargs)
            return encadenado

        def make_modify(orig, dh=domain_hook):
            def encadenado(target, amount, damage_type, source, ctx=None):
                val = dh(target, amount, damage_type, source, ctx)
                if val is not None:
                    amount = val
                if orig:
                    val2 = orig(target, amount, damage_type, source, ctx)
                    if val2 is not None:
                        amount = val2
                return amount
            return encadenado

        def make_chain(orig, dh=domain_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    orig(*args, **kwargs)
                dh(*args, **kwargs)
            return encadenado

        if mode == "short_circuit":
            setattr(base, hook_name, make_short_circuit(original))
        elif mode == "accumulate":
            setattr(base, hook_name, make_accumulate(original))
        elif mode == "modify":
            setattr(base, hook_name, make_modify(original))
        else:  # "chain"
            setattr(base, hook_name, make_chain(original))


__all__ = ["asignar_maestrias", "_encadenar_hook", "_encadenar_hooks"]
