"""Subclases del Druida (Circles): registro de círculos implementados.

Circle of the Land (PHB 2024) — Arid, Polar, Temperate, Tropical
Circle of the Moon (PHB 2024)
Circle of the Sea (PHB 2024)
Circle of the Stars (PHB 2024)
Circle of Spores (PHB 2024)
Circle of the Dreams (XGE) — adaptado a PHB 2024 levels 3, 6, 10, 14
Circle of the Shepherd (XGE) — adaptado a PHB 2024 levels 3, 6, 10, 14
Circle of the Wildfire (TCE) — adaptado a PHB 2024 levels 3, 6, 10, 14
"""

from __future__ import annotations

from .dreams import DreamsFeatures, apply_dreams
from .land import LandFeatures, apply_land
from .moon import MoonFeatures, apply_moon
from .sea import SeaFeatures, apply_sea
from .shepherd import ShepherdFeatures, apply_shepherd
from .spores import SporesFeatures, apply_spores
from .stars import StarsFeatures, apply_stars
from .wildfire import WildfireFeatures, apply_wildfire

__all__ = [
    "LandFeatures",
    "apply_land",
    "MoonFeatures",
    "apply_moon",
    "SeaFeatures",
    "apply_sea",
    "StarsFeatures",
    "apply_stars",
    "SporesFeatures",
    "apply_spores",
    "DreamsFeatures",
    "apply_dreams",
    "ShepherdFeatures",
    "apply_shepherd",
    "WildfireFeatures",
    "apply_wildfire",
]
