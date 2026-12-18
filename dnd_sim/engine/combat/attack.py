"""Tirada de ataque completa: modificadores, ventajas,
críticos, daño, impactos reaccionarios y represalias."""

from __future__ import annotations

import contextlib
import random
from types import SimpleNamespace
from typing import Any

from ...core.dice import RollMode, roll_d20, roll_dice  # noqa: F401
from ...model.attack import Attack
from ...model.combatant import Combatant
from ...rules.conditions import remove_invisibility_on_action

# Nombres parcheados por los tests en ESTE módulo; los hermanos los leen
# por import diferido para que el parche llegue a su llamada.
from ...rules.damage import apply_damage_modifiers, inflict_damage  # noqa: F401
from ...rules.roll_modifiers import (
    RANGED_COVER_AC_BONUS,
    attack_modifiers,
    effective_ac,
    evaluar_d20,
    resolve_attack_range,
    romper_panache,
)
from .attack_bonuses import _actualizar_distancia, _bonus_defensivo, _renunciar_ventaja
from .attack_damage import _resolver_dano_y_efectos, _tag_modificadores, daño_base_arma  # noqa: F401
from .attack_defense import _bando_del, _redirigir_del_bando, _repetir_d20_del_bando
from .attack_effects import _trigger_after_attack_roll


def resolve_roll_mode(
    attacker: Combatant, target: Combatant, attack: Any = None, rng: Any = None
) -> RollMode:
    """Resuelve el modo de tirada por reglas (5e).

    Fuente única: :func:`dnd_sim.rules.roll_modifiers.attack_modifiers` (indicadores
    estáticos + condiciones). Sin ``attack`` solo se aplican los indicadores
    estáticos (compatibilidad).
    """
    if attack is not None:
        return attack_modifiers(attacker, target, attack, rng).mode
    has_adv = bool(getattr(attacker, "attacks_with_advantage", False)) or bool(
        getattr(target, "grants_advantage_to_attackers", False)
    )
    has_dis = bool(getattr(attacker, "attacks_with_disadvantage", False)) or bool(
        getattr(target, "grants_disadvantage_to_attackers", False)
    )
    if has_adv and has_dis:
        return RollMode.NORMAL
    if has_adv:
        return RollMode.ADVANTAGE
    if has_dis:
        return RollMode.DISADVANTAGE
    return RollMode.NORMAL


def _mode_tag(mode: RollMode, result, reason: str = "") -> str:
    """Sufijo de log con el modo de tirada y su motivo."""
    if mode == RollMode.ADVANTAGE:
        tag = f" (ventaja: {result.rolls[0]}, {result.rolls[1]} -> {result.value}"
        return f"{tag}; {reason})" if reason else f"{tag})"
    if mode == RollMode.DISADVANTAGE:
        tag = f" (desventaja: {result.rolls[0]}, {result.rolls[1]} -> {result.value}"
        return f"{tag}; {reason})" if reason else f"{tag})"
    if reason:
        return f" ({reason})"
    return ""


def _defensa_del_bando(
    target: Any, attacker: Any, rango: Any, *, total: int, ca: int, ctx: Any, rng: Any
) -> Any:
    """CA extra y resistencia que el bando del defensor aporta a este golpe.

    Extiende el punto de consulta de CA (``_bonus_defensivo``) a los
    rasgos del OBJETIVO y de sus aliados vivos del contexto (misma
    enumeración que ``reduce_damage_to_allies``: ``ctx.combatants`` sin
    el propio objetivo y sin hostiles; sin ``combatants`` solo se
    pregunta al objetivo). Cada rasgo decide con guards propios y un
    único ``pick``; el resultado agrega las CA extra y las
    resistencias. Sin rasgos que lo definan no hay RNG ni tiradas.
    """
    if target is None:
        return None
    from ...rules.traits import hooks

    ac_extra = 0
    resistencia = False
    for criatura in _bando_del(target, ctx):
        traits = getattr(criatura, "traits", None)
        if not traits:
            continue
        for rasgo in hooks(traits, "defensa_ante_ataque"):
            resultado = rasgo.defensa_ante_ataque(
                target, attacker, rango, total=total, ca=ca, ctx=ctx, rng=rng
            )
            if resultado is None:
                continue
            ac_extra += int(getattr(resultado, "ac_extra", 0) or 0)
            resistencia = resistencia or bool(getattr(resultado, "resistencia", False))
    if ac_extra <= 0 and not resistencia:
        return None
    return SimpleNamespace(ac_extra=max(0, ac_extra), resistencia=resistencia)


