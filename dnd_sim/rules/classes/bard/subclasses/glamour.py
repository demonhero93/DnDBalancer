"""College of Glamour (Colegio del Glamour) - PHB 2024 p65.

Rasgos:
- Nivel 3: Beguiling Magic (Charm Person, Mirror Image siempre preparados.
  Post Enchantment/Illusion spell slot → 1 criatura 60ft Wis save →
  Charmed/Frightened 1min, repeat saves. 1/LR, replenish via Inspiration)
- Nivel 3: Mantle of Inspiration (Bonus Action, gasta 1 inspiración,
  tira dado → hasta CHA mod aliados 60ft: 2×dado temp HP + Reaction move no OA)
- Nivel 6: Mantle of Majesty (Bonus Action 1/LR, Command siempre preparado.
  Cast Command no slot + unearthly appearance 1min (conc). Command as BA.
  Charmed by you → auto-fail save. Replenish: spend level 3+ slot)
- Nivel 14: Unbreakable Majesty (Bonus Action 1/SR/LR.
  Majestic presence 1min. First hit/attacker/turn → Cha save vs spell DC or miss)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes.bard import (
    MANTLE_OF_INSPIRATION_TEMP_HP_MULTIPLIER,
    MANTLE_OF_MAJESTY_DURATION_ROUNDS,
    MANTLE_OF_MAJESTY_REPLENISH_SLOT_LEVEL,
    UNBREAKABLE_MAJESTY_DURATION_ROUNDS,
    spell_save_dc,
)
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick, sample
from .....rules.conditions import Condition
from .....rules.traits.base import Trait
from ...common import _de, _es_aliado_vivo
from ..features import BardFeatures
from ..utils import chain_hook, chain_hook_void, get_bardic_inspiration_die


@dataclass
class GlamourFeatures(Trait):
    """Rasgos del College of Glamour."""

    level: int = 3
    # Beguiling Magic (nivel 3)
    beguiling_magic: bool = False
    beguiling_magic_used: bool = False  # 1/LR
    # Mantle of Inspiration (nivel 3)
    mantle_of_inspiration: bool = False
    # Mantle of Majesty (nivel 6)
    mantle_of_majesty: bool = False
    mantle_of_majesty_used: bool = False  # 1/LR
    mantle_of_majesty_active: bool = False
    mantle_of_majesty_rounds: int = 0
    # Unbreakable Majesty (nivel 14)
    unbreakable_majesty: bool = False
    unbreakable_majesty_used: bool = False  # 1/SR/LR
    unbreakable_majesty_active: bool = False
    unbreakable_majesty_rounds: int = 0
    # Track first hit per attacker per turn for Unbreakable Majesty
    _hits_this_turn: dict[int, int] = field(default_factory=dict, repr=False, compare=False)

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.beguiling_magic_used = False
        self.mantle_of_majesty_used = False
        self.mantle_of_majesty_active = False
        self.mantle_of_majesty_rounds = 0
        self.unbreakable_majesty_used = False
        self.unbreakable_majesty_active = False
        self.unbreakable_majesty_rounds = 0
        self._hits_this_turn.clear()

    def on_short_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga Unbreakable Majesty en descanso corto."""
        if actor is self.owner:
            self.unbreakable_majesty_used = False
            _log_line(ctx, f"{actor.name} recupera Unbreakable Majesty (descanso corto)")

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Recarga usos de larga duración en descanso largo."""
        if actor is not self.owner:
            return
        self.beguiling_magic_used = False
        self.mantle_of_majesty_used = False
        self.unbreakable_majesty_used = False
        _log_line(
            ctx,
            f"{actor.name} recupera Beguiling Magic, Mantle of Majesty, Unbreakable Majesty (descanso largo)",  # noqa: E501
        )

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: decrementa duraciones y limpia contadores."""
        # Mantle of Majesty
        if self.mantle_of_majesty_active and self.mantle_of_majesty_rounds > 0:
            self.mantle_of_majesty_rounds -= 1
            if self.mantle_of_majesty_rounds <= 0:
                self.mantle_of_majesty_active = False
                _log_line(ctx, f"{actor.name} Mantle of Majesty termina")

        # Unbreakable Majesty
        if self.unbreakable_majesty_active and self.unbreakable_majesty_rounds > 0:
            self.unbreakable_majesty_rounds -= 1
            if self.unbreakable_majesty_rounds <= 0:
                self.unbreakable_majesty_active = False
                _log_line(ctx, f"{actor.name} Unbreakable Majesty termina")

        # Limpiar contadores de golpes por turno
        self._hits_this_turn.clear()

    # --- Beguiling Magic (nivel 3) ---

    def can_beguiling_magic(self, rasgo_bard: BardFeatures) -> bool:
        """¿Puede activar Beguiling Magic? (1/LR, gasta inspiración para recargar)."""
        return self.beguiling_magic and not self.beguiling_magic_used and rasgo_bard is not None

    def trigger_beguiling_magic(
        self, actor: Any, spell_school: str, spell_slot_used: bool, ctx: Any, rng: Any
    ) -> bool:
        """Trigger post-casting Enchantment/Illusion spell with slot.

        Args:
            actor: el bardo
            spell_school: escuela del hechizo ("enchantment", "illusion", etc.)
            spell_slot_used: True si se gastó un spell slot
            ctx: contexto
            rng: generador aleatorio

        Returns:
            True si se activó el efecto.
        """
        if not self.can_beguiling_magic(_de(actor, BardFeatures)):
            return False
        if not spell_slot_used:
            return False
        if spell_school.lower() not in ("enchantment", "illusion"):
            return False
        if rng is None:
            return False

        # 50% decide usarlo (política RECKLESS_USE_PROBABILITY = 0.5)
        if pick(rng, ("no", "si")) == "no":
            return False

        self.beguiling_magic_used = True

        # Buscar objetivo único 60ft
        combatants = getattr(ctx, "combatants", None)
        if combatants is None:
            return False

        targets = [
            c
            for c in combatants
            if _es_aliado_vivo(actor, c) is False  # enemigos
            and c is not actor
            and not c.has_condition(Condition.INCAPACITATED)
            and not c.has_condition(Condition.UNCONSCIOUS)
        ]
        if not targets:
            return False

        target = pick(rng, targets)

        # Wis save vs spell DC
        _de(actor, BardFeatures)
        dc = spell_save_dc(actor.level, actor.abilities.mod("cha") if actor.abilities else 0)

        # Roll save
        wis_mod = target.abilities.mod("wis") if target.abilities else 0
        save_roll = roll_dice("1d20", rng) + wis_mod
        success = save_roll >= dc

        # Bard chooses Charmed or Frightened
        condition = (
            Condition.CHARMED
            if pick(rng, ("charmed", "frightened")) == "charmed"
            else Condition.FRIGHTENED
        )

        if not success:
            target.add_condition(condition)
            # Duration: 1 minute = 10 rounds, repeat save each turn
            # Track on target
            if not hasattr(target, "beguiling_magic_effect"):
                target.beguiling_magic_effect = {}
            target.beguiling_magic_effect = {
                "source": actor,
                "condition": condition,
                "dc": dc,
                "rounds": 10,
            }
            _log_line(
                ctx,
                f"{actor.name} Beguiling Magic: {target.name} falla Wis save ({save_roll} vs DC {dc}) → "  # noqa: E501
                f"{condition.name} 1min (repite save cada turno)",
            )
        else:
            _log_line(
                ctx,
                f"{actor.name} Beguiling Magic: {target.name} supera Wis save ({save_roll} vs DC {dc})",  # noqa: E501
            )

        return True

    def replenish_beguiling_magic(self, actor: Any, ctx: Any = None) -> bool:
        """Recarga Beguiling Magic gastando 1 inspiración (no action)."""
        rasgo_bard = _de(actor, BardFeatures)
        if rasgo_bard is None or rasgo_bard.bardic_inspiration_current <= 0:
            return False
        if not self.beguiling_magic_used:
            return False  # No need to replenish

        rasgo_bard.bardic_inspiration_current -= 1
        self.beguiling_magic_used = False
        _log_line(ctx, f"{actor.name} recarga Beguiling Magic gastando 1 inspiración")
        return True

    # --- Mantle of Inspiration (nivel 3) ---

    def can_mantle_of_inspiration(self, rasgo_bard: BardFeatures) -> bool:
        """¿Puede usar Mantle of Inspiration? (nivel 3+, 1 inspiración)."""
        return (
            self.mantle_of_inspiration
            and rasgo_bard is not None
            and rasgo_bard.bardic_inspiration_current > 0
        )

    def execute_mantle_of_inspiration(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Ejecuta Mantle of Inspiration: Bonus Action, gasta 1 inspiración.

        Returns:
            True si se ejecutó.
        """
        rasgo_bard = _de(actor, BardFeatures)
        if not self.can_mantle_of_inspiration(rasgo_bard):
            return False
        if rng is None:
            return False

        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return False

        # Gastar 1 inspiración
        rasgo_bard.bardic_inspiration_current -= 1

        # Tirar dado de inspiración
        die = get_bardic_inspiration_die(rasgo_bard)
        inspiration_roll = roll_dice(die, rng)

        # Temp HP = 2 × roll
        temp_hp = inspiration_roll * MANTLE_OF_INSPIRATION_TEMP_HP_MULTIPLIER

        # Objetivos: hasta CHA mod aliados 60ft (mín 1)
        cha_mod = actor.abilities.mod("cha") if actor.abilities else 0
        max_targets = max(1, cha_mod)

        combatants = getattr(ctx, "combatants", None)
        if combatants is None:
            return False

        allies = [c for c in combatants if _es_aliado_vivo(actor, c) and c is not actor]
        if not allies:
            _log_line(ctx, f"{actor.name} Mantle of Inspiration: no hay aliados en rango")
            return False

        # Seleccionar hasta max_targets aliados (aleatorios)
        selected = allies if len(allies) <= max_targets else sample(rng, allies, max_targets)

        for ally in selected:
            # Aplicar temp HP
            if ally.current_hp > 0:  # Solo vivos
                ally.temp_hp = max(getattr(ally, "temp_hp", 0), temp_hp)
                _log_line(
                    ctx, f"  {ally.name} gana {temp_hp} PG temporales (Mantle of Inspiration)"
                )

                # Reaction: move up to speed without OA
                # En modelo sin posiciones: log only
                speed = getattr(ally, "speed", 30)
                _log_line(
                    ctx, f"  {ally.name} puede usar su reacción para moverse hasta {speed}ft sin OA"
                )

        _log_line(
            ctx,
            f"{actor.name} usa Mantle of Inspiration: {len(selected)} aliados, "
            f"{temp_hp} PG temp cada uno (dado {inspiration_roll}×2), "
            f"reacción para moverse sin OA",
        )
        return True

    # --- Mantle of Majesty (nivel 6) ---

    def can_mantle_of_majesty(self, rasgo_bard: BardFeatures) -> bool:
        """¿Puede activar Mantle of Majesty? (1/LR, o gasta slot nivel 3+)."""
        if not self.mantle_of_majesty:
            return False
        if self.mantle_of_majesty_active:
            return False  # Ya activo
        if not self.mantle_of_majesty_used:
            return True  # Primera vez gratis (1/LR)
        # Ya usado: necesita gastar slot nivel 3+
        return (
            rasgo_bard is not None
            and rasgo_bard.spell_slots is not None
            and any(
                slot_level >= MANTLE_OF_MAJESTY_REPLENISH_SLOT_LEVEL and slots > 0
                for slot_level, slots in rasgo_bard.spell_slots.items()
            )
        )

    def execute_mantle_of_majesty(
        self, actor: Any, ctx: Any, rng: Any, spend_slot: bool = False
    ) -> bool:
        """Activa Mantle of Majesty.

        Args:
            spend_slot: True para gastar slot nivel 3+ en lugar de uso 1/LR.
        """
        rasgo_bard = _de(actor, BardFeatures)
        if not self.can_mantle_of_majesty(rasgo_bard):
            return False
        if rng is None:
            return False

        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return False

        if not self.mantle_of_majesty_used:
            self.mantle_of_majesty_used = True
        elif spend_slot:
            # Gastar slot nivel 3+
            if rasgo_bard.spell_slots is None:
                return False
            for slot_level in range(MANTLE_OF_MAJESTY_REPLENISH_SLOT_LEVEL, 10):
                if rasgo_bard.spell_slots.get(slot_level, 0) > 0:
                    rasgo_bard.spell_slots[slot_level] -= 1
                    _log_line(
                        ctx,
                        f"{actor.name} gasta slot nivel {slot_level} para recargar Mantle of Majesty",  # noqa: E501
                    )
                    break
            else:
                return False
        else:
            return False

        # Activar: 1 minuto (10 rondas), concentración
        self.mantle_of_majesty_active = True
        self.mantle_of_majesty_rounds = MANTLE_OF_MAJESTY_DURATION_ROUNDS

        _log_line(
            ctx,
            f"{actor.name} activa Mantle of Majesty: apariencia ultraterrena 1min (conc), "
            f"Command como acción bonus sin slot. "
            f"Criaturas encantadas por ti fallan save automáticamente vs Command.",
        )
        return True

    def end_mantle_of_majesty(self, actor: Any, ctx: Any = None) -> None:
        """Termina Mantle of Majesty prematuramente (pérdida de concentración)."""
        if self.mantle_of_majesty_active:
            self.mantle_of_majesty_active = False
            self.mantle_of_majesty_rounds = 0
            _log_line(ctx, f"{actor.name} Mantle of Majesty termina (concentración rota)")

    def can_cast_command_bonus(self) -> bool:
        """¿Puede castear Command como bonus action bajo Mantle of Majesty?"""
        return self.mantle_of_majesty_active

    # --- Unbreakable Majesty (nivel 14) ---

    def can_unbreakable_majesty(self) -> bool:
        """¿Puede activar Unbreakable Majesty? (1/SR/LR, no activo)."""
        return (
            self.unbreakable_majesty
            and not self.unbreakable_majesty_active
            and not self.unbreakable_majesty_used
        )

    def execute_unbreakable_majesty(self, actor: Any, ctx: Any, rng: Any) -> bool:
        """Activa Unbreakable Majesty: Bonus Action, 1/SR/LR."""
        if not self.can_unbreakable_majesty():
            return False
        if rng is None:
            return False

        # 50% decide usarlo
        if pick(rng, ("no", "si")) == "no":
            return False

        self.unbreakable_majesty_used = True
        self.unbreakable_majesty_active = True
        self.unbreakable_majesty_rounds = UNBREAKABLE_MAJESTY_DURATION_ROUNDS

        _log_line(
            ctx,
            f"{actor.name} activa Unbreakable Majesty: presencia majestuosa 1min. "
            f"Primer golpe/atacante/turno → save CHA vs CD conjuro o falla.",
        )
        return True

    def on_damage_taken(self, actor: Any, attacker: Any, ctx: Any, rng: Any) -> bool:
        """Unbreakable Majesty: primer golpe por atacante por turno → save CHA o falla.

        Returns:
            True si el ataque falló por Unbreakable Majesty.
        """
        if not self.unbreakable_majesty_active:
            return False
        if actor.conditions.has(Condition.INCAPACITATED):
            self.unbreakable_majesty_active = False
            _log_line(ctx, f"{actor.name} Unbreakable Majesty termina (incapacitado)")
            return False

        attacker_id = id(attacker)
        hits = self._hits_this_turn.get(attacker_id, 0)

        if hits == 0:
            # Primer golpe de este atacante este turno
            self._hits_this_turn[attacker_id] = 1

            # Save CHA vs spell DC
            dc = spell_save_dc(actor.level, actor.abilities.mod("cha") if actor.abilities else 0)
            cha_mod = attacker.abilities.mod("cha") if attacker.abilities else 0
            save_roll = roll_dice("1d20", rng) + cha_mod
            success = save_roll >= dc

            if not success:
                _log_line(
                    ctx,
                    f"{attacker.name} golpea a {actor.name} (Unbreakable Majesty): "
                    f"save CHA {save_roll} vs DC {dc} → FALLA, ataque falla",
                )
                return True  # Attack misses
            else:
                _log_line(
                    ctx,
                    f"{attacker.name} golpea a {actor.name} (Unbreakable Majesty): "
                    f"save CHA {save_roll} vs DC {dc} → éxito, ataque normal",
                )
        else:
            self._hits_this_turn[attacker_id] = hits + 1

        return False


def _rasgo(actor: Any) -> GlamourFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, GlamourFeatures):
            return trait
    return None


def apply_glamour(pj, level=None, rng=None) -> GlamourFeatures:
    """Aplica College of Glamour al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_bard = _de(pj, BardFeatures)
    if rasgo_bard is None:
        raise ValueError("College of Glamour requiere BardFeatures base.")

    trait = GlamourFeatures(name="Colegio del Glamour", level=lvl)
    trait.owner = pj
    trait.beguiling_magic = lvl >= 3
    trait.mantle_of_inspiration = lvl >= 3
    trait.mantle_of_majesty = lvl >= 6
    trait.unbreakable_majesty = lvl >= 14

    # --- Beguiling Magic: hook en spell cast ---
    chain_hook(
        rasgo_bard,
        "on_spell_cast",
        lambda actor, spell, spell_school, spell_slot_used, ctx, rng: trait.trigger_beguiling_magic(
            actor, spell_school, spell_slot_used, ctx, rng
        ),
    )

    # Mantle of Inspiration: hook en bonus action (nueva acción se añade abajo)
    # Mantle of Majesty: hook en bonus action + Command casting
    # Unbreakable Majesty: hook en bonus action + on_damage_taken

    # Añadir acciones
    from .actions import MantleOfInspirationAction, MantleOfMajestyAction, UnbreakableMajestyAction

    if lvl >= 3:
        pj.actions = list(pj.actions) + [MantleOfInspirationAction()]
    if lvl >= 6:
        pj.actions = list(pj.actions) + [MantleOfMajestyAction()]
    if lvl >= 14:
        pj.actions = list(pj.actions) + [UnbreakableMajestyAction()]

    # Hook para Unbreakable Majesty en on_damage_taken
    chain_hook(rasgo_bard, "on_damage_taken", trait.on_damage_taken)

    # Hook para Mantle of Majesty: Concentration check
    chain_hook_void(
        rasgo_bard,
        "on_concentration_lost",
        lambda actor, ctx: trait.end_mantle_of_majesty(actor, ctx),
    )

    # Hook para Command auto-fail save en Mantle of Majesty
    # Se necesita modificar el spell casting de Command
    chain_hook(
        rasgo_bard,
        "on_spell_resolve",
        lambda actor, spell, target, ctx, rng: _glamour_command_autofail(
            trait, actor, spell, target, ctx, rng
        ),
    )

    # Spell preparation: always prepared spells
    # Charm Person, Mirror Image (level 3), Command (level 6)
    # Estos se añaden a la lista de prepared spells sin contar contra el límite

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _glamour_command_autofail(
    trait: GlamourFeatures, actor: Any, spell: Any, target: Any, ctx: Any, rng: Any
) -> bool:
    """Hook: si casteo Command bajo Mantle of Majesty y objetivo está encantado por el bardo → auto-fail save."""  # noqa: E501
    if not trait.mantle_of_majesty_active:
        return False
    if spell is None or getattr(spell, "name", "").lower() != "command":
        return False
    # Check if target is Charmed by this bard
    if target.has_condition(Condition.CHARMED):
        # Check source of charm (simplificado: asumimos que si está charmed y el bardo tiene Mantle of Majesty activo, es por él)  # noqa: E501
        _log_line(
            ctx,
            f"{actor.name} Mantle of Majesty: {target.name} está encantado → save automático fallido vs Command",  # noqa: E501
        )
        # Marcar para que el spell casting sepa que falló
        if not hasattr(target, "_glamour_autofail_command"):
            target._glamour_autofail_command = set()
        target._glamour_autofail_command.add(actor)
    return False


__all__ = ["GlamourFeatures", "apply_glamour"]
