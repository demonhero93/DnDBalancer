"""College of Eloquence (Colegio de la Elocuencia) - PHB 2024 / TCE 2021.

Rasgos:
- Nivel 3: Silver Tongue (ventaja en checks CHA Persuasion/Deception;
  si fallas, gasta inspiración para reroll sumando el dado)
- Nivel 3: Unsettling Words (reacción, gasta 1 inspiración: resta dado
  a próximo saving throw enemigo ≤60ft)
- Nivel 6: Unfailing Inspiration (si inspiración falla en attack/check/save,
  no se gasta el uso)
- Nivel 6: Universal Speech (entiendes/hablas todos los idiomas;
  gastas inspiración para dar entendimiento a otros 1h) — dato sin efecto
- Nivel 14: Infectious Inspiration (cuando criatura usa tu inspiración
  y tiene éxito, puedes dar inspiración a otra criatura sin gasto, 1/turno)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....traits.base import Trait
from ...common import _de
from ..features import BardFeatures
from ..utils import get_bardic_inspiration_die, chain_hook, chain_hook_any, get_bard_features


@dataclass
class EloquenceFeatures(Trait):
    """Rasgos del College of Eloquence."""

    level: int = 3
    # Silver Tongue (nivel 3): ventaja en checks CHA + reroll con inspiración
    silver_tongue: bool = False
    # Unsettling Words (nivel 3): reacción, gasta inspiración, penaliza save enemigo
    unsettling_words: bool = False
    # Unfailing Inspiration (nivel 6): inspiración fallida no gasta uso
    unfailing_inspiration: bool = False
    # Universal Speech (nivel 6): idiomas — dato sin efecto
    universal_speech: bool = False
    # Infectious Inspiration (nivel 14): propagar inspiración en éxito
    infectious_inspiration: bool = False

    # Estado para Infectious Inspiration (1/turno)
    _infectious_used_this_turn: bool = field(default=False, repr=False, compare=False)

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self._infectious_used_this_turn = False

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reset Infectious Inspiration al inicio del turno."""
        if actor is self.owner:
            self._infectious_used_this_turn = False

    # --- Silver Tongue (nivel 3) ---

    def silver_tongue_advantage(self, actor: Any, skill: str) -> bool:
        """¿Aplica ventaja en este check CHA? (Persuasion/Deception)."""
        if not self.silver_tongue:
            return False
        return skill in ("persuasion", "deception")

    def silver_tongue_reroll(self, actor: Any, roll: int, skill: str,
                              ctx: Any, rng: Any) -> int | None:
        """Si falla check Persuasion/Deception, puede gastar inspiración para reroll + dado.

        Args:
            actor: el bardo
            roll: valor del d20 (antes de bonificadores)
            skill: nombre de la skill
            ctx: contexto
            rng: generador aleatorio

        Returns:
            Nuevo valor del d20 si se hace reroll, None si no.
        """
        if not self.silver_tongue:
            return None
        if skill not in ("persuasion", "deception"):
            return None
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo_bard is None or rasgo_bard.bardic_inspiration_current <= 0:
            return None
        if rng is None:
            return None

        # 50% decide usar Silver Tongue para reroll
        if pick(rng, ("no", "si")) == "no":
            return None

        # Gastar 1 inspiración
        rasgo_bard.bardic_inspiration_current -= 1

        # Reroll d20 + sumar dado inspiración
        die = get_bardic_inspiration_die(rasgo_bard)
        from .....core.dice import roll_dice
        inspiration_roll = roll_dice(die, rng)
        new_roll = roll_dice("1d20", rng) + inspiration_roll

        _log_line(ctx, f"{actor.name} usa Silver Tongue (reroll {skill}): "
                       f"{roll} -> {new_roll} (gasta inspiración, +{inspiration_roll})")
        return new_roll

    # --- Unsettling Words (nivel 3) ---

    def can_unsettling_words(self, rasgo_bard: Any) -> bool:
        """¿Puede usar Unsettling Words? (nivel 3+, gasta 1 inspiración)."""
        return (self.unsettling_words
                and rasgo_bard is not None
                and rasgo_bard.bardic_inspiration_current > 0)

    def unsettling_words_penalty(self, actor: Any, enemy: Any, ctx: Any, rng: Any) -> int | None:
        """Unsettling Words: reacción, gasta 1 inspiración, resta dado a save enemigo.

        Args:
            actor: el bardo
            enemy: enemigo haciendo el save
            ctx: contexto
            rng: generador aleatorio

        Returns:
            Penalidad (valor del dado) o None si no se usa.
        """
        if not self.can_unsettling_words(_de(actor, BardFeatures)):
            return None
        if rng is None:
            return None
        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return None

        rasgo_bard = _de(actor, BardFeatures)
        rasgo_bard.bardic_inspiration_current -= 1

        die = get_bardic_inspiration_die(rasgo_bard)
        from .....core.dice import roll_dice
        penalty = roll_dice(die, rng)

        _log_line(ctx, f"{actor.name} usa Unsettling Words: {enemy.name} save -{penalty} "
                       f"(gasta 1 inspiración, {die})")
        return penalty

    # --- Unfailing Inspiration (nivel 6) ---

    def unfailing_inspiration_check(self, actor: Any, roll: int, roll_type: str,
                                     ctx: Any, rng: Any) -> bool:
        """Unfailing Inspiration: si la tirada con inspiración falla, no gasta el uso.

        Se llama DESPUÉS de resolver la tirada con inspiración.
        El motor debe pasar si la tirada tuvo éxito o fallo.

        Args:
            actor: el bardo (dueño de la inspiración)
            roll: valor final del d20+mods (para determinar éxito/fallo)
            roll_type: "attack" | "check" | "save"
            ctx: contexto
            rng: generador aleatorio

        Returns:
            True si se activó (devolvió el uso), False si no.
        """
        if not self.unfailing_inspiration:
            return False

        # Determinar si falló: simplificado - asumimos que roll_type indica el tipo
        # y el motor nos dice si falló. Aquí asumimos que se llama solo en fallo.
        # En implementación real, el motor pasaría un flag 'failed'.

        rasgo_bard = _de(actor, BardFeatures)
        if rasgo_bard is None:
            return False

        # Devolver 1 uso de inspiración
        rasgo_bard.bardic_inspiration_current = min(
            rasgo_bard.bardic_inspiration_max,
            rasgo_bard.bardic_inspiration_current + 1
        )

        _log_line(ctx, f"{actor.name} Unfailing Inspiration: uso devuelto "
                       f"(tirada {roll_type} falló, usos ahora: {rasgo_bard.bardic_inspiration_current})")
        return True

    # --- Universal Speech (nivel 6) ---
    # Dato sin efecto: no hay sistema de idiomas en el modelo

    # --- Infectious Inspiration (nivel 14) ---

    def infectious_inspiration_trigger(self, actor: Any, target: Any,
                                        ctx: Any, rng: Any) -> bool:
        """Infectious Inspiration: cuando criatura usa inspiración con éxito,
        das inspiración a otra criatura (sin gasto, 1/turno).

        Args:
            actor: el bardo (dueño)
            target: criatura que usó la inspiración con éxito
            ctx: contexto
            rng: generador aleatorio

        Returns:
            True si se propagó, False si no.
        """
        if not self.infectious_inspiration:
            return False
        if self._infectious_used_this_turn:
            return False
        if rng is None:
            return False
        if target is actor:
            return False  # no se propaga a sí mismo

        # 50% decide propagar
        if pick(rng, ("no", "si")) == "no":
            return False

        combatants = getattr(ctx, "combatants", None)
        if combatants is None:
            return False

        from ...common import _es_aliado_vivo
        from .....rules.conditions import Condition
        allies = [c for c in combatants
                  if _es_aliado_vivo(actor, c)
                  and c is not actor
                  and c is not target
                  and not c.conditions.has(Condition.INCAPACITATED)]
        if not allies:
            return False

        # Elegir aliado aleatorio
        recipient = pick(rng, allies)

        # Otorgar "inspiración infecciosa" al recipiente
        # En modelo simplificado: log y marca temporal
        if not hasattr(recipient, "infectious_inspiration"):
            recipient.infectious_inspiration = None
        recipient.infectious_inspiration = {
            "source": actor,
            "die": get_bardic_inspiration_die(get_bard_features(actor)),
            "used": False,
        }

        self._infectious_used_this_turn = True

        _log_line(ctx, f"{actor.name} Infectious Inspiration: {recipient.name} "
                       f"recibe inspiración infecciosa (1/turno, sin gasto)")
        return True


