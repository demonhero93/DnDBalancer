"""Walkers de mitigación de daño (fases 1a/1b y turno extra pendiente).

Extraído de :mod:`dnd_sim.rules.damage` para que la comunidad
``inflict_damage`` no mezcle daño genérico con rasgos concretos. No
consume RNG: las decisiones y tiradas viven en los rasgos consultados.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from ..model.combatant import Combatant


def _liberar_turno_extra(target: Any) -> None:
    """Suelta el «en pie» pendiente de Strength Before Death (flag + cola).

    Duck-typing: sin flag o sin cola no hace nada (fichas de prueba).
    Lo usan los dos casos de :func:`inflict_damage`: daño adicional a
    un pendiente (lo remata ``_mark_dead_if_down`` del final) y daño
    desde PV positivos con flag obsoleto (había curado).
    """
    try:
        target.en_pie_pendiente = False
    except Exception:
        pass
    cola = getattr(getattr(target, "state", None),
                   "turnos_extra_pendientes", None)
    if cola is None:
        return
    try:
        while target in cola:
            cola.remove(target)
    except Exception:
        pass


def _mitigacion_de_otros(target: "Combatant", amount: int,
                         damage_type: Any, source: Any, ctx: Any) -> int:
    """Fase 1b: consulta a los rasgos del resto que reducen daño ajeno.

    Recorre los combatientes del contexto (``ctx.combatants``) y les pide
    el hook ``reduce_damage_to_allies``; cada ``None`` deja la cantidad
    como está y cada entero la sustituye (sin bajar de 0). El import es
    perezoso para no cargar ``traits`` al importar ``damage``.
    """
    from .damage import _hooks

    combatientes = getattr(ctx, "combatants", None) or []
    for otro in combatientes:
        if otro is target:
            continue
        traits = getattr(otro, "traits", None)
        if not traits:
            continue
        for rasgo in _hooks(traits, "reduce_damage_to_allies"):
            nuevo = rasgo.reduce_damage_to_allies(target, amount,
                                                  damage_type, source, ctx)
            if nuevo is not None:
                amount = max(0, int(nuevo))
    return amount


def _proteccion_psionica(target: "Combatant", amount: int,
                         damage_type: Any, source: Any, ctx: Any,
                         rng: Any) -> int:
    """Fase 1a: Protective Field (Psi Warrior) reduce el daño entrante.

    Duck-typing SIN ``HOOK_NAMES`` (patrón ``_decidir_maniobra``): cada
    combatiente del contexto puede definir
    ``proteccion_psionica(objetivo, cantidad, tipo_dano, fuente, *,
    ctx, rng)`` y devolver la nueva cantidad (o ``None`` = sin
    cambios). A diferencia de 1b se pregunta a TODOS los combatientes
    incluido el propio objetivo («tú u otra criatura»); los guards de
    nivel, reacción, dados y ``pick`` viven en el rasgo. Sin rasgos que
    lo defina, ni consulta ni RNG.
    """
    combatientes = getattr(ctx, "combatants", None) or []
    nuevo = int(amount)
    for combatiente in combatientes:
        traits = getattr(combatiente, "traits", None)
        if not traits:
            continue
        for rasgo in traits:
            metodo = getattr(rasgo, "proteccion_psionica", None)
            if not callable(metodo):
                continue
            resultado = metodo(target, nuevo, damage_type, source,
                              ctx=ctx, rng=rng)
            if resultado is not None:
                nuevo = max(0, int(resultado))
    return nuevo
