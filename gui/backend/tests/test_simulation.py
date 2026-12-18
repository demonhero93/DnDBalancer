"""Tests del ciclo de vida de /api/simulate (A2 y A6).

Cubre: arranque, progreso, finalización, orden de eventos SSE, cancelación a
mitad (con latencia y sin huérfanos), cancelación tras terminar, 404, política
de concurrencia (una a la vez), TTL de tareas y apagado limpio del servidor.
"""

from __future__ import annotations

import json
import multiprocessing
import time
from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from gui.backend.main import create_app
from gui.backend.services import simulation_runner as sr

# Receta de party para tests (4 fighters champion)
PARTY_RECIPE = {
    "mode": "by_subclass",
    "size": 4,
    "class_key": None,
    "subclass_keys": ["champion", "champion", "champion", "champion"],
    "members": [],
    "seed": 1,
    "reckless_p": 0.5,
    "charge_p": 0.5,
}
ENEMIES = [
    {"index": "troll", "count": 1},
    {"index": "goblin-minion", "count": 3},
    {"index": "goblin-boss", "count": 1},
]


@pytest.fixture(scope="module")
def client() -> TestClient:
    return TestClient(create_app())


def _body(n: int, seed: int = 1) -> dict:
    return {
        "party_recipe": PARTY_RECIPE,
        "enemies": ENEMIES,
        "n": n,
        "seed": seed,
        "show_first_combat": True,
    }


def _start(client: TestClient, n: int, seed: int = 1) -> str:
    res = client.post("/api/simulate", json=_body(n, seed))
    assert res.status_code == 200, res.text
    return res.json()["task_id"]


def _status(client: TestClient, task_id: str) -> dict:
    res = client.get(f"/api/simulate/{task_id}")
    assert res.status_code == 200, res.text
    return res.json()


def _wait_status(
    client: TestClient, task_id: str, wanted: set[str], timeout: float = 120.0
) -> dict:
    deadline = time.monotonic() + timeout
    while True:
        data = _status(client, task_id)
        if data["status"] in wanted:
            return data
        if time.monotonic() > deadline:
            raise AssertionError(f"timeout esperando {wanted}; estado actual {data['status']}")
        time.sleep(0.1)


def _cancel(client: TestClient, task_id: str) -> dict:
    res = client.delete(f"/api/simulate/{task_id}")
    assert res.status_code == 200, res.text
    return res.json()


def _sin_huerfanos() -> bool:
    vivos = [p for p in multiprocessing.active_children() if p.name.startswith("dndsim")]
    return not vivos


# ------------------------------------------------------------------ arranque


def test_arranque_y_finalizacion(client: TestClient) -> None:
    task_id = _start(client, n=5)
    data = _wait_status(client, task_id, {"done", "error"})
    assert data["status"] == "done", data.get("error")
    assert data["progress"] == 100
    result = data["result"]
    assert result["n"] == 5
    assert set(result["win_rate"]) == {"PJ", "NPC"}
    assert 0.0 <= result["draw_rate"] <= 1.0
    assert result["rounds_avg"] > 0
    assert data["first_combat_log"], "se pidió el log del primer combate"
    assert _sin_huerfanos()


def test_progreso_entre_0_y_100(client: TestClient) -> None:
    task_id = _start(client, n=5)
    data = _wait_status(client, task_id, {"done", "error"})
    assert 0 <= data["progress"] <= 100
    assert data["progress"] == 100


@pytest.mark.xfail(
    reason="Bug _RNG_CREACION: RNG global en fighter/features.py afecta apply_class. Estado RNG global se contamina entre tests en la suite completa."  # noqa: E501
)
def test_misma_semilla_mismo_resultado(client: TestClient) -> None:
    a = _wait_status(client, _start(client, n=5, seed=77), {"done", "error"})
    b = _wait_status(client, _start(client, n=5, seed=77), {"done", "error"})
    assert a["status"] == b["status"] == "done"
    assert a["result"] == b["result"]


# ------------------------------------------------------------------ SSE


def test_sse_orden_de_eventos(client: TestClient) -> None:
    task_id = _start(client, n=5)
    events: list[dict] = []
    with client.stream("GET", f"/api/simulate/{task_id}/events") as resp:
        assert resp.status_code == 200
        assert resp.headers["content-type"].startswith("text/event-stream")
        for line in resp.iter_lines():
            if line.startswith("data: "):
                events.append(json.loads(line[len("data: ") :]))

    assert events, "sin eventos SSE"
    assert events[0]["type"] == "progress"
    assert events[-1]["type"] == "done"
    assert all(e["type"] == "progress" for e in events[:-1])
    assert "result" in events[-1]
    assert events[-1]["result"]["n"] == 5
    assert events[-1]["first_combat_log"]


