"""Acciones bonus del Monje: golpe adicional (Martial Arts), Flurry of Blows
y Patient Defense.

Separadas de :mod:`features` para no engordar el módulo de la clase.
La elegibilidad no consume RNG salvo el ``pick`` «no»/«sí» de uso
opcional; sin datos, sin consulta ni azar.
"""
from __future__ import annotations

from typing import Any

from ....core.log import log_line as _log_line
from ....core.randomness import pick
from ....model.actions import ActionType, CombatAction
from ...conditions import Condition, apply_condition
from .features import _rasgo


class MartialArtsBonusAction(CombatAction):
    """Golpe sin armas adicional (Martial Arts, nivel 1): acción adicional
    para hacer un golpe sin armas. En 2024 NO exige haber usado la acción
    Atacar. Se ofrece siempre que haya enemigos vivos.
    """

    def __init__(self) -> None:
        self.name = "Golpe sin Armas Adicional (Artes Marciales)"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None  # el límite es la acción bonus del turno

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        rasgo = _rasgo(actor)
        if rasgo is None or rasgo.level < 1:
            return False
        # Verifica que no lleve armadura/escudo (dato sin efecto en modelo)
        # y que haya enemigos vivos
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = context.actor
        rasgo = _rasgo(actor)
        rng = getattr(context, "rng", None)
        if rasgo is None or rasgo.level < 1 or rng is None:
            return
        from ....core.targeting import valid_targets
        from ....engine.combat import attack_roll
        from ....model.attack import Attack

        enemies = valid_targets(actor, ctx=context)
        if not enemies:
            return
        target = pick(rng, enemies)
        # Golpe sin armas: damage="1d1" (el daño real viene de
        # extra_attack_damage en MonkFeatures que usa el dado AM)
        golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                       damage_type="bludgeoning",
                       properties={"finesse"})
        _log_line(context, f"{actor.name} usa Golpe sin Armas Adicional "
                           f"contra {target.name}")
        attack_roll(actor, target, golpe, rng, context.log, ctx=context)


class FlurryOfBlowsAction(CombatAction):
    """Flurry of Blows (nivel 2): acción adicional; gasta 1 PF; hace 2
    golpes sin armas (3 desde nivel 10, Heightened Focus). NO exige
    haber usado Atacar. Se ofrece solo con ≥1 PF. Es alternativa al
    golpe adicional gratuito de Martial Arts: ambas opciones viven en
    la acción adicional.

    Punto de extensión para subclases: si el rasgo del Monje define
    ``get_flurry_variant(actor, ctx, rng)`` y devuelve un dict con
    "max_attacks", "distinct_targets", "cost_pf_extra" y "enemies_pool",
    se usa esa variante (p. ej. Intoxicated Frenzy del Drunken Master
    nivel 17). La decisión entre Flurry normal y variante es `pick`
    uniforme y la hace el rasgo de la subclase.
    """

    def __init__(self) -> None:
        self.name = "Golpe de Ráfaga (Flurry of Blows)"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        rasgo = _rasgo(actor)
        if rasgo is None or rasgo.level < 2:
            return False
        if rasgo.focus_points_current <= 0:
            return False
        if rasgo.flurry_used_this_turn:
            return False
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = context.actor
        rasgo = _rasgo(actor)
        rng = getattr(context, "rng", None)
        if rasgo is None or rasgo.level < 2 or rng is None:
            return
        if rasgo.focus_points_current <= 0 or rasgo.flurry_used_this_turn:
            return
        from ....core.targeting import valid_targets
        from ....engine.combat import attack_roll
        from ....model.attack import Attack

        # Punto de extensión: variante de Flurry (p. ej. Intoxicated Frenzy)
        variant = None
        for trait in getattr(actor, "traits", None) or []:
            metodo = getattr(trait, "get_flurry_variant", None)
            if callable(metodo):
                variant = metodo(actor, context, rng)
                if variant is not None:
                    break

        enemies = valid_targets(actor, ctx=context)
        if not enemies:
            return

        if variant is not None:
            # Variante de Flurry (ej. Intoxicated Frenzy)
            max_attacks = variant["max_attacks"]
            distinct = variant.get("distinct_targets", False)
            enemies_pool = variant.get("enemies_pool", enemies)
            cost_extra = variant.get("cost_pf_extra", 0)

            # Gastar PF extra si corresponde (el coste base de 1 PF se gasta abajo)
            if cost_extra > 0:
                rasgo.focus_points_current -= cost_extra

            rasgo.focus_points_current -= 1
            rasgo.flurry_used_this_turn = True
            _log_line(context, f"{actor.name} usa Flurry of Blows "
                               f"(variante Frenzy: {max_attacks} golpes, "
                               f"PF restantes: {rasgo.focus_points_current})")

            # Cada golpe a enemigo distinto (sin repetición)
            pool = list(enemies_pool)
            for i in range(max_attacks):
                if not pool:
                    break
                target = pick(rng, pool)
                pool.remove(target)
                golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                               damage_type="bludgeoning",
                               properties={"finesse"})
                attack_roll(actor, target, golpe, rng, context.log, ctx=context)
            return

        # Flurry normal
        num_golpes = 3 if rasgo.heightened_focus else 2

        rasgo.focus_points_current -= 1
        rasgo.flurry_used_this_turn = True
        _log_line(context, f"{actor.name} usa Flurry of Blows "
                           f"({num_golpes} golpes, PF restantes: "
                           f"{rasgo.focus_points_current})")

        # Cada golpe es un ataque normal (puede activar Stunning Strike)
        for i in range(num_golpes):
            enemies = valid_targets(actor, ctx=context)
            if not enemies:
                break
            target = pick(rng, enemies)
            golpe = Attack("Golpe sin armas", "1d1", ability="dex",
                           damage_type="bludgeoning",
                           properties={"finesse"})
            attack_roll(actor, target, golpe, rng, context.log, ctx=context)


