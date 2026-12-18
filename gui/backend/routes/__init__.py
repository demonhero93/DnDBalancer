"""Paquete de rutas de la API."""

from __future__ import annotations

from . import catalog, difficulty, encounters, health, monsters, party, simulation, version

__all__ = [
    "catalog",
    "health",
    "version",
    "monsters",
    "party",
    "simulation",
    "encounters",
    "difficulty",
]
