"""Endpoints de catálogo: clases, subclases y (futuro) monstruos."""

from __future__ import annotations

from fastapi import APIRouter, Query

# D2: Importar SOLO del adaptador
from ..engine_adapter import list_classes as adapter_list_classes
from ..engine_adapter import list_subclasses as adapter_list_subclasses

router = APIRouter(tags=["catalog"])


@router.get("/catalog/classes")
async def list_classes() -> dict:
    """
    Lista todas las clases con sus subclases.

    Fuente: PARTY_TEMPLATES_BY_CLASS (registro del motor).
    No se copian a mano; se leen programáticamente.
    """
    return adapter_list_classes()


@router.get("/catalog/subclasses")
async def list_subclasses_endpoint(
    class_key: str = Query(..., description="Clave de la clase (ej. fighter)"),
) -> dict:
    """
    Lista las subclases de una clase específica.
    """
    return adapter_list_subclasses(class_key)
