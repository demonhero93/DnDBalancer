"""College of Spirits (Colegio de los Espíritus) - TCE 2020.

Rasgos:
- Nivel 3: Guiding Whispers (guidance cantrip gratis, 60ft),
           Spiritual Focus (foco espiritual, objeto),
           Tales from Beyond (bonus action, gasta inspiración, pick 1/12)
- Nivel 6: Spiritual Focus mejora: +d6 heal/damage hechizos bardo,
           Tales from Beyond tira 2 veces y elige
- Nivel 14: Mystical Connection (1/short rest Tales sin gastar inspiración)
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, Callable, Optional, TYPE_CHECKING

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....traits.base import Trait
from ....conditions import Condition
from ...common import _de
from .....core.dice import roll_dice
from ....saves import saving_throw
from .....core.classes.bard import (
    TALES_FROM_BEYOND_TABLE,
    spiritual_focus_bonus_die,
    MYSTICAL_CONNECTION_USES_PER_SHORT_REST,
    bardic_inspiration_die,
)
from ..utils import get_bardic_inspiration_die, chain_hook, chain_hook_void
from ..features import BardFeatures


@dataclass
class SpiritsFeatures(Trait):
    """Rasgos del College of Spirits."""

    level: int = 3
    # Tales from Beyond: contador de usos en descanso corto para Mystical Connection
    mystical_connection_used: int = 0
    # Spiritual Focus: objeto usado como foco (dato, sin efecto mecánico extra)
    spiritual_focus_item: str = ""
    # Guiding Whispers: guidance cantrip ya añadido en apply_spirits
    guiding_whispers: bool = True

    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        pass

    def reset_short_rest(self) -> None:
        """Resetea contadores de descanso corto."""
        self.mystical_connection_used = 0

    def reset_long_rest(self) -> None:
        """Resetea contadores de descanso largo."""
        self.mystical_connection_used = 0

    # --- Guiding Whispers (nivel 3) ---
    # Se resuelve en apply_spirits añadiendo guidance a cantrips known

    # --- Spiritual Focus (nivel 3/6) ---
    def get_spiritual_focus_bonus_die(self) -> str:
        """Devuelve el dado de bonus de Spiritual Focus (nivel 6+)."""
        return spiritual_focus_bonus_die(self.level)

    def apply_spiritual_focus_bonus(self, base_roll: int, rng: Any, ctx: Any,
                                      is_healing: bool, is_damage: bool,
                                      spell_list: str) -> int:
        """Aplica bonus de Spiritual Focus a tirada de heal/damage de hechizo de bardo.

        Args:
            base_roll: valor base de la tirada (ya resuelto)
            rng: generador aleatorio
            ctx: contexto
            is_healing: True si es curación
            is_damage: True si es daño
            spell_list: lista del hechizo ("bard", "cleric", etc.)

        Returns:
            Nuevo valor con bonus aplicado, o base_roll si no aplica.
        """
        if self.level < 6:
            return base_roll
        if spell_list != "bard":
            return base_roll
        if not (is_healing or is_damage):
            return base_roll

        bonus_die = self.get_spiritual_focus_bonus_die()
        if bonus_die == "0d6":
            return base_roll

        bonus = roll_dice(bonus_die, rng)
        nuevo = base_roll + bonus
        _log_line(ctx, f"{self.owner.name} Spiritual Focus: {base_roll} -> {nuevo} (+{bonus} {bonus_die})")
        return nuevo

    # --- Tales from Beyond (nivel 3) ---
    def tales_from_beyond(self, actor: Any, ctx: Any, rng: Any,
                          spend_inspiration: bool = True) -> Optional[dict]:
        """Ejecuta Tales from Beyond.

        Args:
            actor: el bardo (dueño)
            ctx: contexto de combate
            rng: generador aleatorio
            spend_inspiration: si True, gasta 1 uso de inspiración (False para Mystical Connection)

        Returns:
            Dict con {name, type, description, effect_fn} o None si no se puede usar.
        """
        from ..features import BardFeatures
        rasgo_base = _de(self.owner, BardFeatures)
        if rasgo_base is None:
            return None

        # Verificar inspiración (excepto Mystical Connection)
        if spend_inspiration and rasgo_base.bardic_inspiration_current <= 0:
            return None

        # Verificar nivel
        if self.level < 3:
            return None

        # Pick 1/12
        idx = rng.randint(0, 11)
        name, tale_type, description = TALES_FROM_BEYOND_TABLE[idx]

        # Gastar inspiración si corresponde
        if spend_inspiration:
            rasgo_base.bardic_inspiration_current -= 1

        _log_line(ctx, f"{self.owner.name} Tales from Beyond: {name} ({tale_type})")

        # Construir función de efecto según tipo
        effect_fn = self._build_tale_effect(idx, tale_type, actor, ctx, rng)

        return {
            "name": name,
            "type": tale_type,
            "description": description,
            "effect_fn": effect_fn,
            "index": idx,
        }

    def _build_tale_effect(self, idx: int, tale_type: str, actor: Any,
                           ctx: Any, rng: Any) -> Callable[[], None]:
        """Construye la función de efecto para cada tale."""
        from ..features import BardFeatures
        rasgo_base = _de(self.owner, BardFeatures)
        pb = rasgo_base._proficiency_bonus(rasgo_base.level) if rasgo_base else 2
        # Spellcasting mod from owner's CHA
        spell_mod = actor.abilities.mod("cha") if hasattr(actor, "abilities") else 0
        die = get_bardic_inspiration_die(rasgo_base)
        die_value = roll_dice(die, rng)

        # Helper para encontrar aliados/enemigos en rango
        def allies_in_range(center, radius_ft: int):
            res = []
            for t in getattr(ctx, "combatants", []):
                if t is actor:
                    continue
                if getattr(t, "team", None) == getattr(actor, "team", None):
                    # Simplificación: asumimos que están en rango si no hay grid
                    res.append(t)
            return res

        def enemies_in_range(center, radius_ft: int):
            res = []
            for t in getattr(ctx, "combatants", []):
                if t is actor:
                    continue
                if getattr(t, "team", None) != getattr(actor, "team", None):
                    res.append(t)
            return res

        # Efectos por índice (0-11)
        if idx == 0:  # Beast: 1 criatura 30ft: 1d6 necrotic + push 10ft (Str save)
            def effect():
                targets = enemies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                dmg = roll_dice("1d6", rng)
                # Str save
                from ....core.dice import roll_d20
                save_roll = roll_d20(rng)
                str_save = getattr(target, "saves", {}).get("str", 0)
                dc = 8 + spell_mod + pb
                if save_roll + str_save < dc:
                    _log_line(ctx, f"{target.name} falla Str save vs Beast: push 10ft (dato)")
                target.hp = max(0, target.hp - dmg)
                _log_line(ctx, f"Beast: {target.name} -{dmg} necrotic")
            return effect

        elif idx == 1:  # Traveler: aliado 30ft +10ft speed, no OA 1 ronda
            def effect():
                targets = allies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                # Dato: speed bonus y no OA
                _log_line(ctx, f"Traveler: {target.name} +10ft speed, no OA 1 ronda (dato)")
            return effect

        elif idx == 2:  # Beggar: 1 criatura 30ft heal 1d6, si full -> temp HP
            def effect():
                targets = allies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                heal = roll_dice("1d6", rng)
                if target.hp >= target.hp_max:
                    target.temp_hp = max(getattr(target, "temp_hp", 0), heal)
                    _log_line(ctx, f"Beggar: {target.name} full HP -> {heal} temp HP")
                else:
                    target.hp = min(target.hp_max, target.hp + heal)
                    _log_line(ctx, f"Beggar: {target.name} +{heal} HP")
            return effect

        elif idx == 3:  # Dragon: cono 15ft 1d6 fire, Dex save mitad
            def effect():
                targets = enemies_in_range(actor, 15)
                if not targets:
                    return
                dmg = roll_dice("1d6", rng)
                for target in targets:
                    from ....core.dice import roll_d20
                    save_roll = roll_d20(rng)
                    dex_save = getattr(target, "saves", {}).get("dex", 0)
                    dc = 8 + spell_mod + pb
                    if save_roll + dex_save >= dc:
                        dmg_taken = dmg // 2
                    else:
                        dmg_taken = dmg
                    target.hp = max(0, target.hp - dmg_taken)
                    _log_line(ctx, f"Dragon: {target.name} -{dmg_taken} fire (Dex save)")
            return effect

        elif idx == 4:  # Fiend: 1 criatura 30ft 1d6 fire, adv next attack vs it
            def effect():
                targets = enemies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                dmg = roll_dice("1d6", rng)
                target.hp = max(0, target.hp - dmg)
                # Dato: adv next attack vs target
                _log_line(ctx, f"Fiend: {target.name} -{dmg} fire, adv next attack vs it 1 ronda (dato)")
            return effect

        elif idx == 5:  # Queen: aliado 30ft +2 AC 1 ronda
            def effect():
                targets = allies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                # Dato: +2 AC
                _log_line(ctx, f"Queen: {target.name} +2 AC 1 ronda (dato)")
            return effect

        elif idx == 6:  # Ghost: 1 criatura 30ft 1d6 necrotic, desadv next save
            def effect():
                targets = enemies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                dmg = roll_dice("1d6", rng)
                target.hp = max(0, target.hp - dmg)
                # Dato: desadv next save
                _log_line(ctx, f"Ghost: {target.name} -{dmg} necrotic, desadv next save 1 ronda (dato)")
            return effect

        elif idx == 7:  # Hero: aliado 30ft adv next attack/ability check
            def effect():
                targets = allies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                # Dato: adv next attack/check
                _log_line(ctx, f"Hero: {target.name} adv next attack/ability check 1 ronda (dato)")
            return effect

        elif idx == 8:  # Mage: recupera 1 slot nivel <= ceil(PB/2)
            def effect():
                max_level = (pb + 1) // 2
                # Dato: recupera slot
                _log_line(ctx, f"Mage: recupera 1 slot nivel <= {max_level} (dato)")
            return effect

        elif idx == 9:  # Mind: 1 criatura 30ft 1d6 psychic, desadv next attack
            def effect():
                targets = enemies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                dmg = roll_dice("1d6", rng)
                target.hp = max(0, target.hp - dmg)
                # Dato: desadv next attack
                _log_line(ctx, f"Mind: {target.name} -{dmg} psychic, desadv next attack 1 ronda (dato)")
            return effect

        elif idx == 10:  # Monster: 1 criatura 30ft 1d6 force, Wis save o frightened
            def effect():
                targets = enemies_in_range(actor, 30)
                if not targets:
                    return
                target = pick(rng, targets)
                dmg = roll_dice("1d6", rng)
                target.hp = max(0, target.hp - dmg)
                from ....core.dice import roll_d20
                save_roll = roll_d20(rng)
                wis_save = getattr(target, "saves", {}).get("wis", 0)
                dc = 8 + spell_mod + pb
                if save_roll + wis_save < dc:
                    _log_line(ctx, f"Monster: {target.name} -{dmg} force, frightened 1 ronda")
                else:
                    _log_line(ctx, f"Monster: {target.name} -{dmg} force, save éxito")
            return effect

        else:  # idx == 11: Star: hasta 3 criaturas 30ft 1d6 HP cada una
            def effect():
                targets = allies_in_range(actor, 30)
                if not targets:
                    return
                # Pick hasta 3
                chosen = targets[:3] if len(targets) <= 3 else random.sample(targets, 3)
                for target in chosen:
                    heal = roll_dice("1d6", rng)
                    target.hp = min(target.hp_max, target.hp + heal)
                    _log_line(ctx, f"Star: {target.name} +{heal} HP")
            return effect

    # --- Tales from Beyond: roll twice and choose (nivel 6+) ---
    def tales_from_beyond_twice(self, actor: Any, ctx: Any, rng: Any,
                                  spend_inspiration: bool = True) -> Optional[dict]:
        """Tales from Beyond tirando 2 veces y eligiendo (nivel 6+ Spiritual Focus).

        Args:
            actor: el bardo
            ctx: contexto
            rng: generador
            spend_inspiration: si gasta inspiración

        Returns:
            Dict con el tale elegido.
        """
        if self.level < 6:
            return self.tales_from_beyond(actor, ctx, rng, spend_inspiration)

        # Primera tirada
        idx1 = rng.randint(0, 11)
        name1, type1, desc1 = TALES_FROM_BEYOND_TABLE[idx1]

        # Segunda tirada
        idx2 = rng.randint(0, 11)
        name2, type2, desc2 = TALES_FROM_BEYOND_TABLE[idx2]

        # Elegir aleatoriamente entre las dos (50/50)
        if pick(rng, ("first", "second")) == "first":
            chosen_idx = idx1
        else:
            chosen_idx = idx2

        # Ejecutar el elegido
        name, tale_type, description = TALES_FROM_BEYOND_TABLE[chosen_idx]

        from ..features import BardFeatures
        rasgo_base = _de(self.owner, BardFeatures)
        if spend_inspiration and rasgo_base and rasgo_base.bardic_inspiration_current > 0:
            rasgo_base.bardic_inspiration_current -= 1

        _log_line(ctx, f"{self.owner.name} Tales from Beyond (roll twice): {name} ({tale_type})")

        effect_fn = self._build_tale_effect(chosen_idx, tale_type, actor, ctx, rng)

        return {
            "name": name,
            "type": tale_type,
            "description": description,
            "effect_fn": effect_fn,
            "index": chosen_idx,
        }

    # --- Mystical Connection (nivel 14) ---
    def can_use_mystical_connection(self) -> bool:
        """True si puede usar Mystical Connection (nivel 14, 1/short rest)."""
        return self.level >= 14 and self.mystical_connection_used < MYSTICAL_CONNECTION_USES_PER_SHORT_REST

    def use_mystical_connection(self) -> None:
        """Marca uso de Mystical Connection."""
        self.mystical_connection_used += 1


def _rasgo(actor: Any) -> SpiritsFeatures | None:
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, SpiritsFeatures):
            return trait
    return None


def apply_spirits(pj, level=None, rng=None, spiritual_focus_item: str = "") -> SpiritsFeatures:
    """Aplica College of Spirits al PJ (requiere nivel >= 3)."""
    from ..features import BardFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(3, min(20, int(lvl))) if lvl is not None else 3

    rasgo_base = _de(pj, BardFeatures)
    if rasgo_base is None:
        raise ValueError("College of Spirits requiere BardFeatures base.")

    trait = SpiritsFeatures(name="Colegio de los Espíritus", level=lvl)
    trait.owner = pj
    trait.spiritual_focus_item = spiritual_focus_item or "objeto espiritual"

    # Guiding Whispers: añadir guidance cantrip (no cuenta contra límite)
    # Se marca en cantrips_known extra
    if not hasattr(pj, "extra_cantrips"):
        pj.extra_cantrips = set()
    pj.extra_cantrips.add("guidance")
    trait.guiding_whispers = True

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]

    # Encadenar hooks en BardFeatures base para Spiritual Focus bonus
    chain_hook(rasgo_base, "apply_spell_damage",
               lambda roll, ctx, rng, is_healing=False, spell_list="bard":
               trait.apply_spiritual_focus_bonus(roll, rng, ctx, is_healing, not is_healing, spell_list))

    # Encadenar para Tales from Beyond en BardFeatures (para que AI pueda usarlo)
    chain_hook(rasgo_base, "tales_from_beyond",
               lambda actor, ctx, rng, spend_inspiration=True:
               (trait.tales_from_beyond_twice(actor, ctx, rng, spend_inspiration) if trait.level >= 6
                else trait.tales_from_beyond(actor, ctx, rng, spend_inspiration)))

    # Encadenar Mystical Connection
    chain_hook(rasgo_base, "use_mystical_connection",
               lambda actor, ctx, rng:
               (trait.use_mystical_connection() or trait.tales_from_beyond(actor, ctx, rng, spend_inspiration=False))
               if trait.can_use_mystical_connection() else None)

    # Encadenar reset_short_rest / reset_long_rest
    chain_hook_void(rasgo_base, "reset_short_rest", trait.reset_short_rest)
    chain_hook_void(rasgo_base, "reset_long_rest", trait.reset_long_rest)

    return trait


__all__ = ["SpiritsFeatures", "apply_spirits"]