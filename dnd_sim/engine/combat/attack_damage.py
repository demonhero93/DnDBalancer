"""Daño del golpe, modificadores de daño y etiqueta del log."""
from __future__ import annotations

from typing import Any

from ...model.attack import Attack
from ...model.combatant import Combatant
from ...core.enums import parse_damage_type
from ...core.dice import RollMode
from ...rules.conditions import CONDITION_ATTACK_DAMAGE
from ...rules.roll_modifiers import RANGED_COVER_AC_BONUS
from .attack_bonuses import (_bonus_de_rasgos, _bonus_de_tamano,
                             _dados_de_ataque, _piso_dados_rasgos)
from .attack_effects import _efectos_de_impacto, _reaccion_si_procede


def daño_base_arma(attacker: Combatant, target: Combatant, atk: Attack,
                   rango: Any, *, crit: bool, ctx: Any, rng: Any,
                   log: list[str] | None = None) -> int:
    """Daño bruto del arma de un golpe, antes de resistencias.

    Extraído de :func:`attack_roll` sin cambiar el orden de las llamadas
    a ``roll_dice`` ni al RNG. Incluye los dados (con piso GWF si lo
    hay), el mod de característica, el bonus de tamaño, los bonus de
    rasgos (``extra_attack_damage``) y la mitigación de Enfeebling. Lo
    usan el camino normal del ataque y las opciones Piercing/Seeking
    («daño como si hubiera impactado»).
    """
    # Import diferido: el test parchea ``attack.roll_dice`` y debe verse.
    from .attack import roll_dice
    raw_dmg = 0
    if str(getattr(atk, "damage", "") or "").strip() not in ("", "0"):
        # Un ataque sin daño (p. ej. la Telaraña) no tira dados. Con la
        # condición ENLARGADA se usan los dados agrandados de la ficha
        # (o se añade el +1d4 del hechizo Enlarge/Reduce).
        dados = _dados_de_ataque(attacker, atk)
        piso = _piso_dados_rasgos(attacker, atk, rango, ctx, rng)
        # Sin piso se llama igual que siempre (compatibilidad con los
        # roll_dice parcheados en los tests y cero cambio de resultado).
        dados_dmg = (roll_dice(dados, rng, crit=crit, floor=piso)
                     if piso else roll_dice(dados, rng, crit=crit))
        raw_dmg = max(0, dados_dmg + attacker.dmg_bonus(atk))
        raw_dmg += _bonus_de_tamano(attacker, atk, rng)
        # Daño extra de los rasgos del atacante (p. ej. Martial
        # Advantage): entra en el bruto, así que la inmunidad y la
        # resistencia del objetivo también le afectan.
        raw_dmg += _bonus_de_rasgos(attacker, target, rango, crit,
                                    ctx, rng, log, atk=atk)
        # Enfeebling Arrow (Arcane Archer): mientras la marca siga
        # vigente, el daño de los ataques con arma del afectado va a
        # la mitad (los ataques mágicos —hechizos— quedan fuera).
        if (raw_dmg > 0 and not getattr(atk, "magical", False)
                and attacker.state.enfeeble_mitiga(
                    getattr(ctx, "round", None))):
            raw_dmg = raw_dmg // 2
    # Dado de la reacción ofensiva (Riposte, Commander's Strike): se
    # suma PLANO, fuera de roll_dice, para no duplicarlo en crítico, y se
    # consume aunque el arma no tire dados (evita fugas en el ctx).
    bonus_reaccion = int(getattr(ctx, "dano_reaccion", 0) or 0)
    if bonus_reaccion:
        raw_dmg += bonus_reaccion
        ctx.dano_reaccion = 0
    return raw_dmg


def _dano_extra_de_rasgo(target: Any, attacker: Any, rango: Any, dmg: int, *,
                         atk: Any, crit: bool, ctx: Any, rng: Any,
                         log: Any) -> None:
    """Psionic Strike (Psi Warrior): daño de fuerza extra tras impactar.

    Duck-typing (patrón ``_decidir_maniobra``, sin hook HOOK_NAMES): el
    primer rasgo del ATACANTE que define
    ``psionic_strike(target, rango, dmg, *, atk, crit, ctx, rng, log)``
    gasta allí su propio dado y sus decisiones. Se le llama justo
    DESPUÉS del ``inflict_damage`` principal y ANTES del daño adicional
    del arma, solo si el golpe causó daño (``dmg > 0``). ``crit``
    viaja para que el dado extra siga la misma regla de críticos que el
    motor aplica a los dados extra. Sin rasgos que lo definan, ni
    consulta ni RNG.
    """
    if dmg <= 0 or rng is None:
        return
    for rasgo in (getattr(attacker, "traits", None) or []):
        metodo = getattr(rasgo, "psionic_strike", None)
        if metodo is None:
            continue
        metodo(target, rango, dmg, atk=atk, crit=crit, ctx=ctx, rng=rng,
               log=log)
        break


