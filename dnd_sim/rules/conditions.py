"""Condiciones de D&D 5e: estado, duración e implicaciones.

Catálogo cerrado de condiciones (las que afectan a tiradas, acciones y daño).
El estado vive en :class:`ConditionTracker` (uno por combatiente); las reglas
de tiradas viven en :mod:`dnd_sim.rules.roll_modifiers`.

Ninguna mecánica de este módulo consume RNG por sí sola: solo las
salvaciones de repetición del final de turno (y solo si existen).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from ..core.targeting import valid_targets
from ..model.actions import ActionType, CombatAction, actor_is_alive


class Condition(Enum):
    """Condiciones modeladas (catálogo cerrado)."""

    BLINDED = "blinded"
    # Bendición: +1d4 a pruebas de característica y salvaciones (Bless).
    BLESSED = "blessed"
    # Resistencia a un tipo de daño.
    RESISTANT = "resistant"
    # Hechizado: mientras lo esté, sus objetivos se invierten (ataca a los
    # de su propio bando).
    CHARMED = "charmed"
    # Concentración: solo se puede mantener una concentración por lanzador
    # (lanzar otro hechizo concentrado termina la anterior).
    CONCENTRATION = "concentration"
    # Agrandado: ventaja en pruebas y salvaciones de Fuerza (Enlarge del
    # duergar y el hechizo Enlarge/Reduce); el daño crece según la fuente.
    ENLARGED = "enlarged"
    FRIGHTENED = "frightened"
    # Guiado: +1d4 a una prueba de característica (PHB 2024: no se consume
    # al usarla, dura lo que el hechizo).
    GUIDED = "guided"
    # Señalado: el objetivo otorga ventaja a quien lo ataque (Luz de hadas,
    # Rayo guía).
    MARKED = "marked"
    INCAPACITATED = "incapacitated"
    # Invisible: adaptación al simulador, desventaja al ser atacado (el
    # invisible no se ve; su ventaja propia al atacar aún no se modela).
    INVISIBLE = "invisible"
    PARALYZED = "paralyzed"
    PETRIFIED = "petrified"
    POISONED = "poisoned"
    PRONE = "prone"
    # Agarrado (PHB 2024): la criatura agarrada ataca con desventaja salvo
    # contra su agarrador (véase roll_modifiers). La instancia guarda al
    # agarrador en ``source``; el escape lo intenta al inicio de su turno.
    GRAPPLED = "grappled"
    RESTRAINED = "restrained"
    # Ralentizado (hechizo Slow): velocidad a la mitad, -2 CA y salv. DEX,
    # no reacciones, solo acción O bonus action, 1 ataque máx.
    SLOWED = "slowed"
    # Obligado (hechizo Compulsion): forzado a moverse en dirección elegida.
    COMPULSION = "compulsion"
    STUNNED = "stunned"
    UNCONSCIOUS = "unconscious"
    # Marca del cazador (PHB 2024): el **portador** inflige +1d6 Fuerza
    # con sus ataques (véase CONDITION_ATTACK_DAMAGE).
    HUNTERS_MARK = "hunters_mark"
    # Favor divino (PHB 2024): el **portador** inflige +1d4 Radiante.
    DIVINE_FAVOR = "divine_favor"
    # Bendición (Bane): -1d4 a ataques y salvaciones.
    BANED = "baned"
    # Silencio: no puede lanzar hechizos con componente verbal.
    SILENCED = "silenced"
    # Agotamiento (no se modela completamente, solo como marcador).
    EXHAUSTION = "exhaustion"
    # Marcado radiante (Luz de hadas, etc.).
    RADIANT_MARKED = "radiant_marked"


# Condiciones que NO se modelan, con el motivo (no son miembros del Enum).
EXCLUDED_CONDITIONS: dict[str, str] = {
    "deafened": "sentidos: no se modelan (no afectan a tiradas).",
    "exhausted": "el agotamiento depende de la edición de reglas.",
}

# Condiciones que implican otras (5e): STUNNED/PARALYZED/PETRIFIED/UNCONSCIOUS
# incapacitan y UNCONSCIOUS además derriba.
IMPLIED_CONDITIONS: dict[Condition, tuple[Condition, ...]] = {
    Condition.STUNNED: (Condition.INCAPACITATED,),
    Condition.PARALYZED: (Condition.INCAPACITATED,),
    Condition.PETRIFIED: (Condition.INCAPACITATED,),
    Condition.UNCONSCIOUS: (Condition.INCAPACITATED, Condition.PRONE),
}

# Etiquetas en español para el log.
CONDITION_LABELS: dict[Condition, str] = {
    Condition.BLINDED: "cegado",
    Condition.BLESSED: "bendecido",
    Condition.RESISTANT: "resistente",
    Condition.CHARMED: "hechizado",
    Condition.CONCENTRATION: "concentrado",
    Condition.ENLARGED: "agrandado",
    Condition.FRIGHTENED: "aterrorizado",
    Condition.GUIDED: "guiado",
    Condition.INCAPACITATED: "incapacitado",
    Condition.INVISIBLE: "invisible",
    Condition.MARKED: "señalado",
    Condition.PARALYZED: "paralizado",
    Condition.PETRIFIED: "petrificado",
    Condition.POISONED: "envenenado",
    Condition.PRONE: "derribado",
    Condition.GRAPPLED: "agarrado",
    Condition.RESTRAINED: "inmovilizado",
    Condition.SLOWED: "ralentizado",
    Condition.COMPULSION: "obligado",
    Condition.STUNNED: "aturdido",
    Condition.UNCONSCIOUS: "inconsciente",
    Condition.HUNTERS_MARK: "marcado por la caza",
    Condition.DIVINE_FAVOR: "bendecido",
    Condition.BANED: "baneado",
    Condition.RESISTANT: "resistente",
    Condition.SILENCED: "silenciado",
    Condition.EXHAUSTION: "agotamiento",
    Condition.RADIANT_MARKED: "marcado radiante",
}


# Daño extra que el **portador** de una condición inflige con sus ataques
# (PHB 2024): Marca del cazador (+1d6 Fuerza) y Favor divino (+1d4
# Radiante). Simplificación: se suma a todo acierto del portador (no solo
# al objetivo concreto que esté marcado). Véase el impacto en
# ``dnd_sim.engine.combat.attack_roll``.
CONDITION_ATTACK_DAMAGE: dict[Condition, tuple[str, Any]] = {
    Condition.HUNTERS_MARK: ("1d6", "force"),
    Condition.DIVINE_FAVOR: ("1d4", "radiant"),
}


@dataclass
class RepeatSave:
    """Salvación que el afectado puede repetir al final de cada turno suyo.

    ``escalate_to``/``escalate_rounds`` modelan el escalado del Sleep 2024:
    si la repetición falla, la condición «evoluciona» a otra más grave
    (Incapacitado → Inconsciente) durante la duración indicada.
    """

    ability: str
    dc: int
    escalate_to: Any = None  # Condition a la que escala al fallar
    escalate_rounds: int | None = None


@dataclass
class EscapeCheck:
    """Prueba de característica para liberarse de un estado.

    ``skills``: habilidades posibles (preferidas: Atletismo/Acrobacias).
    ``abilities``: características posibles, usadas cuando ``skills`` está
    vacío (si hay más de una, se elige una al azar al intentar escapar).
    ``consumes_action``: la prueba gasta la acción del afectado (como
    "As an action" en las fichas).
    """

    abilities: tuple[str, ...] = ("str",)
    skills: tuple[str, ...] = ()
    dc: int = 10
    consumes_action: bool = False


@dataclass
class ConditionInstance:
    """Una aplicación de una condición (una instancia por fuente)."""

    condition: Condition
    source: Any = None
    # Rondas que le quedan de duración (None = hasta el fin del combate).
    remaining_rounds: int | None = None
    repeat_save: RepeatSave | None = None
    # Prueba de escape (si la hay).
    escape: EscapeCheck | None = None
    # ¿Termina al atacar o al lanzar un hechizo? Es el caso de la
    # invisibilidad estándar («until it attacks or casts a spell»); la
    # Superior Invisibility de la pixie, que dura lo que su concentración,
    # se aplica con False y por eso sobrevive a un ataque.
    break_on_attack: bool = True
    # La fuente del efecto ES mágica (hechizo): lo guarda la instancia al
    # aplicarse para que sus salvaciones de repetición sepan si la
    # Resistencia mágica les aplica. Documentación única del significado:
    # dnd_sim/model/combatant.py.
    magical: bool = False
    # La condición termina en cuanto el afectado recibe daño (Knock Out
    # del Pícaro: «until it takes any damage»).
    ends_on_damage: bool = False
    # Al fallar cada salvación de repetición, el afectado recibe 2d6 de
    # veneno que ignora resistencia pero no inmunidad (Envenom Weapons
    # del Assassin).
    envenom: bool = False


@dataclass
class ConditionTracker:
    """Estado de condiciones de un combatiente.

    Una misma condición puede tener varias instancias (cada fuente con su
    duración y su salvación de repetición): la condición sigue activa
    mientras quede al menos una instancia.
    """

    instances: list[ConditionInstance] = field(default_factory=list)

    def active(self) -> set[Condition]:
        """Condiciones activas, incluyendo las implicadas."""
        active = {inst.condition for inst in self.instances}
        for condition in list(active):
            active.update(IMPLIED_CONDITIONS.get(condition, ()))
        return active

    def has(self, condition: Condition) -> bool:
        """¿Está activa la condición (directa o implicada)?"""
        return condition in self.active()

    def add(self, instance: ConditionInstance) -> ConditionInstance:
        self.instances.append(instance)
        return instance

    def remove_instance(self, instance: ConditionInstance) -> None:
        """Elimina una instancia concreta (si sigue en la lista)."""
        for pos, current in enumerate(self.instances):
            if current is instance:
                del self.instances[pos]
                return

    def clear(self) -> None:
        self.instances.clear()


@dataclass
class ConditionEffect:
    """Efecto de una acción: deja una condición si el objetivo falla la
    salvación.

    ``save_ability=None`` significa que la condición se aplica
    automáticamente al impactar el ataque (sin salvación). Solo se permite
    si hay una salida: ``escape`` (una prueba de liberarse) o
    ``duration_rounds`` (la condición se acaba sola). Si no, el estado
    sería permanente.
    """

    condition: Condition
    save_ability: str | None = None
    dc: int = 0
    duration_rounds: int | None = None
    repeat_save: bool = False
    on_success: str = "none"
    escape: EscapeCheck | None = None
    # Escalado al fallar la repetición (Sleep 2024): véase RepeatSave.
    escalate_to: Any = None
    escalate_rounds: int | None = None
    # El efecto ES mágico (hechizo). Documentación única del significado:
    # dnd_sim/model/combatant.py.
    magical: bool = False
    # Info del hechizo para Spell Thief (opcional).
    spell_level: int | None = None
    spell_index: str | None = None
    spell_name: str | None = None

    def __post_init__(self) -> None:
        if self.save_ability is None and self.escape is None and self.duration_rounds is None:
            raise ValueError(
                f"La condición {self.condition.value!r} necesita una salvación, "
                f"una prueba de escape o una duración limitada: si no, el "
                f"estado no tendría salida."
            )


import contextlib  # noqa: E402

from ..core.log import log_line as _log_line  # noqa: E402


def _label(condition: Condition) -> str:
    return CONDITION_LABELS.get(condition, condition.value)


def _as_condition(condition: Any) -> Condition:
    """Normaliza a ``Condition``; lanza ValueError si no está en el Enum."""
    if isinstance(condition, Condition):
        return condition
    if isinstance(condition, str):
        try:
            return Condition(condition.strip().lower())
        except ValueError:
            pass
    raise ValueError(f"Condición desconocida: {condition!r}")


def _condicion_bloqueada(target: Any, condition: Condition, ctx: Any) -> bool:
    """¿Bloquea ``target`` la ``condition``? (inmunidad estática o por rasgo)."""
    if condition in (getattr(target, "condition_immunities", None) or set()):
        return True
    # Import diferido: traits/__init__ importa defense, que importa este módulo.
    from .traits.base import hooks

    return any(
        r.blocks_condition(condition, ctx)
        for r in hooks(getattr(target, "traits", None), "blocks_condition")
    )


def apply_condition(
    target: Any,
    condition: Any,
    ctx: Any,
    *,
    source: Any = None,
    duration_rounds: int | None = None,
    repeat_save: RepeatSave | None = None,
    escape: EscapeCheck | None = None,
    break_on_attack: bool = True,
    magical: bool = False,
    ends_on_damage: bool = False,
    envenom: bool = False,
    spell_level: int | None = None,
    spell_index: str | None = None,
    spell_name: str | None = None,
) -> ConditionInstance:
    """Aplica una condición a un objetivo y la registra en el log.

    Si el objetivo ya tiene esa condición, se añade otra instancia (cada
    fuente conserva su duración, su salvación de repetición, su escape y si
    termina al atacar).

    Inmunidades: si ``condition`` está en ``Combatant.condition_immunities``
    del objetivo o algún rasgo responde ``True`` a ``blocks_condition``, no
    se crea instancia, el log registra «X es inmune a …» y se devuelve
    ``None`` (ningún llamante usa el retorno). Sin RNG.
    """
    # Spell Thief (Arcane Trickster 17): intercepción antes de la salvación.
    if magical and ctx is not None and target is not None and source is not None:
        from .saves import _spell_thief_intercept

        # Crear un efecto temporal con la info del hechizo para el hook.
        class _TempEffect:
            def __init__(self, level, index, name):
                self.magical = True
                self.spell_level = level
                self.spell_index = index
                self.spell_name = name

        temp_effect = _TempEffect(spell_level, spell_index, spell_name)
        if _spell_thief_intercept(source, target, temp_effect, ctx):
            return None

    condition = _as_condition(condition)
    tracker = getattr(target, "conditions", None)
    if tracker is None:
        raise ValueError(f"{getattr(target, 'name', target)} no tiene registro de condiciones.")

    if _condicion_bloqueada(target, condition, ctx):
        _log_line(ctx, f"{getattr(target, 'name', target)} es inmune a {_label(condition)}")
        return None

    instance = ConditionInstance(
        condition=condition,
        source=source,
        remaining_rounds=duration_rounds,
        repeat_save=repeat_save,
        escape=escape,
        break_on_attack=bool(break_on_attack),
        magical=bool(magical),
        ends_on_damage=bool(ends_on_damage),
        envenom=bool(envenom),
    )
    tracker.add(instance)

    nombre = getattr(target, "name", target)
    # Concentración (5e): se pierde al quedar Incapacitado. ``has``
    # incluye las implícitas (Aturdido, Paralizado, Petrificado,
    # Inconsciente); sin concentración activa el bucle no hace nada y
    # no se consume RNG.
    if tracker.has(Condition.INCAPACITATED):
        for extra in list(tracker.instances):
            if extra.condition is Condition.CONCENTRATION:
                tracker.remove_instance(extra)
                _log_line(ctx, f"{nombre} deja de estar concentrado (incapacitado)")
    if duration_rounds is None:
        duracion = ""
    elif duration_rounds == 1:
        duracion = " (1 ronda)"
    else:
        duracion = f" ({duration_rounds} rondas)"
    _log_line(ctx, f"{nombre} queda {_label(condition)}{duracion}")

    # Estadísticas: veces que se aplicó cada condición.
    conteo = getattr(ctx, "conditions_applied", None)
    if conteo is not None:
        with contextlib.suppress(Exception):
            conteo[condition.value] = conteo.get(condition.value, 0) + 1
    return instance


def remove_condition(target: Any, condition: Any, ctx: Any = None) -> bool:
    """Elimina todas las instancias activas de una condición.

    Devuelve True si había alguna. Para la invisibilidad, que termina por
    un evento y no por el tiempo («until it attacks»), la rutina concreta es
    :func:`remove_invisibility_on_action`, que además distingue la que se
    rompe de la que no.
    """
    condition = _as_condition(condition)
    tracker = getattr(target, "conditions", None)
    if tracker is None:
        return False
    quitadas = False
    for instance in list(tracker.instances):
        if instance.condition is condition:
            tracker.remove_instance(instance)
            quitadas = True
    if quitadas:
        _log_line(ctx, f"{getattr(target, 'name', target)} deja de estar {_label(condition)}")
    return quitadas


def remove_conditions_ended_by_damage(target: Any, ctx: Any = None) -> bool:
    """Elimina las instancias marcadas con ``ends_on_damage``.

    Knock Out del Pícaro: «Unconscious ... until it takes any damage».
    Solo toca instancias con ese flag; el resto del combate no cambia.
    """
    tracker = getattr(target, "conditions", None)
    if tracker is None:
        return False
    quitadas = False
    for instance in list(tracker.instances):
        if getattr(instance, "ends_on_damage", False):
            tracker.remove_instance(instance)
            quitadas = True
            _log_line(
                ctx,
                f"{getattr(target, 'name', target)} deja de estar "
                f"{_label(instance.condition)} (recibe daño)",
            )
    return quitadas


def remove_invisibility_on_action(target: Any) -> bool:
    """Termina la invisibilidad **estándar** al atacar o al lanzar.

    Quita solo las instancias con ``break_on_attack=True``, que es la
    regla de la invisibilidad normal («[Invisibility] ends if the target
    attacks or casts a spell»). La Superior Invisibility de la pixie, que
    dura lo que su concentración, se aplica con ``False`` y por eso aquí no
    se toca.

    Devuelve True si se quitó alguna; no registra nada en el log: quien
    llama añade la línea con su motivo («(ataca)» en
    :func:`dnd_sim.engine.combat.attack_roll`, «(lanza un hechizo)» en
    ``_romper_invisibilidad_al_lanzar``), como ya hacía con
    :func:`remove_condition`.
    """
    tracker = getattr(target, "conditions", None)
    if tracker is None:
        return False
    quitadas = False
    for instance in list(tracker.instances):
        if instance.condition is Condition.INVISIBLE and instance.break_on_attack:
            tracker.remove_instance(instance)
            quitadas = True
    return quitadas


def _queda_accion(actor: Any, ctx: Any) -> bool:
    """¿Le queda acción al actor en este turno?"""
    resources = getattr(ctx, "resources", None)
    if resources is None:
        return False
    try:
        return bool(resources.can_use(ActionType.ACTION))
    except Exception:
        return False


def attempt_escapes(actor: Any, ctx: Any) -> None:
    """Intenta liberarse de los estados con prueba de escape.

    Se llama al INICIO del turno del afectado (no es una elección, es
    automático):

    1. Si el actor está incapacitado, no intenta nada (ni consume RNG): los
       estados que incapacitan se liberan con ``repeat_save`` o por
       duración.
    2. Recorre las instancias con ``escape`` en orden de aplicación. Si la
       prueba consume acción y el actor ya gastó su acción, se salta.
    3. Elige la habilidad (preferida) o, en su defecto, la característica
       (uniforme entre las posibles), tira la prueba y, si tiene éxito,
       elimina la instancia. Si la prueba consumía acción, la gasta acierte
       o falle.

    Orden del RNG: (habilidad/característica elegida, si hay varias) y
    prueba, por instancia y en orden.
    """
    tracker = getattr(actor, "conditions", None)
    if tracker is None or not tracker.instances:
        return
    if not getattr(actor, "can_act", True):
        return  # incapacitado: no intenta escapar

    from ..core.randomness import pick
    from .checks import ability_check, skill_check

    rng = getattr(ctx, "rng", None)
    nombre = getattr(actor, "name", actor)

    for instance in list(tracker.instances):
        escape = getattr(instance, "escape", None)
        if escape is None:
            continue
        if escape.consumes_action and not _queda_accion(actor, ctx):
            continue
        skills = list(getattr(escape, "skills", ()) or ())
        if skills:
            habilidad = skills[0] if len(skills) == 1 else pick(rng, skills)
            resultado = skill_check(actor, habilidad, escape.dc, rng, ctx=ctx)
        else:
            habilidades = list(escape.abilities) or ["str"]
            habilidad = habilidades[0] if len(habilidades) == 1 else pick(rng, habilidades)
            resultado = ability_check(actor, habilidad, escape.dc, rng, ctx=ctx)
        etiqueta = _label(instance.condition)
        # Estadísticas: intentos y éxitos por condición.
        _contar(ctx, "escape_attempts", instance.condition.value)
        if resultado.success:
            _contar(ctx, "escape_successes", instance.condition.value)
            tracker.remove_instance(instance)
            _log_line(
                ctx,
                f"{nombre} se libera de {etiqueta} "
                f"(prueba {habilidad.upper()} {resultado.total} vs CD {escape.dc})",
            )
        else:
            _log_line(
                ctx,
                f"{nombre} no logra liberarse de {etiqueta} "
                f"(prueba {habilidad.upper()} {resultado.total} vs CD {escape.dc})",
            )
        if escape.consumes_action:
            resources = getattr(ctx, "resources", None)
            if resources is not None:
                resources.use(ActionType.ACTION)


def _contar(ctx: Any, atributo: str, nombre: str) -> None:
    """Suma uno en el diccionario de estadísticas indicado del contexto."""
    conteo = getattr(ctx, atributo, None)
    if conteo is None:
        return
    with contextlib.suppress(Exception):
        conteo[nombre] = conteo.get(nombre, 0) + 1


def _dano_de_envenom(instance: ConditionInstance, target: Any, ctx: Any) -> None:
    """Envenom Weapons: 2d6 de veneno al fallar una repetición.

    Ignora la resistencia al veneno (no la inmunidad). Sin RNG en el
    contexto no se inventa la tirada. Se aplica tras el log del fallo y
    antes de descontar la duración, en el orden natural de la repetición.
    """
    rng = getattr(ctx, "rng", None)
    if rng is None:
        return
    from ..core.dice import roll_dice
    from .damage import apply_damage_modifiers, inflict_damage

    dados = int(roll_dice("2d6", rng))
    cantidad = apply_damage_modifiers(dados, "poison", target, ignore_resistance=True)
    inflict_damage(target, cantidad, "poison", source=instance.source, ctx=ctx, rng=rng)
    _log_line(
        ctx,
        f"{getattr(target, 'name', target)} recibe {cantidad} de veneno extra (Envenom Weapons)",
    )


def end_turn(actor: Any, ctx: Any) -> None:
    """Final del turno de un combatiente vivo.

    Para cada instancia de sus condiciones, en el orden en que se añadieron:
    1. Si tiene salvación de repetición, se tira; si tiene éxito, la
       instancia se elimina.
    2. Si sigue y tiene duración finita, se reduce en 1; al llegar a 0 se
       elimina.

    Orden del RNG: las salvaciones de repetición se tiran en el orden de las
    instancias y solo si existen.
    """
    tracker = getattr(actor, "conditions", None)
    # Los hooks de fin de turno (Furia) corren siempre, aunque no haya
    # condiciones: el despacho va ANTES del atajo de abajo.
    traits = getattr(actor, "traits", None)
    if traits:
        from .traits import hooks

        for rasgo in hooks(traits, "on_turn_end"):
            rasgo.on_turn_end(actor, ctx)
    if tracker is None or not tracker.instances:
        return
    nombre = getattr(actor, "name", actor)

    for instance in list(tracker.instances):
        # 1. Salvación de repetición.
        if instance.repeat_save is not None:
            from .saves import registrar_resistencia, saving_throw

            sr = saving_throw(
                actor,
                instance.repeat_save.ability,
                instance.repeat_save.dc,
                ctx.rng,
                magical=bool(getattr(instance, "magical", False)),
                ctx=ctx,
            )
            sr = registrar_resistencia(ctx, actor, sr)
            habilidad = instance.repeat_save.ability.upper()
            if sr.success:
                tracker.remove_instance(instance)
                _log_line(
                    ctx,
                    f"{nombre} supera la salvación de {habilidad} "
                    f"({sr.total} vs CD {sr.dc}): termina {_label(instance.condition)}",
                )
                continue
            _log_line(
                ctx,
                f"{nombre} falla la salvación de {habilidad} "
                f"({sr.total} vs CD {sr.dc}): mantiene {_label(instance.condition)}",
            )
            if getattr(instance, "envenom", False):
                _dano_de_envenom(instance, actor, ctx)
            # Escalado (Sleep 2024): al fallar la repetición, la condición
            # pasa a ser otra más grave por el resto de la duración y sin
            # repetición adicional.
            escalada = getattr(instance.repeat_save, "escalate_to", None)
            if escalada is not None and instance.condition is not escalada:
                tracker.remove_instance(instance)
                tracker.add(
                    ConditionInstance(
                        condition=escalada,
                        source=instance.source,
                        remaining_rounds=instance.repeat_save.escalate_rounds,
                        break_on_attack=instance.break_on_attack,
                    )
                )
                _log_line(
                    ctx,
                    f"{nombre} queda {_label(escalada)} "
                    f"(falló la repetición de {_label(instance.condition)})",
                )
                continue

        # 2. Duración.
        if instance.remaining_rounds is not None:
            instance.remaining_rounds -= 1
            if instance.remaining_rounds <= 0:
                tracker.remove_instance(instance)
                _log_line(ctx, f"{nombre}: termina {_label(instance.condition)}")


def _default_targeting():
    """Área por defecto (import perezoso para no crear ciclos)."""
    from .area import AreaTargeting

    return AreaTargeting()


@dataclass
class ConditionAction(CombatAction):
    """Acción con ``dc`` que deja una condición (sin daño).

    Elige objetivos hostiles vivos (uno al azar, o varios si la acción es de
    área) y cada objetivo tira su propia salvación: si falla, recibe la
    condición.
    """

    effect: Any = None
    targeting: Any = field(default_factory=_default_targeting)
    # Los hechizos de área (Sleep, Luz de hadas...) afectan a todos los
    # objetivos del área; sin este flag, AreaTargeting() con max=None
    # acabaría eligiendo un solo objetivo.
    es_area: bool = False
    usage: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Condición"

    def __post_init__(self) -> None:
        if not getattr(self, "name", ""):
            self.name = "Condición"

    def _seleccionar_objetivos(self, context) -> list:
        """Hostiles vivos: uno al azar, o todos si la acción es de área."""
        from ..core.randomness import pick
        from .area import select_area_targets

        actor = context.actor
        pool = list(valid_targets(actor, ctx=context))
        if not pool:
            return []
        if self.es_area:
            return select_area_targets(actor, context, self.targeting)
        minimo = int(getattr(self.targeting, "min_targets", 1) or 1)
        maximo = getattr(self.targeting, "max_targets", None)
        if maximo is None and minimo <= 1:
            # Objetivo único: uno al azar (sin tocar RNG si hay uno solo).
            return [pick(context.rng, pool)]
        return select_area_targets(actor, context, self.targeting)

    def execute(self, context) -> None:
        if not actor_is_alive(context):
            return  # el actor ya no está en pie: la habilidad no se lanza
        from .saves import registrar_resistencia, saving_throw

        effect = self.effect
        if effect is None:
            return
        actor = context.actor
        objetivos = self._seleccionar_objetivos(context)
        if not objetivos:
            return

        _log_line(
            context,
            f"{getattr(actor, 'name', actor)} usa {self.name} sobre {len(objetivos)} objetivo(s):",
        )

        for objetivo in objetivos:
            if effect.save_ability is None:
                # Sin salvación: la condición se aplica directamente.
                repeat = None
                if effect.repeat_save:
                    repeat = RepeatSave(
                        ability="dex",
                        dc=effect.dc,
                        escalate_to=getattr(effect, "escalate_to", None),
                        escalate_rounds=getattr(effect, "escalate_rounds", None),
                    )
                apply_condition(
                    objetivo,
                    effect.condition,
                    context,
                    source=actor,
                    duration_rounds=effect.duration_rounds,
                    repeat_save=repeat,
                    escape=effect.escape,
                    magical=bool(getattr(effect, "magical", False)),
                    spell_level=getattr(effect, "spell_level", None),
                    spell_index=getattr(effect, "spell_index", None),
                    spell_name=getattr(effect, "spell_name", None),
                )
                continue
            sr = saving_throw(
                objetivo,
                effect.save_ability,
                effect.dc,
                context.rng,
                magical=bool(getattr(effect, "magical", False)),
                ctx=context,
            )
            sr = registrar_resistencia(context, objetivo, sr)
            if sr.success:
                _log_line(
                    context,
                    f"  {getattr(objetivo, 'name', objetivo)}: "
                    f"salvación {effect.save_ability.upper()} {sr.total} "
                    f"vs CD {effect.dc}, éxito: sin efecto",
                )
                continue
            repeat = None
            if effect.repeat_save:
                repeat = RepeatSave(
                    ability=effect.save_ability,
                    dc=effect.dc,
                    escalate_to=getattr(effect, "escalate_to", None),
                    escalate_rounds=getattr(effect, "escalate_rounds", None),
                )
            apply_condition(
                objetivo,
                effect.condition,
                context,
                source=actor,
                duration_rounds=effect.duration_rounds,
                repeat_save=repeat,
                escape=effect.escape,
                magical=bool(getattr(effect, "magical", False)),
                spell_level=getattr(effect, "spell_level", None),
                spell_index=getattr(effect, "spell_index", None),
                spell_name=getattr(effect, "spell_name", None),
            )


__all__ = [
    "Condition",
    "EXCLUDED_CONDITIONS",
    "IMPLIED_CONDITIONS",
    "CONDITION_LABELS",
    "CONDITION_ATTACK_DAMAGE",
    "RepeatSave",
    "EscapeCheck",
    "ConditionInstance",
    "ConditionTracker",
    "ConditionEffect",
    "apply_condition",
    "attempt_escapes",
    "end_turn",
    "ConditionAction",
    "remove_condition",
    "remove_invisibility_on_action",
]
