"""Endpoints de catálogo: clases, subclases y (futuro) monstruos."""

from __future__ import annotations

import unicodedata
from typing import Literal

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


# =============================================================================
# Fase 8: verificación de raza/trasfondo contra la API D&D 2024 (proxy + caché)
# =============================================================================

# Caché de sesión: índice y detalle se piden una sola vez.
_ORIGIN_LIST_CACHE: dict[str, list[dict]] = {}
_ORIGIN_DETAIL_CACHE: dict[str, dict] = {}

# party_templates guarda raza/trasfondo en español y la API solo expone inglés
# (`?lang=es` no traduce species/backgrounds: comprobado, devuelve nombres en
# inglés). Alias normalizados ES -> index de la API para los valores de plantilla.
_ES_ALIASES: dict[str, dict[str, str]] = {
    "race": {
        "humano": "human",
        "mediano": "halfling",
        "enano": "dwarf",
        "elfo": "elf",
        "gnomo": "gnome",
    },
    "background": {
        "soldado": "soldier",
        "acolito": "acolyte",
        "sabio": "sage",
    },
}
_ORIGIN_COLLECTIONS: dict[str, str] = {"race": "species", "background": "backgrounds"}


def _normalize(text: str) -> str:
    """trim + minúsculas + sin tildes (para comparar con index y name)."""
    decomposed = unicodedata.normalize("NFD", text.strip().lower())
    return "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")


async def _origin_list(collection: str) -> list[dict]:
    if collection not in _ORIGIN_LIST_CACHE:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(f"{DND_2024_API_BASE}/{collection}")
            response.raise_for_status()
            _ORIGIN_LIST_CACHE[collection] = response.json().get("results", [])
    return _ORIGIN_LIST_CACHE[collection]


async def _origin_detail(collection: str, index: str) -> dict:
    url = f"{DND_2024_API_BASE}/{collection}/{index}"
    if url not in _ORIGIN_DETAIL_CACHE:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            response.raise_for_status()
            _ORIGIN_DETAIL_CACHE[url] = response.json()
    return _ORIGIN_DETAIL_CACHE[url]


def _match_entry(items: list[dict], target: str) -> dict | None:
    for item in items:
        if target in {_normalize(str(item.get("index", ""))), _normalize(str(item.get("name", "")))}:
            return item
    return None


@router.get("/catalog/origin")
async def search_origin(
    kind: Literal["race", "background"],
    name: str = Query(..., description="Nombre de raza o trasfondo a verificar"),
) -> dict:
    """
    Verifica raza/trasfondo contra la API D&D 2024 y devuelve sus rasgos (Fase 8).

    - kind: "race" (species) o "background" (backgrounds); 422 si no.
    - name: se normaliza (trim, minúsculas, sin tildes) y se compara con el
      `index` y el `name` de la colección; si no coincide, se intenta el alias
      ES->EN de los valores de plantilla.

    Devuelve siempre HTTP 200:
      {"status": "found",     "traits": [nombres]} -> sustituir rasgos de ese origen
      {"status": "not_found", "traits": []}        -> quitar rasgos, campo en rojo
      {"status": "error",     "traits": []}        -> red/timeout: conservar, sin rojo
    """
    collection = _ORIGIN_COLLECTIONS[kind]
    target = _normalize(name)
    if not target:
        return {"status": "not_found", "traits": []}
    try:
        items = await _origin_list(collection)
        entry = _match_entry(items, target)
        if entry is None:
            alias = _ES_ALIASES[kind].get(target)
            if alias:
                entry = _match_entry(items, alias)
        if entry is None:
            return {"status": "not_found", "traits": []}
        detail = await _origin_detail(collection, str(entry.get("index", "")))
        raw = detail.get("traits") or []
        traits = [
            (t.get("name", "") if isinstance(t, dict) else str(t)) for t in raw
        ]
        return {
            "status": "found",
            "traits": [t for t in traits if t],
            "key": entry.get("index", ""),
        }
    except Exception:
        # Nunca 500: el front lo trata como "sin verificar" (sin rojo)
        return {"status": "error", "traits": []}
