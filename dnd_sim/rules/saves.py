"""Tiradas de salvación y daño con salvación (D&D 5e)."""
from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Any, Literal

from ..core.abilities import normalize_ability
from ..core.dice import RollMode, roll_d20, roll_dice
from .damage import apply_damage_modifiers, parse_damage_type

# ``normalize_ability`` vive en :mod:`dnd_sim.core.abilities` (capa core):
# la necesita ``combatant`` y este módulo ya no importa a ``combatant``, así
# que el ciclo saves <-> combatant no puede aparecer. Se reexporta aquí en
# ``__all__`` para no romper la API pública histórica.


# --- SaveResult / saving_throw -----------------------------------------------

@dataclass
class SaveResult:
    ability: str
    dc: int
    rolls: list[int]
    bonus: int
    total: int
    success: bool
    mode: RollMode
    # Fallo automático por condición (aturdido/paralizado/petrificado...):
    # no se tiran dados.
    auto_fail: bool = False
    # True si el fallo se convirtió en éxito con la Resistencia legendaria.
    legendary_resistance_used: bool = False


def _resolve_mode_str(value: Any) -> RollMode:
    if value is None:
        return RollMode.NORMAL
    if isinstance(value, RollMode):
        return value
    text = str(value).strip().lower()
    for mode in RollMode:
        if text == mode.value:
            return mode
    # alias
    if text in ("adv", "advantage"):
        return RollMode.ADVANTAGE
    if text in ("dis", "disadvantage"):
        return RollMode.DISADVANTAGE
    return RollMode.NORMAL


def saving_throw(target: Any, ability: str, dc: int, rng: random.Random,
                 mode: Any = None, *, kind: str | None = None,
                 magical: bool = False, ctx: Any = None) -> SaveResult:
    """Tira una salvación de D&D 5e.

    Un 20 natural NO es éxito automático y un 1 natural NO es fallo
    automático: éxito si total >= dc.

    Las condiciones pueden provocar un **fallo automático** (aturdido,
    paralizado, inconsciente o petrificado fallan siempre FUE y DES): en ese
    caso no se tiran dados y no se consume RNG.

    **Resistencia mágica**: si ``magical`` es True y el objetivo tiene el
    rasgo ``magic_resistance``, la salvación tira con ventaja (una fuente
    más en :func:`dnd_sim.rules.roll_modifiers.save_modifiers`). Ventaja y
    desventaja se anulan entre sí como siempre.

    **Resistencia legendaria**: si la salvación falla (incluido el fallo
    automático) y el objetivo tiene usos de resistencia legendaria, se puede
    convertir el fallo en éxito (según ``resistance_probability``). El
    resultado se marca con ``legendary_resistance_used``.

    ``kind`` dice qué tipo de efecto provoca la salvación cuando quien lo
    conoce lo pasa (``"turn"`` = efecto que convierte no-muertos); lo
    reciben los hooks de rasgo vía
    :func:`dnd_sim.rules.roll_modifiers.save_modifiers`.

    ``ctx`` es el contexto de combate opcional: si llega, los hooks
    ``grant_save_modifiers`` de los rasgos del **resto** de combatientes
    pueden añadir ventaja/desventaja a esta salvación (p. ej. Zealous
    Presence). Sin ``ctx`` no se consulta a nadie (cero coste y cero RNG).
    """
    ab = normalize_ability(ability)
    from .roll_modifiers import save_modifiers
    modifiers = save_modifiers(target, ab, kind, magical=magical, ctx=ctx, rng=rng)

    if modifiers.auto_fail:
        return _con_resistencia_legendaria(target, SaveResult(
            ability=ab,
            dc=int(dc),
            rolls=[],
            bonus=0,
            total=0,
            success=False,
            mode=RollMode.NORMAL,
            auto_fail=True,
        ), rng)

    if mode is None:
        mode = modifiers.mode
    else:
        mode = _resolve_mode_str(mode)
    # A3: consulta perezosa a los rasgos (duck-typing, sin HOOK_NAMES);
    # sin ``ctx`` no se consulta a nadie (cero coste y cero RNG).
    bonus_q = 0
    if ctx is not None:
        from .roll_modifiers import fusionar_modo, modificar_salvacion
        ventaja, desventaja, bonus_q = modificar_salvacion(ab, target, ctx)
        mode = fusionar_modo(mode, ventaja, desventaja)
    bonus = 0
    try:
        bonus = target.saving_throw_bonus(ab)
    except Exception:
        pass
    bonus = int(bonus) + int(bonus_q)
    # Bulwark of Force (Psi Warrior): +2 solo a salvaciones de DES
    # (misma magnitud que la cobertura; ``at_range`` no da salvaciones,
    # así que aquí no hay qué acotar).
    if ab == "dex":
        try:
            from .roll_modifiers import (
                RANGED_COVER_AC_BONUS, cobertura_bulwark_activa)
            if cobertura_bulwark_activa(target):
                bonus = int(bonus) + RANGED_COVER_AC_BONUS
        except Exception:
            pass
    result = roll_d20(rng, mode)
    total = result.value + int(bonus)
    # Suelo del total (Indomitable Might): si el rasgo fija un mínimo y la
    # tirada sale más baja, se usa el mínimo.
    if getattr(modifiers, "minimum_total", None) is not None:
        total = max(int(total), int(modifiers.minimum_total))
    success = total >= int(dc)
    return _con_resistencia_legendaria(target, SaveResult(
        ability=ab,
        dc=int(dc),
        rolls=list(result.rolls),
        bonus=int(bonus),
        total=int(total),
        success=bool(success),
        mode=mode,
    ), rng)