def _oportunidad_contra_bando(
    target: Any, attacker: Any, *, ctx: Any = None, rng: Any = None, log: Any = None
) -> None:
    """Hold the Line (Cavalier): reacción del bando tras un ataque con tirada.

    Duck-typing SIN entrada en ``HOOK_NAMES`` (patrón
    ``sustituir_ataque``): llama al ``ataque_de_oportunidad`` de los
    rasgos de ``_bando_del(target, ctx)`` —el aliado atacado y su
    bando—; cada rasgo decide con guards propios. Guard de reentrada:
    un ataque de reacción (``ctx.is_reaction``) no vuelve a consultar.
    Sin ``ctx``/``rng`` o sin rasgos que lo defina no hay RNG.
    """
    if target is None or attacker is None or ctx is None or rng is None:
        return
    if getattr(ctx, "is_reaction", False):
        return  # reentrada: un ataque de reacción no dispara otro
    for criatura in _bando_del(target, ctx):
        for rasgo in getattr(criatura, "traits", None) or ():
            metodo = getattr(rasgo, "ataque_de_oportunidad", None)
            if callable(metodo):
                metodo(attacker, target, ctx=ctx, rng=rng, log=log)


def _pre_resolve_attack_range(attacker: Any, atk: Any, ctx: Any, rng: Any) -> None:
    """Hook: permite a los rasgos del atacante modificar el ataque antes de resolver el rango.

    Duck-typing: cada rasgo del atacante puede definir
    ``pre_resolve_attack_range(attacker, atk, *, ctx, rng)``.
    Se llama ANTES de ``resolve_attack_range`` para que cambios en
    ``atk.range_type`` afecten la resolución de rango.
    """
    if attacker is None or atk is None or ctx is None or rng is None:
        return
    for rasgo in getattr(attacker, "traits", None) or []:
        metodo = getattr(rasgo, "pre_resolve_attack_range", None)
        if callable(metodo):
            metodo(attacker, atk, ctx=ctx, rng=rng)


def _sustituir_ataque(attacker: Any, target: Any, atk: Any, rango: Any, ctx: Any, rng: Any) -> Any:
    """Primer resultado no-None de ``sustituir_ataque`` de los rasgos.

    Duck-typing (patrón ``resolver_maestria``, sin hook HOOK_NAMES): cada
    rasgo del atacante puede definir
    ``sustituir_ataque(attacker, target, atk, rango, *, ctx, rng)`` y
    devolver un resultado (p. ej. ``AtaqueSustituido``) para que
    :func:`attack_roll` lo devuelva sin tirar d20. Si ningún rasgo lo
    define o todos devuelven ``None``, devuelve ``None`` **sin consumir
    RNG**: el flujo posterior es idéntico al de siempre.
    """
    for rasgo in getattr(attacker, "traits", None) or []:
        metodo = getattr(rasgo, "sustituir_ataque", None)
        if metodo is None:
            continue
        resultado = metodo(attacker, target, atk, rango, ctx=ctx, rng=rng)
        if resultado is not None:
            return resultado
    return None