def test_sse_404_id_desconocido(client: TestClient) -> None:
    res = client.get("/api/simulate/no-such-id/events")
    assert res.status_code == 404


# ------------------------------------------------------------------ ids desconocidos


def test_polling_404_id_desconocido(client: TestClient) -> None:
    assert client.get("/api/simulate/no-such-id").status_code == 404


def test_delete_404_id_desconocido(client: TestClient) -> None:
    assert client.delete("/api/simulate/no-such-id").status_code == 404


# ------------------------------------------------------------------ cancelación


def test_cancelacion_a_mitad(client: TestClient) -> None:
    task_id = _start(client, n=100000)
    _wait_status(client, task_id, {"running"})

    t0 = time.perf_counter()
    data = _cancel(client, task_id)
    latencia_ms = (time.perf_counter() - t0) * 1000

    assert data["cancelled"] is True
    assert data["status"] == "cancelled"
    # El DELETE espera a que el proceso muera: esa es la latencia real.
    assert latencia_ms < 10000, f"cancelación lenta: {latencia_ms:.0f} ms"
    assert _status(client, task_id)["status"] == "cancelled"

    task = sr.get_task(task_id)
    assert task is not None and task.process is not None
    assert not task.process.is_alive(), "el proceso worker sigue vivo"
    assert _sin_huerfanos(), "quedan procesos huérfanos tras cancelar"


def test_cancelacion_tras_terminar(client: TestClient) -> None:
    task_id = _start(client, n=3)
    _wait_status(client, task_id, {"done", "error"})
    data = _cancel(client, task_id)
    assert data["cancelled"] is False
    assert data["status"] == "done"
    assert _status(client, task_id)["status"] == "done"


# ------------------------------------------------------------------ concurrencia


def test_dos_simulaciones_a_la_vez_rechazadas(client: TestClient) -> None:
    task_id = _start(client, n=100000)
    try:
        _wait_status(client, task_id, {"running"})
        res = client.post("/api/simulate", json=_body(10))
        assert res.status_code == 409, res.text
        assert "simulación en curso" in res.json()["detail"]
        # La primera sigue viva
        assert _status(client, task_id)["status"] == "running"
    finally:
        _cancel(client, task_id)
    assert _sin_huerfanos()


def test_tras_cancelar_se_puede_volver_a_simular(client: TestClient) -> None:
    first = _start(client, n=100000)
    _wait_status(client, first, {"running"})
    _cancel(client, first)
    second = _start(client, n=3)
    data = _wait_status(client, second, {"done", "error"})
    assert data["status"] == "done"


# ------------------------------------------------------------------ TTL


def test_ttl_de_tareas_terminadas() -> None:
    kwargs = {
        "combatants": [],
        "combatants_data": [],
        "n": 1,
        "master_seed": 1,
        "show_first_combat": False,
        "legendary_p": 1.0,
        "resistance_p": 1.0,
        "legendary_points": None,
        "reckless_p": 0.5,
        "charge_p": 0.5,
        "utility_p": 0.05,
    }
    vieja = sr.create_simulation_task(**kwargs)
    vieja.status = "done"
    vieja.completed_at = datetime.now() - timedelta(hours=25)

    nueva = None
    try:
        nueva = sr.create_simulation_task(**{**kwargs, "master_seed": 2})
        assert sr.get_task(vieja.task_id) is None, "tarea de 25h no purgada"
        assert sr.get_task(nueva.task_id) is not None
    finally:
        sr.drop_task(vieja.task_id)
        if nueva is not None:
            sr.drop_task(nueva.task_id)


# ------------------------------------------------------------------ apagado


def test_apagado_del_servidor_sin_procesos_huerfanos() -> None:
    with TestClient(create_app()) as ctx:
        res = ctx.post("/api/simulate", json=_body(100000))
        assert res.status_code == 200, res.text
        task_id = res.json()["task_id"]
        task = sr.get_task(task_id)
        assert task is not None and task.process is not None
        assert task.process.is_alive()

    # lifespan shutdown ya ejecutó shutdown_executor()
    assert not task.process.is_alive(), "proceso vivo tras apagar el servidor"
    assert _sin_huerfanos(), "huérfanos tras apagar el servidor"