def _wails_from_the_grave(target: Any, attacker: Any, rango: Any,
                          dmg: int, *, atk: Any, crit: bool, ctx: Any,
                          rng: Any, log: Any) -> None:
    """Wails from the Grave (Phantom): daño necrótico a un segundo objetivo.

    Duck-typing (patrón ``_dano_extra_de_rasgo``): el primer rasgo del
    ATACANTE que define ``aplicar_wails_from_the_grave`` decide allí si
    usa un uso o destruye un trinket. Se le llama justo DESPUÉS del
    ``inflict_damage`` principal (que ya incluye el Sneak Attack) y ANTES
    de Cunning Strike, para que el daño de Death's Friend no revierta un
    Knock Out. Sin rasgo que lo defina, ni consulta ni RNG.
    """
    if dmg <= 0 or rng is None:
        return
    for rasgo in (getattr(attacker, "traits", None) or []):
        metodo = getattr(rasgo, "aplicar_wails_from_the_grave", None)
        if not callable(metodo):
            continue
        metodo(target, rango, dmg, atk=atk, crit=crit, ctx=ctx, rng=rng,
               log=log)
        break


def _dano_extra_de_arma(attacker: Any, target: Any, atk: Any, rng: Any,
                        crit: bool, ctx: Any) -> tuple[int, list[str]]:
    """Daño adicional del arma y por condiciones del atacante."""
    # Import diferido: los tests parchean estos nombres en ``attack``.
    from .attack import apply_damage_modifiers, inflict_damage, roll_dice
    # Daño adicional del arma (p. ej. el 1d6 de fuego del Warhammer
    # del azer o el ácido del mordisco de un dragón). Cada entrada
    # tiene su propio tipo, así que resistencia/inmunidad/vulnerabilidad
    # se resuelven por separado y se suman al total. Los dados extra
    # también se duplican en crítico (como el daño principal).
    extra_total = 0
    extra_partes = []
    for _extra in getattr(atk, "extra_damage", None) or []:
        _raw_x = roll_dice(_extra.damage, rng, crit=crit)
        _dmg_x = apply_damage_modifiers(_raw_x, _extra.damage_type, target,
                                        magical=bool(getattr(atk, "magical", False)))
        # Como el daño principal, la llamada se hace **siempre** (aunque
        # quede en 0 por inmunidad): el registro de daño y las
        # reacciones ven el mismo flujo para los dos tipos.
        inflict_damage(target, _dmg_x, _extra.damage_type,
                       source=attacker, ctx=ctx, crit=crit, rng=rng,
                       magical=bool(getattr(atk, "magical", False)))
        extra_total += _dmg_x
        extra_partes.append(f"{_dmg_x} {_extra.damage_type.value}")
    # Daño extra por condiciones del **atacante** (Marca del cazador,
    # Favor divino): como el daño extra, con su propio tipo y sus
    # modificadores, y sus dados también se duplican en crítico.
    for _cond_extra, (_dados_c, _tipo_c) in CONDITION_ATTACK_DAMAGE.items():
        tracker_c = getattr(attacker, "conditions", None)
        if tracker_c is None or not tracker_c.has(_cond_extra):
            continue
        _tipo_dano = parse_damage_type(_tipo_c)
        _raw_c = roll_dice(_dados_c, rng, crit=crit)
        _dmg_c = apply_damage_modifiers(_raw_c, _tipo_dano, target)
        inflict_damage(target, _dmg_c, _tipo_dano, source=attacker,
                       ctx=ctx, crit=crit, rng=rng)
        extra_total += _dmg_c
        extra_partes.append(f"{_dmg_c} {_tipo_dano.value} "
                            f"({_cond_extra.value})")
    return extra_total, extra_partes