def _redirigir_antes_de_tirada(
    target: Any, attacker: Any, atk: Any, ctx: Any, rng: Any, log: Any
) -> Any:
    """Primer objetivo no-None de ``redirigir_ataque_antes_de_tirada``.

    Duck-typing (patrón ``_sustituir_ataque``, sin hook HOOK_NAMES): cada
    rasgo del OBJETIVO puede redirigir el ataque antes de calcular
    modificadores y tirar el d20 (Misdirection del Mastermind). Devuelve
    el nuevo objetivo o ``None``; sin rasgos que lo definan no hay RNG ni
    cambio de flujo.
    """
    for rasgo in getattr(target, "traits", None) or []:
        metodo = getattr(rasgo, "redirigir_ataque_antes_de_tirada", None)
        if metodo is None:
            continue
        nuevo = metodo(attacker, target, atk, ctx=ctx, rng=rng, log=log)
        if nuevo is not None:
            return nuevo
    return None


def _decidir_maniobra(
    attacker: Any,
    target: Any,
    atk: Any,
    rango: Any,
    *,
    roll: int,
    total: int,
    ca: int,
    hit: bool,
    ctx: Any,
    rng: Any,
    log: Any,
) -> tuple[bool, int]:
    """Punto ÚNICO de decisión de maniobras por ataque (Battle Master).

    Duck-typing (patrón ``_sustituir_ataque``, sin hook HOOK_NAMES): el
    primer rasgo que define
    ``decidir_maniobra(attacker, target, atk, rango, *, roll, total, ca,
    hit, ctx, rng, log)`` recibe la tirada ya conocida y devuelve
    ``(hit, total)`` posiblemente corregidos (Precision Attack puede
    subir el total y convertir un fallo en impacto). Se le llama justo
    DESPUÉS de conocer el resultado y ANTES de aplicar efectos; una
    maniobra como máximo por ataque. El bonificador defensivo del
    defensor (Parry) ya se resolvió antes: la conversión de Precision
    no lo vuelve a consultar (simplificación documentada). Sin rasgos
    que lo definan devuelve los valores recibidos **sin consumir RNG**.
    """
    for rasgo in getattr(attacker, "traits", None) or []:
        metodo = getattr(rasgo, "decidir_maniobra", None)
        if metodo is None:
            continue
        hit, total = metodo(
            attacker,
            target,
            atk,
            rango,
            roll=roll,
            total=total,
            ca=ca,
            hit=hit,
            ctx=ctx,
            rng=rng,
            log=log,
        )
        break
    return hit, total


def _decidir_homing_strike(
    attacker: Any,
    target: Any,
    atk: Any,
    rango: Any,
    *,
    roll: int,
    total: int,
    ca: int,
    hit: bool,
    ctx: Any,
    rng: Any,
    log: Any,
) -> tuple[bool, int]:
    """Homing Strikes (Soulknife 9): dado psiónico a una hoja fallida.

    Duck-typing (sin hook HOOK_NAMES): el primer rasgo del atacante que
    define ``decidir_homing_strike(...)`` puede sumar un dado y convertir
    el fallo en impacto. Sin rasgo que lo defina devuelve los valores sin
    consumir RNG.
    """
    for rasgo in getattr(attacker, "traits", None) or []:
        metodo = getattr(rasgo, "decidir_homing_strike", None)
        if metodo is None:
            continue
        hit, total = metodo(
            attacker,
            target,
            atk,
            rango,
            roll=roll,
            total=total,
            ca=ca,
            hit=hit,
            ctx=ctx,
            rng=rng,
            log=log,
        )
        break
    return hit, total


def _decidir_master_duelist(
    attacker: Any,
    target: Any,
    atk: Any,
    rango: Any,
    *,
    roll: int,
    total: int,
    ca: int,
    hit: bool,
    mode: Any,
    ctx: Any,
    rng: Any,
    log: Any,
):
    """Master Duelist (Swashbuckler 17): repite un fallo con Ventaja.

    Duck-typing: el primer rasgo del atacante que define
    ``decidir_master_duelist(...)`` devuelve
    ``(hit, total, roll, crit, fallo_natural)`` o ``None``. Se consulta
    antes de Stroke of Luck y sin rasgo no consume RNG.
    """
    for rasgo in getattr(attacker, "traits", None) or []:
        metodo = getattr(rasgo, "decidir_master_duelist", None)
        if metodo is None:
            continue
        resultado = metodo(
            attacker,
            target,
            atk,
            rango,
            roll=roll,
            total=total,
            ca=ca,
            hit=hit,
            mode=mode,
            ctx=ctx,
            rng=rng,
            log=log,
        )
        if resultado is not None:
            return resultado
    return None


