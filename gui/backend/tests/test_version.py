"""Tests para el endpoint de versión."""

from __future__ import annotations

from fastapi.testclient import TestClient
from gui.backend.main import create_app


def test_version_endpoint() -> None:
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/version")
    assert response.status_code == 200
    data = response.json()
    assert "app" in data
    assert "engine" in data
    assert "name" in data
    assert data["name"] == "DnD Sim GUI"
