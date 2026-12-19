"""Subclase Order of Scribes (Orden de los Escribas) - TCE p77 / PHB 2024.

Rasgos por nivel (TCE):
- **Wizardly Quill** (2): Bonus action, crea pluma mágica (tinta gratis, copia 2 min/nivel,
  borra texto 5 ft). Utilidad fuera de combate (Opción A: dato sin efecto).
- **Awakened Spellbook** (2): Foco, cambio tipo daño (mismo nivel, spell en spellbook),
  ritual sin +10 min (1/LR), reemplazo libro (short rest).
- **Manifest Mind** (6): Bonus action, mente espectral 60 ft (tiny, intangible, darkvision 60,
  telepatía, dim light 10 ft). Castea desde su espacio (PB/LR o slot). Movimiento 30 ft.
  Termina >300 ft, dispel, book destroyed, death. Sin posiciones → sin cobertura.
- **Master Scrivener** (10): Long rest crea scroll 1/2 nivel (1 action, nivel+1, solo legible
  por scribe, desaparece al castear/next LR). Costo/tiempo scrolls a la mitad (dato).
- **One with the Word** (14): Adv Int (Arcana) con libro. Reacción al daño con mente activa:
  disuelve mente, previene TODO daño, roll 3d6, pierde spells nivel combinado ≥ roll.
  Si no alcanza → 0 HP. No castear perdidos 1d6 LR. 1/LR.

Diferencias TCE vs PHB 2024:
- PHB 2024 no tiene Order of Scribes (está en TCE/SCAG/FRHoF).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, List, Set

from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.classes import ABJURATION_SCHOOL_SPELLS  # reuso tabla genérica
from ....spells import hechizo_soportado
from ....spells.caster import SpellSlots, PJSpellAction
from ....traits.base import Trait
from ..features import WizardFeatures, _añadir_hechizos_escuela, _encadenar_hook
from ...common import _de, _es_aliado_vivo


@dataclass
class ScribesFeatures(Trait):
    """Rasgos de la subclase Order of Scribes."""

    level: int = 1
    owner: Any = field(default=None, repr=False, compare=False)

    # Wizardly Quill (nivel 2): dato sin efecto (utilidad)
    has_quill: bool = False

    # Awakened Spellbook (nivel 2)
    spellbook_awakened: bool = False
    ritual_fast_used: bool = False  # 1/LR ritual sin +10 min

    # Manifest Mind (nivel 6)
    manifest_mind_active: bool = False
    manifest_mind_uses_max: int = 0
    manifest_mind_uses_current: int = 0
    manifest_mind_position: Any = field(default=None, repr=False)  # posición relativa (no modelada)
    manifest_mind_cast_uses_max: int = 0  # PB veces/día
    manifest_mind_cast_uses_current: int = 0

    # Master Scrivener (nivel 10): dato sin efecto (scroll creation)
    master_scrivener_scroll: Any = field(default=None, repr=False)

    # One with the Word (nivel 14)
    one_with_word_used: bool = False  # 1/LR
    lost_spells: Set[str] = field(default_factory=set)  # índices de spells perdidos temporalmente
    lost_spells_rests_remaining: int = 0  # 1d6 long rests

    def reset(self) -> None:
        """Nuevo combate: recarga Manifest Mind casts (long rest) y limpia flags por turno."""
        self.manifest_mind_cast_uses_current = self.manifest_mind_cast_uses_max
        # One with the Word se recarga en long rest (fuera de combate)
        # Lost spells se recuperan tras 1d6 long rests

    def on_long_rest(self, actor: Any, ctx: Any = None) -> None:
        """Long rest: recarga Manifest Mind, ritual fast, One with the Word, lost spells."""
        if actor is not self.owner:
            return
        self.manifest_mind_uses_current = self.manifest_mind_uses_max
        self.manifest_mind_cast_uses_current = self.manifest_mind_cast_uses_max
        self.ritual_fast_used = False
        self.one_with_word_used = False

        # Recuperar lost spells si rests remaining == 0
        if self.lost_spells_rests_remaining > 0:
            self.lost_spells_rests_remaining -= 1
            if self.lost_spells_rests_remaining == 0:
                self.lost_spells.clear()
                _log_line(ctx, f"{actor.name} One with the Word: spells perdidos recuperados")

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        pass

    # --- Awakened Spellbook (nivel 2) ---

    def awaken_spellbook(self, actor: Any, ctx: Any = None) -> None:
        """Activa Awakened Spellbook (se llama en apply_scribes)."""
        self.spellbook_awakened = True
        _log_line(ctx, f"{actor.name} Awakened Spellbook activado: foco, cambio tipo daño, ritual rápido")

    def can_swap_damage_type(self, spell: Any, slot_level: int, ctx: Any = None) -> bool:
        """True si puede cambiar tipo de daño del spell (mismo nivel en spellbook)."""
        if not self.spellbook_awakened or self.level < 2:
            return False
        if not spell or getattr(spell, "level", 0) != slot_level:
            return False
        # Verificar que hay otro spell en spellbook mismo nivel con damage type distinto
        caster = getattr(self.owner, "spellcasting_pc", None)
        if not caster:
            return False
        spell_damage_type = getattr(spell, "damage_type", None)
        if not spell_damage_type:
            return False
        for s in caster.preparados + caster.trucos:
            if getattr(s, "level", 0) == slot_level and getattr(s, "damage_type", None) and \
               s.damage_type != spell_damage_type:
                return True
        return False

    def get_alternate_damage_types(self, spell: Any, slot_level: int) -> List[str]:
        """Retorna lista de damage types disponibles para swap (mismo nivel en spellbook)."""
        if not self.can_swap_damage_type(spell, slot_level):
            return []
        caster = getattr(self.owner, "spellcasting_pc", None)
        if not caster:
            return []
        spell_damage_type = getattr(spell, "damage_type", None)
        alt_types = []
        for s in caster.preparados + caster.trucos:
            if getattr(s, "level", 0) == slot_level and getattr(s, "damage_type", None) and \
               s.damage_type != spell_damage_type:
                alt_types.append(s.damage_type)
        return list(set(alt_types))

    def can_ritual_fast(self) -> bool:
        """Ritual sin +10 min (1/LR)."""
        return self.spellbook_awakened and self.level >= 2 and not self.ritual_fast_used

    def use_ritual_fast(self) -> bool:
        """Usa beneficio de ritual rápido."""
        if self.can_ritual_fast():
            self.ritual_fast_used = True
            return True
        return False

    # --- Manifest Mind (nivel 6) ---

    def can_manifest_mind(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede manifestar mente (1/LR o gastando slot)."""
        if self.level < 6:
            return False
        if self.manifest_mind_active:
            return False
        if actor is not self.owner:
            return False
        if rng is None:
            return False
        # 1/LR gratis, o gastar slot cualquier nivel
        return True

    def manifest_mind(self, actor: Any, ctx: Any = None, rng: Any = None, expend_slot: bool = False) -> bool:
        """Manifiesta mente espectral."""
        if not self.can_manifest_mind(actor, ctx, rng):
            return False

        if not expend_slot:
            if self.manifest_mind_uses_current <= 0:
                return False
            self.manifest_mind_uses_current -= 1
        else:
            # Gastar slot (se maneja externamente)
            pass

        self.manifest_mind_active = True
        self.manifest_mind_cast_uses_current = self.manifest_mind_cast_uses_max
        # Posición: asumimos "en espacio no ocupado 60 ft" - sin modelo de posiciones
        self.manifest_mind_position = "manifested"
        _log_line(ctx, f"{actor.name} Manifest Mind: mente espectral activa (casts {self.manifest_mind_cast_uses_max}/día)")
        return True

    def dismiss_manifest_mind(self, actor: Any, ctx: Any = None) -> None:
        """Descarta mente espectral (bonus action o forzado)."""
        if not self.manifest_mind_active:
            return
        self.manifest_mind_active = False
        self.manifest_mind_position = None
        _log_line(ctx, f"{actor.name} Manifest Mind: mente disipada")

    def can_cast_from_mind(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """True si puede castear desde espacio de la mente (PB veces/día)."""
        if not self.manifest_mind_active:
            return False
        if actor is not self.owner:
            return False
        if self.manifest_mind_cast_uses_current <= 0:
            return False
        if rng is None:
            return False
        return True

    def use_mind_cast(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Usa un cast desde la mente."""
        if not self.can_cast_from_mind(actor, ctx, rng):
            return False
        self.manifest_mind_cast_uses_current -= 1
        _log_line(ctx, f"{actor.name} Manifest Mind: castea desde mente (quedan {self.manifest_mind_cast_uses_current})")
        return True

    def move_manifest_mind(self, actor: Any, ctx: Any = None, rng: Any = None) -> bool:
        """Mueve mente 30 ft (bonus action). Sin posiciones → siempre OK si activa."""
        if not self.manifest_mind_active or actor is not self.owner or rng is None:
            return False
        _log_line(ctx, f"{actor.name} Manifest Mind: mente se mueve 30 ft")
        return True

    # --- One with the Word (nivel 14) ---

    def can_one_with_word(self, target: Any, ctx: Any = None, rng: Any = None) -> bool:
        """One with the Word: reacción al daño con mente activa."""
        if self.level < 14:
            return False
        if self.one_with_word_used:
            return False
        if target is not self.owner:
            return False
        if not self.manifest_mind_active:
            return False
        # rng es opcional para validación básica
        return True

    def apply_one_with_word(self, target: Any, damage: int, ctx: Any = None, rng: Any = None) -> int:
        """Previene TODO daño, disuelve mente, pierde spells nivel combinado ≥ 3d6."""
        if not self.can_one_with_word(target, ctx, rng):
            return damage

        self.one_with_word_used = True
        self.dismiss_manifest_mind(target, ctx)

        # Roll 3d6
        roll = roll_dice("3d6", rng)
        _log_line(ctx, f"{target.name} One with the Word: previene {damage} daño, roll 3d6={roll}, "
                       f"pierde spells nivel combinado ≥ {roll}")

        # Perder spells del spellbook (preparados + trucos) nivel combinado ≥ roll
        caster = getattr(target, "spellcasting_pc", None)
        if caster:
            # Recopilar spells disponibles (no perdidos ya)
            available = []
            for s in caster.preparados + caster.trucos:
                idx = getattr(s, "index", None)
                lvl = getattr(s, "level", 0)
                if idx and idx not in self.lost_spells and lvl > 0:
                    available.append((idx, lvl, s))

            # Ordenar por nivel descendente para perder los más altos primero
            available.sort(key=lambda x: x[1], reverse=True)

            total_level = 0
            lost = []
            for idx, lvl, s in available:
                if total_level >= roll:
                    break
                lost.append((idx, lvl, s))
                total_level += lvl
                self.lost_spells.add(idx)

            if total_level < roll:
                # No hay spells suficientes → drop to 0 HP
                _log_line(ctx, f"{target.name} One with the Word: insuficientes spells ({total_level}<{roll}), ¡0 HP!")
                target.hp = 0
            else:
                _log_line(ctx, f"{target.name} One with the Word: pierde {len(lost)} spells (nivel total {total_level})")
                # Spells perdidos no disponibles por 1d6 long rests
                self.lost_spells_rests_remaining = roll_dice("1d6", rng)

        return 0  # Previene TODO daño

    def is_spell_lost(self, spell_index: str) -> bool:
        """Verifica si un spell está perdido temporalmente."""
        return spell_index in self.lost_spells

    def modify_incoming_damage(self, target: Any, amount: int, damage_type: Any,
                               source: Any, ctx: Any = None) -> int | None:
        """Hook: One with the Word previene daño."""
        if self.level >= 14 and self.manifest_mind_active and target is self.owner:
            reduced = self.apply_one_with_word(target, amount, ctx, getattr(ctx, "rng", None))
            if reduced != amount:
                return reduced
        return None

    # --- Hooks compartidos ---

    def grant_save_advantage(self, target: Any, save_type: str, ctx: Any = None) -> bool:
        """One with the Word: advantage en Int (Arcana) checks con libro."""
        if self.level >= 14 and self.spellbook_awakened and target is self.owner:
            if save_type == "int":  # Arcana checks usan Int
                return True
        return False


def apply_scribes(pj, level=None, lista=None) -> ScribesFeatures:
    """Aplica la subclase Order of Scribes al PJ."""
    from ....spells import aplicar_lanzamiento
    from . import ScribesFeatures

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(1, min(20, int(lvl))) if lvl is not None else 1

    if lvl < 2:
        return None

    base_trait = None
    for trait in getattr(pj, "traits", None) or []:
        if isinstance(trait, WizardFeatures):
            base_trait = trait
            break

    if base_trait is None:
        raise ValueError("apply_scribes requiere WizardFeatures base")

    domain = ScribesFeatures(name="Order of Scribes", level=lvl)
    domain.owner = pj

    # Wizardly Quill (nivel 2): dato sin efecto
    domain.has_quill = True
    _log_line(None, f"{pj.name} Wizardly Quill: pluma mágica disponible")

    # Awakened Spellbook (nivel 2)
    domain.awaken_spellbook(pj, None)

    # Manifest Mind (nivel 6)
    if lvl >= 6:
        from .....core.shared import proficiency_bonus
        domain.manifest_mind_uses_max = 1  # 1/LR gratis
        domain.manifest_mind_uses_current = 1
        domain.manifest_mind_cast_uses_max = proficiency_bonus(lvl)
        domain.manifest_mind_cast_uses_current = domain.manifest_mind_cast_uses_max

    # Master Scrivener (nivel 10): dato sin efecto
    # One with the Word (nivel 14): se configura en trait

    # Encadenar hooks
    _encadenar_hook(base_trait, domain, "modify_incoming_damage")
    _encadenar_hook(base_trait, domain, "grant_save_advantage")

    pj.traits = list(getattr(pj, "traits", None) or []) + [domain]
    return domain


__all__ = ["ScribesFeatures", "apply_scribes"]