def _golpe_de_suerte(
    attacker: Any,
    target: Any,
    atk: Any,
    rango: Any,
    *,
    roll: int,
    total: int,
    ca: int,
    hit: bool,
    ctx: Any,
    rng: Any,
    log: Any,
):
    """Stroke of Luck (Pícaro, 20): convierte un fallo en un 20 natural.

    Duck-typing: el primer rasgo que define
    ``golpe_de_suerte(attacker, target, atk, rango, *, roll, total, ca,
    hit, ctx, rng, log)`` devuelve ``(hit, total, crit)`` o ``None``.
    Se consulta tras ``_decidir_maniobra`` y antes del crítico
    automático. Sin rasgo que lo defina, ni consulta ni RNG.
    """
    for rasgo in getattr(attacker, "traits", None) or []:
        metodo = getattr(rasgo, "golpe_de_suerte", None)
        if metodo is None:
            continue
        resultado = metodo(
            attacker,
            target,
            atk,
            rango,
            roll=roll,
            total=total,
            ca=ca,
            hit=hit,
            ctx=ctx,
            rng=rng,
            log=log,
        )
        if resultado is not None:
            return resultado
    return None


def _reducir_dano_recibido(
    target: Any, attacker: Any, rango: Any, dmg: int, *, ctx: Any, rng: Any, log: Any
) -> int:
    """Primer resultado de ``reducir_dano_recibido`` de los rasgos del OBJETIVO.

    Duck-typing (patrón ``_sustituir_ataque``, sin hook HOOK_NAMES): cada
    rasgo del defensor puede definir
    ``reducir_dano_recibido(attacker, rango, dmg, *, ctx, rng, log)``
    y devolver el daño resultante (p. ej. Parry del Battle Master). Se le
    llama justo ANTES de ``inflict_damage``, cuando el golpe ya impactó.
    Sin rasgos que lo definan devuelve ``dmg`` **sin consumir RNG**.
    """
    for rasgo in getattr(target, "traits", None) or []:
        metodo = getattr(rasgo, "reducir_dano_recibido", None)
        if metodo is None:
            continue
        return int(metodo(attacker, rango, dmg, ctx=ctx, rng=rng, log=log))
    return dmg


def _reaccionar_al_fallo(
    target: Any, attacker: Any, rango: Any, *, ctx: Any, rng: Any, log: Any
) -> None:
    """Primer ``reaccionar_al_fallo`` de los rasgos del OBJETIVO (Riposte).

    Duck-typing (patrón ``_reducir_dano_recibido``, sin hook HOOK_NAMES):
    cada rasgo del defensor puede definir
    ``reaccionar_al_fallo(attacker, rango, *, ctx, rng, log)`` y
    resolver su reacción cuando la tirada de ataque enemiga FALLA. Se
    le llama tras la rama de fallo de :func:`attack_roll`. Sin rasgos
    que lo definan **no se consume RNG**.
    """
    for rasgo in getattr(target, "traits", None) or []:
        metodo = getattr(rasgo, "reaccionar_al_fallo", None)
        if metodo is None:
            continue
        metodo(attacker, rango, ctx=ctx, rng=rng, log=log)
        break