def _dano_de_asesino(attacker: Any, target: Any, atk: Any, rango: Any,
                     dmg: int, *, crit: bool, ctx: Any, rng: Any,
                     log: Any):
    """Assassinate (Pícaro/Assassin): extra fijo y posible duplicado.

    Duck-typing (patrón ``_dano_extra_de_rasgo``): el primer rasgo del
    atacante que define ``dano_de_asesino(target, atk, rango, dmg, *,
    crit, ctx, rng, log)`` devuelve ``(extra, duplicar)`` o ``None``.
    Se consulta tras el daño base del arma (Sneak Attack incluido) y
    ANTES de inmunidad/resistencia/vulnerabilidad, que es el orden de
    Death Strike (duplicar todo el daño del ataque y luego mitigar).
    Sin rasgo que lo defina, ni consulta ni RNG.
    """
    for rasgo in (getattr(attacker, "traits", None) or []):
        metodo = getattr(rasgo, "dano_de_asesino", None)
        if not callable(metodo):
            continue
        resultado = metodo(target, atk, rango, dmg, crit=crit, ctx=ctx,
                           rng=rng, log=log)
        if resultado is not None:
            return resultado
    return None


def _resolver_dano_y_efectos(
        attacker: Combatant, target: Combatant, atk: Attack, rango: Any,
        crit: bool, roll: int, result: Any, bonus: int, total: int,
        mode: RollMode, modifiers: Any, ca_efectiva: int,
        resistencia_defensor: bool, ctx: Any, rng: Any,
        log: list[str] | None, log_enabled: bool) -> int:
    """Aplica el daño y los efectos de un impacto en su orden original."""
    # Import diferido: los tests parchean estos nombres en ``attack``.
    from .attack import (_mode_tag, _reducir_dano_recibido,
                         apply_damage_modifiers, inflict_damage)
    # Modo neto de la tirada para rasgos que dependen de él (Sneak
    # Attack: ventaja/desventaja). Estado transitorio del contexto: se
    # escribe justo antes del daño y se limpia después.
    if ctx is not None:
        ctx.ataque_con_ventaja = mode == RollMode.ADVANTAGE
        ctx.ataque_con_desventaja = mode == RollMode.DISADVANTAGE
    raw_dmg = daño_base_arma(attacker, target, atk, rango, crit=crit,
                             ctx=ctx, rng=rng, log=log)
    if ctx is not None:
        ctx.ataque_con_ventaja = False
        ctx.ataque_con_desventaja = False
    # Assassinate / Death Strike (Assassin): extra fijo y, si procede,
    # duplicado de TODO el daño del ataque, siempre antes de las
    # resistencias del objetivo.
    asesino = _dano_de_asesino(attacker, target, atk, rango, raw_dmg,
                               crit=crit, ctx=ctx, rng=rng, log=log)
    if asesino is not None:
        extra, duplicar = asesino
        raw_dmg += int(extra)
        if duplicar:
            raw_dmg *= 2
    dt = atk.damage_type
    # Única fuente de inmunidad/resistencia/vulnerabilidad (y de la
    # resistencia por estar petrificado): la regla se aplicaba **dos
    # veces** —una en este bloque y otra en apply_damage_modifiers— y el
    # valor de este bloque se descartaba justo después; solo sobrevivía
    # la etiqueta del log, que ahora se deriva del resultado real.
    # Resistencia de Warding Maneuver (Cavalier): se concede al tipo
    # de ESTE ataque solo durante la llamada (camino existente de
    # resistencias). Si el objetivo ya resistía, la mitad se aplica
    # una sola vez: no se acumula.
    _resis_previas = getattr(target, "resistances", None)
    _warding = (resistencia_defensor
                and dt not in (_resis_previas or set()))
    if _warding:
        target.resistances = set(_resis_previas or set()) | {dt}
    dmg = apply_damage_modifiers(raw_dmg, dt, target,
                                 magical=bool(getattr(atk, "magical", False)))
    if _warding:
        target.resistances = _resis_previas
    mod_tag = _tag_modificadores(raw_dmg, dmg, dt, target,
                                 magical=bool(getattr(atk, "magical", False)))
    # Resistencia por marca del defensor (p. ej. Protectores
    # Ancestrales): si el atacante está marcado y golpea a quien no
    # es su marcador, el daño principal queda a la mitad, igual que
    # una resistencia (sin apilarse con la del tipo: se calcula una
    # sola vez a partir del resultado ya modificado).
    _marcador = getattr(getattr(attacker, "state", None),
                        "marked_by", None)
    if dmg > 0 and _marcador is not None and target is not _marcador:
        dmg = max(0, dmg // 2)
    # Parry (Battle Master): el defensor reduce el daño justo antes
    # de aplicarlo (duck-typing sobre el OBJETIVO; sin rasgos que lo
    # definan el valor no cambia y no se consume RNG).
    dmg = _reducir_dano_recibido(target, attacker, rango, dmg,
                                 ctx=ctx, rng=rng, log=log)
    # ``crit`` y ``rng`` viajan con el daño: los rasgos que se salvan a
    # 0 PV (Undead Fortitude) necesitan saber si el golpe fue crítico y
    # con qué tirar.
    inflict_damage(target, dmg, dt, source=attacker, ctx=ctx,
                   crit=crit, rng=rng,
                   magical=bool(getattr(atk, "magical", False)))
    # Wails from the Grave (Phantom): tras el daño principal (Sneak Attack
    # incluido) y antes del daño extra y de Cunning Strike.
    _wails_from_the_grave(target, attacker, rango, dmg, atk=atk,
                          crit=crit, ctx=ctx, rng=rng, log=log)
    # Psionic Strike (Psi Warrior): daño de fuerza extra tras el daño
    # principal, antes del daño adicional del arma (duck-typing sobre
    # el atacante; sin rasgo que lo defina, ni consulta ni RNG).
    _dano_extra_de_rasgo(target, attacker, rango, dmg, atk=atk,
                         crit=crit, ctx=ctx, rng=rng, log=log)
    extra_total, extra_partes = _dano_extra_de_arma(
        attacker, target, atk, rng, crit, ctx)
    extra_tag = (" + " + " + ".join(extra_partes)) if extra_partes else ""
    if log_enabled:
        mode_tag = _mode_tag(mode, result, modifiers.reason())
        tag = " CRÍTICO" if crit else ""
        ca_tag = (f" (+{RANGED_COVER_AC_BONUS} cobertura a distancia)"
                  if getattr(getattr(target, "state", None), "at_range", False) else "")
        log.append(f"  {attacker.name} -> {target.name} con {atk.name}: "
                   f"{roll}{mode_tag}+{bonus}={total} vs CA {ca_efectiva}{ca_tag}{tag}, "
                   f"{dmg} daño{extra_tag} (HP {max(target.hp, 0)}/{target.max_hp}){mod_tag}")
    _efectos_de_impacto(attacker, target, atk, rango, dmg, modifiers,
                        ctx, rng, log, log_enabled)
    # Reacción del objetivo al recibir daño (p. ej. Hellish Rebuke).
    if dmg + extra_total > 0:
        _reaccion_si_procede(target, ctx)
    return dmg


def _tag_modificadores(raw: int, final: int, dt: Any, target: Any, *,
                       magical: bool = False) -> str:
    """Etiqueta del log con lo que han hecho inmunidad/resistencia/vulnerabilidad.

    Se deriva del resultado de :func:`dnd_sim.rules.damage.apply_damage_modifiers`
    (así el log también refleja la resistencia de estar petrificado, que la
    regla reimplementada en ``attack_roll`` no contemplaba). Sin daño que
    modificar no hay etiqueta.

    Si el daño NO es mágico y la regla que actúa es una ``nonmagical_*``
    del objetivo, la etiqueta lo indica («resistencia a daño no mágico:
    9 -> 4»).
    """
    if int(raw) <= 0 or int(final) == int(raw):
        return ""
    inmunidades = set(getattr(target, "immunities", set()) or set())
    resistencias = set(getattr(target, "resistances", set()) or set())
    sufijo = ""
    if not magical:
        inm_nm = set(getattr(target, "nonmagical_immunities", set()) or set())
        res_nm = set(getattr(target, "nonmagical_resistances", set()) or set())
        if (dt in inm_nm and dt not in inmunidades) or (
                dt in res_nm and dt not in resistencias):
            sufijo = " a daño no mágico"
        inmunidades |= inm_nm
        resistencias |= res_nm
    if dt in inmunidades:
        return f" (inmune{sufijo})"
    resiste = dt in resistencias
    vulnerable = dt in getattr(target, "vulnerabilities", set())
    if resiste and vulnerable:
        after_resist = int(raw) // 2
        return (f" (resistencia{sufijo}: {raw} -> {after_resist})"
                f" (vulnerable: {after_resist} -> {final})")
    if resiste:
        return f" (resistencia{sufijo}: {raw} -> {final})"
    if vulnerable:
        return f" (vulnerable: {raw} -> {final})"
    # Otra regla de apply_damage_modifiers (p. ej. petrificado: resiste todo).
    return f" (resistencia{sufijo}: {raw} -> {final})"
