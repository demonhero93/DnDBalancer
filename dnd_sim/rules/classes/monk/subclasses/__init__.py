"""Subclases del Monje.

Implementadas: Ascendant Dragon (Fizban's), Astral Self (Tasha's),
Drunken Master (Xanathar's), Warrior of the Elements (PHB 2024),
Way of the Kensei (Xanathar's), Way of the Long Death (SCAG),
Warrior of Mercy (PHB 2024), Warrior of the Open Hand (PHB 2024),
Warrior of Shadow (PHB 2024), Way of the Sun Soul (SCAG/XGE).
La receta para añadir otra está en ``docs/receta_subclase_monk.md``.
"""

from __future__ import annotations

from .ascendant_dragon import (
    AscendantDragonFeatures,
    apply_ascendant_dragon,
)
from .astral_self import (
    AstralSelfFeatures,
    apply_astral_self,
)
from .drunken_master import (
    DrunkenMasterFeatures,
    apply_drunken_master,
)
from .elements import (
    ElementsFeatures,
    apply_elements,
)
from .kensei import (
    KenseiFeatures,
    apply_kensei,
)
from .long_death import (
    LongDeathFeatures,
    apply_long_death,
)
from .mercy import (
    MercyFeatures,
    apply_mercy,
)
from .open_hand import (
    OpenHandFeatures,
    apply_open_hand,
)
from .shadow import (
    ShadowFeatures,
    apply_shadow,
)
from .sun_soul import (
    SunSoulFeatures,
    apply_sun_soul,
)

__all__ = [
    "AscendantDragonFeatures",
    "apply_ascendant_dragon",
    "AstralSelfFeatures",
    "apply_astral_self",
    "DrunkenMasterFeatures",
    "apply_drunken_master",
    "ElementsFeatures",
    "apply_elements",
    "KenseiFeatures",
    "apply_kensei",
    "LongDeathFeatures",
    "apply_long_death",
    "MercyFeatures",
    "apply_mercy",
    "OpenHandFeatures",
    "apply_open_hand",
    "ShadowFeatures",
    "apply_shadow",
    "SunSoulFeatures",
    "apply_sun_soul",
]
