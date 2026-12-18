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
        golpe = Attack(
            "Golpe sin armas",
            "1d1",
            ability="dex",
            damage_type="bludgeoning",
            properties={"finesse"},
        )
        _log_line(context, f"{actor.name} usa Golpe sin Armas Adicional contra {target.name}")
        attack_roll(actor, target, golpe, rng, context.log, ctx=context)


class FlurryOfBlowsAction(CombatAction):
    """Flurry of Blows (nivel 2): acción adicional; gasta 1 PF; hace 2
    golpes sin armas (3 desde nivel 10, Heightened Focus). NO exige
    haber usado Atacar. Se ofrece solo con ≥1 PF (o 0 PF si un rasgo
    modifica el coste via ``get_flurry_cost_modifier``). Es alternativa
    al golpe adicional gratuito de Martial Arts: ambas opciones viven
    en la acción adicional.

    Puntos de extensión para subclases:
    - ``get_flurry_variant(actor, ctx, rng)``: devuelve un dict con
      "max_attacks", "distinct_targets", "cost_pf_extra",
      "enemies_pool", "allow_healing_substitution", etc. (p. ej.
      Intoxicated Frenzy, Warrior of Mercy Hand of Healing).
    - ``get_flurry_cost_modifier(actor, ctx)``: devuelve el coste en PF
      (0 = gratis, 1 = normal, >1 = extra). Usado por Shadow Flurry
      (Cloak of Shadows nivel 17).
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
        # Punto de extensión: modificador del coste de Flurry (p. ej. Shadow Flurry)
        cost_modifier = 1
        for trait in getattr(actor, "traits", None) or []:
            metodo = getattr(trait, "get_flurry_cost_modifier", None)
            if callable(metodo):
                cost_modifier = metodo(actor, ctx)
                break
        if rasgo.focus_points_current < cost_modifier:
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
        # Punto de extensión: modificador del coste de Flurry (p. ej. Shadow Flurry)
        cost_modifier = 1
        for trait in getattr(actor, "traits", None) or []:
            metodo = getattr(trait, "get_flurry_cost_modifier", None)
            if callable(metodo):
                cost_modifier = metodo(actor, context)
                break
        if rasgo.focus_points_current < cost_modifier or rasgo.flurry_used_this_turn:
            return
        from ....core.targeting import valid_targets
        from ....engine.combat import attack_roll
        from ....model.attack import Attack

        # Punto de extensión: variante de Flurry (p. ej. Intoxicated Frenzy,
        # Warrior of Mercy Hand of Healing)
        variant = None
        variant_source = None
        for trait in getattr(actor, "traits", None) or []:
            metodo = getattr(trait, "get_flurry_variant", None)
            if callable(metodo):
                variant = metodo(actor, context, rng)
                if variant is not None:
                    variant_source = trait
                    break

        enemies = valid_targets(actor, ctx=context)
        if not enemies:
            return

        if variant is not None:
            # Variante Intoxicated Frenzy (Drunken Master): usa claves
            # "max_attacks", "distinct_targets", "enemies_pool", "cost_pf_extra"
            if "max_attacks" in variant:
                max_attacks = variant["max_attacks"]
                distinct = variant.get("distinct_targets", False)
                enemies_pool = variant.get("enemies_pool", enemies)
                cost_extra = variant.get("cost_pf_extra", 0)

                if cost_extra > 0:
                    rasgo.focus_points_current -= cost_extra

                rasgo.focus_points_current -= cost_modifier
                rasgo.flurry_used_this_turn = True
                _log_line(
                    context,
                    f"{actor.name} usa Flurry of Blows "
                    f"(variante Frenzy: {max_attacks} golpes, "
                    f"PF restantes: {rasgo.focus_points_current})",
                )

                pool = list(enemies_pool)
                for _i in range(max_attacks):
                    if not pool:
                        break
                    target = pick(rng, pool)
                    if distinct:
                        pool.remove(target)
                    golpe = Attack(
                        "Golpe sin armas",
                        "1d1",
                        ability="dex",
                        damage_type="bludgeoning",
                        properties={"finesse"},
                    )
                    attack_roll(actor, target, golpe, rng, context.log, ctx=context)
                return

            # Variante Warrior of Mercy (Hand of Healing en Flurry): usa claves
            # "allow_healing_substitution", "max_healing_substitutions",
            # "healing_costs_pf", "uses_flurry_healing_harm"
            if variant.get("allow_healing_substitution"):
                max_subs = variant.get("max_healing_substitutions", 1)
                variant.get("healing_costs_pf", False)
                variant.get("uses_flurry_healing_harm", False)

                rasgo.focus_points_current -= cost_modifier
                rasgo.flurry_used_this_turn = True

                num_golpes = 3 if rasgo.heightened_focus else 2

                _log_line(
                    context,
                    f"{actor.name} usa Flurry of Blows "
                    f"(variante Mercy: {num_golpes} huecos, "
                    f"máx {max_subs} curaciones, "
                    f"PF restantes: {rasgo.focus_points_current})",
                )

                # Marcar que estamos en Flurry para Open Hand Technique
                context.in_flurry = True
                substitutions_made = 0
                for _i in range(num_golpes):
                    # Decidir: golpe normal o Hand of Healing (solo si quedan subs)
                    use_healing = False
                    if substitutions_made < max_subs:
                        # Verificar si hay objetivos elegibles
                        elegibles = []
                        if variant_source is not None:
                            elegibles = variant_source._objetivos_elegibles_curacion(actor, context)
                        if elegibles:
                            use_healing = pick(rng, ("golpe", "curacion")) == "curacion"
                    if use_healing:
                        if variant_source is not None:
                            substitutions_made = variant_source.execute_hand_of_healing_in_flurry(
                                actor, context, rng, substitutions_made, max_subs
                            )
                        continue

                    # Golpe sin armas normal
                    enemies_now = valid_targets(actor, ctx=context)
                    if not enemies_now:
                        break
                    target = pick(rng, enemies_now)
                    golpe = Attack(
                        "Golpe sin armas",
                        "1d1",
                        ability="dex",
                        damage_type="bludgeoning",
                        properties={"finesse"},
                    )
                    attack_roll(actor, target, golpe, rng, context.log, ctx=context)
                context.in_flurry = False
                return

        # Flurry normal (sin variante)
        num_golpes = 3 if rasgo.heightened_focus else 2

        rasgo.focus_points_current -= cost_modifier
        rasgo.flurry_used_this_turn = True
        _log_line(
            context,
            f"{actor.name} usa Flurry of Blows "
            f"({num_golpes} golpes, PF restantes: "
            f"{rasgo.focus_points_current})",
        )

        # Marcar que estamos en Flurry para Open Hand Technique
        context.in_flurry = True
        # Cada golpe es un ataque normal (puede activar Stunning Strike)
        for _i in range(num_golpes):
            enemies = valid_targets(actor, ctx=context)
            if not enemies:
                break
            target = pick(rng, enemies)
            golpe = Attack(
                "Golpe sin armas",
                "1d1",
                ability="dex",
                damage_type="bludgeoning",
                properties={"finesse"},
            )
            attack_roll(actor, target, golpe, rng, context.log, ctx=context)
        context.in_flurry = False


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
            die_sides = int(die_str.split("d")[-1])
            roll1 = int(roll_dice(f"1d{die_sides}", rng))
            roll2 = int(roll_dice(f"1d{die_sides}", rng))
            temp_hp_ganados = roll1 + roll2
            actual = int(getattr(actor, "temp_hp", 0) or 0)
            actor.temp_hp = max(actual, temp_hp_ganados)
            _log_line(
                context,
                f"{actor.name} usa Patient Defense: "
                f"Dodge + {temp_hp_ganados} PG temporales "
                f"(PF restantes: {rasgo.focus_points_current})",
            )
        else:
            _log_line(
                context,
                f"{actor.name} usa Patient Defense: "
                f"Dodge (PF restantes: {rasgo.focus_points_current})",
            )


def _contexto(args, kwargs):
    """Extrae CombatContext de args/kwargs (patrón común)."""
    if args and hasattr(args[0], "actor"):
        return args[0]
    return kwargs.get("context") or kwargs.get("ctx")


__all__ = ["MartialArtsBonusAction", "FlurryOfBlowsAction", "PatientDefenseAction"]
