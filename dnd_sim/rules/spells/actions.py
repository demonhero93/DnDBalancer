"""Acciones de hechizo que el motor ejecuta en un turno."""

from __future__ import annotations

import contextlib
from dataclasses import dataclass, field
from typing import Any

from dnd_sim.core.enums import parse_damage_type
from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage
from dnd_sim.rules.traits.base import Trait

from ...core.classes.cleric import spell_save_dc
from ...core.dice import roll_dice
from ...core.log import log_line as _log_line
from ...core.randomness import pick, sample
from ...core.targeting import valid_targets
from ...model.actions import ActionType, CombatAction, CombatContext, TurnResources, actor_is_alive
from ..conditions import Condition, apply_condition, remove_invisibility_on_action
from ..saves import saving_throw
from ..usage import ActionUsage
from .effects import _tiene_estado, apply_concentration
from .reactions import trigger_reaction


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
                f"  {getattr(actor, 'name', actor)} deja de estar invisible (lanza un hechizo)"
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
            print(f"DEBUG SpellAttackAction: executing {atk.name} on {target.name}")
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
        from ...engine.combat import _tag_modificadores
        from ..damage import apply_damage_modifiers, inflict_damage, parse_damage_type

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
            inflict_damage(target, final, dt, source=context.actor, ctx=context, magical=True)
            alcanzados.append(target)
            log = context.log if (context.log is not None) else None
            if log is not None:
                tag = _tag_modificadores(cantidad, final, dt, target, magical=True)
                log.append(
                    f"  {getattr(context.actor, 'name', context.actor)} -> "
                    f"{getattr(target, 'name', target)} con {self.name}: "
                    f"{final} daño{tag} "
                    f"(HP {max(target.hp, 0)}/{target.max_hp})"
                )
        # Reacciones de los objetivos heridos (una por turno propio cada uno).
        for objetivo in alcanzados:
            trigger_reaction(objetivo, context)


@dataclass
class HealAction(CombatAction):
    """Curación: solo se lanza contra un **aliado que ha perdido vida**
    (incluye aliados a 0 PG que no estén muertos)."""

    effect: Any = None  # HealEffect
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
        objetivo.hp = min(int(getattr(objetivo, "max_hp", 0)), int(antes) + int(cantidad))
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
            log.append(
                f"  {getattr(context.actor, 'name', context.actor)} cura a "
                f"{getattr(objetivo, 'name', objetivo)} con {self.name}: "
                f"+{cantidad} HP (HP {objetivo.hp}/{objetivo.max_hp})"
            )


@dataclass
class MultiTargetHealAction(CombatAction):
    """Curación multi-objetivo (ej. Mass Healing Word, Mass Cure Wounds).

    Cura hasta 6 aliados (incluyendo al lanzador) con una sola tirada
    compartida. Si hay más de 6 elegibles, elige 6 al azar sin repetición.
    """

    effect: Any = None  # HealEffect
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
            cantidad = (
                self.effect.amount(context.rng, caster=context.actor, target=objetivo)
                if self.effect
                else 0
            )
            objetivo.hp = min(int(getattr(objetivo, "max_hp", 0)), int(antes) + int(cantidad))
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
            log.append(
                f"  {getattr(context.actor, 'name', context.actor)} cura a "
                f"{nombres} con {self.name}: +{cantidad} HP cada uno"
            )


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

    effect: Any = None  # StateEffect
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
        return not (
            condicion is not None
            and getattr(self.effect, "duration_rounds", None) is None
            and _tiene_estado(getattr(context, "actor", None), condicion)
        )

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
        with contextlib.suppress(Exception):
            apply_condition(
                objetivo,
                efecto.condition,
                context,
                source=context.actor,
                duration_rounds=getattr(efecto, "duration_rounds", None),
                break_on_attack=getattr(efecto, "break_on_attack", True),
            )


