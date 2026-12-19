"""Utilidades compartidas de las subclases del Fighter.

``_de``, ``_orden_tamano`` y ``_TAMANOS`` viven en
:mod:`dnd_sim.rules.classes.common`; este módulo mantiene sus nombres
locales para las subclases del Fighter.
"""
from __future__ import annotations

from ..common import _TAMANOS, _de, _orden_tamano


__all__ = ["_TAMANOS", "_de", "_orden_tamano"]
