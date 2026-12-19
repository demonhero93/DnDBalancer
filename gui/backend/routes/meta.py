"""Endpoint de metadatos: límites y valores válidos (D12)."""

from __future__ import annotations

from fastapi import APIRouter

# D2: Importar del adaptador
from ..engine_adapter import get_limits

router = APIRouter(prefix="/meta", tags=["meta"])


@router.get("/limits")
async def get_limits_endpoint() -> dict:
    """
    Devuelve los límites y valores válidos oficiales (fuente única D12).
    Usado por el frontend para validación en tiempo real y por tests.
    """
    return get_limits()
