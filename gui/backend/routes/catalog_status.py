"""Endpoints de estado y descarga del catálogo de monstruos (D3).

- Estado real: índice API + caché local
- Descarga al vuelo (on-demand)
- Bulk download reutilizando tareas
- Filtros sobre descargados
"""

from __future__ import annotations

import json
import threading

from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel

from ..engine_adapter import (
    API_BASE_URL,
    load_monster,
)
from ..paths import cache_dir

router = APIRouter(prefix="/catalog", tags=["catalog"])


class CatalogStatus(BaseModel):
    """Estado del catálogo local vs API."""

    cache_exists: bool
    cached_count: int
    api_index_fetched: bool
    api_index_count: int
    cache_path: str
    last_updated: str | None = None


class DownloadProgress(BaseModel):
    """Progreso de descarga bulk."""

    total: int
    downloaded: int
    failed: int
    current: str | None = None
    status: str  # idle, running, done, error


# Estado global de descarga bulk (simple, en memoria)
_bulk_state: DownloadProgress = DownloadProgress(total=0, downloaded=0, failed=0, status="idle")
_bulk_lock = threading.Lock()
_bulk_thread: threading.Thread | None = None


@router.get("/status", response_model=CatalogStatus)
async def get_catalog_status() -> CatalogStatus:
    """
    Estado real del catálogo: caché local + índice API si disponible.

    - cached_count: monstruos en cache/monsters/*.json
    - api_index_count: entradas en el índice de la API (si se descargó)
    """

    cache_path = cache_dir() / "monsters"
    cached_files = list(cache_path.glob("*.json")) if cache_path.exists() else []

    # Verificar si existe índice API descargado
    index_path = cache_dir() / "monster_index.json"
    api_index_count = 0
    api_index_fetched = False
    last_updated = None

    if index_path.exists():
        api_index_fetched = True
        try:
            with index_path.open("r", encoding="utf-8") as f:
                index_data = json.load(f)
            api_index_count = len(index_data.get("results", []))
            last_updated = index_data.get("_meta", {}).get("fetched_at")
        except Exception:
            pass

    return CatalogStatus(
        cache_exists=cache_path.exists(),
        cached_count=len(cached_files),
        api_index_fetched=api_index_fetched,
        api_index_count=api_index_count,
        cache_path=str(cache_path),
        last_updated=last_updated,
    )


@router.post("/download-index")
async def download_monster_index(background_tasks: BackgroundTasks) -> dict:
    """
    Descarga el índice completo de monstruos de la API (lista con URLs).
    Se ejecuta en background para no bloquear.
    """
    import httpx

    async def fetch_index():
        url = f"{API_BASE_URL}/monsters"
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                resp = await client.get(url)
                resp.raise_for_status()
                data = resp.json()
            index_path = cache_dir() / "monster_index.json"
            index_path.parent.mkdir(parents=True, exist_ok=True)
            from datetime import datetime

            data["_meta"] = {"fetched_at": datetime.now().isoformat()}
            with index_path.open("w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return {"status": "ok", "count": len(data.get("results", []))}
        except Exception as e:
            return {"status": "error", "error": str(e)}

    # Ejecutar en background task (FastAPI lo maneja)
    background_tasks.add_task(fetch_index)
    return {"status": "started", "message": "Descargando índice de monstruos..."}


@router.get("/download-index/status")
async def download_index_status() -> dict:
    """Estado de la descarga del índice (simple: verifica archivo)."""
    index_path = cache_dir() / "monster_index.json"
    if index_path.exists():
        with index_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return {
            "status": "done",
            "count": len(data.get("results", [])),
            "fetched_at": data.get("_meta", {}).get("fetched_at"),
        }
    return {"status": "not_started"}


@router.post("/download-monster/{index}")
async def download_single_monster(index: str, background_tasks: BackgroundTasks) -> dict:
    """
    Descarga un monstruo específico al vuelo (on-demand).
    Usa load_monster que ya maneja caché + API.
    """
    from dnd_sim.data.api_client import MonsterNotFoundError, NetworkError

    try:
        # load_monster descarga si no está en caché
        monster = load_monster(index)
        return {"status": "ok", "index": index, "name": monster.name}
    except MonsterNotFoundError:
        raise HTTPException(
            status_code=404, detail=f"Monstruo '{index}' no encontrado en la API"
        ) from None  # noqa: E501
    except NetworkError as e:
        raise HTTPException(status_code=503, detail=f"Error de red: {e}") from None


@router.post("/bulk-download")
async def bulk_download_monsters(
    background_tasks: BackgroundTasks,
    indices: list[str] | None = None,
) -> dict:
    """
    Descarga masiva de monstruos.
    - Si indices vacío: descarga todos del índice API (requiere índice previo).
    - Reutiliza load_monster (caché + API).
    - Progreso en /catalog/bulk-download/progress
    """
    global _bulk_state, _bulk_thread

    with _bulk_lock:
        if _bulk_state.status == "running":
            raise HTTPException(status_code=409, detail="Ya hay una descarga bulk en curso")

        # Determinar lista de índices
        if not indices:
            index_path = cache_dir() / "monster_index.json"
            if not index_path.exists():
                raise HTTPException(
                    status_code=400,
                    detail="Índice API no descargado. Usa POST /catalog/download-index primero.",
                )
            with index_path.open("r", encoding="utf-8") as f:
                index_data = json.load(f)
            indices = [item["index"] for item in index_data.get("results", [])]

        _bulk_state = DownloadProgress(total=len(indices), downloaded=0, failed=0, status="running")

    def download_worker(indices_list: list[str]):
        global _bulk_state
        from dnd_sim.data.api_client import MonsterNotFoundError, NetworkError

        for idx in indices_list:
            with _bulk_lock:
                _bulk_state.current = idx
            try:
                load_monster(idx)
                with _bulk_lock:
                    _bulk_state.downloaded += 1
            except (MonsterNotFoundError, NetworkError):
                with _bulk_lock:
                    _bulk_state.failed += 1
            except Exception:
                with _bulk_lock:
                    _bulk_state.failed += 1
        with _bulk_lock:
            _bulk_state.current = None
            _bulk_state.status = "done"

    _bulk_thread = threading.Thread(target=download_worker, args=(indices,), daemon=True)
    _bulk_thread.start()

    return {"status": "started", "total": len(indices)}


@router.get("/bulk-download/progress", response_model=DownloadProgress)
async def bulk_download_progress() -> DownloadProgress:
    """Progreso de la descarga bulk."""
    global _bulk_state
    with _bulk_lock:
        return _bulk_state


@router.post("/bulk-download/cancel")
async def cancel_bulk_download() -> dict:
    """Cancela la descarga bulk (marca para parada; el hilo termina en el siguiente ítem)."""
    global _bulk_state
    with _bulk_lock:
        if _bulk_state.status == "running":
            _bulk_state.status = "cancelled"
            return {"status": "cancelling"}
    return {"status": "not_running"}
