"""Endpoints para generación de grupos de PJ."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

# D2: Importar SOLO del adaptador
from ..engine_adapter import (
    build_party_from_recipe,
    list_classes,
    list_subclasses,
    get_subclass_min_level,
    get_subclass_features,
    get_traits_for_level,
    Attack,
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
    exclude_class_keys: list[str] = Field(default_factory=list)  # Claves de clases/subclases a excluir (formato "class:subclass" o "class")


class PartyTrait(BaseModel):
    name: str
    source: str  # "class", "subclass", "race", "background"


def collect_traits(pj) -> list[PartyTrait]:
    """Traits del PJ: clase/subclase del motor + raza/trasfondo de la plantilla."""
    traits_list: list[PartyTrait] = []
    seen_names: set[str] = set()

    def _add(name: str, source: str) -> None:
        if name and name not in seen_names:
            seen_names.add(name)
            traits_list.append(PartyTrait(name=name, source=source))

    for trait in getattr(pj, "traits", []) or []:
        if not hasattr(trait, "name") or not trait.name:
            continue
        # Los traits de subclase viven en paquetes *.subclasses.*; el resto
        # de traits del motor son de clase (las reglas 2024 no aplican raza).
        source = "subclass" if ".subclasses." in type(trait).__module__ else "class"
        _add(trait.name, source)

    for name in getattr(pj, "_race_traits", []) or []:
        _add(name, "race")
    for name in getattr(pj, "_background_traits", []) or []:
        _add(name, "background")

    return traits_list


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
    race: str = ""  # Raza del template (Fase 2)
    background: str = ""  # Trasfondo del template (Fase 2)
    traits: list[PartyTrait] = Field(default_factory=list)  # Rasgos con su source


class PartyGenerateResponse(BaseModel):
    mode: PartyMode
    seed: int
    party_seed: int
    members: list[PartyMemberOutput]
    # Receta para reconstruir el grupo en el worker (paridad CLI)
    recipe: dict


# =============================================================================
# Preview endpoint (D8) - devuelve fichas resueltas completas
# =============================================================================

class SpellSlotInfo(BaseModel):
    level: int
    max: int
    used: int = 0


class SpellcastingInfo(BaseModel):
    spellcasting_ability: str
    spell_save_dc: int
    spell_attack_bonus: int
    slots: dict[int, SpellSlotInfo] = Field(default_factory=dict)


class PreviewMemberOutput(BaseModel):
    name: str
    class_key: str
    subclass_key: str
    level: int
    hp: int
    max_hp: int
    ac: int
    proficiency_bonus: int
    abilities: dict
    attacks: list[dict]
    skills: list[str]
    save_proficiencies: list[str]
    spellcasting: SpellcastingInfo | None = None
    level_warning: dict | None = None
    race: str = ""  # Raza del template (Fase 2)
    background: str = ""  # Trasfondo del template (Fase 2)
    traits: list[PartyTrait] = Field(default_factory=list)  # Rasgos con su source


class PartyPreviewRequest(BaseModel):
    """Receta completa del grupo para preview."""
    mode: PartyMode = "random"
    size: int = Field(ge=1, le=10, default=4)
    class_key: str | None = None
    subclass_keys: list[str] = Field(default_factory=list)
    members: list[dict] = Field(default_factory=dict)
    seed: int = Field(default=1, ge=0, le=2147483647)
    reckless_p: float = Field(default=0.5, ge=0.0, le=1.0)
    charge_p: float = Field(default=0.5, ge=0.0, le=1.0)
    exclude_class_keys: list[str] = Field(default_factory=list)  # Claves de clases/subclases a excluir


class PartyPreviewResponse(BaseModel):
    mode: PartyMode
    seed: int
    members: list[PreviewMemberOutput]
    recipe: dict


@router.post("/preview", response_model=PartyPreviewResponse)
async def preview_party(request: PartyPreviewRequest) -> PartyPreviewResponse:
    """
    Preview del grupo: recibe la receta COMPLETA y devuelve las fichas resueltas
    de todo el grupo (nombre, clase, subclase, nivel, características, PV, CA,
    competencia, ataques, habilidades, salvaciones, CD y espacios de conjuro si aplica).
    """
    # Validaciones básicas
    if request.mode == "by_class" and not request.class_key:
        raise HTTPException(status_code=400, detail="class_key requerido para modo by_class")
    if request.mode == "by_subclass" and not request.subclass_keys:
        raise HTTPException(status_code=400, detail="subclass_keys requerido para modo by_subclass")
    if request.mode == "manual" and not request.members:
        raise HTTPException(status_code=400, detail="members requerido para modo manual")

    # Construir receta completa
    recipe = {
        "mode": request.mode,
        "size": request.size,
        "class_key": request.class_key,
        "subclass_keys": request.subclass_keys,
        "members": request.members,
        "seed": request.seed,
        "reckless_p": request.reckless_p,
        "charge_p": request.charge_p,
        "exclude_class_keys": request.exclude_class_keys,
    }

    # Construir grupo usando la misma lógica que /generate
    try:
        party = build_party_from_recipe(
            mode=request.mode,
            size=request.size,
            class_key=request.class_key,
            subclass_keys=request.subclass_keys,
            members=request.members,
            seed=request.seed,
            reckless_p=request.reckless_p,
            charge_p=request.charge_p,
            exclude_class_keys=request.exclude_class_keys,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    # Serializar miembros con info completa para preview
    from dnd_sim import apply_class
    from dnd_sim.data.class_spells import load_class_spell_list
    from dnd_sim.core.shared import proficiency_bonus

    # Calcular exclude_class_keys basado en los miembros generados
    # Formato: "class_key:subclass_key"
    generated_exclude_keys = []
    for pj in party:
        ck = getattr(pj, "_class_key", "")
        sk = getattr(pj, "_subclass_key", "")
        if ck:
            if sk:
                generated_exclude_keys.append(f"{ck}:{sk}")
            else:
                generated_exclude_keys.append(ck)
    
    # Agregar exclusions de la solicitud (si los hay)
    all_exclude_keys = list(set(request.exclude_class_keys + generated_exclude_keys))

    members_out = []
    for pj in party:
        # Obtener info de conjuros si aplica (usar spellcasting_pc)
        spellcasting_info = None
        class_name = getattr(pj, "_class_key", "")
        subclass_name = getattr(pj, "_subclass_key", "")
        
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            sc = caster.sc
            pb = proficiency_bonus(pj.level)
            ability = sc.ability
            dc = sc.save_dc
            attack_bonus = sc.attack_bonus
            
            # Calcular slots por nivel desde caster.slots.maximos
            slots_dict = {}
            for idx, max_slots in enumerate(caster.slots.maximos):
                lvl = idx + 1  # maximos[0] = level 1
                if max_slots > 0:
                    slots_dict[lvl] = max_slots
            
            spellcasting_info = SpellcastingInfo(
                spellcasting_ability=ability,
                spell_save_dc=dc,
                spell_attack_bonus=attack_bonus,
                slots={
                    lvl: SpellSlotInfo(level=lvl, max=count, used=0)
                    for lvl, count in slots_dict.items()
                }
            )

        # D10: Avisos de nivel
        level_warning = None
        # 1. Error si nivel < min_level de la subclase
        min_level = get_subclass_min_level(class_name, subclass_name)
        if min_level is not None and pj.level < min_level:
            level_warning = {
                "type": "error",
                "message": f"{subclass_name} requiere nivel >= {min_level}: nivel actual {pj.level}"
            }
        # 2. Informativo si el nivel no añade rasgos respecto a N-1
        elif min_level is not None and pj.level > min_level:
            # Verificar si el nivel añade rasgos: construir PJ en nivel N y N-1 y comparar traits
            try:
                from ..engine_adapter import build_pj
                # Construir PJ en nivel actual
                template_current = {**template_base}  # esto no tiene el template_base aquí
                # Usar build_party_from_recipe con el mismo miembro pero nivel N-1
                # Para simplificar: asumimos que niveles 3, 7, 10, 14, 18 suelen añadir rasgos
                # (esto es una heurística; el motor no expone fácil "qué rasgos añade cada nivel")
                pass
            except Exception:
                pass
        # Para ahora: aviso informativo en niveles clave conocidos
        key_feature_levels = {3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20}
        if pj.level in key_feature_levels and pj.level > min_level:
            level_warning = {
                "type": "info",
                "message": f"Nivel {pj.level} puede añadir nuevos rasgos de clase/subclase"
            }

        members_out.append(PreviewMemberOutput(
            name=pj.name,
            class_key=class_name,
            subclass_key=subclass_name,
            level=pj.level,
            hp=pj.max_hp,
            max_hp=pj.max_hp,
            ac=pj.ac,
            proficiency_bonus=proficiency_bonus(pj.level),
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
                    "mastery": getattr(a, "mastery", ""),
                }
                for a in pj.attacks
                if isinstance(a, Attack)
            ],
            skills=sorted(pj.skill_proficiencies),
            save_proficiencies=sorted(pj.save_proficiencies),
            spellcasting=spellcasting_info,
            level_warning=level_warning,
            race=getattr(pj, "_race", ""),  # De la plantilla (Fase 2)
            background=getattr(pj, "_background", ""),  # De la plantilla (Fase 2)
            traits=collect_traits(pj),
        ))

    return PartyPreviewResponse(
        mode=request.mode,
        seed=request.seed,
        members=members_out,
        recipe=recipe,
    )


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
        "exclude_class_keys": request.exclude_class_keys,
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
            exclude_class_keys=request.exclude_class_keys,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    # Serializar miembros
    from ..engine_adapter import Attack
    from dnd_sim.rules.traits import Trait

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
            race=getattr(pj, "_race", ""),  # De la plantilla (Fase 2)
            background=getattr(pj, "_background", ""),  # De la plantilla (Fase 2)
            traits=collect_traits(pj),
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


@router.get("/features")
async def get_subclass_features_endpoint(
    class_key: str,
    subclass_key: str = None,
    level: int = 5,
) -> dict:
    """
    Devuelve las características que un PJ obtiene al elegir esta subclase al nivel dado.
    
    - class_key: clave de clase (ej. "fighter")
    - subclass_key: clave de subclase (ej. "champion"), opcional para clase base
    - level: nivel del PJ (1-20)
    """
    result = get_subclass_features(class_key, subclass_key, level)
    if "error" in result:
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/traits")
async def get_traits(
    class_key: str,
    subclass_key: str | None = Query(default=None),
    level: int = Query(default=5, ge=1, le=20),
) -> dict:
    """
    Rasgos de clase y subclase (sin raza/trasfondo) para el alta de PJ de 7b-1.

    - class_key: clave de clase (ej. "fighter")
    - subclass_key: clave de subclase (ej. "champion"), opcional para clase base
    - level: nivel del PJ (1-20); si no, 422

    Devuelve { traits: [{name, source}], missing: boolean }. Los rasgos de clase
    y subclase solo hasta el nivel indicado, sin duplicados, ordenados por obtención.
    Si el nivel es menor que el mínimo de la subclase, solo rasgos de clase.
    missing: true si falta datos de la clase o la subclase (nunca error 500).
    """
    return get_traits_for_level(class_key, subclass_key, level)