def _preparar_tirada(
    attacker: Combatant,
    target: Combatant,
    atk: Attack,
    rng: random.Random,
    log: list[str] | None,
    ctx: Any,
    allow_friendly: bool,
) -> Any:
    """Guardas, rango, distancia, sustitución y modificadores del ataque.

    Devuelve ``(rango, target, modifiers, mode, renuncia, sustituido)``.
    ``target`` puede cambiar por una redirección previa a la tirada
    (Misdirection); los modificadores y la CA se calculan contra él. Si
    un rasgo sustituye el ataque, ``modifiers`` y ``mode`` son ``None`` y
    el llamador debe devolver ``sustituido`` sin tirar d20.
    """
    if not allow_friendly and not attacker.is_hostile_to(target):
        raise ValueError(
            f"{attacker.name} no es hostil a {target.name}: no se permite fuego amigo."
        )
    # Un ataque contra un enemigo extiende la Furia del bárbaro (aunque
    # la tirada falle: basta con haber atacado). Lo limpie ``begin_turn``.
    state = getattr(attacker, "state", None)
    if state is not None:
        with contextlib.suppress(Exception):
            state.attacked_this_turn = True
    # (1) Hook: permite a los rasgos modificar el ataque antes de resolver rango.
    _pre_resolve_attack_range(attacker, atk, ctx, rng)
    # (1) Rango resuelto.
    rango = resolve_attack_range(atk, rng)
    # (2) Estado de distancia del atacante.
    _actualizar_distancia(attacker, rango, log)
    # (2b) Sustitución del ataque por duck-typing: si un rasgo del
    # atacante decide reemplazar esta tirada (Piercing/Seeking Arrow),
    # devuelve su resultado aquí SIN d20, sin ``after_attack_roll`` ni
    # maestrías. Sin rasgos o ``None`` → flujo idéntico sin RNG.
    sustituido = _sustituir_ataque(attacker, target, atk, rango, ctx, rng)
    if sustituido is not None:
        return rango, target, None, None, False, sustituido
    # (2c) Redirección ANTES de calcular modificadores y tirar (Misdirection):
    # el objetivo puede cambiar a quien le da cobertura. Se consulta una sola
    # vez y solo con el objetivo original, así que un ataque no se encadena.
    nuevo = _redirigir_antes_de_tirada(target, attacker, atk, ctx, rng, log)
    if nuevo is not None:
        target = nuevo
    # (3) Modificadores (el rango ya está decidido). Un atacante invisible
    # ataca **con ventaja**; la invisibilidad se quita **después** de
    # resolver el golpe entero, no aquí: «until it attacks» significa que
    # este ataque ya se resuelve con ventaja y con el atacante delante
    # (Parry: «must see the attacker»), y a partir de aquí deja de estar
    # invisible (# TODO: también al lanzar un hechizo o al usar Enlarge;
    # hoy solo la rompe un ataque).
    modifiers = attack_modifiers(attacker, target, atk, rango, ctx=ctx, rng=rng)
    mode = modifiers.mode
    # (4b) Rapid Strike (Samurai, A4): con ventaja neta el rasgo puede
    # renunciar a la ventaja antes del d20 a cambio de un ataque
    # adicional al final de este ataque (consulta duck-typing
    # ``renunciar_ventaja``; sin rasgo que la defina, ni consulta ni
    # RNG). La renuncia quita la ventaja, NO añade desventaja.
    renuncia = _renunciar_ventaja(attacker, atk, mode, ctx, rng)
    if renuncia:
        mode = RollMode.NORMAL
    return rango, target, modifiers, mode, renuncia, None


