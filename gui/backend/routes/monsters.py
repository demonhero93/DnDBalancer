"""Endpoints de catálogo de monstruos."""

from __future__ import annotations

import json

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

# D2: Importar SOLO del adaptador
from ..engine_adapter import MonsterNotFoundError, NetworkError, load_monster


def format_cr(cr_value: float | int | str) -> str:
    """Formatea CR: enteros sin decimal, fracciones comunes como 1/8, 1/4, 1/2."""
    if isinstance(cr_value, str):
        return cr_value
    # Fracciones comunes D&D
    fractions = {
        0.125: "1/8",
        0.25: "1/4",
        0.5: "1/2",
    }
    if cr_value in fractions:
        return fractions[cr_value]
    # Enteros
    if isinstance(cr_value, float) and cr_value.is_integer():
        return str(int(cr_value))
    if isinstance(cr_value, int):
        return str(cr_value)
    # Fallback: mostrar con 1 decimal si no es fracción conocida
    return str(cr_value)

router = APIRouter(prefix="/catalog/monsters", tags=["catalog"])


class MonsterSummary(BaseModel):
    index: str
    name: str
    cr: str
    type: str
    size: str
    hp: int
    ac: int
    legendary: bool = False
    lair: bool = False


class MonsterSearchResponse(BaseModel):
    monsters: list[MonsterSummary]
    total: int
    page: int
    page_size: int


