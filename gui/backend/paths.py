"""Rutas de datos y estáticos para la GUI (funcionan en dev, pip y empaquetado)."""

from __future__ import annotations

import os
import sys
from pathlib import Path


def _is_frozen() -> bool:
    """Detecta si la app está empaquetada (PyInstaller, Nuitka, cx_Freeze, etc.)."""
    return getattr(sys, "frozen", False)


def _project_root() -> Path:
    """Directorio raíz del proyecto (donde está pyproject.toml)."""
    # En desarrollo: subimos desde este archivo hasta encontrar pyproject.toml
    current = Path(__file__).resolve()
    for parent in [current.parent, *current.parents]:
        if (parent / "pyproject.toml").exists():
            return parent
    # Fallback: directorio de trabajo
    return Path.cwd()


def data_dir() -> Path:
    """
    Directorio de datos persistentes de la app (caché, guardados, config).

    Prioridad:
    1. Variable de entorno DNDSIM_DATA_DIR
    2. Modo desarrollo (repo local con pyproject.toml) -> ./cache
    3. Directorio estándar por OS (producción / empaquetado)
    """
    # 1. Variable de entorno (prioridad alta)
    if env := os.environ.get("DNDSIM_DATA_DIR"):
        return Path(env).expanduser().resolve()

    # 2. Modo desarrollo
    if _project_root().joinpath("pyproject.toml").exists():
        dev_cache = _project_root() / "cache"
        dev_cache.mkdir(parents=True, exist_ok=True)
        return dev_cache

    # 3. Producción / empaquetado
    if os.name == "nt":  # Windows
        base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        return base / "DnDSim"
    elif sys.platform == "darwin":  # macOS
        return Path.home() / "Library" / "Application Support" / "DnDSim"
    else:  # Linux / Unix (XDG)
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
        return base / "dndsim"


def cache_dir() -> Path:
    """Directorio de caché (monstruos, hechizos, listas de clase)."""
    d = data_dir() / "cache"
    d.mkdir(parents=True, exist_ok=True)
    return d


def saves_dir() -> Path:
    """Directorio de guardados (encuentros, resultados)."""
    d = data_dir() / "saves"
    d.mkdir(parents=True, exist_ok=True)
    return d


def static_dir() -> Path:
    """
    Directorio con archivos estáticos compilados (frontend/dist).

    Funciona en:
    - Desarrollo: gui/frontend/dist (tras `npm run build`)
    - pip install: sitio del paquete (dndsim_gui/static/)
    - Empaquetado: sys._MEIPASS (PyInstaller) o junto al ejecutable
    """
    # 1. Empaquetado (PyInstaller)
    if _is_frozen():
        if hasattr(sys, "_MEIPASS"):
            return Path(sys._MEIPASS) / "static"
        # Nuitka / cx_Freeze / otros: junto al ejecutable
        return Path(sys.executable).parent / "static"

    # 2. pip install (paquete instalado)
    try:
        import dndsim_gui

        return Path(dndsim_gui.__file__).parent / "static"
    except ImportError:
        pass

    # 3. Desarrollo local (repo)
    return _project_root() / "gui" / "frontend" / "dist"


def ensure_data_dirs() -> None:
    """Crea los directorios de datos necesarios."""
    cache_dir()
    saves_dir()


__all__ = [
    "data_dir",
    "cache_dir",
    "saves_dir",
    "static_dir",
    "ensure_data_dirs",
]
