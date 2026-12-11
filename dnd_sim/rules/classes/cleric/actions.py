"""Acciones de la clase Clérigo (Channel Divinity, Divine Intervention, etc.)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from ....model.actions import ActionType, CombatAction
from ....core.randomness import pick
from ....core.targeting import valid_targets
from ...conditions import Condition, apply_condition
from ....core.dice import roll_dice
from ..common import _cobertura, _es_aliado_vivo
from ...spells import hechizo_soportado


# Registry para opciones de Canalizar Divinidad por subclase
# Cada entrada: clave -> (check_fn, execute_fn)
# check_fn(owner, ctx, rng) -> bool: si la opción está disponible
# execute_fn(owner, ctx, rng, rasgo_base) -> None: ejecuta el efecto
_CHANNEL_DIVINITY_OPTIONS: dict[str, tuple[Callable, Callable]] = {}


def registrar_opcion_canalizar_divinidad(
    clave: str,
    check_fn: Callable[[Any, Any, Any], bool],
    execute_fn: Callable[[Any, Any, Any, Any], None],
) -> None:
    """Registra una opción de Canalizar Divinidad para una subclase.

    Args:
        clave: nombre único de la opción (ej. "preserve_life", "guided_strike")
        check_fn: función (owner, ctx, rng) -> bool que verifica disponibilidad
        execute_fn: función (owner, ctx, rng, rasgo_base) -> None que ejecuta el efecto
    """
    if clave in _CHANNEL_DIVINITY_OPTIONS:
        raise ValueError(f"Opción de Canalizar Divinidad duplicada: {clave}")
    _CHANNEL_DIVINITY_OPTIONS[clave] = (check_fn, execute_fn)


def _obtener_opciones_canalizar_divinidad(owner: Any, ctx: Any, rng: Any) -> list[str]:
    """Devuelve lista de claves de efectos elegibles con objetivo válido usando el registry."""
    opts = []
    for clave, (check_fn, _) in _CHANNEL_DIVINITY_OPTIONS.items():
        try:
            if check_fn(owner, ctx, rng):
                opts.append(clave)
        except Exception:
            # Si falla el check, no añadir la opción
            pass
    return opts


@dataclass
class ChannelDivinityAction(CombatAction):
    """Canalizar Divinidad: acción Mágica que elige un efecto.

    Efectos disponibles (pick uniforme entre elegibles con objetivo válido):
    - Divine Spark (curar): aliado herido a ≤30 pies.
    - Divine Spark (dañar): enemigo a ≤30 pies, salvación CON.
    - Turn Undead: no-muertos a ≤30 pies, salvación SAB (Asustado+Incapacitado).
      Si Sear Undead (nivel 5+): daño radiante extra a los que fallen.

    Sin posiciones: "a ≤30 pies" = cobertura abstracta (probabilidad 1.0).
    """

    action_type: ActionType = ActionType.ACTION
    name: str = "Canalizar Divinidad"
    usage: Any = None
    es_accion_magia: bool = True  # marca para Oleada de Acción

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        # Recursos de turno, combatiente vivo y uso (heredado).
        if not super().can_use(*args, **kwargs):
            return False
        context = kwargs.get("context") or kwargs.get("ctx")
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
                break
        if context is None:
            return True
        rasgo = _rasgo_cleric(context.actor)
        if rasgo is None or not rasgo.can_use_channel_divinity(context, context.rng):
            return False
        # Debe haber al menos una opción elegible.
        return bool(_opciones_elegibles(context.actor, context, context.rng))

    def execute(self, context: Any) -> None:
        if not getattr(context, "actor", None):
            return
        rasgo = _rasgo_cleric(context.actor)
        if rasgo is None or not rasgo.can_use_channel_divinity(context, context.rng):
            return
        opciones = _opciones_elegibles(context.actor, context, context.rng)
        if not opciones:
            return
        eleccion = pick(context.rng, opciones)
        rasgo.use_channel_divinity(context.rng)
        _ejecutar_efecto(context.actor, eleccion, context, context.rng)


def _rasgo_cleric(actor: Any) -> Any:
    from .features import ClericFeatures
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, ClericFeatures):
            return trait
    return None


def _opciones_elegibles(owner: Any, ctx: Any, rng: Any) -> list[str]:
    """Devuelve lista de claves de efectos elegibles con objetivo válido."""
    rasgo = _rasgo_cleric(owner)
    if rasgo is None or rasgo.level < 2:
        return []
    opts = []
    # Opciones base (siempre disponibles si hay objetivo válido)
    # Divine Spark curar: aliado herido
    if _hay_aliado_herido(owner, ctx):
        opts.append("spark_heal")
    # Divine Spark dañar: enemigo
    if _hay_enemigo(owner, ctx):
        opts.append("spark_damage")
    # Turn Undead: no-muerto vivo
    if _hay_no_muerto(owner, ctx):
        opts.append("turn_undead")
    # Opciones de subclases (via registry)
    opts.extend(_obtener_opciones_canalizar_divinidad(owner, ctx, rng))
    return opts


def _tiene_light_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Light Domain y puede usar Radiance of the Dawn."""
    from .subclasses.light import LightFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LightFeatures):
            return trait.can_use_radiance_of_the_dawn(ctx, rng)
    return False


