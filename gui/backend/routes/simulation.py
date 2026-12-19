"""Endpoints de simulación con SSE y cancelación."""

from __future__ import annotations

import asyncio
import json

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

# D2: Importar del adaptador
from ..engine_adapter import build_party_from_recipe, serialize_combatants_for_worker

# simulation_runner se importa directamente (no va por adaptador para evitar ciclos)
from ..services.simulation_runner import (
    SimulationBusyError,
    active_task,
    cancel_task,
    create_simulation_task,
    drop_task,
    get_task,
    start_task,
)

router = APIRouter(prefix="/simulate", tags=["simulation"])


class SimulationRequest(BaseModel):
    # Configuración del encuentro (receta + enemigos)
    party_recipe: dict  # Receta completa del grupo (modo, semilla, etc.)
    enemies: list[dict]  # Lista de monstruos: {index, count}
    n: int = Field(default=1000, ge=1, le=100000)
    seed: int = Field(default=1, ge=0, le=2147483647)
    show_first_combat: bool = True
    legendary_p: float = Field(default=1.0, ge=0.0, le=1.0)
    resistance_p: float = Field(default=1.0, ge=0.0, le=1.0)
    legendary_points: int | None = None
    reckless_p: float = Field(default=0.5, ge=0.0, le=1.0)
    charge_p: float = Field(default=0.5, ge=0.0, le=1.0)
    utility_p: float = Field(default=0.05, ge=0.0, le=1.0)
    n_workers: int = Field(default=1, ge=1, le=64)


class SimulationStartResponse(BaseModel):
    task_id: str
    status: str
    message: str


class SimulationStatusResponse(BaseModel):
    task_id: str
    status: str  # pending, running, done, cancelled, error
    progress: int  # 0-100
    result: dict | None = None
    first_combat_log: list[str] | None = None
    error: str | None = None


@router.post("", response_model=SimulationStartResponse)
async def start_simulation(request: SimulationRequest) -> SimulationStartResponse:
    """
    Inicia una simulación en background.
    Devuelve task_id para consultar progreso/resultados via SSE o polling.
    Semilla maestra directa (paridad CLI): seed -> worker usa seed directamente.
    El worker recibe la receta y construye el grupo completo en proceso spawn.
    """
    # Política A6: una simulación a la vez.
    if active_task() is not None:
        raise HTTPException(
            status_code=409,
            detail="Ya hay una simulación en curso. Cancela o espera a que termine.",
        )

    # Construir grupo desde receta (para serializar y pasar al worker)
    try:
        party = build_party_from_recipe(
            mode=request.party_recipe["mode"],
            size=request.party_recipe["size"],
            class_key=request.party_recipe.get("class_key"),
            subclass_keys=request.party_recipe.get("subclass_keys", []),
            members=request.party_recipe.get("members", []),
            seed=request.party_recipe["seed"],
            reckless_p=request.party_recipe["reckless_p"],
            charge_p=request.party_recipe["charge_p"],
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    # Serializar combatants para el worker
    from ..engine_adapter import Combatant, load_monster

    combatants: list[Combatant] = party
    for e in request.enemies:
        index = e["index"]
        count = e.get("count", 1)
        for i in range(count):
            monster = load_monster(index)
            if count > 1:
                monster.name = f"{monster.name} {i + 1}"
            combatants.append(monster)

    combatants_data = serialize_combatants_for_worker(combatants)

    # Crear tarea
    task = create_simulation_task(
        combatants=combatants,
        combatants_data=combatants_data,
        n=request.n,
        master_seed=request.seed,
        show_first_combat=request.show_first_combat,
        legendary_p=request.legendary_p,
        resistance_p=request.resistance_p,
        legendary_points=request.legendary_points,
        reckless_p=request.reckless_p,
        charge_p=request.charge_p,
        utility_p=request.utility_p,
        n_workers=request.n_workers,
    )

    # Iniciar en background
    try:
        start_task(task)
    except SimulationBusyError as exc:
        # No dejar tareas huérfanas en pendiente
        drop_task(task.task_id)
        raise HTTPException(status_code=409, detail=str(exc)) from exc

    return SimulationStartResponse(
        task_id=task.task_id,
        status=task.status,
        message="Simulación iniciada. Usa GET /simulate/{task_id}/events para SSE o GET /simulate/{task_id} para polling.",  # noqa: E501
    )


@router.get("/{task_id}", response_model=SimulationStatusResponse)
async def get_simulation_status(task_id: str) -> SimulationStatusResponse:
    """Consulta el estado de una simulación (polling)."""
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    return SimulationStatusResponse(
        task_id=task.task_id,
        status=task.status,
        progress=task.progress,
        result=task.result,
        first_combat_log=task.first_combat_log,
        error=task.error,
    )


@router.get("/{task_id}/events")
async def simulation_events(task_id: str, request: Request) -> StreamingResponse:
    """
    Server-Sent Events para progreso en tiempo real.
    Eventos: progress, done, error, cancelled.
    """
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    async def event_generator():
        while True:
            # Verificar si cliente desconectado
            if await request.is_disconnected():
                break

            if task.status == "running":
                # Emite en cada ciclo (0.5s): sirve de keep-alive mientras el
                # motor no expone progreso parcial (progress se queda en 0).
                yield f"data: {json.dumps({'type': 'progress', 'progress': task.progress})}\n\n"
                await asyncio.sleep(0.5)
            elif task.status == "done":
                yield f"data: {json.dumps({'type': 'done', 'result': task.result, 'first_combat_log': task.first_combat_log})}\n\n"  # noqa: E501
                break
            elif task.status == "error":
                yield f"data: {json.dumps({'type': 'error', 'error': task.error})}\n\n"
                break
            elif task.status == "cancelled":
                yield f"data: {json.dumps({'type': 'cancelled'})}\n\n"
                break
            else:
                await asyncio.sleep(0.5)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@router.delete("/{task_id}")
async def cancel_simulation(task_id: str) -> dict:
    """Cancela una simulación en curso."""
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    cancelled = cancel_task(task)
    return {"task_id": task_id, "cancelled": cancelled, "status": task.status}
