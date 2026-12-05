"""Subclase Way of the Ascendant Dragon del Monje (Fizban's Treasury of Dragons).

Adaptada al Monje PHB 2024: donde el texto original dice "ki" se usan los
Puntos de Enfoque (PF) y la CD de PF del Monje (8 + mod Sab + competencia).
La subclase original es de reglas 2014; esta adaptación es la decisión del
proyecto.

Decisiones de simulación documentadas:

- **Draconic Disciple** (3):
  - Draconic Strike: se integra en la decisión de Empowered Strikes
    (nivel 6 del Monje base) mediante un punto de extensión genérico
    "tipos alternativos del golpe sin armas" en MonkFeatures. Cuando el
    Monje tiene este rasgo (nivel 3+), la decisión de `get_unarmed_damage_type`
    elige uniformemente entre: tipo normal (contundente), Fuerza (Force, si
    nivel >= 6) y los 5 elementales (ácido, frío, fuego, rayo, veneno).
    Solo afecta a golpes sin armas, no a armas de Monje. Sin RNG si todas
    las opciones son equivalentes contra el objetivo (misma
    resistencia/inmunidad).
  - Draconic Presence: dato sin efecto (no hay pruebas sociales en combate).
  - Tongue of Dragons: dato sin efecto (no hay modelo de idiomas).

- **Breath of the Dragon** (3 y 11): implementado en O28c.

- **Wings Unfurled** (6): dato sin efecto (movimiento; sin posiciones).

- **Aspect of the Wyrm** (11): implementado en O28d.

- **Ascendant Aspect** (17): implementado en O28e.

Tipos de daño elementales de la subclase: ácido, frío, fuego, rayo y veneno.
Se elige con `pick` uniforme cada vez que hay que elegir. Duración "1 minuto" = 10
rondas.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .....core.classes import MAX_LEVEL, MIN_LEVEL
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....conditions import Condition, RepeatSave, apply_condition
from ....traits.base import Trait
from ..features import MonkFeatures, _rasgo

#: Niveles de activación de los rasgos.
DRACONIC_DISCIPLE_LEVEL = 3
BREATH_OF_THE_DRAGON_LEVEL = 3
WINGS_UNFURLED_LEVEL = 6
ASPECT_OF_THE_WYRM_LEVEL = 11
ASCENDANT_ASPECT_LEVEL = 17

#: Tipos de daño elementales de la subclase.
ELEMENTAL_DAMAGE_TYPES: tuple[str, ...] = ("acid", "cold", "fire", "lightning", "poison")


@dataclass
class AscendantDragonFeatures(Trait):
    """Rasgos de Way of the Ascendant Dragon y estado por combate."""

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # --- Estado por combate ---
    # Aspect of the Wyrm (nivel 11)
    aspect_active: bool = False
    aspect_rounds_left: int = 0
    aspect_mode: str | None = None  # "frightful" | "resistance"
    aspect_damage_type: str | None = None  # tipo para modo resistance
    aspect_uses_free: int = 0  # 1 uso gratis por combate
    # Ascendant Aspect (nivel 17): no necesita estado adicional

    def reset(self) -> None:
        """Un combate nuevo: limpia estado de aura y uso gratis."""
        self.aspect_active = False
        self.aspect_rounds_left = 0
        self.aspect_mode = None
        self.aspect_damage_type = None
        self.aspect_uses_free = 1  # 1 uso gratis por combate

    @property
    def draconic_disciple(self) -> bool:
        return self.level >= DRACONIC_DISCIPLE_LEVEL

    @property
    def breath_of_the_dragon(self) -> bool:
        return self.level >= BREATH_OF_THE_DRAGON_LEVEL

    @property
    def wings_unfurled(self) -> bool:
        return self.level >= WINGS_UNFURLED_LEVEL

    @property
    def aspect_of_the_wyrm(self) -> bool:
        return self.level >= ASPECT_OF_THE_WYRM_LEVEL

    @property
    def ascendant_aspect(self) -> bool:
        return self.level >= ASCENDANT_ASPECT_LEVEL

    # --- Punto de extensión: Draconic Strike ---
    def _tipos_alternativos_golpe_sin_armas(self) -> list[str]:
        """Draconic Strike (nivel 3): ofrece los 5 tipos elementales."""
        if self.level >= DRACONIC_DISCIPLE_LEVEL:
            return list(ELEMENTAL_DAMAGE_TYPES)
        return []


def _elegir_tipo_elemental(rng: Any) -> str:
    """Elige un tipo de daño elemental uniforme entre los 5."""
    return pick(rng, ELEMENTAL_DAMAGE_TYPES)


def apply_ascendant_dragon(pj: Any, level: int | None = None,
                           rng: Any = None) -> AscendantDragonFeatures:
    """Aplica Way of the Ascendant Dragon a un Monje de nivel >= 3.

    Exige que ``pj`` ya tenga :class:`MonkFeatures`
    (:func:`apply_monk`). Lanza ``ValueError`` si el nivel es < 3 o la
    clase no es Monje.
    """
    _ = rng
    monk = _rasgo(pj)
    if monk is None:
        raise ValueError("Primero aplica la clase monje con apply_monk(pj).")
    lvl = monk.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < DRACONIC_DISCIPLE_LEVEL:
        raise ValueError(
            f"Ascendant Dragon requiere nivel >= {DRACONIC_DISCIPLE_LEVEL}: "
            f"llegó {lvl}."
        )
    rasgo = AscendantDragonFeatures(name="Ascendant Dragon", level=lvl)
    rasgo.owner = pj
    pj.traits.append(rasgo)
    return rasgo


__all__ = [
    "DRACONIC_DISCIPLE_LEVEL",
    "BREATH_OF_THE_DRAGON_LEVEL",
    "WINGS_UNFURLED_LEVEL",
    "ASPECT_OF_THE_WYRM_LEVEL",
    "ASCENDANT_ASPECT_LEVEL",
    "ELEMENTAL_DAMAGE_TYPES",
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "_elegir_tipo_elemental",
]