def _tiene_corona_of_light(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Light Domain y puede usar Corona of Light."""
    from .subclasses.light import LightFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LightFeatures):
            return trait.can_use_corona_of_light(ctx, rng)
    return False


def _tiene_life_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Life Domain y puede usar Preserve Life."""
    from .subclasses.life import LifeFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LifeFeatures):
            return trait.can_preserve_life(ctx, rng)
    return False


def _tiene_arcana_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Arcana Domain y puede usar Arcane Abjuration."""
    from .subclasses.arcana import ArcanaFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, ArcanaFeatures):
            return trait.can_arcane_abjuration(ctx, rng)
    return False


def _tiene_order_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Order Domain y puede usar Order's Demand."""
    from .subclasses.order import OrderFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, OrderFeatures):
            return trait.can_use_order_demand(ctx, rng)
    return False


def _tiene_trickery_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Trickery Domain y puede usar Invoke Duplicity o Cloak of Shadows."""
    from .subclasses.trickery import TrickeryFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, TrickeryFeatures):
            # Invoke Duplicity (nivel 2+) o Cloak of Shadows (nivel 6+)
            return trait.can_invoke_duplicity(ctx, rng) or trait.can_cloak_of_shadows(ctx, rng)
    return False


def _tiene_twilight_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene Twilight Domain y puede usar Twilight Sanctuary."""
    from .subclasses.twilight import TwilightFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, TwilightFeatures):
            return trait.can_twilight_sanctuary(ctx, rng)
    return False


def _tiene_war_domain(owner: Any, ctx: Any, rng: Any) -> bool:
    """Verifica si el PJ tiene War Domain y puede usar Guided Strike o War God's Blessing."""
    from .subclasses.war import WarFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, WarFeatures):
            return trait.can_guided_strike(ctx, rng) or trait.can_war_gods_blessing(ctx, rng)
    return False


def _hay_aliado_herido(owner: Any, ctx: Any) -> bool:
    if not ctx or not hasattr(ctx, "combatants"):
        return False
    for c in ctx.combatants:
        if c is owner:
            continue
        if not _es_aliado_vivo(owner, c):
            continue
        if getattr(c, "hp", 0) < getattr(c, "max_hp", 0):
            return True
    return False


def _hay_enemigo(owner: Any, ctx: Any) -> bool:
    if not ctx or not hasattr(ctx, "combatants"):
        return False
    for c in ctx.combatants:
        if c is owner:
            continue
        if getattr(c, "hostile", True) and getattr(c, "alive", True):
            return True
    return False


def _hay_no_muerto(owner: Any, ctx: Any) -> bool:
    if not ctx or not hasattr(ctx, "combatants"):
        return False
    for c in ctx.combatants:
        if c is owner:
            continue
        if not getattr(c, "alive", True):
            continue
        # Verificar creature_type == "undead" (ver C7)
        if getattr(c, "creature_type", "") == "undead":
            return True
    return False