def _resolver_defensas(
    target: Combatant,
    attacker: Combatant,
    atk: Attack,
    rango: Any,
    mode: Any,
    ctx: Any,
    rng: random.Random,
    log: list[str] | None,
    roll: int,
    total: int,
    crit: bool,
    fallo_natural: bool,
    ca_efectiva: int,
    bonus_total: int,
    auto_crit: bool,
) -> Any:
    """Pasos 5-6b: CA, reacciones del bando defensor y maniobras.

    Devuelve ``(target, roll, total, crit, fallo_natural, ca_efectiva,
    resistencia, hit)``; ``target`` cambia si Cloud Rune redirige el golpe.
    """
    # Estadística: ataques recibidos por objetivos a distancia.
    if getattr(getattr(target, "state", None), "at_range", False):
        recibidos = getattr(ctx, "attacks_at_range", None) if ctx is not None else None
        if recibidos is not None:
            with contextlib.suppress(Exception):
                recibidos.append(1)
    # (6) Bonificador de CA del defensor (Parry): solo se le pregunta si el
    # ataque iba a entrar y no es crítico (un 20 natural acierta siempre,
    # así que el rasgo no tendría nada que hacer). Como la tirada y la CA
    # se le pasan, el rasgo solo gasta su reacción si con eso el golpe
    # falla.
    if not fallo_natural and not crit and total >= ca_efectiva:
        extra_ca = _bonus_defensivo(target, attacker, rango, total, ca_efectiva, ctx, rng)
        if extra_ca:
            ca_efectiva += extra_ca
    # Warding Maneuver (Cavalier): el bando del defensor (él mismo o
    # sus aliados) puede reaccionar con CA extra y, si el golpe sigue
    # entrando, resistencia. Se consulta si el golpe iba a entrar —o si
    # es crítico, que siempre impacta pero la resistencia aplica—; un
    # 1 natural no consulta.
    resistencia_defensor = False
    if crit or (not fallo_natural and total >= ca_efectiva):
        defensa = _defensa_del_bando(
            target, attacker, rango, total=total, ca=ca_efectiva, ctx=ctx, rng=rng
        )
        if defensa is not None:
            resistencia_defensor = bool(defensa.resistencia)
            if not crit and defensa.ac_extra:
                ca_efectiva += defensa.ac_extra
    # Runic Shield (Rune Knight): si el golpe iba a entrar, el bando
    # del defensor puede forzar la repetición del d20 (un solo d20 en
    # modo normal, sin conservar la ventaja original). El total nuevo
    # se compara con la CA ya modificada y el crítico/1 natural se
    # reevalúan con el umbral del atacante; si ahora falla, no hay
    # daño ni efectos de impacto (la línea siguiente recalcula ``hit``).
    if crit or (not fallo_natural and total >= ca_efectiva):
        repetido = _repetir_d20_del_bando(
            target, attacker, rango, bonus=bonus_total, ctx=ctx, rng=rng, atk=atk, log=log
        )
        if repetido is not None:
            roll, total, crit, fallo_natural = repetido
    # Cloud Rune (Rune Knight): si el golpe sigue entrando, el bando
    # del defensor puede redirigirlo a otro enemigo del dueño. Roll,
    # total y crítico se conservan; solo se recalcula la CA contra el
    # nuevo objetivo (el ``hit`` de la línea siguiente ya lo contempla
    # y el daño de abajo se aplica a ``target``, que pasa a ser él).
    if crit or (not fallo_natural and total >= ca_efectiva):
        redirigido = _redirigir_del_bando(
            target, attacker, rango, ctx=ctx, rng=rng, atk=atk, log=log
        )
        if redirigido is not None:
            target = redirigido
            ca_efectiva = effective_ac(target)
    hit = crit or (not fallo_natural and total >= ca_efectiva)
    # (6b) Punto ÚNICO de decisión de maniobras (Battle Master): tras
    # conocer la tirada y ANTES de aplicar efectos. Puede corregir el
    # total y el impacto (Precision); sin rasgo que lo defina el flujo
    # es idéntico y no consume RNG.
    hit, total = _decidir_maniobra(
        attacker,
        target,
        atk,
        rango,
        roll=roll,
        total=total,
        ca=ca_efectiva,
        hit=hit,
        ctx=ctx,
        rng=rng,
        log=log,
    )
    # Homing Strikes (Soulknife): corrige un fallo con la hoja psíquica.
    # Sin rasgo que lo defina, mismo flujo y cero RNG.
    hit, total = _decidir_homing_strike(
        attacker,
        target,
        atk,
        rango,
        roll=roll,
        total=total,
        ca=ca_efectiva,
        hit=hit,
        ctx=ctx,
        rng=rng,
        log=log,
    )
    # Master Duelist (Swashbuckler): un fallo se repite con Ventaja antes
    # de Stroke of Luck. Sin rasgo, mismo flujo y cero RNG.
    duelo = _decidir_master_duelist(
        attacker,
        target,
        atk,
        rango,
        roll=roll,
        total=total,
        ca=ca_efectiva,
        hit=hit,
        mode=mode,
        ctx=ctx,
        rng=rng,
        log=log,
    )
    if duelo is not None:
        hit, total, roll, crit, fallo_natural = duelo
    # Golpe de Suerte (Pícaro, 20): un fallo puede convertirse en 20
    # natural (crítico si impacta). Sin rasgo, ni consulta ni RNG.
    suerte = _golpe_de_suerte(
        attacker,
        target,
        atk,
        rango,
        roll=roll,
        total=total,
        ca=ca_efectiva,
        hit=hit,
        ctx=ctx,
        rng=rng,
        log=log,
    )
    if suerte is not None:
        hit, total, crit = suerte
    # Crítico automático (objetivo paralizado o inconsciente a cuerpo a
    # cuerpo): el impacto es crítico aunque el d20 esté fuera del rango
    # crítico; un 1 natural sigue fallando.
    if hit and auto_crit:
        crit = True
    return (target, roll, total, crit, fallo_natural, ca_efectiva, resistencia_defensor, hit)


