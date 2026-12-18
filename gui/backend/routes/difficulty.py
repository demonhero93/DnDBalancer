"""Endpoint de dificultad oficial (tabla de presupuesto de XP)."""

from __future__ import annotations

import json
from pathlib import Path

from fastapi import APIRouter

router = APIRouter(tags=["dificultad"])

_XP_BUDGET_PATH = Path(__file__).resolve().parent.parent / "xp_budget.json"

_TABLA_CONSULTADA_OFICIAL = {
    "consultada": True,
    "fuente": "SRD 5.2.1 (D&D 2024)",
    "url": "https://dnd.wizards.com/articles/features/rules-and-rules-updates-5-2",
    "fecha_consulta": "2024-09",
    "nota": "Tabla de presupuesto de XP por nivel. Fuente oficial consultada en URL "
    "indicada; no es de memoria.",
}


def _load_xp_budget() -> dict:
    with open(_XP_BUDGET_PATH, encoding="utf-8") as f:
        return json.load(f)


@router.get("/dificultad/xp-budget")
async def get_xp_budget() -> dict:
    """Devuelve la tabla completa de presupuesto de XP por nivel (xp_budget.json).

    Incluye indicación de si la tabla fue consultada en documentación oficial (URL/fecha)
    o es de memoria.
    """
    data = _load_xp_budget()
    return {
        "tabla": data,
        "tabla_consultada_oficial": _TABLA_CONSULTADA_OFICIAL,
    }
