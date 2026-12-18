"""Configuración compartida para tests del backend GUI."""

from __future__ import annotations

import sys
from pathlib import Path

# Añadir el directorio raíz al path para importar dnd_sim
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pytest  # noqa: E402


@pytest.fixture(scope="session")
def app():
    from gui.backend.main import create_app

    return create_app()


@pytest.fixture(scope="session")
def client(app):
    from fastapi.testclient import TestClient

    return TestClient(app)