def _ejecutar_efecto(owner: Any, efecto: str, ctx: Any, rng: Any) -> None:
    from .features import ClericFeatures
    rasgo = _rasgo_cleric(owner)
    if rasgo is None:
        return
    wis_mod = owner.abilities.mod("wis")
    dc = 8 + wis_mod + (2 + (rasgo.level - 1) // 4)  # spell_save_dc
    # Divine Spark dados
    from ....core.classes import divine_spark_dice
    spark_dice = divine_spark_dice(rasgo.level)  # "1d8", "2d8", etc.

    # Opciones base (siempre usan rasgo base)
    if efecto == "spark_heal":
        _divine_spark_heal(owner, ctx, rng, wis_mod, spark_dice, dc)
    elif efecto == "spark_damage":
        _divine_spark_damage(owner, ctx, rng, wis_mod, spark_dice, dc)
    elif efecto == "turn_undead":
        _turn_undead(owner, ctx, rng, wis_mod, dc, rasgo.level)
    # Opciones de subclase (delegar al trait de dominio via registry)
    elif efecto in _CHANNEL_DIVINITY_OPTIONS:
        _, execute_fn = _CHANNEL_DIVINITY_OPTIONS[efecto]
        execute_fn(owner, ctx, rng, rasgo)


def _divine_spark_heal(owner: Any, ctx: Any, rng: Any, wis_mod: int,
                       spark_dice: str, dc: int) -> None:
    """Curar a un aliado herido: Xd8 + mod SAB.

    Si el caster tiene Supreme Healing (Life Domain 17), usa el valor
    máximo de cada dado.
    """
    # Verificar Supreme Healing
    supreme_healing = False
    from .subclasses.life import LifeFeatures
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LifeFeatures) and trait.supreme_healing:
            supreme_healing = True
            break

    aliados = []
    for c in getattr(ctx, "combatants", []) or []:
        if c is owner:
            continue
        if not _es_aliado_vivo(owner, c):
            continue
        if getattr(c, "hp", 0) < getattr(c, "max_hp", 0):
            aliados.append(c)
    if not aliados:
        return
    objetivo = pick(rng, aliados)
    if supreme_healing:
        # Calcular máximo: cada d8 = 8
        import re
        match = re.match(r'(\d+)d(\d+)', spark_dice)
        if match:
            num = int(match.group(1))
            roll = num * 8
        else:
            roll = 0
    else:
        roll = roll_dice(spark_dice, rng)
    cantidad = roll + wis_mod
    antes = objetivo.hp
    objetivo.hp = min(objetivo.max_hp, antes + cantidad)
    _log_line(ctx, f"{owner.name} usa Divine Spark (curar) en {objetivo.name}: "
                   f"{spark_dice}+{wis_mod}={cantidad} (HP {objetivo.hp}/{objetivo.max_hp})")


def _divine_spark_damage(owner: Any, ctx: Any, rng: Any, wis_mod: int,
                         spark_dice: str, dc: int) -> None:
    """Daño a enemigo: Xd8 + mod SAB, salvación CON para mitad."""
    from ...saves import saving_throw, registrar_resistencia
    from ...damage import apply_damage_modifiers, inflict_damage
    from ....core.enums import DamageType, parse_damage_type

    enemigos = []
    for c in getattr(ctx, "combatants", []) or []:
        if c is owner:
            continue
        if getattr(c, "hostile", True) and getattr(c, "alive", True):
            enemigos.append(c)
    if not enemigos:
        return
    objetivo = pick(rng, enemigos)
    tipo, txt = pick(rng, (("necrotic", "necrótico"), ("radiant", "radiante")))
    roll = roll_dice(spark_dice, rng)
    total = roll + wis_mod
    # Salvación CON
    sr = saving_throw(objetivo, "con", dc, rng, ctx=ctx, magical=True)
    sr = registrar_resistencia(ctx, objetivo, sr)
    if sr.success:
        daño = total // 2
        _log_line(ctx, f"{owner.name} usa Divine Spark ({txt}) en {objetivo.name}: "
                       f"salva CON {sr.total} vs CD {dc}, mitad = {daño}")
    else:
        daño = total
        _log_line(ctx, f"{owner.name} usa Divine Spark ({txt}) en {objetivo.name}: "
                       f"falla CON {sr.total} vs CD {dc}, {daño} daño")
    dt = parse_damage_type(tipo)
    daño_final = apply_damage_modifiers(daño, dt, objetivo, magical=True)
    inflict_damage(objetivo, daño_final, dt, source=owner, ctx=ctx, rng=rng, magical=True)


