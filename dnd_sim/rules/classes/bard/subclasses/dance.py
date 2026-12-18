"""College of Dance (Colegio de la Danza) - PHB 2024 p64.

Rasgos:
- Nivel 3: Dazzling Footwork (Unarmored Defense DEX+CHA, Advantage Performance dance,
  Agile Strikes: unarmed strike al gastar inspiración, Bardic Damage: DEX para atq,
  daño = dado inspiración + DEX bludgeoning)
- Nivel 6: Inspiring Movement (reacción: enemigo termina turno ≤5ft → gasta 1 inspiración
  → mueve mitad speed + aliado ≤30ft mueve mitad speed, sin OA)
- Nivel 6: Tandem Footwork (al tirar iniciativa, gasta 1 inspiración → tira dado →
  bonus iniciativa a ti y aliados ≤30ft)
- Nivel 14: Leading Evasion (DEX save half damage: éxito = 0, fallo = half.
  Comparte con criaturas ≤5ft mismo save. No si incapacitado)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....conditions import Condition
from ....traits.base import Trait
from ...common import _de
from ..features import BardFeatures
from ..utils import chain_hook, get_bardic_inspiration_die


@dataclass
class DanceFeatures(Trait):
    """Rasgos del College of Dance."""

    level: int = 3
    # Dazzling Footwork (nivel 3): Unarmored Defense, Agile Strikes, Bardic Damage
    dazzling_footwork: bool = False
    # Inspiring Movement (nivel 6): reacción movimiento
    inspiring_movement: bool = False
    # Tandem Footwork (nivel 6): bonus iniciativa
    tandem_footwork: bool = False
    # Leading Evasion (nivel 14): evasión mejorada + aura
    leading_evasion: bool = False

    # Estado para Unarmored Defense: armadura/escudo deshabilitado
    _wearing_armor: bool = field(default=False, repr=False, compare=False)
    _wielding_shield: bool = field(default=False, repr=False, compare=False)

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass

    def on_equipment_change(self, actor: Any, ctx: Any = None) -> None:
        """Actualiza si lleva armadura/escudo (para Unarmored Defense)."""
        if actor is not self.owner:
            return
        # El modelo no tiene sistema de equipamiento detallado,
        # esto es un hook para futura integración.
        # Por ahora asumimos que no lleva armadura/escudo si usa esta subclase.
        pass

    # --- Dazzling Footwork (nivel 3) ---

    def get_unarmored_ac(self, actor: Any) -> int | None:
        """Calcula AC sin armadura: 10 + DEX + CHA (si no lleva armadura/escudo).

        Returns:
            AC calculado o None si no aplica (lleva armadura/escudo).
        """
        if not self.dazzling_footwork:
            return None
        # En este modelo simplificado: asumimos que el bardo de danza no usa armadura/escudo
        # Una implementación completa chequearía actor.equipment
        dex_mod = actor.abilities.mod("dex") if actor.abilities else 0
        cha_mod = actor.abilities.mod("cha") if actor.abilities else 0
        return 10 + dex_mod + cha_mod

    def agile_strikes_unarmed(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Agile Strikes: al gastar inspiración, hace un Unarmed Strike.

        Se llama desde BardicInspirationAction.execute modificado.
        """
        if not self.dazzling_footwork:
            return False
        if rng is None:
            return False
        # 50% decide hacerlo (política RECKLESS_USE_PROBABILITY = 0.5)
        if pick(rng, ("no", "si")) == "no":
            return False

        _log_line(
            ctx, f"{actor.name} usa Agile Strikes: Unarmed Strike como parte de gastar inspiración"
        )
        return True

    def bardic_damage_unarmed(self, actor: Any, target: Any, ctx: Any, rng: Any) -> int:
        """Bardic Damage: daño del Unarmed Strike = dado inspiración + DEX (bludgeoning).

        Returns:
            Daño a aplicar (0 si no aplica).
        """
        if not self.dazzling_footwork:
            return 0
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo_bard is None or rasgo_bard.bardic_inspiration_current <= 0:
            return 0
        if rng is None:
            return 0

        die = get_bardic_inspiration_die(rasgo_bard)
        from .....core.dice import roll_dice

        inspiration_roll = roll_dice(die, rng)
        dex_mod = actor.abilities.mod("dex") if actor.abilities else 0
        total_damage = inspiration_roll + dex_mod

        _log_line(
            ctx,
            f"{actor.name} Bardic Damage (Unarmed Strike): {total_damage} contundente "
            f"(dado inspiración {inspiration_roll} + DEX {dex_mod})",
        )
        return total_damage

    def uses_dex_for_unarmed(self) -> bool:
        """Bardic Damage: usa DEX en lugar de STR para Unarmed Strikes."""
        return self.dazzling_footwork

    # --- Inspiring Movement (nivel 6) ---

    def can_inspiring_movement(self, rasgo_bard: Any) -> bool:
        """¿Puede usar Inspiring Movement? (nivel 6+, enemigo ≤5ft, gasta 1 inspiración)."""
        return (
            self.inspiring_movement
            and rasgo_bard is not None
            and rasgo_bard.bardic_inspiration_current > 0
        )

    def inspiring_movement_trigger(
        self, actor: Any, enemy: Any, ctx: Any, rng: Any
    ) -> tuple[bool, int | None]:
        """Trigger de Inspiring Movement: enemigo termina turno ≤5ft.

        Args:
            actor: el bardo (dueño)
            enemy: enemigo que terminó turno
            ctx: contexto
            rng: generador aleatorio

        Returns:
            (se_activa, distancia_movimiento) - distancia es mitad speed del bardo
        """
        if not self.can_inspiring_movement(_de(actor, BardFeatures)):
            return (False, None)
        if rng is None:
            return (False, None)
        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return (False, None)

        # Gastar 1 inspiración
        rasgo_bard = _de(actor, BardFeatures)
        rasgo_bard.bardic_inspiration_current -= 1

        # Movimiento = mitad speed (asumimos 30ft base -> 15ft)
        # speed puede ser int (legacy) o dict {"walk": 30, "fly": 40, ...}
        raw_speed = getattr(actor, "speed", 30)
        speed = raw_speed.get("walk", 30) if isinstance(raw_speed, dict) else raw_speed
        half_speed = speed // 2

        _log_line(
            ctx,
            f"{actor.name} usa Inspiring Movement: se mueve {half_speed}ft "
            f"(enemigo {enemy.name} terminó turno ≤5ft), gasta 1 inspiración",
        )
        return (True, half_speed)

    def inspiring_movement_ally_move(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Aliado ≤30ft también se mueve mitad speed (usa su reacción).

        Returns:
            True si hay aliado que se mueve.
        """
        if not self.inspiring_movement or rng is None:
            return False
        # 50% hay aliado disponible y decide moverse
        if pick(rng, ("no", "si")) == "no":
            return False

        combatants = getattr(ctx, "combatants", None)
        if combatants is None:
            return False

        from ...common import _es_aliado_vivo

        allies = [c for c in combatants if _es_aliado_vivo(actor, c) and c is not actor]
        if not allies:
            return False

        # Elegir aliado aleatorio
        ally = pick(rng, allies)
        speed = getattr(ally, "speed", 30)
        half_speed = speed // 2

        _log_line(
            ctx,
            f"  {ally.name} usa su reacción para moverse {half_speed}ft "
            f"(Inspiring Movement de {actor.name}, sin OA)",
        )
        return True

    # --- Tandem Footwork (nivel 6) ---

    def tandem_footwork_initiative(self, actor: Any, ctx: Any, rng: Any) -> int | None:
        """Tandem Footwork: al tirar iniciativa, gasta 1 inspiración → bonus a iniciativa.

        Args:
            actor: el bardo
            ctx: contexto
            rng: generador aleatorio

        Returns:
            Bonus a iniciativa (valor del dado) o None si no se usa.
        """
        if not self.tandem_footwork:
            return None
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo_bard is None or rasgo_bard.bardic_inspiration_current <= 0:
            return None
        if rng is None:
            return None

        # Condición: no incapacitado
        if actor.conditions.has(Condition.INCAPACITATED):
            return None

        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return None

        # Gastar 1 inspiración
        rasgo_bard.bardic_inspiration_current -= 1

        # Tirar dado de inspiración
        die = get_bardic_inspiration_die(rasgo_bard)
        from .....core.dice import roll_dice

        bonus = roll_dice(die, rng)

        _log_line(
            ctx,
            f"{actor.name} usa Tandem Footwork: +{bonus} a iniciativa (gasta 1 inspiración, {die})",
        )

        # Aplicar a aliados ≤30ft que pueden ver/oir
        # Simplificado: log only, la aplicación real requeriría sistema de posiciones/visión
        _log_line(ctx, f"  Aliados ≤30ft que ven/oyen también ganan +{bonus} a iniciativa")

        return bonus

    # --- Leading Evasion (nivel 14) ---

    def leading_evasion_modify_save(
        self,
        actor: Any,
        save_result: str,
        damage_half: int,
        ctx: Any,
    ) -> tuple[str, int]:
        """Leading Evasion: modifica resultado de DEX save para half damage.

        Args:
            actor: el bardo (o aliado afectado)
            save_result: "success" | "fail"
            damage_half: daño a la mitad (valor numérico)
            ctx: contexto

        Returns:
            (nuevo_resultado, daño_final)
            - success -> "success", 0 daño
            - fail -> "fail", damage_half
        """
        if not self.leading_evasion:
            return (save_result, damage_half if save_result == "fail" else 0)

        # No funciona si incapacitado
        if actor.conditions.has(Condition.INCAPACITATED):
            return (save_result, damage_half if save_result == "fail" else 0)

        if save_result == "success":
            _log_line(ctx, f"{actor.name} Leading Evasion: éxito en DEX save → 0 daño")
            return ("success", 0)
        else:
            _log_line(
                ctx, f"{actor.name} Leading Evasion: fallo en DEX save → mitad daño ({damage_half})"
            )
            return ("fail", damage_half)

    def leading_evasion_aura(self, actor: Any, ctx: Any) -> list[Any]:
        """Obtiene aliados ≤5ft que comparten Leading Evasion (mismo save).

        En modelo sin posiciones: retorna lista vacía (dato sin efecto).
        """
        if not self.leading_evasion:
            return []
        _log_line(
            ctx,
            f"{actor.name} Leading Evasion aura: aliados ≤5ft comparten beneficio [dato sin efecto]",  # noqa: E501
        )
        return []


def _rasgo(actor: Any) -> DanceFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, DanceFeatures):
            return trait
    return None


def apply_dance(pj, level=None, rng=None) -> DanceFeatures:
    """Aplica College of Dance al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_bard = _de(pj, BardFeatures)
    if rasgo_bard is None:
        raise ValueError("College of Dance requiere BardFeatures base.")

    trait = DanceFeatures(name="Colegio de la Danza", level=lvl)
    trait.owner = pj
    trait.dazzling_footwork = lvl >= 3
    trait.inspiring_movement = lvl >= 6
    trait.tandem_footwork = lvl >= 6
    trait.leading_evasion = lvl >= 14

    # Encadenar hooks en BardFeatures base para Agile Strikes y Bardic Damage
    # Agile Strikes: modificar BardicInspirationAction para permitir unarmed strike
    original_bi_execute = None
    for action in pj.actions:
        if isinstance(action, BardicInspirationAction):
            original_bi_execute = action.execute
            break

    if original_bi_execute is not None:

        def dance_bi_execute(actor: Any, target: Any, ctx: Any = None) -> None:
            # Ejecutar inspiración normal primero
            original_bi_execute(actor, target, ctx)

            # Agile Strikes: unarmed strike al gastar inspiración
            rasgo_dance = _de(actor, DanceFeatures)
            if rasgo_dance is not None and rasgo_dance.dazzling_footwork and ctx is not None:
                rng = getattr(ctx, "rng", None)
                if rng is not None and rasgo_dance.agile_strikes_unarmed(actor, ctx, rng):
                    # El motor de combate debería ejecutar el unarmed strike aquí
                    # Por ahora: log
                    _log_line(
                        ctx,
                        f"  Agile Strikes: {actor.name} puede hacer Unarmed Strike [pendiente motor]",  # noqa: E501
                    )

        action.execute = dance_bi_execute

    # Bardic Damage: hook para daño de unarmed strike
    # Se usaría desde el motor de combate al resolver unarmed strike
    # Por ahora documentamos que existe el método bardic_damage_unarmed

    # Unarmored Defense: hook para calcular AC
    chain_hook(rasgo_bard, "get_ac", lambda actor: trait.get_unarmored_ac(actor))

    # Inspiring Movement: hook en reacción a enemigo terminando turno
    chain_hook(rasgo_bard, "on_enemy_turn_end", trait.inspiring_movement_trigger)

    # Tandem Footwork: hook en initiative roll
    chain_hook(rasgo_bard, "on_initiative", trait.tandem_footwork_initiative)

    # Leading Evasion: hook en DEX save
    chain_hook(rasgo_bard, "on_dex_save", trait.leading_evasion_modify_save)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


# Import forward reference for type hints
from ..actions import BardicInspirationAction  # noqa: E402

__all__ = ["DanceFeatures", "apply_dance"]
