"""Endpoints de catálogo: clases, subclases y (futuro) monstruos."""

from __future__ import annotations

import httpx
from fastapi import APIRouter, Query

# D2: Importar SOLO del adaptador
from ..engine_adapter import list_classes as adapter_list_classes
from ..engine_adapter import list_subclasses as adapter_list_subclasses

router = APIRouter(tags=["catalog"])

# URL base de la API D&D 2024
DND_2024_API_BASE = "https://www.dnd5eapi.co/api/2024"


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


@router.get("/catalog/races")
async def search_races(name: str = Query(..., description="Nombre de la raza a buscar")) -> dict:
    """
    Busca una raza en la API D&D 2024.

    Devuelve el nombre y key si existe, o error si no se encuentra.
    """
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(f"{DND_2024_API_BASE}/species")
            if response.status_code != 200:
                return {"error": "Error al consultar API D&D 2024", "found": False}

            data = response.json()
            races = data.get("results", [])

            # Buscar coincidencia (case-insensitive)
            name_lower = name.lower()
            for race in races:
                if race.get("name", "").lower() == name_lower:
                    return {
                        "found": True,
                        "name": race.get("name"),
                        "key": race.get("index", ""),
                    }

            return {"found": False, "error": "No encontrada en la API D&D 2024", "name": name}
    except Exception as e:
        return {"found": False, "error": f"Error de conexión: {str(e)}", "name": name}


@router.get("/catalog/backgrounds")
async def search_backgrounds(name: str = Query(..., description="Nombre del trasfondo a buscar")) -> dict:
    """
    Busca un trasfondo en la API D&D 2024.

    Devuelve el nombre y key si existe, o error si no se encuentra.
    """
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(f"{DND_2024_API_BASE}/backgrounds")
            if response.status_code != 200:
                return {"error": "Error al consultar API D&D 2024", "found": False}

            data = response.json()
            backgrounds = data.get("results", [])

            # Buscar coincidencia (case-insensitive)
            name_lower = name.lower()
            for bg in backgrounds:
                if bg.get("name", "").lower() == name_lower:
                    return {
                        "found": True,
                        "name": bg.get("name"),
                        "key": bg.get("index", ""),
                    }

            return {"found": False, "error": "No encontrada en la API D&D 2024", "name": name}
    except Exception as e:
        return {"found": False, "error": f"Error de conexión: {str(e)}", "name": name}