def _efectos_tras_tirada(
    attacker: Combatant,
    target: Combatant,
    atk: Attack,
    hit: bool,
    dmg: int | None,
    rango: Any,
    renuncia: bool,
    ctx: Any,
    rng: random.Random,
    log: list[str] | None,
) -> None:
    """Maestrías, disparadores posteriores y contraataques del ataque."""
    # Reacción del defensor al FALLO de la tirada (p. ej. Riposte del
    # Battle Master): duck-typing sobre el OBJETIVO, igual que Parry.
    if not hit:
        _reaccionar_al_fallo(target, attacker, rango, ctx=ctx, rng=rng, log=log)
    # Tras resolver la tirada (acierte o falle): p. ej. el ataque extra de
    # las Garras del Path of the Beast, que se dispara «cuando atacas con
    # ellas», no solo cuando impactan.
    # Maestría con Armas: solo si el arma trae clave (los monstruos/PCs sin
    # ella no invocan nada → cero coste y cero RNG).
    if str(getattr(atk, "mastery", "") or "").strip():
        from ...rules.mastery import al_acertar, al_fallar

        if hit:
            al_acertar(attacker, target, atk, damage=dmg, rango=rango, ctx=ctx, rng=rng, log=log)
        else:
            al_fallar(attacker, target, atk, rango=rango, ctx=ctx, rng=rng, log=log)
    _trigger_after_attack_roll(attacker, target, atk, hit, log, ctx, rng)
    # Panache (Swashbuckler): un ataque de un compañero, acierte o falle,
    # termina la marca DESPUÉS de resolverlo.
    romper_panache(target, attacker)
    # Hold the Line (Cavalier): tras resolver un ataque con tirada
    # (acerte o falle) el bando del OBJETIVO puede contraatacar. Los
    # hechizos de salvación y el área no pasan por aquí.
    _oportunidad_contra_bando(target, attacker, ctx=ctx, rng=rng, log=log)
    # Rapid Strike: tras resolver el ataque principal (impacte o
    # falle), el ataque adicional corre el MISMO flujo completo contra
    # el mismo objetivo (el efectivo, por si Cloud Rune redirigió). No
    # gasta Extra Attack (está dentro de attack_roll, no en el bucle
    # de la acción) ni puede reactivarse: el flag por turno ya está
    # gastado en la renuncia.
    if renuncia:
        attack_roll(attacker, target, atk, rng, log, ctx=ctx)


