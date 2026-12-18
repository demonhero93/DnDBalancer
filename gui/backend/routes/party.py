"""Endpoints para generación de grupos de PJ."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

# D2: Importar SOLO del adaptador
from ..engine_adapter import (
    list_classes,
    list_subclasses,
)

router = APIRouter(prefix="/party", tags=["party"])


PartyMode = Literal["manual", "random", "diverse", "by_class", "by_subclass"]


class PartyMemberInput(BaseModel):
    class_key: str
    subclass_key: str
    level: int = Field(ge=1, le=20, default=5)
    overrides: dict = Field(default_factory=dict)


class PartyGenerateRequest(BaseModel):
    mode: PartyMode = "random"
    size: int = Field(ge=1, le=10, default=4)
    class_key: str | None = None
    subclass_keys: list[str] = Field(default_factory=list)
    members: list[PartyMemberInput] = Field(default_factory=list)
    seed: int = Field(default=1, ge=0, le=2147483647)
    reckless_p: float = Field(default=0.5, ge=0.0, le=1.0)
    charge_p: float = Field(default=0.5, ge=0.0, le=1.0)


class PartyMemberOutput(BaseModel):
    name: str
    class_key: str
    subclass_key: str
    level: int
    hp: int
    max_hp: int
    ac: int
    abilities: dict
    attacks: list[dict]
    class_applied: bool = False


class PartyGenerateResponse(BaseModel):
    mode: PartyMode
    seed: int
    party_seed: int
    members: list[PartyMemberOutput]
    # Receta para reconstruir el grupo en el worker (paridad CLI)
    recipe: dict


@router.post("/generate", response_model=PartyGenerateResponse)
async def generate_party(request: PartyGenerateRequest) -> PartyGenerateResponse:
    """
    Genera un grupo de PJ según el modo especificado.
    Usa semilla maestra directa (paridad CLI): seed -> rng = random.Random(seed).
    Devuelve el grupo Y la receta para que el worker lo reconstruya.
    """
    # Validaciones
    if request.mode == "by_class" and not request.class_key:
        raise HTTPException(status_code=400, detail="class_key requerido para modo by_class")
    if request.mode == "by_subclass" and not request.subclass_keys:
        raise HTTPException(status_code=400, detail="subclass_keys requerido para modo by_subclass")
    if request.mode == "manual" and not request.members:
        raise HTTPException(status_code=400, detail="members requerido para modo manual")

    # Validar clase/subclase en modo manual
    if request.mode == "manual":
        classes_data = list_classes()
        class_keys = [c["key"] for c in classes_data["classes"]]
        for m in request.members:
            if m.class_key not in class_keys:
                raise HTTPException(status_code=400, detail=f"Clase desconocida: {m.class_key}")
            class_data = [c for c in classes_data["classes"] if c["key"] == m.class_key][0]
            sub_keys = [s["key"] for s in class_data["subclasses"]]
            if m.subclass_key not in sub_keys:
                raise HTTPException(
                    status_code=400, detail=f"Subclase desconocida: {m.subclass_key}"
                )

    # Receta completa para el worker (paridad CLI)
    recipe = {
        "mode": request.mode,
        "size": request.size,
        "class_key": request.class_key,
        "subclass_keys": request.subclass_keys,
        "members": [m.model_dump() for m in request.members],
        "seed": request.seed,
        "reckless_p": request.reckless_p,
        "charge_p": request.charge_p,
    }

    # Construir grupo para respuesta (UI) usando la misma lógica
    from ..engine_adapter import build_party_from_recipe

    try:
        party = build_party_from_recipe(
            mode=request.mode,
            size=request.size,
            class_key=request.class_key,
            subclass_keys=request.subclass_keys,
            members=[m.model_dump() for m in request.members],
            seed=request.seed,
            reckless_p=request.reckless_p,
            charge_p=request.charge_p,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    # Serializar miembros
    from ..engine_adapter import Attack

    members_out = [
        PartyMemberOutput(
            name=pj.name,
            class_key=getattr(pj, "_class_key", ""),
            subclass_key=getattr(pj, "_subclass_key", ""),
            level=pj.level,
            hp=pj.max_hp,
            max_hp=pj.max_hp,
            ac=pj.ac,
            abilities={
                "str": pj.abilities.str,
                "dex": pj.abilities.dex,
                "con": pj.abilities.con,
                "int": pj.abilities.int,
                "wis": pj.abilities.wis,
                "cha": pj.abilities.cha,
            },
            attacks=[
                {
                    "name": a.name,
                    "damage": a.damage,
                    "ability": a.ability,
                    "range": a.range_type.value,
                }
                for a in pj.attacks
                if isinstance(a, Attack)
            ],
            class_applied=True,
        )
        for pj in party
    ]

    return PartyGenerateResponse(
        mode=request.mode,
        seed=request.seed,
        party_seed=request.seed,
        members=members_out,
        recipe=recipe,
    )


@router.get("/templates")
async def get_templates() -> dict:
    """
    Devuelve todas las plantillas disponibles para modo manual.
    Formato compatible con tests existentes: {"templates": {...}}
    """
    data = list_classes()
    # Convertir formato {"classes": [...]} a {"templates": {class_key: {...}}}
    templates = {}
    for c in data["classes"]:
        base = c["base_subclass"]
        subclasses = {s["key"]: {"name": s["name"]} for s in c["subclasses"]}
        templates[c["key"]] = {
            "base": {"name": c["name"], "subclass": base} if base else None,
            "subclasses": subclasses,
        }
    return {"templates": templates}


# Re-export catalog endpoints (classes/subclasses) using adapter
@router.get("/classes")
async def get_classes() -> dict:
    return list_classes()


@router.get("/subclasses")
async def get_subclasses(class_key: str) -> dict:
    return list_subclasses(class_key)
