"""Metadatos de la aplicación GUI."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("dnd-sim")
except PackageNotFoundError:
    __version__ = "dev"

__app_name__ = "DnD Sim GUI"
__author__ = "Jose Maria"
__license__ = "MIT + CC BY 4.0 (SRD 5.2)"
__description__ = "Interfaz gráfica para el simulador de combate D&D 5e"

__all__ = [
    "__version__",
    "__app_name__",
    "__author__",
    "__license__",
    "__description__",
]