def _turn_undead(owner: Any, ctx: Any, rng: Any, wis_mod: int,
                 dc: int, level: int) -> None:
    """Turn Undead: no-muertos a ≤30 pies, salvación SAB.
    Fallo: Asustado + Incapacitado 10 rondas (termina si recibe daño).
    Sear Undead (nivel 5+): daño radiante = mod SAB d8 (mín 1d8) a los que fallen.
    """
    from ...saves import saving_throw, registrar_resistencia
    from ...damage import apply_damage_modifiers, inflict_damage
    from ....core.enums import DamageType, parse_damage_type

    no_muertos = []
    for c in getattr(ctx, "combatants", []) or []:
        if c is owner:
            continue
        if not getattr(c, "alive", True):
            continue
        if getattr(c, "creature_type", "") == "undead":
            no_muertos.append(c)
    if not no_muertos:
        return

    # Sear Undead: tirar daño una vez (mod SAB d8, mín 1d8)
    sear_dice = f"{max(1, wis_mod)}d8" if level >= 5 else None
    sear_damage = 0
    if sear_dice:
        sear_damage = roll_dice(sear_dice, rng)

    for objetivo in no_muertos:
        sr = saving_throw(objetivo, "wis", dc, rng, ctx=ctx, magical=True, kind="turn")
        sr = registrar_resistencia(ctx, objetivo, sr)
        if sr.success:
            _log_line(ctx, f"{owner.name} usa Turn Undead en {objetivo.name}: "
                           f"salva SAB {sr.total} vs CD {dc}")
            continue
        # Fallo: Asustado + Incapacitado
        apply_condition(objetivo, Condition.FRIGHTENED, ctx, source=owner,
                        duration_rounds=10, ends_on_damage=True)
        apply_condition(objetivo, Condition.INCAPACITATED, ctx, source=owner,
                        duration_rounds=10, ends_on_damage=True)
        _log_line(ctx, f"{owner.name} usa Turn Undead en {objetivo.name}: "
                       f"falla SAB {sr.total} vs CD {dc} -> Asustado+Incapacitado")
        # Sear Undead
        if sear_damage > 0:
            dt = parse_damage_type("radiant")
            daño_final = apply_damage_modifiers(sear_damage, dt, objetivo, magical=True)
            inflict_damage(objetivo, daño_final, dt, source=owner, ctx=ctx, rng=rng, magical=True)
            _log_line(ctx, f"  Sear Undead: {objetivo.name} recibe {daño_final} radiante")


