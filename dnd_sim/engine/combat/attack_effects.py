"""Riders de condición y disparadores de rasgos tras el impacto."""
from __future__ import annotations

from typing import Any


def _efectos_de_impacto(attacker: Any, target: Any, atk: Any, rango: Any,
                        dmg: int, modifiers: Any, ctx: Any, rng: Any,
                        log: list[str] | None, log_enabled: bool) -> None:
    """Riders de salvación/condición y disparadores tras el impacto."""
    _riders_to_run = list(getattr(atk, "save_riders", None) or [])
    if _riders_to_run:
        # Import perezoso **una vez**, fuera del bucle: si no, se repite
        # por cada rider del ataque.
        from ...rules.saves import resolve_save_damage as _rsd
    for _rider in _riders_to_run:
        _rctx = type("RiderCtx", (), {})()
        _rctx.rng = rng
        _rctx.log = log
        _rctx.verbose = log_enabled
        # Los riders también ven a los demás combatientes, así que la
        # mitigación de terceros (Espíritu Guardián) les llega igual.
        _rctx.combatants = getattr(ctx, "combatants", None)
        _rsd(attacker, target, _rider, _rctx)
    # Riders de condición (tras el daño y los riders de daño).
    _apply_condition_riders(attacker, target, atk, rng, log, ctx)
    # Reacción del objetivo golpeado (p. ej. Heated Body del azer): se
    # ejecuta en cada impacto, aunque el daño haya sido 0 por inmunidad.
    _trigger_after_being_hit(target, attacker, rango,
                             log, ctx, rng)
    # Efectos del propio atacante tras impactar (p. ej. Protectores
    # Ancestrales: marcar a la primera criatura golpeada en el turno).
    _trigger_after_dealing_hit(attacker, target, rango,
                               log, ctx, rng, atk=atk, damage=dmg)
    # Efectos posteriores al impacto (p. ej. el enganche del cloaker):
    # reciben los modificadores para poder ver si el ataque iba con
    # ventaja (enganche a la cabeza).
    for _efecto in getattr(atk, "on_hit_effects", None) or []:
        _efecto.execute(attacker, target, ctx, modifiers)


def _apply_condition_riders(attacker, target, atk, rng, log, ctx) -> None:
    """Aplica las condiciones del ataque (si el objetivo falla la salvación)."""
    riders = list(getattr(atk, "condition_riders", None) or [])
    if not riders:
        return
    from ...rules.conditions import RepeatSave, apply_condition
    from ...rules.saves import registrar_resistencia, saving_throw

    _ctx = ctx
    if _ctx is None:
        _ctx = type("RiderCtx", (), {})()
        _ctx.rng = rng
        _ctx.log = log
        _ctx.verbose = log is not None
        _ctx.conditions_applied = None

    for rider in riders:
        repeat = None
        if rider.repeat_save:
            repeat = RepeatSave(ability=rider.save_ability, dc=rider.dc)
        if rider.save_ability is None:
            # Sin salvación: la condición se aplica al impactar.
            apply_condition(
                target, rider.condition, _ctx,
                source=attacker,
                duration_rounds=rider.duration_rounds,
                repeat_save=repeat,
                escape=rider.escape,
                magical=bool(getattr(rider, "magical", False)),
            )
            continue
        sr = saving_throw(target, rider.save_ability, rider.dc, rng,
                          magical=bool(getattr(rider, "magical", False)),
                          ctx=_ctx)
        sr = registrar_resistencia(_ctx, target, sr)
        if sr.success:
            continue
        apply_condition(
            target, rider.condition, _ctx,
            source=attacker,
            duration_rounds=rider.duration_rounds,
            repeat_save=repeat,
            escape=rider.escape,
            magical=bool(getattr(rider, "magical", False)),
        )


def _trigger_after_being_hit(target: Any, attacker: Any, rango: Any,
                             log: Any, ctx: Any, rng: Any = None) -> None:
    """Dispara los rasgos de ``target`` que reaccionan a ser golpeado.

    Hoy solo ``Heated Body`` (azer): daño de fuego a quien impacta cuerpo a
    cuerpo. El hook se ejecuta tras el daño, en **cada** impacto (aunque el
    daño haya sido 0 por inmunidad del objetivo), porque el trigger de la
    ficha es el impacto, no el daño recibido. Solo se piden los rasgos que
    sobrescriben el hook (:func:`dnd_sim.rules.traits.hooks`).
    """
    traits = getattr(target, "traits", None)
    if not traits:
        return
    from ...rules.traits import hooks
    hookable = hooks(traits, "after_being_hit")
    if not hookable:
        return
    _ctx = ctx
    if _ctx is None:
        _ctx = type("HitCtx", (), {})()
        _ctx.rng = rng
        _ctx.log = log
        _ctx.verbose = log is not None
    elif getattr(_ctx, "rng", None) is None:
        _ctx.rng = rng
    for trait in hookable:
        trait.after_being_hit(target, attacker, rango, ctx=_ctx)