class PatientDefenseAction(CombatAction):
    """Patient Defense (nivel 2): acción adicional. Gratis = Disengage
    (sin efecto por no haber movimiento: no se ofrece sola). Con 1 PF =
    Disengage + Dodge. Dodge: hasta el inicio de su siguiente turno los
    ataques contra el Monje tienen desventaja (si ve al atacante y no
    está incapacitado) y tiene ventaja en salvaciones de Destreza.
    Nivel 10 (Heightened Focus): al pagar el PF gana PG temporales =
    2 tiradas del dado de Artes Marciales.
    """

    def __init__(self) -> None:
        self.name = "Defensa Paciente (Patient Defense)"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        actor = getattr(ctx, "actor", None)
        rasgo = _rasgo(actor)
        if rasgo is None or rasgo.level < 2:
            return False
        # Dodge requiere reacción libre (se gasta al ser atacado)
        # y no estar ya esquivando
        state = getattr(actor, "state", None)
        if state is not None and getattr(state, "dodging", False):
            return False
        # Ofrecemos solo la versión con PF (Dodge + opcional temp HP)
        # Disengage gratis es dato sin efecto (sin movimiento)
        if rasgo.focus_points_current <= 0:
            return False
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return False
        return pick(rng, ("no", "si")) == "si"

    def execute(self, context: Any) -> None:
        actor = context.actor
        rasgo = _rasgo(actor)
        rng = getattr(context, "rng", None)
        if rasgo is None or rasgo.level < 2 or rng is None:
            return
        if rasgo.focus_points_current <= 0:
            return
        from ....core.dice import roll_dice

        rasgo.focus_points_current -= 1
        rasgo.patient_defense_active = True
        state = getattr(actor, "state", None)
        if state is not None:
            state.dodging = True

        # Heightened Focus (nivel 10): PG temporales = 2dAM
        temp_hp_ganados = 0
        if rasgo.heightened_focus:
            from ....core.classes import martial_arts_die
            die_str = martial_arts_die(rasgo.level)  # "1d8", "1d10", etc.
            die_sides = int(die_str.split('d')[-1])
            roll1 = int(roll_dice(f"1d{die_sides}", rng))
            roll2 = int(roll_dice(f"1d{die_sides}", rng))
            temp_hp_ganados = roll1 + roll2
            actual = int(getattr(actor, "temp_hp", 0) or 0)
            actor.temp_hp = max(actual, temp_hp_ganados)
            _log_line(context, f"{actor.name} usa Patient Defense: "
                               f"Dodge + {temp_hp_ganados} PG temporales "
                               f"(PF restantes: {rasgo.focus_points_current})")
        else:
            _log_line(context, f"{actor.name} usa Patient Defense: "
                               f"Dodge (PF restantes: {rasgo.focus_points_current})")


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


__all__ = ["MartialArtsBonusAction", "FlurryOfBlowsAction",
           "PatientDefenseAction"]