def _preserve_life(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Preserve Life (Life Domain): cura pool de 5*nivel entre aliados heridos."""
    from .subclasses.life import LifeFeatures
    life_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LifeFeatures):
            life_trait = trait
            break
    if life_trait is None:
        return
    life_trait.apply_preserve_life(ctx, rng)


def _log_line(ctx: Any, line: str) -> None:
    log = getattr(ctx, "log", None)
    if log is not None:
        log.append(f"  {line}")


# --- Divine Intervention (nivel 10) ---

@dataclass
class DivineInterventionAction(CombatAction):
    """Intervención Divina: acción Mágica que lanza un hechizo de Clérigo ≤5 sin espacio.

    Elige uniformemente entre los hechizos preparados del Clérigo que sean:
    - Nivel <= 5
    - Soportados por el motor (hechizo_soportado -> acción, no reacción/bonus, con efecto)
    - No sean trucos (nivel 0)

    No gasta espacio de conjuros. 1 uso por combate (reset en ClericFeatures.reset).
    """

    action_type: ActionType = ActionType.ACTION
    name: str = "Intervención Divina"
    usage: Any = None
    es_accion_magia: bool = True

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        context = kwargs.get("context") or kwargs.get("ctx")
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
                break
        if context is None:
            return True
        rasgo = _rasgo_cleric(context.actor)
        if rasgo is None or not rasgo.can_divine_intervention(context.rng):
            return False
        # Debe haber al menos un hechizo elegible.
        return bool(_hechizos_elegibles(context.actor, context))

    def execute(self, context: Any) -> None:
        if not getattr(context, "actor", None):
            return
        rasgo = _rasgo_cleric(context.actor)
        if rasgo is None or not rasgo.can_divine_intervention(context.rng):
            return
        hechizos = _hechizos_elegibles(context.actor, context)
        if not hechizos:
            return
        eleccion = pick(context.rng, hechizos)
        rasgo.divine_intervention_used = True
        _lanzar_sin_espacio(context.actor, eleccion, context, context.rng)


def _hechizos_elegibles(owner: Any, ctx: Any) -> list[Any]:
    """Devuelve lista de hechizos preparados elegibles para Intervención Divina."""
    rasgo = _rasgo_cleric(owner)
    if rasgo is None or rasgo.level < 10:
        return []
    caster = getattr(owner, "spellcasting_pc", None)
    if caster is None:
        return []
    elegibles = []
    for spell in caster.preparados:
        nivel = int(getattr(spell, "level", 0) or 0)
        if 1 <= nivel <= 5 and hechizo_soportado(spell):
            elegibles.append(spell)
    return elegibles


def _lanzar_sin_espacio(owner: Any, spell: Any, ctx: Any, rng: Any) -> None:
    """Ejecuta un hechizo sin gastar espacio (para Intervención Divina)."""
    from ...spells.caster import spell_action
    interno = spell_action(spell, owner.spellcasting_pc.sc, slot_level=spell.level)
    if interno is None:
        return
    interno.execute(ctx)
    _log_line(ctx, f"{owner.name} usa Intervención Divina: {spell.name} (nivel {spell.level}) sin espacio")


def _radiance_of_the_dawn(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Radiance of the Dawn (Light Domain): 2d10 + nivel, salvación CON (mitad), solo enemigos."""
    # Buscar el rasgo LightFeatures
    from .subclasses.light import LightFeatures
    light_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LightFeatures):
            light_trait = trait
            break
    if light_trait is None:
        return
    light_trait.apply_radiance_of_the_dawn(ctx, rng)


def _corona_of_light(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Corona of Light (Light Domain): acción Mágica, 10 rondas o hasta caer a 0 PG."""
    from .subclasses.light import LightFeatures
    light_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, LightFeatures):
            light_trait = trait
            break
    if light_trait is None:
        return
    light_trait.apply_corona_of_light(ctx, rng)


def _arcane_abjuration(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Arcane Abjuration (Arcana Domain): celestial/elemental/fey/fiend, salvación SAB."""
    from .subclasses.arcana import ArcanaFeatures
    arcana_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, ArcanaFeatures):
            arcana_trait = trait
            break
    if arcana_trait is None:
        return
    arcana_trait.apply_arcane_abjuration(ctx, rng)


def _order_demand(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Order's Demand (Order Domain): Encantado hasta final siguiente turno del Clérigo o daño."""
    from .subclasses.order import OrderFeatures
    order_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, OrderFeatures):
            order_trait = trait
            break
    if order_trait is None:
        return
    order_trait.apply_order_demand(ctx, rng)


def _invoke_duplicity(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Invoke Duplicity (Trickery Domain): duplicado ilusorio 10 rondas, Ventaja en ataques de hechizo."""
    from .subclasses.trickery import TrickeryFeatures
    trickery_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, TrickeryFeatures):
            trickery_trait = trait
            break
    if trickery_trait is None:
        return
    trickery_trait.apply_invoke_duplicity(ctx, rng)


def _cloak_of_shadows(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Cloak of Shadows (Trickery Domain): Invisible 2 rondas con breaks."""
    from .subclasses.trickery import TrickeryFeatures
    trickery_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, TrickeryFeatures):
            trickery_trait = trait
            break
    if trickery_trait is None:
        return
    trickery_trait.apply_cloak_of_shadows(ctx, rng)


