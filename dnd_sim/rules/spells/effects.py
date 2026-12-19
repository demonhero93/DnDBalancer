"""Efectos que aplican los hechizos: curaciones, estados y
su mantenimiento (concentración)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..conditions import Condition, apply_condition
from ...core.dice import roll_dice
from ...core.log import log_line as _log_line


@dataclass
class HealEffect:
    """Curación de un hechizo (dados ya resueltos: "1d8 + 5")."""

    heal: str = "1d8"

    def amount(self, rng, *, caster: Any = None, target: Any = None, max_heal: bool = False) -> int:
        """Puntos de vida curados.

        Si ``max_heal`` es True (o el caster tiene rasgo ``supreme_healing``),
        usa el valor máximo de cada dado en lugar de tirar.
        Si ``target`` está a 0 PG y el caster tiene ``circle_of_mortality``,
        también usa valor máximo (Circle of Mortality, Grave Domain).
        """
        # Comprobar Supreme Healing en el caster
        if not max_heal and caster is not None:
            for trait in getattr(caster, "traits", None) or ():
                # Duck-typing: buscar rasgo con flag supreme_healing
                if getattr(trait, "supreme_healing", False):
                    max_heal = True
                    break
                # Circle of Mortality (Grave Domain): max roll si objetivo a 0 PG
                if target is not None and getattr(trait, "circle_of_mortality", False):
                    hp = getattr(target, "hp", 1)
                    if hp <= 0:
                        max_heal = True
                        break

        if max_heal:
            return self._max_amount()
        # Si heal es un número plano (p.ej. "5" para Aid), devolverlo directamente
        texto = str(self.heal or "").strip()
        if texto and "d" not in texto and texto.replace("+", "").replace("-", "").isdigit():
            try:
                return int(texto)
            except Exception:
                pass
        try:
            return int(roll_dice(self.heal, rng))
        except Exception:
            return 0

    def _max_amount(self) -> int:
        """Calcula la curación máxima (cada dado al máximo)."""
        import re
        # Formato: "NdX + MOD" o "NdX" o "MOD"
        texto = self.heal.replace(" ", "")
        total = 0
        # Buscar NdX
        for match in re.finditer(r'(\d+)d(\d+)', texto):
            num = int(match.group(1))
            sides = int(match.group(2))
            total += num * sides
        # Buscar modificador plano al final (+N o -N)
        mod_match = re.search(r'([+-]\d+)(?!d)', texto)
        if mod_match:
            total += int(mod_match.group(1))
        return total


@dataclass
class StateEffect:
    """Estado que aplica un hechizo (sin salvación: el hechizo lo decide).

    ``target``: ``"self"`` (el lanzador) o ``"ally"`` (un aliado).
    ``break_on_attack``: si el estado termina al atacar o al lanzar un
    hechizo (la invisibilidad estándar). La Superior Invisibility de la
    pixie, que dura lo que su concentración, lo pone a ``False``.
    """

    condition: Any = None
    duration_rounds: int | None = None
    target: str = "self"
    break_on_attack: bool = True


def _tiene_estado(actor: Any, condition: Any) -> bool:
    """¿Ya tiene ``actor`` la condición ``condition``? (sin excepciones)."""
    if actor is None or condition is None:
        return False
    try:
        return bool(actor.conditions.has(condition))
    except Exception:
        return False


def apply_concentration(caster: Any, ctx: Any,
                        duration_rounds: int | None = None) -> None:
    """Concentra: termina la concentración anterior y aplica la nueva.

    Solo se puede mantener una concentración por lanzador (lanzar otro
    hechizo concentrado termina el anterior).
    """
    tracker = getattr(caster, "conditions", None)
    if tracker is None:
        return
    # Limpiar blessed_targets al cambiar de concentración (incluye Bless)
    if hasattr(caster, "blessed_targets"):
        caster.blessed_targets.clear()
    # Limpiar aura_of_life_allies al cambiar de concentración
    if hasattr(caster, "aura_of_life_allies"):
        for aliado in caster.aura_of_life_allies:
            from ....core.enums import DamageType
            aliado.resistances.discard(DamageType.NECROTIC)
        caster.aura_of_life_allies.clear()
    # Llamar a ConcentrationTrait.on_lose_concentration si existe (nueva concentración rompe la anterior)
    for trait in getattr(caster, "traits", None) or []:
        if hasattr(trait, "on_lose_concentration"):
            try:
                trait.on_lose_concentration(ctx)
            except Exception:
                pass
    try:
        for instance in list(getattr(tracker, "instances", []) or []):
            if instance.condition is Condition.CONCENTRATION:
                tracker.remove_instance(instance)
    except Exception:
        pass
    try:
        apply_condition(caster, Condition.CONCENTRATION, ctx, source=caster,
                        duration_rounds=duration_rounds)
    except Exception:
        pass


def chequeo_concentracion_al_danio(target: Any, amount: int, ctx: Any,
                                   rng: Any, *, magical: bool = False) -> bool:
    """Salvación de Constitución al recibir daño (5e): ¿sigue concentrado?

    CD ``max(10, daño // 2)`` con la salvación de CON del objetivo. Si
    falla, termina su concentración (todas las instancias). Devuelve
    ``True`` si sigue concentrado o si no lo estaba.

    Cero RNG si no hay concentración activa o si no llega generador (el
    motor no inventa tiradas); aplica a PJ y monstruos por igual (la
    vía de daño es única).
    """
    tracker = getattr(target, "conditions", None)
    if tracker is None:
        return True
    activas = [i for i in list(getattr(tracker, "instances", []) or [])
               if i.condition is Condition.CONCENTRATION]
    if not activas or rng is None:
        return True
    dc = max(10, int(amount or 0) // 2)
    from ..saves import saving_throw
    sr = saving_throw(target, "con", dc, rng, magical=magical, ctx=ctx)
    if ctx is not None:
        try:
            from ..saves import registrar_resistencia
            sr = registrar_resistencia(ctx, target, sr)
        except Exception:
            pass
    nombre = getattr(target, "name", target)
    if sr.success:
        _log_line(ctx, f"{nombre} mantiene la concentración "
                       f"(CON {sr.total} vs CD {dc})")
        return True
    for instancia in activas:
        tracker.remove_instance(instancia)
    # Limpiar blessed_targets al perder concentración
    if hasattr(target, "blessed_targets"):
        target.blessed_targets.clear()
        _log_line(ctx, f"  Bless de {nombre} termina (concentración perdida)")
    # Limpiar aura_of_life_allies al perder concentración
    if hasattr(target, "aura_of_life_allies"):
        for aliado in target.aura_of_life_allies:
            # Quitar resistencia necrótica
            from ....core.enums import DamageType
            aliado.resistances.discard(DamageType.NECROTIC)
        target.aura_of_life_allies.clear()
        _log_line(ctx, f"  Aura of Life de {nombre} termina (concentración perdida)")
    # Llamar a ConcentrationTrait.on_lose_concentration si existe
    for trait in getattr(target, "traits", None) or []:
        if hasattr(trait, "on_lose_concentration"):
            try:
                trait.on_lose_concentration(ctx)
            except Exception:
                pass
    _log_line(ctx, f"{nombre} pierde la concentración "
                   f"(CON {sr.total} vs CD {dc})")
    return False
