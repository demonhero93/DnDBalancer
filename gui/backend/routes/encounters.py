"""Endpoints para CRUD de encuentros (guardar/cargar JSON schema v1).

D4: CRUD desactivado por defecto (feature flag ENABLE_ENCOUNTERS_CRUD=false).
"""

from __future__ import annotations

import json
import os
import re
import uuid
from datetime import datetime
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, File, HTTPException, UploadFile
from pydantic import BaseModel, Field

from ..paths import saves_dir

# D4: Feature flag - CRUD desactivado por defecto
ENABLE_ENCOUNTERS_CRUD = os.environ.get("ENABLE_ENCOUNTERS_CRUD", "false").lower() == "true"


def _check_crud_enabled() -> None:
    if not ENABLE_ENCOUNTERS_CRUD:
        raise HTTPException(
            status_code=403,
            detail="Endpoints de encuentros desactivados. Establece ENABLE_ENCOUNTERS_CRUD=true para habilitar.",  # noqa: E501
        )


router = APIRouter(prefix="/encounters", tags=["encounters"])

SCHEMA_VERSION = 1

# Ids de encuentro: solo [A-Za-z0-9_-]. Corta path traversal (A7).
_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")

# Modelos para validación


class AbilitiesModel(BaseModel):
    str_: int = Field(ge=1, le=30, default=10, alias="str")
    dex: int = Field(ge=1, le=30, default=10)
    con: int = Field(ge=1, le=30, default=10)
    int_: int = Field(ge=1, le=30, default=10, alias="int")
    wis: int = Field(ge=1, le=30, default=10)
    cha: int = Field(ge=1, le=30, default=10)


class AttackOverride(BaseModel):
    name: str
    damage_die: str
    ability: Literal["str", "dex", "con", "int", "wis", "cha"]
    range: Literal["melee", "ranged", "reach"]


class CharacterOverrides(BaseModel):
    name: str | None = None
    abilities: AbilitiesModel | None = None
    max_hp: int | None = Field(default=None, ge=1)
    ac: int | None = Field(default=None, ge=1)
    save_proficiencies: list[str] | None = None
    skill_proficiencies: list[str] | None = None
    skill_expertise: list[str] | None = None
    attacks: list[AttackOverride] | None = None


class PartyMember(BaseModel):
    class_key: str = Field(alias="class")
    subclass_key: str = Field(alias="subclass")
    level: int = Field(ge=1, le=20)
    overrides: CharacterOverrides = Field(default_factory=CharacterOverrides)


class PartyConfig(BaseModel):
    mode: Literal["manual", "random", "diverse", "by_class", "by_subclass"]
    class_filter: str | None = None
    subclass_keys: list[str] = Field(default_factory=list)
    members: list[PartyMember]


class EnemySpec(BaseModel):
    index: str
    count: int = Field(ge=1, le=20)


class SimulationConfig(BaseModel):
    n: int = Field(ge=1, le=100000, default=1000)
    show_first_combat: bool = True
    legendary_p: float = Field(ge=0.0, le=1.0, default=1.0)
    resistance_p: float = Field(ge=0.0, le=1.0, default=1.0)
    legendary_points: int | None = None
    reckless_p: float = Field(ge=0.0, le=1.0, default=0.5)
    charge_p: float = Field(ge=0.0, le=1.0, default=0.5)
    utility_p: float = Field(ge=0.0, le=1.0, default=0.05)


class EncounterBase(BaseModel):
    schema: int = SCHEMA_VERSION
    name: str
    seed: int = Field(ge=0, le=2147483647)
    party: PartyConfig
    enemies: list[EnemySpec]
    simulation: SimulationConfig
    results: dict | None = None
    engine_version: str | None = None
    templates_version: str | None = None


class EncounterCreate(EncounterBase):
    pass


class EncounterUpdate(BaseModel):
    name: str | None = None
    party: PartyConfig | None = None
    enemies: list[EnemySpec] | None = None
    simulation: SimulationConfig | None = None


class EncounterResponse(BaseModel):
    id: str
    schema: int
    name: str
    seed: int
    party: PartyConfig
    enemies: list[EnemySpec]
    simulation: SimulationConfig
    results: dict | None
    engine_version: str | None
    templates_version: str | None
    created_at: datetime
    updated_at: datetime


# Almacén en memoria (en producción usar BD)
_encounters: dict[str, dict] = {}


def _validate_enemies(enemies: list[EnemySpec]) -> None:
    total = sum(e.count for e in enemies)
    if total > 20:
        raise HTTPException(status_code=400, detail=f"Máximo 20 enemigos, recibido {total}")


def _get_saves_path() -> Path:
    return saves_dir()


