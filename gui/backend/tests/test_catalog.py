"""Tests para los endpoints de catálogo."""

from __future__ import annotations

from fastapi.testclient import TestClient
from gui.backend.main import create_app


def test_list_classes() -> None:
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/classes")
    assert response.status_code == 200
    data = response.json()
    assert "classes" in data
    classes = data["classes"]
    assert isinstance(classes, list)
    assert len(classes) > 0
    # Verificar estructura básica
    for cls in classes:
        assert "key" in cls
        assert "name" in cls
        assert "subclasses" in cls
        assert isinstance(cls["subclasses"], list)


def test_list_subclasses_valid_class() -> None:
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/subclasses?class_key=fighter")
    assert response.status_code == 200
    data = response.json()
    assert "class" in data
    assert "subclasses" in data
    assert data["class"] == "fighter"
    assert isinstance(data["subclasses"], list)
    assert len(data["subclasses"]) > 0
    for sub in data["subclasses"]:
        assert "key" in sub
        assert "name" in sub


def test_list_subclasses_invalid_class() -> None:
    app = create_app()
    client = TestClient(app)
    response = client.get("/api/catalog/subclasses?class_key=invalid_class")
    assert response.status_code == 200
    data = response.json()
    assert "error" in data
    assert "subclasses" in data
    assert data["subclasses"] == []
