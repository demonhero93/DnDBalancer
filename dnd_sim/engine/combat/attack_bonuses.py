"""Modificadores de la tirada de ataque y daño base del arma."""
from __future__ import annotations

from typing import Any

from ...core.dice import RollMode
from ...rules.conditions import Condition
from ...rules.roll_modifiers import AttackRange


def _agrandado(combatant: Any) -> bool:
    """¿Tiene activa la condición ENLARGED (agrandado)?"""
    tracker = getattr(combatant, "conditions", None)
    if tracker is None:
        return False
    try:
        return tracker.has(Condition.ENLARGED)
    except Exception:
        return False


def _dados_de_ataque(attacker: Any, atk: Any) -> str:
    """Dados a tirar en ``attack_roll``.

    Si el atacante está agrandado y el ataque declara su variante
    agrandada (la ficha del duergar: «or 11 (2d8 + 2) ... while
    enlarged»), se usan esos dados; si no, los normales.
    """
    dados = str(getattr(atk, "damage", "") or "")
    variante = str(getattr(atk, "enlarged_damage", "") or "")
    if variante and _agrandado(attacker):
        return variante
    return dados


def _bonus_de_tamano(attacker: Any, atk: Any, rng: Any) -> int:
    """+1d4 de las armas agrandadas por el hechizo Enlarge/Reduce.

    El rasgo del duergar ya lleva sus dados duplicados en
    ``enlarged_damage`` (no se suma dos veces). Los ataques de hechizo
    usan la característica de lanzamiento, no Fuerza, así que no reciben
    este bonus («attacks with them [weapons] deal 1d4 extra damage»).
    """
    if not _agrandado(attacker):
        return 0
    if getattr(atk, "enlarged_damage", None):
        return 0
    if str(getattr(atk, "ability", "") or "").strip().lower() != "str":
        return 0
    if not str(getattr(atk, "damage", "") or "").strip():
        return 0
    # Import diferido: el test parchea ``attack.roll_dice`` y debe verse.
    from .attack import roll_dice
    return roll_dice("1d4", rng)


def _bonus_de_rasgos(attacker: Any, target: Any, rango: Any, crit: bool,
                     ctx: Any, rng: Any, log: Any, atk: Any = None) -> int:
    """Daño adicional que los rasgos del atacante suman a este golpe.

    Hoy solo Martial Advantage (hobgoblin): el hook decide si le aplica (su
    condición es de posición, resuelta al azar si el atacante tiene
    aliados) y tira sus dados. Devuelve la suma de todos los rasgos que
    aporten; el import de :mod:`dnd_sim.rules.traits` es perezoso y solo se hace
    si el atacante tiene rasgos.
    """
    traits = getattr(attacker, "traits", None)
    if not traits:
        return 0
    from ...rules.traits import hooks
    total = 0
    for rasgo in hooks(traits, "extra_attack_damage"):
        bonus = int(rasgo.extra_attack_damage(attacker, target, rango,
                                              crit=crit, ctx=ctx,
                                              rng=rng, atk=atk) or 0)
        if bonus <= 0:
            continue
        total += bonus
        if log is not None:
            log.append(f"  {getattr(attacker, 'name', attacker)} suma "
                       f"{bonus} de {getattr(rasgo, 'name', rasgo)} "
                       f"(daño extra)")
    return total


def _piso_dados_rasgos(attacker: Any, atk: Any, rango: Any, ctx: Any,
                       rng: Any) -> int:
    """Piso de los dados de daño que los rasgos del atacante imponen.

    Mismo patrón perezoso que :func:`_bonus_de_rasgos`; el máximo entre
    los rasgos gana (0 = sin piso, comportamiento idéntico al anterior).
    """
    traits = getattr(attacker, "traits", None)
    if not traits:
        return 0
    from ...rules.traits import hooks
    piso = 0
    for rasgo in hooks(traits, "damage_dice_upgrades"):
        piso = max(piso, int(rasgo.damage_dice_upgrades(attacker, atk,
                                                        rango=rango, ctx=ctx,
                                                        rng=rng) or 0))
    return piso


def _bonus_defensivo(target: Any, attacker: Any, rango: Any, total: int,
                     ca: int, ctx: Any, rng: Any) -> int:
    """CA extra que los rasgos del defensor suman a **este** ataque.

    Hoy solo Parry (hobgoblin warlord): el hook decide si le aplica (solo
    cuerpo a cuerpo, con arma a la mano y si ve al atacante) y, como recibe
    la tirada y la CA efectiva, gasta su reacción solo si con el bonificador
    el golpe deja de entrar. Devuelve la suma de todos los rasgos que
    aporten; el import de :mod:`dnd_sim.rules.traits` es perezoso y solo se hace
    si el defensor tiene rasgos (como en :func:`_bonus_de_rasgos`).
    """
    traits = getattr(target, "traits", None)
    if not traits:
        return 0
    from ...rules.traits import hooks
    total_bonus = 0
    for rasgo in hooks(traits, "defensive_ac_bonus"):
        bonus = int(rasgo.defensive_ac_bonus(target, attacker, rango,
                                              total=total, ca=ca, ctx=ctx,
                                              rng=rng) or 0)
        if bonus > 0:
            total_bonus += bonus
    return total_bonus


def _renunciar_ventaja(attacker: Any, atk: Any, mode: RollMode,
                       ctx: Any, rng: Any) -> bool:
    """Rapid Strike (Samurai): ¿renuncia a la ventaja neta de esta tirada?

    Duck-typing (patrón ``_reaccionar_al_fallo``, SIN entrada en
    ``HOOK_NAMES``): cada rasgo del ATACANTE puede definir
    ``renunciar_ventaja(atk, *, ctx, rng) -> bool``. Se consulta tras
    calcular el modo final de ventaja y ANTES de tirar el d20; si
    responde que sí, :func:`attack_roll` tira en modo normal y, al
    final, ejecuta el ataque adicional contra el mismo objetivo.

    Solo se consulta con ventaja neta (sin ella no hay ventaja que
    renunciar) y **sin rasgos que lo definan no se consume RNG**.
    """
    if mode is not RollMode.ADVANTAGE:
        return False
    for rasgo in (getattr(attacker, "traits", None) or []):
        metodo = getattr(rasgo, "renunciar_ventaja", None)
        if metodo is None:
            continue
        if metodo(atk, ctx=ctx, rng=rng):
            return True
        break
    return False


def _actualizar_distancia(attacker, rango, log) -> None:
    """El atacante queda a distancia tras un ataque a distancia (y al revés)."""
    state = getattr(attacker, "state", None)
    if state is None:
        return
    a_distancia = rango is AttackRange.RANGED
    if getattr(state, "at_range", False) == a_distancia:
        return
    state.at_range = a_distancia
    if log is not None:
        nombre = getattr(attacker, "name", attacker)
        log.append(f"  {nombre} {'pasa a distancia' if a_distancia else 'se acerca'}")