def attack_roll(
    attacker: Combatant,
    target: Combatant,
    atk: Attack,
    rng: random.Random,
    log: list[str] | None = None,
    verbose: bool = False,
    ctx: Any = None,
    allow_friendly: bool = False,
) -> Any:
    """Resuelve un ataque.

    Secuencia (documentada):

    1. ``resolve_attack_range``: se decide el rango (un arma "cuerpo a
       cuerpo o a distancia" se decide con ``pick`` en **cada** ataque, lo
       que consume RNG).
    2. Se actualiza ``attacker.state.at_range`` (un ataque a distancia deja
       al atacante a distancia; uno cuerpo a cuerpo, cerca).
    3. ``attack_modifiers`` con el rango ya resuelto: un atacante invisible
       ataca con ventaja.
    4. Tirada del d20 con el modo obtenido.
    5. CA efectiva del objetivo (+2 si está a distancia) y comparación con
       la tirada.
    6. Si el ataque iba a entrar, los rasgos del defensor pueden subir su
       CA **contra ese ataque** (Parry), que es cuando se les consulta.
    7. La invisibilidad del atacante termina («until it attacks»): aquí, y
       no antes, porque mientras exista el ataque sale con ventaja y el
       defensor **no puede verlo** (Parry: «must see the attacker»).

    ``allow_friendly`` salta la salvaguarda de fuego amigo para un efecto
    que **fuerza** a un combatiente a atacar a su propio bando (p. ej. la
    rama de venganza de la Fiereza infecciosa); el valor por defecto
    ``False`` conserva el guard en todas las llamadas normales.

    Devuelve el resultado de un ``sustituir_ataque`` de los rasgos (si lo
    hay) en el paso 2b; en ese caso no tira d20 y devuelve ese objeto.
    """
    rango, target, modifiers, mode, renuncia, sustituido = _preparar_tirada(
        attacker, target, atk, rng, log, ctx, allow_friendly
    )
    if sustituido is not None:
        return sustituido
    # (4) Tirada.
    result = roll_d20(rng, mode)
    roll = result.value
    bonus = attacker.to_hit(atk)
    total = roll + bonus + modifiers.bonus
    # ¿Crítico y 1 natural? según el umbral del ATACANTE (20 por
    # defecto; Champion lo amplía vía duck-typing). Mismo sitio y mismo
    # orden que el antiguo ``roll == 20``.
    crit, fallo_natural = evaluar_d20(roll, attacker, atk)
    # (5) CA efectiva (cobertura a distancia).
    ca_efectiva = effective_ac(target)
    (target, roll, total, crit, fallo_natural, ca_efectiva, resistencia_defensor, hit) = (
        _resolver_defensas(
            target,
            attacker,
            atk,
            rango,
            mode,
            ctx,
            rng,
            log,
            roll,
            total,
            crit,
            fallo_natural,
            ca_efectiva,
            bonus + modifiers.bonus,
            modifiers.auto_crit_on_hit,
        )
    )
    # (7) Termina la invisibilidad del atacante («until it attacks»), ya
    # resuelto el golpe: mientras existía no se le podía ver (Parry).
    if remove_invisibility_on_action(attacker) and log is not None:
        log.append(f"  {attacker.name} deja de estar invisible (ataca)")
    log_enabled = log is not None
    dmg = None
    if hit:
        dmg = _resolver_dano_y_efectos(
            attacker,
            target,
            atk,
            rango,
            crit,
            roll,
            result,
            bonus,
            total,
            mode,
            modifiers,
            ca_efectiva,
            resistencia_defensor,
            ctx,
            rng,
            log,
            log_enabled,
        )

    elif log_enabled:
        mode_tag = _mode_tag(mode, result, modifiers.reason())
        ca_tag = (
            f" (+{RANGED_COVER_AC_BONUS} cobertura a distancia)"
            if getattr(getattr(target, "state", None), "at_range", False)
            else ""
        )
        log.append(
            f"  {attacker.name} -> {target.name} con {atk.name}: "
            f"{roll}{mode_tag}+{bonus}={total} vs CA {ca_efectiva}{ca_tag}, falla"
        )
    _efectos_tras_tirada(attacker, target, atk, hit, dmg, rango, renuncia, ctx, rng, log)
