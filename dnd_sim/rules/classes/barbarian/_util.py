"""Utilidades compartidas de las subclases del Barbarian.

`_de`, `_orden_tamano` y `_TAMANOS` se comparten desde
:mod:`dnd_sim.rules.classes.common`; aquí se conserva `_orden_de` para
los imports existentes y `_furia_de` para las subclases bárbaras.
"""
from __future__ import annotations

from typing import Any

from ..common import _TAMANOS, _de, _orden_tamano as _orden_de
from .features import RageAction


def _furia_de(actor: Any) -> RageAction | None:
    """La acción «Entrar en Furia» de ``actor`` (o None)."""
    for accion in getattr(actor, "actions", None) or []:
        if isinstance(accion, RageAction):
            return accion
    return None


__all__ = ["_de", "_furia_de", "_orden_de"]