def _twilight_sanctuary(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Twilight Sanctuary (Twilight Domain): esfera 30 ft, 10 rondas, PG temporales."""
    from .subclasses.twilight import TwilightFeatures
    twilight_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, TwilightFeatures):
            twilight_trait = trait
            break
    if twilight_trait is None:
        return
    twilight_trait.apply_twilight_sanctuary(ctx, rng)


def _guided_strike(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """Guided Strike (War Domain): +10 a tirada de ataque tras ver el resultado."""
    from .subclasses.war import WarFeatures
    war_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, WarFeatures):
            war_trait = trait
            break
    if war_trait is None:
        return
    # Guided Strike se aplica en el hook after_attack_roll, no aquí.
    # Esta función solo gasta el uso de Canalizar Divinidad.
    # El +10 se aplica via WarFeatures.apply_guided_strike cuando se dispara el hook.
    from .features import ClericFeatures
    rasgo_base = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, ClericFeatures):
            rasgo_base = trait
            break
    if rasgo_base is not None:
        rasgo_base.use_channel_divinity(rng)
    _log_line(ctx, f"{owner.name} usa Guided Strike (Canalizar Divinidad)")


def _war_gods_blessing(owner: Any, ctx: Any, rng: Any, rasgo: Any) -> None:
    """War God's Blessing (War Domain): aliado +10 a siguiente ataque o salvación."""
    from .subclasses.war import WarFeatures
    war_trait = None
    for trait in getattr(owner, "traits", None) or ():
        if isinstance(trait, WarFeatures):
            war_trait = trait
            break
    if war_trait is None:
        return
    war_trait.apply_war_gods_blessing(ctx, rng)


# ============================================================
# Registro de opciones de Canalizar Divinidad por subclase
# ============================================================

def _registrar_opciones_base() -> None:
    """Registra opciones base de Canalizar Divinidad (siempre disponibles)."""
    # Divine Spark (curar)
    registrar_opcion_canalizar_divinidad(
        "spark_heal",
        lambda owner, ctx, rng: _hay_aliado_herido(owner, ctx),
        lambda owner, ctx, rng, rasgo: _divine_spark_heal(owner, ctx, rng, owner.abilities.mod("wis"),
            divine_spark_dice(_rasgo_cleric(owner).level), 8 + owner.abilities.mod("wis") + (2 + (_rasgo_cleric(owner).level - 1) // 4)),
    )
    # Divine Spark (dañar)
    registrar_opcion_canalizar_divinidad(
        "spark_damage",
        lambda owner, ctx, rng: _hay_enemigo(owner, ctx),
        lambda owner, ctx, rng, rasgo: _divine_spark_damage(owner, ctx, rng, owner.abilities.mod("wis"),
            divine_spark_dice(_rasgo_cleric(owner).level), 8 + owner.abilities.mod("wis") + (2 + (_rasgo_cleric(owner).level - 1) // 4)),
    )
    # Turn Undead
    registrar_opcion_canalizar_divinidad(
        "turn_undead",
        lambda owner, ctx, rng: _hay_no_muerto(owner, ctx),
        lambda owner, ctx, rng, rasgo: _turn_undead(owner, ctx, rng, owner.abilities.mod("wis"),
            8 + owner.abilities.mod("wis") + (2 + (_rasgo_cleric(owner).level - 1) // 4), _rasgo_cleric(owner).level),
    )


def _registrar_opciones_life_domain() -> None:
    """Registra opciones de Life Domain (Preserve Life)."""
    from .subclasses.life import LifeFeatures
    registrar_opcion_canalizar_divinidad(
        "preserve_life",
        lambda owner, ctx, rng: any(
            isinstance(t, LifeFeatures) and t.can_preserve_life(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_preserve_life(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, LifeFeatures)),
            None
        ),
    )


def _registrar_opciones_light_domain() -> None:
    """Registra opciones de Light Domain (Radiance of the Dawn, Corona of Light)."""
    from .subclasses.light import LightFeatures
    registrar_opcion_canalizar_divinidad(
        "radiance_of_the_dawn",
        lambda owner, ctx, rng: any(
            isinstance(t, LightFeatures) and t.can_use_radiance_of_the_dawn(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_radiance_of_the_dawn(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, LightFeatures)),
            None
        ),
    )
    registrar_opcion_canalizar_divinidad(
        "corona_of_light",
        lambda owner, ctx, rng: any(
            isinstance(t, LightFeatures) and t.can_use_corona_of_light(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_corona_of_light(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, LightFeatures)),
            None
        ),
    )


def _registrar_opciones_arcana_domain() -> None:
    """Registra opciones de Arcana Domain (Arcane Abjuration)."""
    from .subclasses.arcana import ArcanaFeatures
    registrar_opcion_canalizar_divinidad(
        "arcane_abjuration",
        lambda owner, ctx, rng: any(
            isinstance(t, ArcanaFeatures) and t.can_arcane_abjuration(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_arcane_abjuration(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, ArcanaFeatures)),
            None
        ),
    )


def _registrar_opciones_order_domain() -> None:
    """Registra opciones de Order Domain (Order's Demand)."""
    from .subclasses.order import OrderFeatures
    registrar_opcion_canalizar_divinidad(
        "order_demand",
        lambda owner, ctx, rng: any(
            isinstance(t, OrderFeatures) and t.can_use_order_demand(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_order_demand(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, OrderFeatures)),
            None
        ),
    )


def _registrar_opciones_twilight_domain() -> None:
    """Registra opciones de Twilight Domain (Twilight Sanctuary)."""
    from .subclasses.twilight import TwilightFeatures
    registrar_opcion_canalizar_divinidad(
        "twilight_sanctuary",
        lambda owner, ctx, rng: any(
            isinstance(t, TwilightFeatures) and t.can_twilight_sanctuary(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_twilight_sanctuary(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, TwilightFeatures)),
            None
        ),
    )


def _registrar_opciones_trickery_domain() -> None:
    """Registra opciones de Trickery Domain (Invoke Duplicity, Cloak of Shadows)."""
    from .subclasses.trickery import TrickeryFeatures
    registrar_opcion_canalizar_divinidad(
        "invoke_duplicity",
        lambda owner, ctx, rng: any(
            isinstance(t, TrickeryFeatures) and t.can_invoke_duplicity(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_invoke_duplicity(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, TrickeryFeatures)),
            None
        ),
    )
    registrar_opcion_canalizar_divinidad(
        "cloak_of_shadows",
        lambda owner, ctx, rng: any(
            isinstance(t, TrickeryFeatures) and t.can_cloak_of_shadows(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        lambda owner, ctx, rng, rasgo: next(
            (t.apply_cloak_of_shadows(ctx, rng) for t in getattr(owner, "traits", None) or ()
             if isinstance(t, TrickeryFeatures)),
            None
        ),
    )


def _registrar_opciones_war_domain() -> None:
    """Registra opciones de War Domain (Guided Strike, War God's Blessing)."""
    from .subclasses.war import WarFeatures
    registrar_opcion_canalizar_divinidad(
        "guided_strike",
        lambda owner, ctx, rng: any(
            isinstance(t, WarFeatures) and t.can_guided_strike(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        _guided_strike,
    )
    registrar_opcion_canalizar_divinidad(
        "war_gods_blessing",
        lambda owner, ctx, rng: any(
            isinstance(t, WarFeatures) and t.can_war_gods_blessing(ctx, rng)
            for t in getattr(owner, "traits", None) or ()
        ),
        _war_gods_blessing,
    )


def registrar_todas_opciones_canalizar_divinidad() -> None:
    """Registra todas las opciones de Canalizar Divinidad.
    
    Debe llamarse una vez al importar el módulo para poblar el registry.
    """
    _registrar_opciones_base()
    _registrar_opciones_life_domain()
    _registrar_opciones_light_domain()
    _registrar_opciones_arcana_domain()
    _registrar_opciones_order_domain()
    _registrar_opciones_twilight_domain()
    _registrar_opciones_trickery_domain()
    _registrar_opciones_war_domain()


# Registrar todas las opciones al importar el módulo
registrar_todas_opciones_canalizar_divinidad()