def _rasgo(actor: Any) -> EloquenceFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, EloquenceFeatures):
            return trait
    return None


def apply_eloquence(pj, level=None, rng=None) -> EloquenceFeatures:
    """Aplica College of Eloquence al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures
    from ..actions import BardicInspirationAction

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_bard = _de(pj, BardFeatures)
    if rasgo_bard is None:
        raise ValueError("College of Eloquence requiere BardFeatures base.")

    trait = EloquenceFeatures(name="Colegio de la Elocuencia", level=lvl)
    trait.owner = pj
    trait.silver_tongue = lvl >= 3
    trait.unsettling_words = lvl >= 3
    trait.unfailing_inspiration = lvl >= 6
    trait.universal_speech = lvl >= 6
    trait.infectious_inspiration = lvl >= 14

    # --- Silver Tongue: hook en skill checks CHA ---
    # El motor de checks debería consultar silver_tongue_advantage y silver_tongue_reroll
    # Por ahora documentamos los métodos disponibles

    # --- Unsettling Words: hook en enemy saving throw ---
    chain_hook(rasgo_bard, "on_enemy_save", trait.unsettling_words_penalty)

    # --- Unfailing Inspiration: hook en BardicInspirationAction ---
    original_bi_execute = None
    for action in pj.actions:
        if isinstance(action, BardicInspirationAction):
            original_bi_execute = action.execute
            break

    if original_bi_execute is not None:
        def eloquence_bi_execute(actor: Any, target: Any, ctx: Any = None) -> None:
            # Ejecutar inspiración normal
            original_bi_execute(actor, target, ctx)

            # Unfailing Inspiration: si la tirada falla, devolver uso
            # Nota: la implementación completa requiere que el motor informe
            # si la tirada tuvo éxito. Aquí solo documentamos el hook.
            rasgo_eloquence = _de(actor, EloquenceFeatures)
            if (rasgo_eloquence is not None
                    and rasgo_eloquence.unfailing_inspiration
                    and ctx is not None):
                # El motor debería llamar a unfailing_inspiration_check en fallo
                _log_line(ctx, f"  Unfailing Inspiration: hook activo [pendiente motor]")

        action.execute = eloquence_bi_execute

    # --- Infectious Inspiration: hook cuando aliado gasta inspiración con éxito ---
    # Se activaría desde el motor al resolver uso de inspiración
    # Por ahora documentamos el método infectious_inspiration_trigger

    # --- Universal Speech: dato sin efecto ---
    _log_line(None, f"{pj.name} Universal Speech: entiende/habla todos los idiomas [dato sin efecto]")

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


# Import forward reference
from ..features import BardFeatures
from ..actions import BardicInspirationAction

__all__ = ["EloquenceFeatures", "apply_eloquence"]