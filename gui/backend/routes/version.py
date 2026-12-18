"""Endpoint de versión de la app y del motor."""

from __future__ import annotations

from fastapi import APIRouter

from .. import __about__

router = APIRouter(tags=["version"])


@router.get("/version")
async def get_version() -> dict:
    """Versión de la app GUI y del motor dnd_sim."""
    return {
        "app": __about__.__version__,
        "engine": __about__.__version__,
        "name": __about__.__app_name__,
    }
