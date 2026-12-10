"""Acciones de la clase Clérigo (Channel Divinity, Divine Intervention, etc.)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ....model.actions import ActionType, CombatAction
from ....core.randomness import pick
from ....core.targeting import valid_targets
from ...conditions import Condition, apply_condition
from ....core.dice import roll_dice
from ..common import _cobertura, _es_aliado_vivo
from ...spells import hechizo_soportado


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
    # Divine Spark curar: aliado herido
    if _hay_aliado_herido(owner, ctx):
        opts.append("spark_heal")
    # Divine Spark dañar: enemigo
    if _hay_enemigo(owner, ctx):
        opts.append("spark_damage")
    # Turn Undead: no-muerto vivo
    if _hay_no_muerto(owner, ctx):
        opts.append("turn_undead")
    # Preserve Life (Life Domain): aliados bloodied
    if _tiene_life_domain(owner, ctx, rng):
        opts.append("preserve_life")
    # Radiance of the Dawn (Light Domain): nivel 3+, enemigos vivos
    if _tiene_light_domain(owner, ctx, rng):
        opts.append("radiance_of_the_dawn")
    # Corona of Light (Light Domain): nivel 17+, usos disponibles
    if _tiene_corona_of_light(owner, ctx, rng):
        opts.append("corona_of_light")
    # Arcane Abjuration (Arcana Domain): celestial/elemental/fey/fiend
    if _tiene_arcana_domain(owner, ctx, rng):
        opts.append("arcane_abjuration")
    # Order's Demand (Order Domain): nivel 3+, enemigos elegibles
    if _tiene_order_domain(owner, ctx, rng):
        opts.append("order_demand")
    # Twilight Sanctuary (Twilight Domain): nivel 2+
    if _tiene_twilight_domain(owner, ctx, rng):
        opts.append("twilight_sanctuary")
    # Invoke Duplicity (Trickery Domain): nivel 2+
    if _tiene_trickery_domain(owner, ctx, rng):
        # Verificar cuál está disponible
        from .subclasses.trickery import TrickeryFeatures
        for trait in getattr(owner, "traits", None) or ():
            if isinstance(trait, TrickeryFeatures):
                if trait.can_invoke_duplicity(ctx, rng):
                    opts.append("invoke_duplicity")
                if trait.can_cloak_of_shadows(ctx, rng):
                    opts.append("cloak_of_shadows")
                break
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

    if efecto == "spark_heal":
        _divine_spark_heal(owner, ctx, rng, wis_mod, spark_dice, dc)
    elif efecto == "spark_damage":
        _divine_spark_damage(owner, ctx, rng, wis_mod, spark_dice, dc)
    elif efecto == "turn_undead":
        _turn_undead(owner, ctx, rng, wis_mod, dc, rasgo.level)
    elif efecto == "preserve_life":
        _preserve_life(owner, ctx, rng, rasgo)
    elif efecto == "radiance_of_the_dawn":
        _radiance_of_the_dawn(owner, ctx, rng, rasgo)
    elif efecto == "corona_of_light":
        _corona_of_light(owner, ctx, rng, rasgo)
    elif efecto == "arcane_abjuration":
        _arcane_abjuration(owner, ctx, rng, rasgo)
    elif efecto == "order_demand":
        _order_demand(owner, ctx, rng, rasgo)
    elif efecto == "twilight_sanctuary":
        _twilight_sanctuary(owner, ctx, rng, rasgo)
    elif efecto == "invoke_duplicity":
        _invoke_duplicity(owner, ctx, rng, rasgo)
    elif efecto == "cloak_of_shadows":
        _cloak_of_shadows(owner, ctx, rng, rasgo)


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