def _con_resistencia_legendaria(target: Any, result: SaveResult,
                                rng: random.Random) -> SaveResult:
    """Punto único donde se aplica la Resistencia legendaria.

    Import local (evita el ciclo ``saves`` -> ``legendary`` -> ``area`` ->
    ``saves``).
    """
    from .legendary import legendary_resistance
    try:
        return legendary_resistance(target, result, rng)
    except Exception:
        return result


def registrar_resistencia(ctx: Any, target: Any, result: SaveResult) -> SaveResult:
    """Log y estadísticas si la Resistencia legendaria se ha gastado.

    Se llama justo después de cada :func:`saving_throw` (el único sitio
    con contexto de combate). Si la salvación sigue fallando después de
    la Resistencia legendaria, aquí se despacha también el hook
    ``after_failed_save`` de los rasgos de ``target`` (p. ej. Unstable
    Backlash, Fanatical Focus): sin ``ctx``, sin fallo o sin rasgos que
    lo sobrescriban no se consulta nada (cero coste y cero RNG). Un rasgo
    puede **devolver** un ``SaveResult`` nuevo que sustituya al original
    (la repetición de Fanatical Focus): si lo hace, es el valor que
    devuelven los call sites.
    """
    from .legendary import registrar_resistencia_legendaria
    try:
        result = registrar_resistencia_legendaria(ctx, target, result)
    except Exception:
        pass
    return _avisar_fallo_salvacion(target, result, ctx)


def _avisar_fallo_salvacion(target: Any, result: SaveResult,
                            ctx: Any) -> SaveResult:
    """Despacha el hook ``after_failed_save`` si la salvación falló.

    Devuelve ``result`` (o el ``SaveResult`` que un rasgo devuelva para
    sustituirlo; si uno lo salva, se corta el bucle).
    """
    if ctx is None or target is None or result.success:
        return result
    traits = getattr(target, "traits", None)
    if not traits:
        return result
    from .traits.base import hooks
    for rasgo in hooks(traits, "after_failed_save"):
        nuevo = rasgo.after_failed_save(target, result.ability, result, ctx)
        if nuevo is not None:
            result = nuevo
            if result.success:
                break
    return result


# --- SaveDamage / resolve_save_damage ---------------------------------------

@dataclass
class SaveDamage:
    ability: Any
    dc: int
    damage: str
    damage_type: Any = "bludgeoning"
    on_success: Literal["none", "half"] = "none"
    # El efecto ES mágico (hechizos). Documentación única del significado:
    # dnd_sim/model/combatant.py.
    magical: bool = False
    # Info del hechizo para Spell Thief (opcional, rellenado por spell_action).
    spell_level: int | None = None
    spell_index: str | None = None
    spell_name: str | None = None

    def __post_init__(self) -> None:
        self.ability = normalize_ability(self.ability)
        try:
            self.damage_type = parse_damage_type(self.damage_type)
        except Exception:
            pass


def _as_combat_context(ctx: Any) -> Any:
    return ctx


from ..core.log import log_line as _log_line


def _inflict_for_save(target: Any, amount: int, damage_type: Any,
                      source: Any, ctx: Any = None, *,
                      magical: bool = False) -> None:
    # Import local para evitar ciclos.
    from .damage import inflict_damage
    inflict_damage(target, amount, damage_type, source=source, ctx=ctx,
                   magical=magical)


@dataclass
class SaveDamageOutcome:
    """Resultado de aplicar un daño con salvación a un objetivo."""

    save: SaveResult
    rolled_damage: int
    damage_after_save: int
    final_damage: int
    damage_type: Any = None


