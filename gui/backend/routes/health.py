"""Endpoint de health check."""

from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check() -> dict:
    """Health check simple para balanceadores y monitoreo."""
    return {"status": "ok"}


@router.get("/ready")
async def readiness_check() -> dict:
    """Health check de ready - verifica frontend disponible."""
    from ..paths import static_dir
    return {
        "status": "ok" if static_dir().exists() else "degraded",
        "frontend_available": static_dir().exists(),
        "api": "ok"
    }
