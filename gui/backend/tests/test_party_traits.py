"""Tests del endpoint /api/party/traits (Fase 7b-1).

Cubre: niveles 1/3/5/20, subclase sin rasgos, nivel fuera de rango (422),
y que los rasgos de clase/subclase sean los MISMOS que la alta de PJ.
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from gui.backend.main import create_app


@pytest.fixture(scope="module")
def client() -> TestClient:
    return TestClient(create_app())


def _traits(client: TestClient, class_key: str, subclass_key: str | None, level: int) -> dict:
    params: dict = {"class_key": class_key, "level": level}
    if subclass_key:
        params["subclass_key"] = subclass_key
    res = client.get("/api/party/traits", params=params)
    assert res.status_code == 200, res.text
    return res.json()


def _alta(client: TestClient, class_key: str, subclass_key: str) -> dict:
    res = client.post("/api/party/generate", json={
        "mode": "by_subclass",
        "size": 1,
        "seed": 1,
        "class_key": class_key,
        "subclass_keys": [subclass_key],
        "reckless_p": 0.5,
        "charge_p": 0.5,
    })
    assert res.status_code == 200, res.text
    return res.json()["members"][0]


# ── niveles ─────────────────────────────────────────────────────────────

@pytest.mark.parametrize("level", [1, 3, 5, 20])
def test_niveles_validos(client: TestClient, level: int) -> None:
    data = _traits(client, "fighter", "champion", level)
    assert data["missing"] is False
    assert isinstance(data["traits"], list)


def test_nivel_0_422(client: TestClient) -> None:
    res = client.get("/api/party/traits", params={"class_key": "fighter", "subclass_key": "champion", "level": 0})
    assert res.status_code == 422


def test_nivel_21_422(client: TestClient) -> None:
    res = client.get("/api/party/traits", params={"class_key": "fighter", "subclass_key": "champion", "level": 21})
    assert res.status_code == 422


def test_nivel_no_entero_422(client: TestClient) -> None:
    res = client.get("/api/party/traits", params={"class_key": "fighter", "subclass_key": "champion", "level": "abc"})
    assert res.status_code == 422


# ── subclase sin rasgos / clase desconocida ──────────────────────────────

def test_clase_desconocida_missing(client: TestClient) -> None:
    data = _traits(client, "clase_inexistente", None, 5)
    assert data["missing"] is True
    assert data["traits"] == []


def test_subclase_desconocida_missing_y_solo_clase(client: TestClient) -> None:
    data = _traits(client, "fighter", "subclase_inexistente", 5)
    assert data["missing"] is True
    # Solo rasgos de clase, nunca de subclase
    for t in data["traits"]:
        assert t["source"] == "class"


def test_nivel_menor_que_min_de_subclase_solo_clase(client: TestClient) -> None:
    # champion requiere nivel 3; a nivel 2 no debe aportar rasgos de subclase
    data = _traits(client, "fighter", "champion", 2)
    assert data["missing"] is False
    for t in data["traits"]:
        assert t["source"] == "class"


def test_nivel_igual_a_min_de_subclase(client: TestClient) -> None:
    data = _traits(client, "fighter", "champion", 3)
    assert data["missing"] is False


# ── mismos rasgos que la alta de PJ ──────────────────────────────────────

@pytest.mark.parametrize(
    "class_key,subclass_key",
    [
        ("rogue", "assassin"),
        ("wizard", "evocation"),
        ("monk", "shadow"),
        ("barbarian", "beast"),
    ],
)
def test_mismos_rasgos_que_alta(client: TestClient, class_key: str, subclass_key: str) -> None:
    traits = _traits(client, class_key, subclass_key, 5)["traits"]
    alta = _alta(client, class_key, subclass_key)
    alta_traits = [t for t in alta["traits"] if t["source"] in ("class", "subclass")]
    assert traits == alta_traits
