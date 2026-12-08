"""Acciones de hechizo que el motor ejecuta en un turno."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ...model.actions import (ActionType, CombatAction, CombatContext,
                              TurnResources, actor_is_alive)
from ..conditions import apply_condition, remove_invisibility_on_action, Condition
from ...core.dice import roll_dice
from ...core.randomness import pick, sample
from ...core.targeting import valid_targets
from ...core.classes.cleric import spell_save_dc
from ..usage import ActionUsage
from .effects import _tiene_estado, apply_concentration
from .reactions import trigger_reaction
from ..saves import saving_throw
from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage
from dnd_sim.core.enums import DamageType, parse_damage_type


def _romper_invisibilidad_al_lanzar(context: CombatContext) -> None:
    """Lanzar un hechizo termina la propia invisibilidad del lanzador.

    «[Invisibility] ends if the target attacks or casts a spell». El duergar
    lo declara además para su Enlarge/Reduce. Se ejecuta al **principio** de
    cada acción de hechizo, antes de que su efecto se resuelva: así el
    hechizo Invisibility se re-aplica después (quien lo refresca sigue
    invisible) pero Enlarge u otro hechizo dejan al lanzador visible.

    Solo quita la invisibilidad **estándar**
    (:func:`dnd_sim.rules.conditions.remove_invisibility_on_action`): la Superior
    Invisibility de la pixie, que dura lo que su concentración, no se toca.

    Es idempotente: si el lanzador no estaba invisible no hace nada ni
    registra nada en el log, por lo que llamarlo más de una vez (p. ej. un
    ``SpellAction`` que envuelve a otra acción de hechizo) es inofensivo.
    """
    actor = getattr(context, "actor", None)
    if actor is None:
        return
    # No se pasa ctx: aquí se añade la línea con el **motivo** («lanza un
    # hechizo»), igual que hace attack_roll con «(ataca)».
    if remove_invisibility_on_action(actor):
        log = getattr(context, "log", None)
        if log is not None:
            log.append(
                f"  {getattr(actor, 'name', actor)} deja de estar invisible "
                f"(lanza un hechizo)"
            )


@dataclass
class SpellAttackAction(CombatAction):
    """Ataque de hechizo con uno o varios elementos.

    Cada elemento es un ataque independiente contra un objetivo elegido al
    azar (p. ej. los cuatro rayos del hechizo de fuerza arcana).
    """

    spell: Any = None
    attacks: list = field(default_factory=list)
    damage_options: list = field(default_factory=list)
    action_type: ActionType = ActionType.ACTION
    name: str = "Hechizo"
    usage: ActionUsage | None = None

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return  # el actor ya no está en pie: el hechizo no se lanza
        _romper_invisibilidad_al_lanzar(context)
        from ...engine.combat import attack_roll
        ataques = self.attacks
        if self.damage_options:
            # Varias opciones de daño: se elige una al azar al lanzar.
            from dataclasses import replace
            dados = pick(context.rng, self.damage_options)
            ataques = [replace(a, damage=dados) for a in ataques]
        for atk in ataques:
            # Cada elemento es un lanzamiento: si el actor cae entre rayos,
            # los siguientes no se lanzan.
            if not actor_is_alive(context):
                return
            enemies = valid_targets(context.actor, ctx=context)
            if not enemies:
                return
            target = pick(context.rng, enemies)
            log = context.log if (context.log is not None) else None
            attack_roll(context.actor, target, atk, context.rng, log, ctx=context)


@dataclass
class SpellFixedDamageAction(CombatAction):
    """Daño automático: acierta siempre y sin tirada de ataque ni de
    salvación (p. ej. el Proyectil Mágico).

    El objetivo se elige al azar entre los hostiles vivos y el daño pasa por
    :func:`dnd_sim.rules.damage.apply_damage_modifiers` igual que el de un ataque
    (un inmune al tipo de daño no pierde PV).
    """

    damage: str = "1d4"
    damage_type: str = "force"
    elements: int = 1
    action_type: ActionType = ActionType.ACTION
    name: str = "Hechizo"
    usage: ActionUsage | None = None

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return  # el actor ya no está en pie: el hechizo no se lanza
        _romper_invisibilidad_al_lanzar(context)
        from ..damage import (apply_damage_modifiers, inflict_damage,
                             parse_damage_type)
        from ...engine.combat import _tag_modificadores
        alcanzados = []
        for _ in range(max(1, int(self.elements or 1))):
            # Si el actor cae entre elementos, los siguientes no se lanzan.
            if not actor_is_alive(context):
                return
            targets = valid_targets(context.actor, ctx=context)
            if not targets:
                return
            target = pick(context.rng, targets)
            dt = parse_damage_type(self.damage_type)
            cantidad = roll_dice(self.damage, context.rng)
            # Como el daño de un ataque, la inmunidad/resistencia/
            # vulnerabilidad del objetivo se resuelve antes de infligir
            # (p. ej. un objetivo inmune al daño de fuerza no pierde PV
            # con el Proyectil Mágico). El daño es SIEMPRE mágico: son
            # datos de un hechizo.
            final = apply_damage_modifiers(cantidad, dt, target, magical=True)
            inflict_damage(target, final, dt,
                           source=context.actor, ctx=context, magical=True)
            alcanzados.append(target)
            log = context.log if (context.log is not None) else None
            if log is not None:
                tag = _tag_modificadores(cantidad, final, dt, target,
                                         magical=True)
                log.append(f"  {getattr(context.actor, 'name', context.actor)} -> "
                           f"{getattr(target, 'name', target)} con {self.name}: "
                           f"{final} daño{tag} "
                           f"(HP {max(target.hp, 0)}/{target.max_hp})")
        # Reacciones de los objetivos heridos (una por turno propio cada uno).
        for objetivo in alcanzados:
            trigger_reaction(objetivo, context)


@dataclass
class HealAction(CombatAction):
    """Curación: solo se lanza contra un **aliado que ha perdido vida**
    (incluye aliados a 0 PG que no estén muertos)."""

    effect: Any = None            # HealEffect
    action_type: ActionType = ActionType.ACTION
    name: str = "Curación"
    usage: ActionUsage | None = None

    def _aliados_objetivo(self, context: CombatContext) -> list:
        """Aliados (mismo bando) que han perdido vida o están a 0 PG vivos."""
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c is actor:
                continue
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            hp = getattr(c, "hp", 0)
            max_hp = getattr(c, "max_hp", 0)
            if hp >= max_hp:
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        return bool(self._aliados_objetivo(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return  # el actor ya no está en pie: el hechizo no se lanza
        _romper_invisibilidad_al_lanzar(context)
        objetivo = None
        aliados = self._aliados_objetivo(context)
        if aliados:
            objetivo = pick(context.rng, aliados)
        if objetivo is None or self.effect is None:
            return
        # Pasar el caster y target para Supreme Healing / Circle of Mortality
        cantidad = self.effect.amount(context.rng, caster=context.actor, target=objetivo)
        antes = getattr(objetivo, "hp", 0)
        objetivo.hp = min(int(getattr(objetivo, "max_hp", 0)),
                          int(antes) + int(cantidad))
        # Revivir: si estaba a 0 PG o menos, quitar inconsciente y caído.
        if antes <= 0:
            from ..conditions import Condition, remove_condition
            remove_condition(objetivo, Condition.UNCONSCIOUS, context)
            # PRONE e INCAPACITATED se quitan al quitar UNCONSCIOUS (implicadas)
        # Registrar objetivo curado para hooks (Disciple of Life, etc.)
        if not hasattr(context, "last_heal_targets"):
            context.last_heal_targets = []
        context.last_heal_targets.append(objetivo)
        log = context.log if (context.log is not None) else None
        if log is not None:
            log.append(f"  {getattr(context.actor, 'name', context.actor)} cura a "
                       f"{getattr(objetivo, 'name', objetivo)} con {self.name}: "
                       f"+{cantidad} HP (HP {objetivo.hp}/{objetivo.max_hp})")


@dataclass
class MultiTargetHealAction(CombatAction):
    """Curación multi-objetivo (ej. Mass Healing Word, Mass Cure Wounds).

    Cura hasta 6 aliados (incluyendo al lanzador) con una sola tirada
    compartida. Si hay más de 6 elegibles, elige 6 al azar sin repetición.
    """

    effect: Any = None            # HealEffect
    action_type: ActionType = ActionType.ACTION
    name: str = "Curación en área"
    usage: ActionUsage | None = None
    max_targets: int = 6

    def _aliados_objetivo(self, context: CombatContext) -> list:
        """Aliados (mismo bando) que han perdido vida o están a 0 PG vivos."""
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            hp = getattr(c, "hp", 0)
            max_hp = getattr(c, "max_hp", 0)
            if hp >= max_hp:
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        return bool(self._aliados_objetivo(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        aliados = self._aliados_objetivo(context)
        if not aliados:
            return
        # Elegir hasta max_targets (pick sin reemplazo si hay más)
        if len(aliados) > self.max_targets:
            objetivos = sample(context.rng, aliados, self.max_targets)
        else:
            objetivos = aliados
        # Una tirada de curación por objetivo (D4) para soportar Circle of Mortality por objetivo
        for objetivo in objetivos:
            antes = getattr(objetivo, "hp", 0)
            cantidad = self.effect.amount(context.rng, caster=context.actor, target=objetivo) if self.effect else 0
            objetivo.hp = min(int(getattr(objetivo, "max_hp", 0)),
                              int(antes) + int(cantidad))
            # Revivir si estaba a 0 PG
            if antes <= 0:
                from ..conditions import Condition, remove_condition
                remove_condition(objetivo, Condition.UNCONSCIOUS, context)
        # Registrar objetivos curados para hooks
        if not hasattr(context, "last_heal_targets"):
            context.last_heal_targets = []
        context.last_heal_targets.extend(objetivos)
        log = context.log if (context.log is not None) else None
        if log is not None:
            nombres = ", ".join(getattr(o, "name", str(o)) for o in objetivos)
            log.append(f"  {getattr(context.actor, 'name', context.actor)} cura a "
                       f"{nombres} con {self.name}: +{cantidad} HP cada uno")


@dataclass
class SpellStateAction(CombatAction):
    """Hechizo que deja un estado (guiado, marcado...).

    ``effect`` es un :class:`StateEffect`. El estado se aplica al lanzador
    (``target="self"``) o a un aliado (``target="ally"``).

    Si el estado dura hasta un evento y el actor ya lo tiene, la acción no
    se ofrece: re-aplicarlo no cambiaría nada y solo gastaría la acción
    (véase :meth:`can_use`). Por eso la Superior Invisibility de la pixie
    se ofrece una sola vez: una vez usada ya no se pierde.
    """

    effect: Any = None            # StateEffect
    action_type: ActionType = ActionType.ACTION
    name: str = "Hechizo"
    usage: ActionUsage | None = None

    def _aliados(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c is actor or c in enemigos:
                continue
            if not getattr(c, "alive", False):
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        if getattr(self.effect, "target", "self") == "ally":
            return bool(self._aliados(context))
        # Un estado que dura hasta un evento (invisible: hasta atacar o
        # lanzar) no se «refresca»: si el actor ya lo tiene, aplicarlo otra
        # vez no cambiaría nada y solo gastaría la acción. Superior
        # Invisibility es at-will, así que aquí es donde se evita el gasto.
        condicion = getattr(self.effect, "condition", None)
        if (condicion is not None
                and getattr(self.effect, "duration_rounds", None) is None
                and _tiene_estado(getattr(context, "actor", None), condicion)):
            return False
        return True

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return  # el actor ya no está en pie: el hechizo no se lanza
        _romper_invisibilidad_al_lanzar(context)
        efecto = self.effect
        if efecto is None:
            return
        objetivo = context.actor
        if getattr(efecto, "target", "self") == "ally":
            aliados = self._aliados(context)
            if not aliados:
                return
            objetivo = pick(context.rng, aliados)
        try:
            apply_condition(
                objetivo, efecto.condition, context,
                source=context.actor,
                duration_rounds=getattr(efecto, "duration_rounds", None),
                break_on_attack=getattr(efecto, "break_on_attack", True),
            )
        except Exception:
            pass


@dataclass
class BlessAction(CombatAction):
    """Bless: hasta 3 + 1 por nivel sobre 1 aliados ganan +1d4 a ataques y salvaciones.

    El caster registra a los bendecidos y les otorga el bono via
    grant_attack_modifiers / grant_save_modifiers (dice_bonus = "1d4").
    Concentración: se pierde si se lanza otra concentración, recibe daño y falla
    la salvación CON, o queda incapacitado/muerto.
    """

    spell: Any = None             # Spell (para slot_level)
    action_type: ActionType = ActionType.ACTION
    name: str = "Bendición"
    usage: ActionUsage | None = None
    concentration: bool = True
    duration_rounds: int = 10  # 1 minuto = 10 rondas

    def _aliados(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        # Verificar que el caster no tenga ya concentración activa
        caster = context.actor
        try:
            if caster.conditions.has(Condition.CONCENTRATION):
                return False  # Ya está concentrando
        except Exception:
            pass
        return bool(self._aliados(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        # Aplicar concentración
        apply_concentration(context.actor, context, self.duration_rounds)
        # Seleccionar objetivos
        aliados = self._aliados(context)
        if not aliados:
            return
        max_targets = 3 + max(0, (self.spell.slot_level or 1) - 1)
        if len(aliados) > max_targets:
            objetivos = sample(context.rng, aliados, max_targets)
        else:
            objetivos = aliados
        # Marcar objetivos como bendecidos por este caster
        caster = context.actor
        if not hasattr(caster, "blessed_targets"):
            caster.blessed_targets = set()
        for obj in objetivos:
            caster.blessed_targets.add(obj)
        _log_line(context, f"{caster.name} lanza Bless sobre: "
                       f"{', '.join(o.name for o in objetivos)} (+1d4 a ataques y salvaciones)")
        # Añadir trait de Bless al caster para grant_*_modifiers
        from ...traits.base import Trait
        class _BlessTrait(Trait):
            name: str = "Bless"
            def grant_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                                       rango: Any, ctx: Any = None, rng: Any = None,
                                       atk: Any = None) -> None:
                caster = self.owner
                if caster and getattr(caster, "blessed_targets", None) and target in caster.blessed_targets:
                    mods.dice_bonus = "1d4"
            def grant_save_modifiers(self, mods: Any, target: Any, ability: str,
                                     kind: str | None = None, ctx: Any = None) -> None:
                caster = self.owner
                if caster and getattr(caster, "blessed_targets", None) and target in caster.blessed_targets:
                    mods.dice_bonus = "1d4"
        # Añadir trait si no existe
        has_bless = any(isinstance(t, _BlessTrait) for t in getattr(caster, "traits", None) or [])
        if not has_bless:
            bless_trait = _BlessTrait()
            bless_trait.owner = caster
            caster.traits = list(getattr(caster, "traits", None) or []) + [bless_trait]
        _log_line(context, f"{caster.name} lanza Bless sobre: "
                       f"{', '.join(o.name for o in objetivos)} (+1d4 a ataques y salvaciones)")


@dataclass
class AuraOfLifeAction(CombatAction):
    """Aura of Life: concentración, 30 pies, 10 minutos.

    Efectos mientras el caster mantiene la concentración:
    - Aliados en el aura (todos los aliados vivos): resistencia a daño necrótico
    - Los PG máximos de los aliados no pueden reducirse
    - Aliado a 0 PG que empieza su turno en el aura recupera 1 PG

    Sin posiciones: "en el aura" = todos los aliados vivos (cobertura 1.0).
    """

    spell: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Aura de la Vida"
    usage: ActionUsage | None = None
    concentration: bool = True
    duration_rounds: int = 100  # 10 minutos = 100 rondas

    def _aliados(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        caster = context.actor
        try:
            if caster.conditions.has(Condition.CONCENTRATION):
                return False
        except Exception:
            pass
        return bool(self._aliados(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        apply_concentration(context.actor, context, self.duration_rounds)
        # Seleccionar aliados (todos en aura, cobertura 1.0)
        aliados = self._aliados(context)
        if not aliados:
            return
        caster = context.actor
        # Marcar aliados en aura para resistencia necrótica y curación 1 PG
        if not hasattr(caster, "aura_of_life_allies"):
            caster.aura_of_life_allies = set()
        for obj in aliados:
            caster.aura_of_life_allies.add(obj)
            # Añadir resistencia necrótica
            from ....core.enums import DamageType
            obj.resistances.add(DamageType.NECROTIC)
        _log_line(context, f"{caster.name} activa Aura de la Vida: "
                       f"{len(aliados)} aliados ganan resistencia necrótica")
        # Añadir trait para on_turn_start (curación 1 PG a 0 PG) y grant_save_modifiers (PG máx no reducibles)
        from ...traits.base import Trait
        class _AuraOfLifeTrait(Trait):
            name: str = "Aura of Life"
            def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
                caster = self.owner
                if not caster or not getattr(caster, "aura_of_life_allies", None):
                    return
                for aliado in caster.aura_of_life_allies:
                    if getattr(aliado, "hp", 0) <= 0 and getattr(aliado, "alive", True):
                        aliado.hp = 1
                        from ...conditions import remove_condition
                        remove_condition(aliado, Condition.UNCONSCIOUS, ctx)
                        _log_line(ctx, f"  Aura of Life: {aliado.name} recupera 1 PG (inicio de turno)")
            def grant_save_modifiers(self, mods: Any, target: Any, ability: str,
                                     kind: str | None = None, ctx: Any = None) -> None:
                # PG máximos no reducibles: no se modela reducción de PG máx en el motor
                pass
        # Añadir trait si no existe
        has_aura = any(isinstance(t, _AuraOfLifeTrait) for t in getattr(caster, "traits", None) or [])
        if not has_aura:
            aura_trait = _AuraOfLifeTrait()
            aura_trait.owner = caster
            caster.traits = list(getattr(caster, "traits", None) or []) + [aura_trait]


@dataclass
class SpellAction(CombatAction):
    """Lanzamiento de un hechizo.

    Aplica la concentración (si el hechizo la requiere) y delega el efecto
    en ``effect``.
    """

    spell: Any = None             # Spell
    effect: Any = None            # CombatAction (el efecto real)
    concentration: bool = False
    duration_rounds: int | None = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Hechizo"
    usage: ActionUsage | None = None

    def can_use(self, *args, **kwargs) -> bool:
        # 1. Uso limitado propio (el pool de slots del nivel del hechizo).
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        # 2. Recurso de turno de **su** tipo de acción (acción, acción bonus
        #    o reacción). Se comprueba aquí porque algunos efectos sobrescriben
        #    can_use() sin mirar los recursos (p. ej. HealAction): sin esta
        #    comprobación, un hechizo de acción bonus se filtraría en su fase.
        resources = kwargs.get("resources")
        context = kwargs.get("context") or kwargs.get("ctx")
        for arg in args:
            if isinstance(arg, TurnResources):
                resources = arg
            elif hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        if resources is None and context is not None:
            resources = getattr(context, "resources", None)
        if resources is not None:
            try:
                if not resources.can_use(self.action_type):
                    return False
            except Exception:
                pass
        # 3. Restricciones del efecto (aliado herido, objetivos, su propio
        #    uso limitado...). El efecto comparte action_type con este.
        if self.effect is None:
            return False
        try:
            return bool(self.effect.can_use(*args, **kwargs))
        except Exception:
            return False

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return  # el actor ya no está en pie: el hechizo no se lanza
        _romper_invisibilidad_al_lanzar(context)
        # Limpiar lista de objetivos curados para este lanzamiento
        context.last_heal_targets = []
        if self.concentration:
            apply_concentration(context.actor, context, self.duration_rounds)
        if self.effect is not None:
            self.effect.execute(context)


@dataclass
class AidAction(CombatAction):
    """Aid: aumenta PG máximos y actuales de hasta 3 criaturas por 5 + 5 por nivel sobre 2.

    Dura 8 horas = 1 combate en el sim. Se revierte en reset().
    """

    effect: Any = None            # HealEffect (usa heal para el bonus)
    action_type: ActionType = ActionType.ACTION
    name: str = "Ayuda"
    usage: ActionUsage | None = None
    max_targets: int = 3

    def _aliados_objetivo(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            # Solo si no tiene Aid activo (evitar doble Aid)
            if getattr(c, "has_aid", False):
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        return bool(self._aliados_objetivo(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        aliados = self._aliados_objetivo(context)
        if not aliados:
            return
        if len(aliados) > self.max_targets:
            objetivos = sample(context.rng, aliados, self.max_targets)
        else:
            objetivos = aliados
        # Bonus de PG: 5 + 5 por nivel sobre 2
        bonus = 5
        if self.effect:
            # effect.heal contiene "5" o "5+5" etc. Usar amount base
            bonus = self.effect.amount(context.rng, caster=context.actor)
        for objetivo in objetivos:
            # Marcar que tiene Aid para no duplicar
            objetivo.has_aid = True
            objetivo.max_hp += bonus
            objetivo.hp += bonus
            # Guardar bonus base para reset()
            if not hasattr(objetivo, "aid_bonus"):
                objetivo.aid_bonus = 0
            objetivo.aid_bonus += bonus
            _log_line(context, f"{context.actor.name} usa Aid en {objetivo.name}: "
                           f"PG máximos +{bonus} ({objetivo.hp}/{objetivo.max_hp})")


@dataclass
class ConditionRemovalAction(CombatAction):
    """Lesser/Greater Restoration: elimina una condición de un aliado.

    Condiciones eliminables: Blinded, Deafened, Paralyzed, Poisoned,
    Charmed, Petrified (Greater). Si hay varias, pick una.
    """

    effect: Any = None            # lista de condiciones eliminables
    action_type: ActionType = ActionType.BONUS_ACTION
    name: str = "Restauración"
    usage: ActionUsage | None = None

    def _aliados_con_condicion(self, context: CombatContext, condiciones_objetivo: list) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            # Verificar si tiene alguna de las condiciones objetivo
            for cond in condiciones_objetivo:
                try:
                    if c.conditions.has(cond):
                        aliados.append(c)
                        break
                except Exception:
                    pass
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        if self.effect is None:
            return False
        return bool(self._aliados_con_condicion(context, self.effect))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        if self.effect is None:
            return
        aliados = self._aliados_con_condicion(context, self.effect)
        if not aliados:
            return
        objetivo = pick(context.rng, aliados)
        # Elegir una condición al azar (pick) de las que tiene
        condiciones_presentes = []
        for cond in self.effect:
            try:
                if objetivo.conditions.has(cond):
                    condiciones_presentes.append(cond)
            except Exception:
                pass
        if not condiciones_presentes:
            return
        condicion_a_quitar = pick(context.rng, condiciones_presentes)
        from ..conditions import remove_condition
        remove_condition(objetivo, condicion_a_quitar, context)
        _log_line(context, f"{context.actor.name} usa {self.name} en {objetivo.name}: "
                           f"quita {condicion_a_quitar.value}")


@dataclass
class DeathWardAction(CombatAction):
    """Death Ward: protege contra la muerte una vez (8 horas).

    Si el objetivo bajaría a 0 PG por daño, queda a 1 PG y el hechizo termina.
    """

    effect: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Guardia contra la Muerte"
    usage: ActionUsage | None = None

    def _aliados_objetivo(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            # Solo si no tiene Death Ward activo
            if getattr(c, "has_death_ward", False):
                continue
            aliados.append(c)
        return aliados

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        return bool(self._aliados_objetivo(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        aliados = self._aliados_objetivo(context)
        if not aliados:
            return
        objetivo = pick(context.rng, aliados)
        objetivo.has_death_ward = True
        # Añadir trait/hook para on_reduced_to_zero_hp
        from ..traits.base import Trait
        class _DeathWardTrait(Trait):
            name: str = "Death Ward"
            def on_reduced_to_zero_hp(self, owner, amount, damage_type, source, crit, ctx, rng):
                if getattr(owner, "has_death_ward", False):
                    owner.has_death_ward = False
                    owner.hp = 1
                    owner.dead = False
                    _log_line(ctx, f"{owner.name} Death Ward: queda con 1 PG")
                    return 1  # nuevo HP
                return None
        ward_trait = _DeathWardTrait()
        objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [ward_trait]
        _log_line(context, f"{context.actor.name} usa Death Ward en {objetivo.name}: "
                           f"protegido contra la muerte (8 horas)")


@dataclass
class RayOfEnfeeblementAction(CombatAction):
    """Ray of Enfeeblement: rayo necrótico, save CON, falla = half weapon damage.

    2d8 necrótico (upcast +1d8/nivel sobre 2). Concentración 1 min = 10 rondas.
    Efecto falla: objetivo inflige mitad de daño con ataques de arma (no hechizos).
    """

    spell: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Ray of Enfeeblement"
    usage: ActionUsage | None = None
    concentration: bool = True
    duration_rounds: int = 10  # 1 minuto = 10 rondas

    def _enemigos_validos(self, context: CombatContext) -> list:
        """Enemigos vivos (cobertura 1.0, sin posiciones)."""
        actor = context.actor
        return valid_targets(actor, ctx=context)

    def can_use(self, *args, **kwargs) -> bool:
        usage = getattr(self, "usage", None)
        if usage is not None and not usage.available:
            return False
        context = None
        for arg in args:
            if hasattr(arg, "rng") and hasattr(arg, "actor"):
                context = arg
        context = context or kwargs.get("context") or kwargs.get("ctx")
        if context is None:
            return True
        # Verificar que el caster no tenga ya concentración activa
        caster = context.actor
        try:
            if caster.conditions.has(Condition.CONCENTRATION):
                return False  # Ya está concentrando
        except Exception:
            pass
        return bool(self._enemigos_validos(context))

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        _romper_invisibilidad_al_lanzar(context)
        # Aplicar concentración
        apply_concentration(context.actor, context, self.duration_rounds)
        # Pick 1 enemigo al azar (cobertura 1.0)
        enemigos = self._enemigos_validos(context)
        if not enemigos:
            return
        objetivo = pick(context.rng, enemigos)
        # Save CON
        dc = spell_save_dc(self.spell.slot_level or 2, context.actor.abilities.mod("wis"))
        from ....saves import saving_throw
        sr = saving_throw(objetivo, "con", dc, context.rng, ctx=context, magical=True)
        # Daño base
        slot = self.spell.slot_level or 2
        base_dice = 2 + max(0, slot - 2)  # 2d8 nivel 2, +1d8 por nivel sobre 2
        daño = roll_dice(f"{base_dice}d8", context.rng)
        if sr.success:
            daño = daño // 2
            _log_line(context, f"{context.actor.name} Ray of Enfeeblement en {objetivo.name}: "
                           f"save CON {sr.total} vs CD {dc}, {daño} necrótico, sin efecto adicional")
        else:
            _log_line(context, f"{context.actor.name} Ray of Enfeeblement en {objetivo.name}: "
                           f"falla CON {sr.total} vs CD {dc}, {daño} necrótico, half weapon damage")
        # Infligir daño necrótico
        from ....core.enums import DamageType, parse_damage_type
        dt = parse_damage_type("necrotic")
        from ....damage import apply_damage_modifiers, inflict_damage
        daño_final = apply_damage_modifiers(daño, dt, objetivo, magical=True)
        inflict_damage(objetivo, daño_final, dt, source=context.actor, ctx=context, rng=context.rng, magical=True)
        # Si falló la save, añadir trait half weapon damage
        if not sr.success:
            from ..traits.base import Trait
            class _RayOfEnfeeblementTrait(Trait):
                name: str = "Ray of Enfeeblement"
                def modify_incoming_damage(self, target, amt, damage_type, source, ctx):
                    # source es el atacante; verificar si es ataque de arma
                    if source is None:
                        return amt
                    # Obtener el ataque usado (heurística: primer ataque del source)
                    atk = None
                    if hasattr(source, "attacks") and source.attacks:
                        atk = source.attacks[0]
                    # Weapon attack = not spell_attack y range_type != "spell"
                    if atk is not None and not getattr(atk, "spell_attack", False) \
                            and getattr(atk, "range_type", None) != "spell":
                        return amt // 2
                    return amt
            trait = _RayOfEnfeeblementTrait()
            objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [trait]
        _log_line(context, f"{context.actor.name} lanza Ray of Enfeeblement sobre {objetivo.name}")