@dataclass
class BlessAction(CombatAction):
    """Bless: hasta 3 + 1 por nivel sobre 1 aliados ganan +1d4 a ataques y salvaciones.

    El caster registra a los bendecidos y les otorga el bono via
    grant_attack_modifiers / grant_save_modifiers (dice_bonus = "1d4").
    Concentración: se pierde si se lanza otra concentración, recibe daño y falla
    la salvación CON, o queda incapacitado/muerto.
    """

    spell: Any = None  # Spell (para slot_level)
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
        _log_line(
            context,
            f"{caster.name} lanza Bless sobre: "
            f"{', '.join(o.name for o in objetivos)} (+1d4 a ataques y salvaciones)",
        )
        # Añadir trait de Bless al caster para grant_*_modifiers
        from dnd_sim.rules.traits.base import Trait

        class _BlessTrait(Trait):
            name: str = "Bless"

            def grant_attack_modifiers(
                self,
                mods: Any,
                attacker: Any,
                target: Any,
                rango: Any,
                ctx: Any = None,
                rng: Any = None,
                atk: Any = None,
            ) -> None:
                caster = self.owner
                if (
                    caster
                    and getattr(caster, "blessed_targets", None)
                    and target in caster.blessed_targets
                ):
                    mods.dice_bonus = "1d4"

            def grant_save_modifiers(
                self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None
            ) -> None:
                caster = self.owner
                if (
                    caster
                    and getattr(caster, "blessed_targets", None)
                    and target in caster.blessed_targets
                ):
                    mods.dice_bonus = "1d4"

        # Añadir trait si no existe
        has_bless = any(isinstance(t, _BlessTrait) for t in getattr(caster, "traits", None) or [])
        if not has_bless:
            bless_trait = _BlessTrait()
            bless_trait.owner = caster
            caster.traits = list(getattr(caster, "traits", None) or []) + [bless_trait]
        _log_line(
            context,
            f"{caster.name} lanza Bless sobre: "
            f"{', '.join(o.name for o in objetivos)} (+1d4 a ataques y salvaciones)",
        )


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
            from dnd_sim.core.enums import DamageType

            obj.resistances.add(DamageType.NECROTIC)
        _log_line(
            context,
            f"{caster.name} activa Aura de la Vida: "
            f"{len(aliados)} aliados ganan resistencia necrótica",
        )
        # Añadir trait para on_turn_start (curación 1 PG a 0 PG) y grant_save_modifiers (PG máx no reducibles)  # noqa: E501
        from dnd_sim.rules.traits.base import Trait

        class _AuraOfLifeTrait(Trait):
            name: str = "Aura of Life"

            def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
                caster = self.owner
                if not caster or not getattr(caster, "aura_of_life_allies", None):
                    return
                for aliado in caster.aura_of_life_allies:
                    if getattr(aliado, "hp", 0) <= 0 and getattr(aliado, "alive", True):
                        aliado.hp = 1
                        from dnd_sim.rules.conditions import remove_condition

                        remove_condition(aliado, Condition.UNCONSCIOUS, ctx)
                        _log_line(
                            ctx, f"  Aura of Life: {aliado.name} recupera 1 PG (inicio de turno)"
                        )

            def grant_save_modifiers(
                self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None
            ) -> None:
                # PG máximos no reducibles: no se modela reducción de PG máx en el motor
                pass

        # Añadir trait si no existe
        has_aura = any(
            isinstance(t, _AuraOfLifeTrait) for t in getattr(caster, "traits", None) or []
        )
        if not has_aura:
            aura_trait = _AuraOfLifeTrait()
            aura_trait.owner = caster
            caster.traits = list(getattr(caster, "traits", None) or []) + [aura_trait]


