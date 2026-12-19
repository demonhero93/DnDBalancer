"""Circle of the Land (Circulo de la Tierra) - PHB 2024.

Terrenos implementados: Arid, Polar, Temperate, Tropical.

Features por nivel:
- 3: Circle Spells (siempre preparados), Cantrip (1 extra)
- 6: Natural Recovery (recuperar slots en descanso corto)
- 10: Land's Stride (ignora terreno difícil no mágico, ventaja vs plantas)
- 14: Nature's Ward (inmunidad veneno/enfermedad, ventaja vs charm/frighten)
- 14: Nature's Sanctuary (action: sanctuary effect, Wis save)
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from dnd_sim.core.classes import (
    ARID_LAND_SPELLS,
    POLAR_LAND_SPELLS,
    TEMPERATE_LAND_SPELLS,
    TROPICAL_LAND_SPELLS,
)
from dnd_sim.core.dice import roll_dice
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.core.randomness import pick
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.rules.spells.caster import PJSpellAction
from dnd_sim.rules.classes.common import _encadenar_hook
from ..features import DruidFeatures


@dataclass
class LandFeatures(DruidFeatures):
    """Rasgos del Circle of the Land."""

    # Terreno elegido (fijo en build): "arid", "polar", "temperate", "tropical"
    land_type: str = "temperate"

    # Natural Recovery (nivel 6): slots recuperados en descanso corto
    natural_recovery_used: bool = False

    # Land's Stride (nivel 10): ignora terreno difícil no mágico
    lands_stride: bool = False

    # Nature's Ward (nivel 14): inmunidad poison/disease, ventaja vs charm/frighten
    natures_ward: bool = False

    # Nature's Sanctuary (nivel 14): acción Mágica, sanctuary effect
    natures_sanctuary_used: bool = False


def _get_land_spells(land_type: str) -> dict[int, list[str]]:
    """Devuelve la tabla de Circle Spells para el terreno."""
    return {
        "arid": ARID_LAND_SPELLS,
        "polar": POLAR_LAND_SPELLS,
        "temperate": TEMPERATE_LAND_SPELLS,
        "tropical": TROPICAL_LAND_SPELLS,
    }[land_type]


def _añadir_circle_spells(pj: Any, caster: Any, nivel: int, land_type: str, lista=None) -> None:
    """Añade Circle Spells a preparados (si están en pool legal y soportados)."""
    domain_spells = _get_land_spells(land_type)

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in domain_spells.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Usar lista pasada o cargar de la API
    if lista is None:
        from dnd_sim.data.class_spells import load_class_spell_list
        lista = load_class_spell_list("druid", nivel_lanzador=nivel)

    for spell in lista:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and hechizo_soportado(spell):
            ya_preparado = any(getattr(s, "index", None) == idx for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)
                pj_action = PJSpellAction(spell=spell, caster=caster)
                ya_accion = any(getattr(a, "spell", None) is spell for a in pj.actions)
                if not ya_accion:
                    pj.actions.append(pj_action)


def apply_land(pj, level: int | None = None, rng=None, land_type: str = "temperate", lista=None) -> LandFeatures:
    """Aplica Circle of the Land al PJ (requiere nivel >= 3).

    Parámetros ordenados como el resto de subclases: pj, level, rng, kwargs específicos.
    """
    from dnd_sim.rules.spells import aplicar_lanzamiento
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "land")

    trait.circle = "land"
    domain = LandFeatures(name="Circle of the Land", level=trait.level)
    domain.owner = pj
    domain.land_type = land_type

    # Circle Spells (nivel 3+): siempre preparados, no cuentan contra límite
    if trait.level >= 3:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            _añadir_circle_spells(pj, caster, trait.level, land_type, lista)

        # Cantrip extra (nivel 3): 1 truco adicional de druida.
        # shortcut: el contador no se modela (mismo patrón que sea/stars/spores:
        # nadie lee trucos_conocidos en PCSpellcasting); no se appendea None a
        # trucos porque construir_acciones crearía una acción con spell=None.
        caster.trucos_conocidos = len(caster.trucos) + 1

    # Natural Recovery (nivel 6): recuperar slots en descanso corto
    # Se encadena en on_short_rest del trait base
    def on_short_rest(self, actor: Any, ctx: Any = None, rng: Any = None) -> None:
        if actor is not self.owner:
            return
        if self.natural_recovery_used:
            return
        if self.level < 6:
            return

        caster = getattr(actor, "spellcasting_pc", None)
        if caster is None:
            return

        slots = caster.slots
        # Recupera slots hasta nivel 3, total niveles = PB (redondeado arriba)
        from dnd_sim.core.classes import _proficiency_bonus
        pb = _proficiency_bonus(self.level)
        max_slot_level = min(3, (self.level + 1) // 2)  # max slot level for full caster

        # Recuperar slots gastados (simplificado: recuperar 1 slot del nivel más alto disponible)
        for slot_level in range(max_slot_level, 0, -1):
            if pb <= 0:
                break
            idx = slot_level - 1
            if idx < len(slots.actuales) and slots.actuales[idx] < slots.maximos[idx]:
                recover = min(slots.maximos[idx] - slots.actuales[idx], pb)
                slots.actuales[idx] += recover
                pb -= recover
                _log_line(ctx, f"{actor.name} Natural Recovery: recupera {recover} slot(s) nivel {slot_level}")

        self.natural_recovery_used = True

    domain.on_short_rest = on_short_rest.__get__(domain, LandFeatures)
    _encadenar_hook(trait, domain, "on_short_rest")

    # Land's Stride (nivel 10): ignora terreno difícil no mágico
    if trait.level >= 10:
        domain.lands_stride = True
        # Dato sin efecto en combate (el motor no modela terreno difícil)

    # Nature's Ward (nivel 14): inmunidad poison/disease, ventaja vs charm/frighten
    if trait.level >= 14:
        # shortcut: solo flag; el motor no aplica aquí inmunidades ni ventaja
        # de salvación (los hooks grant_* no tienen implementación en este trait)
        domain.natures_ward = True

    # Nature's Sanctuary (nivel 14): acción Mágica, sanctuary effect
    if trait.level >= 14:
        domain.natures_sanctuary_used = False

        from .actions import NatureSanctuaryAction
        pj.actions.append(NatureSanctuaryAction())

    pj.traits.append(domain)
    return domain


__all__ = ["LandFeatures", "apply_land"]