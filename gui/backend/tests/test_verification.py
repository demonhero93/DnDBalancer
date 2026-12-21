"""Tests para endpoints de verificación de raza y trasfondo."""

from __future__ import annotations

from fastapi.testclient import TestClient
from gui.backend.main import create_app


def test_search_race_found() -> None:
    """Verificar que se encuentra una raza válida."""
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/races?name=Human")
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is True
    assert data["name"] == "Human"
    assert "key" in data


def test_search_race_not_found() -> None:
    """Verificar que se detecta una raza inexistente."""
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/races?name=NoExisteRaza")
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is False
    assert "error" in data


def test_search_background_found() -> None:
    """Verificar que se encuentra un trasfondo válido."""
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/backgrounds?name=Criminal")
    assert response.status_code == 200
    data = response.json()
    # El criminal es un trasfondo estándar de D&D 2024
    assert data["found"] is True
    assert "name" in data


def test_search_background_not_found() -> None:
    """Verificar que se detecta un trasfondo inexistente."""
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/backgrounds?name=NoExisteTrasfondo")
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is False
    assert "error" in data


def test_search_race_case_insensitive() -> None:
    """Verificar que la búsqueda es case-insensitive."""
    app = create_app()
    client = TestClient(app)
    
    # Mayúsculas
    response = client.get("/api/catalog/races?name=HUMAN")
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is True
    
    # Minúsculas
    response = client.get("/api/catalog/races?name=human")
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is True


def test_search_race_empty() -> None:
    """Verificar comportamiento con nombre vacío."""
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/races?name=")
    assert response.status_code == 200
    data = response.json()
    assert data["found"] is False