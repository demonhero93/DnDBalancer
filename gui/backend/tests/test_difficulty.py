"""Tests para el endpoint de dificultad oficial (GET xp-budget y POST calculo)."""

from __future__ import annotations

from fastapi.testclient import TestClient
from gui.backend.main import create_app


def test_xp_budget_tabla_niveles() -> None:
    client = TestClient(create_app())
    resp = client.get("/api/difficulty/xp-budget")
    assert resp.status_code == 200, resp.text
    data = resp.json()
    tabla = data["tabla"]["levels"]
    # Valores correctos del PDF SRD 5.2.1 (páginas 221-222)
    assert tabla["1"] == {"low": 50, "moderate": 75, "high": 100}
    assert tabla["5"] == {"low": 500, "moderate": 750, "high": 1100}
    assert tabla["10"] == {"low": 1600, "moderate": 2300, "high": 3100}
    assert tabla["20"] == {"low": 6400, "moderate": 13200, "high": 22000}
    assert "source" in data["tabla"]
    assert data["tabla"]["source"]["document"] == "SRD 5.2.1 - Combat Encounter Difficulty"


def test_dificultad_niveles_mixtos() -> None:
    client = TestClient(create_app())
    resp = client.post(
        "/api/difficulty/",
        json={"party_levels": [1, 3, 5], "monsters": [{"cr": "1/4", "count": 1}]},
    )
    assert resp.status_code == 200, resp.text
    data = resp.json()
    # Goblin 1/4 = 50 XP * 1 = 50
    assert data["xp_total"] == 50
    # Budgets: L1(50/75/100)+L3(150/225/400)+L5(500/750/1100) = 700/1050/1600
    assert data["party_xp_budget"] == {"low": 700, "moderate": 1050, "high": 1600}
    assert data["label"] == "Low"
    assert data["label_es"] == "Baja"
    assert data["position"] == 0


def test_dificultad_sin_party_400() -> None:
    client = TestClient(create_app())
    resp = client.post("/api/difficulty/", json={"party_levels": []})
    assert resp.status_code == 400 or resp.status_code == 422, resp.text


def test_dificultad_sin_enemigos_posicion_low() -> None:
    client = TestClient(create_app())
    resp = client.post(
        "/api/difficulty/", json={"party_levels": [5], "monsters": []}
    )
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["xp_total"] == 0
    assert data["party_xp_budget"] == {"low": 500, "moderate": 750, "high": 1100}
    assert data["label"] == "Low"
    assert data["position"] == 0


def test_dificultad_superior_a_alta() -> None:
    client = TestClient(create_app())
    # 1 PJ nivel 5: high=1100. Troll (CR 5 = 1800) * 1 = 1800 > 1100 -> Above High
    resp = client.post(
        "/api/difficulty/",
        json={"party_levels": [5], "monsters": [{"cr": "5", "count": 1}]},
    )
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["xp_total"] == 1800
    assert data["label"] == "Above High"
    assert data["label_es"] == "Superior a Alta"
    assert data["position"] == 3


def test_dificultad_xp_igual_al_presupuesto() -> None:
    client = TestClient(create_app())
    # 1 PJ nivel 1: high=100 (nuevo valor PDF). Usamos xp=100 -> igual a high -> High
    resp = client.post(
        "/api/difficulty/",
        json={"party_levels": [1], "monsters": [{"xp": 100, "count": 1}]},
    )
    assert resp.status_code == 200, resp.text
    data = resp.json()
    assert data["xp_total"] == 100
    assert data["label"] == "High"
    assert data["position"] == 2


def test_dificultad_cr_desconocido_400() -> None:
    client = TestClient(create_app())
    resp = client.post(
        "/api/difficulty/",
        json={"party_levels": [1], "monsters": [{"cr": "99", "count": 1}]},
    )
    assert resp.status_code == 400, resp.text
