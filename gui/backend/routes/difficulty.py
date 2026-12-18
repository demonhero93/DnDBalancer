"""Endpoint de dificultad oficial (presupuesto de XP por nivel, SRD 5.2.1).

GET  /api/difficulty/xp-budget   -> tabla completa de presupuesto por nivel.
POST /api/difficulty/            -> recibe niveles del grupo y monstruos,
                                    devuelve XP total, presupuestos, etiqueta y posición.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(tags=["difficulty"])

_XP_BUDGET_PATH = Path(__file__).resolve().parent.parent / "xp_budget.json"

# CR -> XP (SRD 5.2.1). Valores transcritos; procedencia no verificada online
# (la URL indicada no sirve el documento SRD; ver _TABLA_CONSULTADA_OFICIAL).
_CR_TO_XP: dict[str, int] = {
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
}

_LABELS = ("Low", "Moderate", "High", "Above High")
_LABELS_ES = ("Baja", "Moderada", "Alta", "Superior a Alta")


_TABLA_CONSULTADA_OFICIAL = {
    "consultada": False,
    "fuente": "SRD 5.2.1 (D&D 2024 rules revision) - no verificado online",
    "url": "https://dnd.wizards.com/articles/features/rules-and-rules-updates-5-2",
    "fecha_consulta": "2025",
    "nota": "URL no devolve el documento SRD 5.2.1 (redirige a inicio) y la consulta web falló. "
    "Tabla transcrita del repositorio existente; fecha corregida a 2025 (SRD 5.2.1 es de 2025).",
}


def _load_xp_budget() -> dict[str, Any]:
    with open(_XP_BUDGET_PATH, encoding="utf-8") as f:
        return json.load(f)


def _budget_for_level(level: int) -> dict[str, int]:
    levels = _load_xp_budget()["levels"]
    key = str(min(max(level, 1), 20))
    return levels[key]


def _xp_from_monster(monster: dict[str, Any]) -> int:
    if "xp" in monster and monster["xp"] is not None:
        return int(monster["xp"])
    cr = str(monster.get("cr", ""))
    if cr in _CR_TO_XP:
        return _CR_TO_XP[cr]
    raise HTTPException(status_code=400, detail=f"CR desconocido o sin xp: {cr!r}")


class DifficultyRequest(BaseModel):
    party_levels: list[int] = Field(..., min_length=1, example=[1, 3, 5])
    monsters: list[dict[str, Any]] = Field(default_factory=list, example=[{"cr": "1/4", "count": 1}])


class DifficultyResponse(BaseModel):
    xp_total: int
    party_xp_budget: dict[str, int]
    xp_per_level: list[dict[str, Any]]
    label: str
    label_es: str
    position: int


@router.get("/difficulty/xp-budget")
async def get_xp_budget() -> dict[str, Any]:
    """Devuelve la tabla completa de presupuesto de XP por nivel (xp_budget.json)."""
    data = _load_xp_budget()
    return {
        "tabla": data,
        "tabla_consultada_oficial": _TABLA_CONSULTADA_OFICIAL,
    }


@router.post("/difficulty/", response_model=DifficultyResponse)
async def calculate_difficulty(req: DifficultyRequest) -> DifficultyResponse:
    """Calcula dificultad oficial de un encuentro.

    Recibe niveles del grupo (party_levels) y monstruos (con cr o xp + count).
    Devuelve XP total, presupuesto del grupo (suma por nivel), etiqueta y posición.
    """
    # Presupuesto del grupo = suma de presupuestos por nivel (niveles mixtos = suma).
    party_budget = {"low": 0, "moderate": 0, "high": 0}
    xp_per_level: list[dict[str, Any]] = []
    for lvl in req.party_levels:
        b = _budget_for_level(lvl)
        party_budget["low"] += b["low"]
        party_budget["moderate"] += b["moderate"]
        party_budget["high"] += b["high"]
        xp_per_level.append({"level": lvl, **b})

    # XP total = suma de xp * count por monstruo.
    xp_total = 0
    for m in req.monsters:
        count = int(m.get("count", 1))
        xp_total += _xp_from_monster(m) * count

    # Etiqueta = presupuesto más bajo cuyo umbral cubre el XP total.
    # position: 0=Low,1=Moderate,2=High,3=Above High.
    if xp_total <= party_budget["low"]:
        label, label_es, position = _LABELS[0], _LABELS_ES[0], 0
    elif xp_total <= party_budget["moderate"]:
        label, label_es, position = _LABELS[1], _LABELS_ES[1], 1
    elif xp_total <= party_budget["high"]:
        label, label_es, position = _LABELS[2], _LABELS_ES[2], 2
    else:
        label, label_es, position = _LABELS[3], _LABELS_ES[3], 3

    return DifficultyResponse(
        xp_total=xp_total,
        party_xp_budget=party_budget,
        xp_per_level=xp_per_level,
        label=label,
        label_es=label_es,
        position=position,
    )