def _mode_tag(save: SaveResult) -> str:
    """ Sufijo de log con la tirada (ventaja/desventaja)."""
    if save.mode == RollMode.ADVANTAGE:
        return f" (ventaja: {save.rolls[0]}, {save.rolls[1]} -> {save.value - save.bonus})"
    if save.mode == RollMode.DISADVANTAGE:
        return f" (desventaja: {save.rolls[0]}, {save.rolls[1]} -> {save.value - save.bonus})"
    return ""


def _outcome_tag(save: SaveResult, on_success: str) -> str:
    """Etiqueta de log del resultado de la salvación."""
    if save.success and on_success == "half":
        return "mitad"
    if save.success and on_success == "none":
        return "ninguno"
    return "completo"


def _evasion_de(target: Any, ability: Any, on_success: Any) -> bool:
    """¿Algún rasgo del objetivo activa Evasion para este efecto?

    Duck-typing (patrón ``_reducir_dano_recibido``): el rasgo define
    ``evasion(ability, on_success) -> bool``. Sin rasgo que lo defina,
    ``False`` y ningún RNG.
    """
    for rasgo in (getattr(target, "traits", None) or ()):
        metodo = getattr(rasgo, "evasion", None)
        if metodo is None:
            continue
        try:
            return bool(metodo(ability, on_success))
        except Exception:
            return False
    return False


def _spell_thief_intercept(source: Any, target: Any, effect: SaveDamage,
                           ctx: Any) -> bool:
    """Spell Thief (Arcane Trickster 17): intercepción de hechizo.

    Se consulta a los rasgos del objetivo (duck-typing) para ver si quiere
    usar su reacción. Si lo usa, fuerza al lanzador a una salvación contra
    la CD de hechizos del AT. Si el lanzador falla:
    - El efecto contra el AT se anula (ya manejado por el llamante).
    - El AT roba el hechizo si es nivel >= 1 y lo puede lanzar.
    - El lanzador no puede volver a lanzar ese hechizo en el combate.

    Devuelve ``True`` si el efecto fue interceptado y negado.
    """
    if ctx is None or target is None or source is None:
        return False
    # Solo hechizos mágicos (no alientos, etc.).
    if not getattr(effect, "magical", False):
        return False
    # Buscar rasgo con spell_thief_intercept.
    for rasgo in (getattr(target, "traits", None) or []):
        fn = getattr(rasgo, "spell_thief_intercept", None)
        if not callable(fn):
            continue
        return fn(source, effect, ctx)
    return False


def apply_save_damage(source: Any, target: Any, effect: SaveDamage,
                       rolled_damage: int, ctx: Any, on_resolved=None) -> SaveDamageOutcome:
    """Núcleo del daño con salvación: el daño **ya está tirado**.

    Hace, en este orden: tirada de salvación propia del objetivo ->
    aplicación de ``on_success`` (mitad/nada/completo) -> resistencias,
    vulnerabilidades e inmunidades del objetivo -> ``inflict_damage``.

    ``on_resolved`` es un callback opcional que recibe el
    :class:`SaveDamageOutcome` justo antes de infligir el daño (permite
    loguear con el daño final ya calculado).

    No tira el daño: eso es responsabilidad de quien llama (así un área puede
    compartir la misma tirada base entre varios objetivos).
    """
    # Spell Thief (Arcane Trickster 17): intercepción antes de la salvación.
    interceptado = _spell_thief_intercept(source, target, effect, ctx)
    if interceptado:
        # Efecto negado contra el objetivo: devolver outcome con éxito y 0 daño.
        from ..core.dice import RollMode
        sr = SaveResult(
            ability=effect.ability, dc=int(effect.dc), rolls=[],
            bonus=0, total=0, success=True, mode=RollMode.NORMAL,
            auto_fail=False,
        )
        return SaveDamageOutcome(
            save=sr, rolled_damage=rolled_damage,
            damage_after_save=0, final_damage=0,
            damage_type=effect.damage_type,
        )

    eff = effect
    if not isinstance(eff, SaveDamage):
        eff = SaveDamage(
            ability=getattr(effect, "ability", "dex"),
            dc=getattr(effect, "dc", 0),
            damage=getattr(effect, "damage", "0"),
            damage_type=getattr(effect, "damage_type", "bludgeoning"),
            on_success=getattr(effect, "on_success", "none"),
            magical=bool(getattr(effect, "magical", False)),
        )

    rng = getattr(ctx, "rng", None)
    if rng is None and hasattr(ctx, "randint"):
        rng = ctx

    raw_damage = int(rolled_damage)

    # 1. Tirar salvación (la del objetivo: ventaja/desventaja propias).
    #    ``magical=eff.magical``: la Resistencia mágica solo aplica si el
    #    efecto es mágico (hechizo); los alientos y salvaciones de ficha
    #    van con False por defecto.
    sr = saving_throw(target, eff.ability, int(eff.dc), rng,
                      magical=eff.magical, ctx=ctx)
    sr = registrar_resistencia(ctx, target, sr)

    # 2. Aplicar el éxito de la salvación. Evasion (Pícaro, 7): si el
    #    efecto permite salvación de DES para mitad, éxito = 0 y fallo =
    #    mitad. Sin rasgo que lo defina, el flujo es idéntico.
    if (eff.on_success == "half"
            and _evasion_de(target, eff.ability, eff.on_success)):
        dmg_after_save = 0 if sr.success else raw_damage // 2
    elif sr.success:
        if eff.on_success == "half":
            dmg_after_save = raw_damage // 2
        else:
            dmg_after_save = 0
    else:
        dmg_after_save = raw_damage

    # 3. Aplicar modificadores del objetivo.
    dt = eff.damage_type
    try:
        dt = parse_damage_type(dt)
    except Exception:
        pass
    final = apply_damage_modifiers(int(dmg_after_save), dt, target,
                                   magical=eff.magical)

    outcome = SaveDamageOutcome(
        save=sr,
        rolled_damage=raw_damage,
        damage_after_save=int(dmg_after_save),
        final_damage=int(final),
        damage_type=dt,
    )

    # 4. Log (antes de infligir, como en el flujo original).
    if on_resolved is not None:
        try:
            on_resolved(outcome)
        except Exception:
            pass

    # 5. Infligir daño por la función única.
    _inflict_for_save(target, final, dt, source, ctx, magical=eff.magical)

    return outcome