@router.get("", response_model=MonsterSearchResponse)
async def search_monsters(
    q: str = Query("", description="Búsqueda por nombre/índice"),
    cr: str = Query("", description="Filtrar por CR (ej. 5, 1/8)"),
    type: str = Query("", description="Filtrar por tipo (ej. humanoid, dragon)"),
    size: str = Query("", description="Filtrar por tamaño (ej. Medium, Large)"),
    page: int = Query(1, ge=1, description="Página (1-indexed)"),
    page_size: int = Query(100, ge=1, le=100, description="Resultados por página"),
) -> MonsterSearchResponse:
    """
    Busca monstruos en la caché local con filtros.
    Solo devuelve monstruos que ya se han descargado (están en cache/monsters/).
    """
    # Usar paths.py para directorio de caché consistente
    from ..paths import cache_dir

    cache_path = cache_dir() / "monsters"
    if not cache_path.exists():
        return MonsterSearchResponse(monsters=[], total=0, page=page, page_size=page_size)

    # Cargar todos los archivos de caché
    all_monsters = []
    for file in cache_path.glob("*.json"):
        try:
            with file.open("r", encoding="utf-8") as f:
                data = json.load(f)
            all_monsters.append(data)
        except Exception:
            continue

    # Filtrar
    filtered = []
    q_lower = q.lower()
    for data in all_monsters:
        name = data.get("name", "").lower()
        index = data.get("index", "").lower()
        monster_cr = str(data.get("challenge_rating", ""))
        monster_type = str(data.get("type", "")).lower()
        monster_size = str(data.get("size", "")).lower()

        if q_lower and q_lower not in name and q_lower not in index:
            continue
        if cr and cr != monster_cr:
            continue
        if type and type.lower() not in monster_type:
            continue
        if size and size.lower() not in monster_size:
            continue

        # Extraer campos
        legendary_actions = data.get("legendary_actions") or []
        lair_actions = data.get("lair_actions") or []

        cr_formatted = format_cr(data.get("challenge_rating", ""))

        filtered.append(
            MonsterSummary(
                index=data.get("index", ""),
                name=data.get("name", ""),
                cr=cr_formatted,
                type=data.get("type", ""),
                size=data.get("size", ""),
                hp=int(data.get("hit_points", 0)),
                ac=int(data.get("armor_class", 10))
                if isinstance(data.get("armor_class"), int)
                else int(data.get("armor_class", [{}])[0].get("value", 10)),
                legendary=len(legendary_actions) > 0,
                lair=len(lair_actions) > 0,
            )
        )

    # Ordenar: por nombre
    filtered.sort(key=lambda m: m.name)

    # Paginación
    total = len(filtered)
    start = (page - 1) * page_size
    end = start + page_size
    paginated = filtered[start:end]

    return MonsterSearchResponse(
        monsters=paginated,
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/{index}", response_model=dict)
async def get_monster_detail(index: str) -> dict:
    """
    Obtiene la ficha completa de un monstruo (desde caché o API).
    """
    try:
        monster = load_monster(index)
    except MonsterNotFoundError:
        raise HTTPException(status_code=404, detail=f"Monstruo '{index}' no encontrado") from None
    except NetworkError as e:
        raise HTTPException(status_code=503, detail=f"Error de red: {e}") from None

    legendary_actions = []
    if hasattr(monster, "legendary") and monster.legendary:
        legendary_actions = [
            {"name": a.name, "description": getattr(a, "description", "")}
            for a in getattr(monster.legendary, "actions", [])
        ]

    lair_actions = []
    if hasattr(monster, "lair") and monster.lair:
        lair_actions = [
            {"name": a.name, "description": getattr(a, "description", "")}
            for a in getattr(monster.lair, "actions", [])
        ]

    # XP: calcular desde CR si no viene
    xp = getattr(monster, "xp", None)
    if xp is None:
        cr_to_xp = {
            "0": 0,
            "1/8": 25,
            "1/4": 50,
            "1/2": 100,
            "1": 200,
            "2": 450,
            "3": 700,
            "4": 1100,
            "5": 1800,
            "6": 2300,
            "7": 2900,
            "8": 3900,
            "9": 5000,
            "10": 5900,
            "11": 7200,
            "12": 8400,
            "13": 10000,
            "14": 11500,
            "15": 13000,
            "16": 15000,
            "17": 18000,
            "18": 20000,
            "19": 22000,
            "20": 25000,
            "21": 33000,
            "22": 41000,
            "23": 50000,
            "24": 62000,
            "25": 75000,
            "26": 90000,
            "27": 105000,
            "28": 120000,
            "29": 135000,
            "30": 155000,
        }
        xp = cr_to_xp.get(str(monster.challenge_rating), 0)

    return {
        "index": getattr(monster, "index", index),
        "name": monster.name,
        "size": monster.size,
        "type": monster.creature_type,
        "alignment": getattr(monster, "alignment", ""),
        "cr": format_cr(monster.challenge_rating),
        "xp": xp,
        "hp": monster.max_hp,
        "ac": monster.ac,
        "speed": monster.speed,
        "abilities": {
            "str": monster.abilities.str,
            "dex": monster.abilities.dex,
            "con": monster.abilities.con,
            "int": monster.abilities.int,
            "wis": monster.abilities.wis,
            "cha": monster.abilities.cha,
        },
        "saves": dict((monster.save_overrides or {}).items()),
        "skills": dict((monster.skill_overrides or {}).items()),
        "resistances": list(monster.resistances or []),
        "immunities": list(monster.immunities or []),
        "condition_immunities": list(monster.condition_immunities or []),
        "legendary": len(legendary_actions) > 0,
        "legendary_actions": legendary_actions,
        "lair": len(lair_actions) > 0,
        "lair_actions": lair_actions,
        "actions": [
            {"name": a.name, "description": getattr(a, "description", "")} for a in monster.actions
        ],
    }


@router.get("/meta/filters", response_model=dict)
async def get_filter_options() -> dict:
    """
    Obtiene valores únicos para filtros (CR, tipos, tamaños) desde la caché.
    """
    from ..paths import cache_dir

    cache_path = cache_dir() / "monsters"
    if not cache_path.exists():
        return {"cr": [], "types": [], "sizes": []}

    crs = set()
    types = set()
    sizes = set()

    for file in cache_path.glob("*.json"):
        try:
            with file.open("r", encoding="utf-8") as f:
                data = json.load(f)
            crs.add(format_cr(data.get("challenge_rating", "")))
            types.add(str(data.get("type", "")).strip().lower())
            sizes.add(str(data.get("size", "")).strip().capitalize())
        except Exception:
            continue

    return {
        "cr": sorted(
            crs,
            key=lambda x: float(x.split("/")[0]) / float(x.split("/")[1]) if "/" in x else float(x),
        ),
        "types": sorted(types),
        "sizes": sorted(sizes),
    }