def _encounter_file(encounter_id: str) -> Path:
    """Ruta del JSON de un encuentro. Rechaza ids maliciosos (400)."""
    if not _ID_RE.match(encounter_id):
        raise HTTPException(status_code=400, detail="Id de encuentro inválido")
    path = (_get_saves_path() / f"{encounter_id}.json").resolve()
    if path.parent != _get_saves_path().resolve():  # defensa en profundidad
        raise HTTPException(status_code=400, detail="Id de encuentro inválido")
    return path


def _load_encounter_from_file(encounter_id: str) -> dict:
    path = _encounter_file(encounter_id)
    if not path.exists():
        raise HTTPException(status_code=404, detail="Encuentro no encontrado")
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save_encounter_to_file(encounter_id: str, data: dict) -> None:
    path = _encounter_file(encounter_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@router.post("", response_model=EncounterResponse, status_code=201)
async def create_encounter(encounter: EncounterCreate) -> EncounterResponse:
    """Crea un nuevo encuentro y lo guarda en disco."""
    _check_crud_enabled()
    _validate_enemies(encounter.enemies)

    encounter_id = str(uuid.uuid4())[:8]
    now = datetime.now()

    data = encounter.model_dump()
    data.update(
        {
            "id": encounter_id,
            "created_at": now.isoformat(),
            "updated_at": now.isoformat(),
        }
    )

    _encounters[encounter_id] = data
    _save_encounter_to_file(encounter_id, data)

    return EncounterResponse(**data)


@router.get("", response_model=list[EncounterResponse])
async def list_encounters() -> list[EncounterResponse]:
    """Lista todos los encuentros guardados."""
    _check_crud_enabled()
    # Cargar desde disco si no están en memoria
    saves_path = _get_saves_path()
    if saves_path.exists():
        for file in saves_path.glob("*.json"):
            eid = file.stem
            if eid not in _encounters:
                with file.open("r", encoding="utf-8") as f:
                    _encounters[eid] = json.load(f)

    result = []
    for data in _encounters.values():
        result.append(EncounterResponse(**data))
    result.sort(key=lambda x: x.updated_at, reverse=True)
    return result


@router.get("/{encounter_id}", response_model=EncounterResponse)
async def get_encounter(encounter_id: str) -> EncounterResponse:
    """Obtiene un encuentro por ID."""
    _check_crud_enabled()
    if encounter_id in _encounters:
        data = _encounters[encounter_id]
    else:
        data = _load_encounter_from_file(encounter_id)
        _encounters[encounter_id] = data
    return EncounterResponse(**data)


@router.put("/{encounter_id}", response_model=EncounterResponse)
async def update_encounter(encounter_id: str, update: EncounterUpdate) -> EncounterResponse:
    """Actualiza un encuentro existente."""
    _check_crud_enabled()
    if encounter_id in _encounters:
        data = _encounters[encounter_id]
    else:
        data = _load_encounter_from_file(encounter_id)

    # Aplicar actualizaciones parciales
    update_dict = update.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        if key in ("party", "enemies", "simulation") and value is not None or value is not None:
            data[key] = value

    if "enemies" in data:
        _validate_enemies([EnemySpec(**e) for e in data["enemies"]])

    data["updated_at"] = datetime.now().isoformat()
    _encounters[encounter_id] = data
    _save_encounter_to_file(encounter_id, data)

    return EncounterResponse(**data)


@router.delete("/{encounter_id}")
async def delete_encounter(encounter_id: str) -> dict:
    """Elimina un encuentro."""
    _check_crud_enabled()
    path = _encounter_file(encounter_id)
    if path.exists():
        path.unlink()
    _encounters.pop(encounter_id, None)
    return {"deleted": True, "id": encounter_id}


@router.post("/validate", response_model=dict)
async def validate_encounter(encounter: EncounterCreate) -> dict:
    """Valida un encuentro sin guardarlo."""
    _check_crud_enabled()
    _validate_enemies(encounter.enemies)
    return {"valid": True, "message": "Encuentro válido"}


@router.post("/migrate", response_model=dict)
async def migrate_encounter(file: UploadFile = File(...)) -> dict:  # noqa: B008
    """Migra un encuentro de versión antigua a schema actual."""
    _check_crud_enabled()
    content = await file.read()
    try:
        data = json.loads(content.decode("utf-8"))
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="JSON inválido") from None

    old_schema = data.get("schema", 0)
    if old_schema >= SCHEMA_VERSION:
        return {"migrated": False, "message": "Ya está en versión actual", "data": data}

    # Migración v0 -> v1 (ejemplo)
    if old_schema == 0:
        data["schema"] = SCHEMA_VERSION
        data["name"] = data.get("name", "Encuentro migrado")
        data["engine_version"] = "unknown"
        data["templates_version"] = "unknown"
        # Asegurar estructura party.members
        if "party" in data and "members" not in data["party"]:
            data["party"]["members"] = []

    return {"migrated": True, "from_schema": old_schema, "to_schema": SCHEMA_VERSION, "data": data}