def resolve_save_damage(source: Any, target: Any, effect: SaveDamage,
                        ctx: Any) -> int:
    """Resuelve daño con salvación. Devuelve el daño final infligido.

    Orden del RNG: daño primero, luego salvación.
    """
    # Obtener rng.
    rng = getattr(ctx, "rng", None)
    if rng is None and hasattr(ctx, "randint"):
        rng = ctx

    # Obligar a un enemigo a tirar salvación extiende la Furia: el que
    # fuerza es ``source``. Lo limpie ``begin_turn``.
    state = getattr(source, "state", None)
    if state is not None:
        try:
            state.forced_save_this_turn = True
        except Exception:
            pass

    eff = effect
    if not isinstance(eff, SaveDamage):
        # tolerante: construir desde dict-like
        eff = SaveDamage(
            ability=getattr(effect, "ability", "dex"),
            dc=getattr(effect, "dc", 0),
            damage=getattr(effect, "damage", "0"),
            damage_type=getattr(effect, "damage_type", "bludgeoning"),
            on_success=getattr(effect, "on_success", "none"),
        )

    verbose = bool(getattr(ctx, "verbose", False)) or (getattr(ctx, "log", None) is not None)

    # 1. Tirar daño completo UNA vez.
    raw_damage = roll_dice(str(eff.damage), rng)

    def _log_line_outcome(outcome: SaveDamageOutcome) -> None:
        if not verbose:
            return
        sr = outcome.save
        roll_value = sr.total - sr.bonus
        mode_tag = _mode_tag(sr)
        outcome_tag = _outcome_tag(sr, eff.on_success)
        _log_line(ctx, f"  {getattr(source, 'name', source)} -> {getattr(target, 'name', target)}: "
                 f"salvación {sr.ability.upper()} {roll_value}{mode_tag}+{sr.bonus}={sr.total} "
                 f"vs CD {sr.dc}, {'éxito' if sr.success else 'fallo'}, "
                 f"daño {outcome.rolled_damage} -> {outcome.damage_after_save} ({outcome_tag})")

    # 2. Núcleo: salvación, modificadores del objetivo e infligir daño.
    outcome = apply_save_damage(source, target, eff, raw_damage, ctx,
                                on_resolved=_log_line_outcome)

    # 3. Reacción del objetivo al recibir daño (p. ej. Hellish Rebuke).
    if int(outcome.final_damage) > 0:
        _reaccion_si_procede(target, ctx)

    return int(outcome.final_damage)


def _reaccion_si_procede(target: Any, ctx: Any) -> None:
    """Dispara la reacción de ``target`` si acaba de recibir daño (5e).

    Import perezoso de ``spells`` para evitar ciclos de importación.
    """
    if target is None or ctx is None:
        return
    from .spells import trigger_reaction
    try:
        trigger_reaction(target, ctx)
    except Exception:
        pass


# Exportar normalize para uso interno también.
__all__ = [
    "ABILITY_ALIASES",
    "normalize_ability",
    "SaveResult",
    "saving_throw",
    "registrar_resistencia",
    "SaveDamage",
    "SaveDamageOutcome",
    "apply_save_damage",
    "resolve_save_damage",
]