class HeroismTrait(Trait):
    """Trait que otorga Heroism: PG temporales al inicio del turno + inmunidad a Asustado.

    Se añade al objetivo cuando se lanza Heroism. Se elimina cuando el lanzador
    pierde la concentración.
    """

    name: str = "Heroism"

    def __init__(self, caster: Any, wis_mod: int):
        super().__init__()
        self.caster = caster
        self.wis_mod = max(1, wis_mod)  # mínimo 1 PG temporal
        self.owner = None  # se asigna al añadirse al objetivo

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Al inicio del turno del objetivo: otorga PG temporales = mod SAB del lanzador."""
        if actor is not self.owner:
            return
        # PG temporales no se acumulan: max(actual, nuevo)
        current_temp = int(getattr(actor, "temp_hp", 0) or 0)
        actor.temp_hp = max(current_temp, self.wis_mod)
        _log_line(
            ctx, f"Heroism: {actor.name} gana {self.wis_mod} PG temporales (total {actor.temp_hp})"
        )

    def blocks_condition(self, condition: Any, ctx: Any = None) -> bool:
        """Inmunidad a la condición Asustado (Frightened)."""
        from ..conditions import Condition

        return condition is Condition.FRIGHTENED

    def remover(self) -> None:
        """Limpieza cuando se pierde la concentración."""
        # Los PG temporales se mantienen hasta que se consuman o termine el combate
        pass


@dataclass
class HeroismAction(CombatAction):
    """Heroism: concentración, 1 minuto. Objetivo gana PG temporales = mod SAB
    al inicio de cada turno + inmunidad a Asustado.

    Se rastrea en caster.heroism_targets para limpieza al perder concentración.
    """

    spell: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Heroísmo"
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
        # Seleccionar objetivo (un aliado)
        aliados = self._aliados(context)
        if not aliados:
            return
        objetivo = pick(context.rng, aliados) if len(aliados) > 1 else aliados[0]
        caster = context.actor
        # Calcular mod SAB del caster
        wis_mod = max(1, caster.abilities.mod("wis"))
        # Añadir trait Heroism al objetivo
        heroism_trait = HeroismTrait(caster, wis_mod)
        objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [heroism_trait]
        heroism_trait.owner = objetivo
        # Rastrear en caster para limpieza al perder concentración
        if not hasattr(caster, "heroism_targets"):
            caster.heroism_targets = {}
        caster.heroism_targets[objetivo] = heroism_trait
        _log_line(
            context,
            f"{caster.name} lanza Heroism sobre {objetivo.name}: "
            f"+{wis_mod} PG temporales/turno, inmunidad a Asustado",
        )


@dataclass
class EmbodimentOfLawAction(CombatAction):
    """Embodiment of the Law (Order Domain nivel 6): permite lanzar un hechizo
    de encantamiento (tiempo normal 1 acción) como acción adicional gastando 1 uso.

    Usos = max(1, mod SAB), se recargan en reset(). Compite por pick uniforme.
    Respeta R5: tras lanzar hechizo como acción adicional, solo truco 1 acción.
    """

    action_type: ActionType = ActionType.BONUS_ACTION
    name: str = "Embodiment of the Law"
    usage: ActionUsage | None = None
    concentration: bool = False
    es_accion_magia: bool = True  # marca para regla R5

    def _hechizos_elegibles(self, caster: Any) -> list:
        """Hechizos de encantamiento preparados con tiempo 1 acción y slot >= 1."""
        elegibles = []
        for spell in getattr(caster, "preparados", []):
            if getattr(spell, "level", 0) >= 1:
                school = getattr(spell, "school", "")
                if school == "enchantment":
                    casting_time = getattr(spell, "casting_time", "").lower()
                    if "1 action" in casting_time or casting_time == "action":
                        elegibles.append(spell)
        return elegibles

    def can_use(self, *args, **kwargs) -> bool:
        # Verificar recursos de turno (acción adicional)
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
        # Verificar regla R5: si ya lanzó hechizo como acción adicional, no puede
        if resources is not None and getattr(resources, "bonus_action_spell_cast", False):
            return False
        # Buscar OrderFeatures para verificar usos
        actor = None
        if context is not None:
            actor = getattr(context, "actor", None)
        if actor is None:
            for arg in args:
                if hasattr(arg, "actor"):
                    actor = arg.actor
                    break
        if actor is None:
            return False
        # Encontrar OrderFeatures
        order_trait = None
        for trait in getattr(actor, "traits", None) or []:
            from dnd_sim.rules.classes.cleric.subclasses.order import OrderFeatures

            if isinstance(trait, OrderFeatures):
                order_trait = trait
                break
        if order_trait is None or order_trait.embodiment_current <= 0:
            return False
        # Verificar que hay hechizos elegibles
        elegibles = self._hechizos_elegibles(actor)
        return bool(elegibles)

    def execute(self, context: CombatContext) -> None:
        if not actor_is_alive(context):
            return
        actor = context.actor
        # Encontrar OrderFeatures
        order_trait = None
        for trait in getattr(actor, "traits", None) or []:
            from dnd_sim.rules.classes.cleric.subclasses.order import OrderFeatures

            if isinstance(trait, OrderFeatures):
                order_trait = trait
                break
        if order_trait is None or order_trait.embodiment_current <= 0:
            return
        # Hechizos elegibles
        elegibles = self._hechizos_elegibles(actor)
        if not elegibles:
            return
        # Pick uniforme entre elegibles
        spell = pick(context.rng, elegibles) if len(elegibles) > 1 else elegibles[0]
        # Gastar uso
        order_trait.use_embodiment()
        # Marcar que se lanzó hechizo como acción adicional (regla R5)
        if context.resources is not None:
            context.resources.bonus_action_spell_cast = True
        # Lanzar el hechizo sin gastar slot (se gasta en la ejecución real)
        # Usar la lógica de SpellAction pero con slot_level del hechizo
        slot_level = spell.level
        from .caster import spell_action

        interno = spell_action(spell, actor.spellcasting_pc.sc, slot_level=slot_level)
        if interno is None:
            return
        # Marcar como acción adicional para el efecto
        interno.action_type = ActionType.BONUS_ACTION
        interno.execute(context)
        _log_line(
            context,
            f"{actor.name} usa Embodiment of the Law: "
            f"{spell.name} como acción adicional (usa 1 uso)",
        )


@dataclass
class SpellAction(CombatAction):
    """Lanzamiento de un hechizo.

    Aplica la concentración (si el hechizo la requiere) y delega el efecto
    en ``effect``.
    """

    spell: Any = None  # Spell
    effect: Any = None  # CombatAction (el efecto real)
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

    effect: Any = None  # HealEffect (usa heal para el bonus)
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
            _log_line(
                context,
                f"{context.actor.name} usa Aid en {objetivo.name}: "
                f"PG máximos +{bonus} ({objetivo.hp}/{objetivo.max_hp})",
            )


@dataclass
class ConditionRemovalAction(CombatAction):
    """Lesser/Greater Restoration: elimina una condición de un aliado.

    Condiciones eliminables: Blinded, Deafened, Paralyzed, Poisoned,
    Charmed, Petrified (Greater). Si hay varias, pick una.
    """

    effect: Any = None  # lista de condiciones eliminables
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
        _log_line(
            context,
            f"{context.actor.name} usa {self.name} en {objetivo.name}: "
            f"quita {condicion_a_quitar.value}",
        )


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

            def __post_init__(self):
                self.name = "Death Ward"

            def on_reduced_to_zero_hp(self, owner, amount, damage_type, source, crit, ctx, rng):
                if getattr(owner, "has_death_ward", False):
                    owner.has_death_ward = False
                    owner.hp = 1
                    owner.dead = False
                    _log_line(ctx, f"{owner.name} Death Ward: queda con 1 PG")
                    return 1  # nuevo HP
                return None

        ward_trait = _DeathWardTrait()
        ward_trait.name = "Death Ward"  # ensure name is set
        objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [ward_trait]
        _log_line(
            context,
            f"{context.actor.name} usa Death Ward en {objetivo.name}: "
            f"protegido contra la muerte (8 horas)",
        )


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
        sr = saving_throw(objetivo, "con", dc, context.rng, ctx=context, magical=True)
        # Daño base
        slot = self.spell.slot_level or 2
        base_dice = 2 + max(0, slot - 2)  # 2d8 nivel 2, +1d8 por nivel sobre 2
        daño = roll_dice(f"{base_dice}d8", context.rng)
        if sr.success:
            daño = daño // 2
            _log_line(
                context,
                f"{context.actor.name} Ray of Enfeeblement en {objetivo.name}: "
                f"salvación CON {sr.total} vs CD {dc}, {daño} necrótico, sin efecto adicional",
            )
        else:
            _log_line(
                context,
                f"{context.actor.name} Ray of Enfeeblement en {objetivo.name}: "
                f"falla CON {sr.total} vs CD {dc}, {daño} necrótico, half weapon damage",
            )
        # Infligir daño necrótico
        dt = parse_damage_type("necrotic")
        daño_final = apply_damage_modifiers(daño, dt, objetivo, magical=True)
        inflict_damage(
            objetivo,
            daño_final,
            dt,
            source=context.actor,
            ctx=context,
            rng=context.rng,
            magical=True,
        )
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
                    if (
                        atk is not None
                        and not getattr(atk, "spell_attack", False)
                        and getattr(atk, "range_type", None) != "spell"
                    ):
                        return amt // 2
                    return amt

            trait = _RayOfEnfeeblementTrait()
            objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [trait]
        _log_line(context, f"{context.actor.name} lanza Ray of Enfeeblement sobre {objetivo.name}")


# --- Peace Domain Spell Actions ---


@dataclass
class SanctuaryTrait(Trait):
    """Trait para Sanctuary: ventaja en salvaciones, ataques contra el objetivo requieren save SAB."""  # noqa: E501

    name: str = "Sanctuary"

    def __init__(self, caster: Any, dc: int, rng: Any):
        super().__init__()
        self.caster = caster
        self.dc = dc
        self.rng = rng
        self.owner = None  # se asigna al añadirse al objetivo

    def grant_save_modifiers(
        self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None
    ) -> None:
        """Ventaja en todas las salvaciones."""
        if target is self.owner:
            mods.advantage_sources.append("Sanctuary")


@dataclass
class SanctuaryAction(CombatAction):
    """Sanctuary: acción adicional, 1 minuto. Objetivo tiene ventaja en salvaciones
    y los ataques contra él requieren salvación SAB (CD del lanzador) o fallan."""

    spell: Any = None
    action_type: ActionType = ActionType.BONUS_ACTION
    name: str = "Sagrario"
    usage: ActionUsage | None = None
    concentration: bool = False
    duration_rounds: int = 10  # 1 minuto = 10 rondas

    def _aliados_objetivo(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            # Solo si no tiene Sanctuary activo
            if getattr(c, "has_sanctuary", False):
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
        objetivo = pick(context.rng, aliados) if len(aliados) > 1 else aliados[0]
        caster = context.actor
        # Calcular CD
        dc = spell_save_dc(self.spell.slot_level or 1, caster.abilities.mod("wis"))
        # Añadir trait Sanctuary al objetivo
        sanctuary_trait = SanctuaryTrait(caster, dc, context.rng)
        objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [sanctuary_trait]
        sanctuary_trait.owner = objetivo
        objetivo.has_sanctuary = True
        # Rastrear en caster para limpieza (opcional) - usar id() como clave
        if not hasattr(caster, "sanctuary_targets"):
            caster.sanctuary_targets = {}
        caster.sanctuary_targets[id(objetivo)] = sanctuary_trait
        _log_line(
            context,
            f"{caster.name} lanza Sanctuary sobre {objetivo.name}: "
            f"ventaja en salvaciones, ataques requieren save SAB CD {dc} (10 rondas)",
        )


class WardingBondTrait(Trait):
    """Trait para Warding Bond: +1 CA/salvaciones, Resistencia, daño reflejado al Clérigo."""

    name: str = "Warding Bond"

    def __init__(self, caster: Any):
        super().__init__()
        self.caster = caster
        self.owner = None  # se asigna al añadirse al objetivo

    def grant_ac_modifiers(self, mods: Any, target: Any, ctx: Any = None) -> None:
        if target is self.owner:
            mods.ac_bonus += 1

    def grant_save_modifiers(
        self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None
    ) -> None:
        if target is self.owner:
            mods.save_bonus += 1

    def modify_incoming_damage(
        self, damage: int, damage_type: Any, target: Any, attacker: Any, ctx: Any = None
    ) -> int:
        if target is self.owner:
            return damage // 2  # Resistencia
        return damage

    def after_damage_taken(
        self,
        target: Any,
        attacker: Any,
        damage: int,
        damage_type: Any,
        ctx: Any = None,
        rng: Any = None,
    ) -> None:
        if target is not self.owner:
            return
        if damage <= 0:
            return
        owner = self.caster
        if owner is None or not getattr(owner, "alive", True):
            return
        # El Clérigo recibe el mismo daño (tipo original, sin Resistencia)
        from dnd_sim.core.enums import DamageType, parse_damage_type
        from dnd_sim.rules.damage import apply_damage_modifiers, inflict_damage

        dt = (
            damage_type
            if isinstance(damage_type, DamageType)
            else parse_damage_type(str(damage_type))
        )
        daño_reflejado = apply_damage_modifiers(
            damage, dt, owner, magical=getattr(ctx, "magical", False)
        )
        inflict_damage(
            owner,
            daño_reflejado,
            dt,
            source=attacker,
            ctx=ctx,
            rng=rng,
            magical=getattr(ctx, "magical", False),
        )
        _log_line(
            ctx,
            f"Warding Bond: {owner.name} recibe {daño_reflejado} daño reflejado de {target.name}",
        )


@dataclass
class WardingBondAction(CombatAction):
    """Warding Bond: acción, 1 hora. +1 CA/salvaciones, Resistencia al daño.
    Cuando el objetivo recibe daño, el Clérigo recibe el mismo daño."""

    spell: Any = None
    caster: Any = None  # PCSpellcasting
    action_type: ActionType = ActionType.ACTION
    name: str = "Vínculo Protector"
    usage: ActionUsage | None = None
    concentration: bool = False
    duration_rounds: int = 600  # 1 hora = 600 rondas

    def _aliados_objetivo(self, context: CombatContext) -> list:
        actor = context.actor
        enemigos = valid_targets(actor, ctx=context)
        aliados = []
        for c in getattr(context, "combatants", None) or []:
            if c in enemigos:
                continue
            if getattr(c, "dead", False):
                continue
            # Solo si no tiene Warding Bond activo
            if getattr(c, "has_warding_bond", False):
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
        objetivo = pick(context.rng, aliados) if len(aliados) > 1 else aliados[0]
        caster = context.actor
        # Añadir trait Warding Bond al objetivo
        warding_bond_trait = WardingBondTrait(caster)
        objetivo.traits = list(getattr(objetivo, "traits", None) or []) + [warding_bond_trait]
        warding_bond_trait.owner = objetivo
        objetivo.has_warding_bond = True
        _log_line(
            context,
            f"{caster.name} lanza Warding Bond sobre {objetivo.name}: "
            f"+1 CA/salvaciones, Resistencia, daño reflejado al Clérigo (1 hora)",
        )


class BeaconOfHopeTrait(Trait):
    """Trait para Beacon of Hope: curación máxima, ventaja en salvaciones SAB y tiradas de muerte."""  # noqa: E501

    name: str = "Beacon of Hope"

    def __init__(self, caster: Any):
        super().__init__()
        self.caster = caster
        self.owner = None  # se asigna al añadirse al caster

    def grant_save_modifiers(
        self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None
    ) -> None:
        if not self._es_aliado_en_rango(target, ctx):
            return
        if ability == "wis" or kind == "death_save":
            mods.advantage_sources.append("Beacon of Hope")

    def _es_aliado_en_rango(self, criatura: Any, ctx: Any) -> bool:
        owner = self.caster
        if owner is None or criatura is owner:
            return True
        try:
            if owner.is_hostile_to(criatura):
                return False
        except Exception:
            return False
        return getattr(criatura, "alive", True)


@dataclass
class BeaconOfHopeAction(CombatAction):
    """Beacon of Hope: concentración, 1 minuto. Aliados a 30 ft: curación máxima
    (dados al máximo), ventaja en salvaciones de Sabiduría y tiradas de muerte."""

    spell: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Faro de Esperanza"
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
        # Añadir trait al caster para los hooks
        beacon_trait = BeaconOfHopeTrait(context.actor)
        context.actor.traits = list(getattr(context.actor, "traits", None) or []) + [beacon_trait]
        beacon_trait.owner = context.actor
        context.actor.beacon_of_hope_active = True
        _log_line(
            context,
            f"{context.actor.name} activa Beacon of Hope: "
            f"curación máxima, ventaja en SAB/muerte para aliados a 30 ft (10 rondas)",
        )


class AuraOfPurityTrait(Trait):
    """Trait para Aura of Purity: Resistencia veneno, Inmune Envenenado,
    Ventaja en salvaciones vs Envenenado/Paralizado/Aturdido/Inconsciente/Encantado/Asustado."""

    name: str = "Aura of Purity"

    def __init__(self, caster: Any):
        super().__init__()
        self.caster = caster
        self.owner = None  # se asigna al añadirse al caster

    def grant_save_modifiers(
        self, mods: Any, target: Any, ability: str, kind: str | None = None, ctx: Any = None
    ) -> None:
        if not self._es_aliado_en_rango(target, ctx):
            return
        condiciones_con_ventaja = {
            "poisoned",
            "paralyzed",
            "stunned",
            "unconscious",
            "charmed",
            "frightened",
        }
        if kind and kind.lower() in condiciones_con_ventaja:
            mods.advantage_sources.append("Aura of Purity")

    def modify_incoming_damage(
        self, damage: int, damage_type: Any, target: Any, attacker: Any, ctx: Any = None
    ) -> int:
        if not self._es_aliado_en_rango(target, ctx):
            return damage
        from dnd_sim.core.enums import DamageType, parse_damage_type

        dt = (
            damage_type
            if isinstance(damage_type, DamageType)
            else parse_damage_type(str(damage_type))
        )
        if dt == DamageType.POISON:
            return damage // 2  # Resistencia a veneno
        return damage

    def _es_aliado_en_rango(self, criatura: Any, ctx: Any) -> bool:
        owner = self.caster
        if owner is None or criatura is owner:
            return True
        try:
            if owner.is_hostile_to(criatura):
                return False
        except Exception:
            return False
        return getattr(criatura, "alive", True)

    def blocks_condition(self, condition: Any, ctx: Any = None) -> bool:
        """Inmunidad a Envenenado (Poisoned)."""
        from dnd_sim.rules.conditions import Condition

        return condition is Condition.POISONED


@dataclass
class AuraOfPurityAction(CombatAction):
    """Aura of Purity: concentración, 1 minuto. Aliados a 30 ft: Resistencia a veneno,
    Inmunidad a Envenenado, Ventaja en salvaciones vs Envenenado/Paralizado/Aturdido/
    Inconsciente/Encantado/Asustado."""

    spell: Any = None
    action_type: ActionType = ActionType.ACTION
    name: str = "Aura de Pureza"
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
        # Añadir trait al caster para los hooks
        aura_trait = AuraOfPurityTrait(context.actor)
        context.actor.traits = list(getattr(context.actor, "traits", None) or []) + [aura_trait]
        aura_trait.owner = context.actor
        context.actor.aura_of_purity_active = True
        _log_line(
            context,
            f"{context.actor.name} activa Aura of Purity: "
            f"Resistencia veneno, Inmune Envenenado, ventaja vs condiciones para aliados a 30 ft (10 rondas)",  # noqa: E501
        )