def _trigger_after_dealing_hit(attacker: Any, target: Any, rango: Any,
                               log: Any, ctx: Any, rng: Any = None,
                               atk: Any = None,
                               damage: int | None = None) -> None:
    """Dispara los rasgos de ``attacker`` que reaccionan a impactar.

    Espejo de :func:`_trigger_after_being_hit` por el lado del atacante
    (p. ej. Protectores Ancestrales: marcar a la primera criatura
    golpeada en el turno; el Mordisco de la Bestia: curar). Como allí, se
    ejecuta tras el daño y en cada impacto, y solo se piden los rasgos que
    sobrescriben el hook (:func:`dnd_sim.rules.traits.hooks`). ``atk`` es
    el objeto ataque y ``damage`` el daño principal final ya aplicado.
    """
    traits = getattr(attacker, "traits", None)
    if not traits:
        return
    from ...rules.traits import hooks
    hookable = hooks(traits, "after_dealing_hit")
    if not hookable:
        return
    _ctx = ctx
    if _ctx is None:
        _ctx = type("HitCtx", (), {})()
        _ctx.rng = rng
        _ctx.log = log
        _ctx.verbose = log is not None
    elif getattr(_ctx, "rng", None) is None:
        _ctx.rng = rng
    for trait in hookable:
        trait.after_dealing_hit(target, attacker, rango, ctx=_ctx, atk=atk,
                                damage=damage)

    # Nuevo hook: on_ally_weapon_hit — se llama en TODOS los combatientes
    # para reacciones como Infused Strikes (Drakewarden) cuando un aliado
    # impacta con ataque con arma.
    if ctx is not None and hasattr(ctx, "combatants"):
        from ...rules.traits import hooks
        for combatant in ctx.combatants:
            if not combatant.alive:
                continue
            c_traits = getattr(combatant, "traits", None)
            if not c_traits:
                continue
            hookable = hooks(c_traits, "on_ally_weapon_hit")
            if not hookable:
                continue
            for trait in hookable:
                trait.on_ally_weapon_hit(attacker, target, atk, ctx=_ctx, rng=rng)

    # Order's Wrath (Order Domain 17): si el objetivo está maldito por un
    # Clérigo Order y el atacante es un aliado (distinto del Clérigo),
    # consumir la maldición e infligir 2d8 psíquicos extra.
    _check_order_wrath_consumption(attacker, target, log, rng, ctx)


def _check_order_wrath_consumption(attacker: Any, target: Any, log: Any,
                                   rng: Any, ctx: Any) -> None:
    """Verifica si hay una maldición Order's Wrath activa en el objetivo
    y si el atacante es un aliado del Clérigo que la impuso."""
    if rng is None:
        return
    # Buscar Clérigos con OrderFeatures que tengan wrath en este objetivo
    combatants = getattr(ctx, "combatants", None) if ctx else None
    if not combatants:
        return
    from dnd_sim.rules.classes.cleric.subclasses.order import OrderFeatures
    for cleric in combatants:
        if cleric is attacker:
            continue  # El propio Clérigo no consume su propia maldición
        order_trait = None
        for trait in getattr(cleric, "traits", None) or []:
            if isinstance(trait, OrderFeatures):
                order_trait = trait
                break
        if order_trait is None:
            continue
        if order_trait._wrath_target is not target:
            continue
        # Verificar que el atacante es aliado del Clérigo
        try:
            if cleric.is_hostile_to(attacker):
                continue
        except Exception:
            continue
        # Consumir maldición
        extra_damage = order_trait.order_wrath_consumir(attacker, target, ctx, rng)
        if extra_damage > 0:
            from ...damage import apply_damage_modifiers, inflict_damage
            from dnd_sim.core.enums import DamageType, parse_damage_type
            dt = parse_damage_type("psychic")
            final_damage = apply_damage_modifiers(extra_damage, dt, target, magical=True)
            inflict_damage(target, final_damage, dt, source=attacker, ctx=ctx, rng=rng, magical=True)
            if log is not None:
                log.append(f"  Order's Wrath consumida por {attacker.name} contra {target.name}: "
                           f"{final_damage} psíquico extra")


def _trigger_after_attack_roll(attacker: Any, target: Any, atk: Any,
                               hit: bool, log: Any, ctx: Any,
                               rng: Any = None) -> None:
    """Dispara los rasgos de ``attacker`` tras su tirada de ataque.

    Se llama al final de :func:`attack_roll`, tanto si impactó como si
    falló (p. ej. el ataque extra de las Garras). Solo se piden los rasgos
    que sobrescriben el hook (:func:`dnd_sim.rules.traits.hooks`).
    """
    traits = getattr(attacker, "traits", None)
    if not traits:
        return
    from ...rules.traits import hooks
    hookable = hooks(traits, "after_attack_roll")
    if not hookable:
        return
    _ctx = ctx
    if _ctx is None:
        _ctx = type("RollCtx", (), {})()
        _ctx.rng = rng
        _ctx.log = log
        _ctx.verbose = log is not None
    elif getattr(_ctx, "rng", None) is None:
        _ctx.rng = rng
    for trait in hookable:
        trait.after_attack_roll(attacker, target, atk, hit, ctx=_ctx, rng=rng)


def _reaccion_si_procede(target: Any, ctx: Any) -> None:
    """Dispara la reacción de ``target`` si acaba de recibir daño (5e).

    El import es perezoso para evitar ciclos (``spells`` importa ``combat``
    dentro de sus funciones).
    """
    if target is None or ctx is None:
        return
    from ...rules.spells import trigger_reaction
    try:
        trigger_reaction(target, ctx)
    except Exception:
        pass