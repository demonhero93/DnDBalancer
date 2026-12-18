"""Subclases del Brujo (Pactos)."""

from __future__ import annotations

from .archfey import ArchfeyFeatures, apply_archfey
from .celestial import CelestialFeatures, apply_celestial
from .fathomless import FathomlessFeatures, apply_fathomless
from .fiend import FiendFeatures, apply_fiend
from .genie import GenieFeatures, apply_genie
from .great_old_one import GreatOldOneFeatures, apply_great_old_one
from .hexblade import HexbladeFeatures, apply_hexblade
from .undead import UndeadFeatures, apply_undead
from .undying import UndyingFeatures, apply_undying

__all__ = [
    "ArchfeyFeatures",
    "apply_archfey",
    "CelestialFeatures",
    "apply_celestial",
    "FiendFeatures",
    "apply_fiend",
    "FathomlessFeatures",
    "apply_fathomless",
    "GenieFeatures",
    "apply_genie",
    "GreatOldOneFeatures",
    "apply_great_old_one",
    "HexbladeFeatures",
    "apply_hexblade",
    "UndeadFeatures",
    "apply_undead",
    "UndyingFeatures",
    "apply_undying",
]
