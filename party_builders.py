"""Funciones para construir parties de PJ a partir de plantillas."""

from __future__ import annotations

import random
from typing import Any

from dnd_sim import (Abilities, Attack, AttackRange, Combatant, PlayerCharacter,
                     apply_class, load_monster)
from dnd_sim.core.log import log_line

from party_templates import (
    PARTY_TEMPLATES,
    PARTY_TEMPLATES_RANDOM,
    PARTY_TEMPLATES_BY_CLASS,
)


def _parse_monster_token(token: str):
    """Devuelve (index, cantidad) aceptando 'index' o 'index:N'."""
    if ":" in token:
        index, count_text = token.rsplit(":", 1)
        count = int(count_text)
    else:
        index, count = token, 1
    if count < 1:
        raise ValueError("La cantidad debe ser >= 1")
    return index, count


def _load_party(specs: list[str], legendary_p: float = 1.0,
                resistance_p: float = 1.0,
                legendary_points: int | None = None) -> list:
    monsters: list[Combatant] = []
    for spec in specs:
        index, count = _parse_monster_token(spec)
        for i in range(1, count + 1):
            monster = load_monster(index)
            if count > 1:
                monster.name = f"{monster.name} {i}"
            legendary = getattr(monster, "legendary", None)
            if legendary is not None:
                legendary.use_probability = legendary_p
                legendary.resistance_probability = resistance_p
                if legendary_points is not None:
                    legendary.points_max = legendary_points
                    legendary.points_left = legendary_points
            monsters.append(monster)
    return monsters


def _build_pj(template: dict, reckless_p: float | None = None,
              charge_p: float | None = None) -> PlayerCharacter:
    """Crea un PJ a partir de una plantilla de ``PARTY_TEMPLATES*``."""
    ataques = []
    for datos in template["attacks"]:
        nombre, dado, habilidad = datos[0], datos[1], datos[2]
        rango = datos[3] if len(datos) > 3 else "melee"
        ataques.append(
            Attack(nombre, dado, ability=habilidad,
                   range_type=AttackRange(rango))
        )
    pj = PlayerCharacter(
        name=template["name"],
        max_hp=template["max_hp"],
        ac=template["ac"],
        level=template["level"],
        save_proficiencies=set(template.get("save_proficiencies", ())),
        skill_proficiencies=set(template.get("skill_proficiencies", ())),
        skill_expertise=set(template.get("skill_expertise", ())),
        abilities=Abilities(**template["abilities"]),
        attacks=ataques,
    )
    if template.get("class_name"):
        extra: dict = {}
        if template.get("spell_list"):
            from dnd_sim.data.class_spells import load_class_spell_list
            extra["lista"] = load_class_spell_list(
                template["spell_list"],
                nivel_lanzador=template["level"])
        apply_class(pj, template["class_name"],
                    template.get("subclass_name"),
                    skills=template.get("skill_proficiencies", ()),
                    level=template["level"], **extra)
    if reckless_p is not None:
        from dnd_sim.rules.classes.barbarian.features import (
            BarbarianFeatures,
        )
        for trait in getattr(pj, "traits", None) or []:
            if isinstance(trait, BarbarianFeatures):
                trait.reckless_probability = float(reckless_p)
    if charge_p is not None:
        for trait in getattr(pj, "traits", None) or []:
            if hasattr(trait, "charge_probability"):
                trait.charge_probability = float(charge_p)
    return pj


def _build_party(size: int, reckless_p: float | None = None,
                 charge_p: float | None = None) -> list:
    """Construye el grupo de PJ a partir de las plantillas base."""
    if size < 1 or size > len(PARTY_TEMPLATES):
        raise ValueError(
            f"El grupo debe tener entre 1 y {len(PARTY_TEMPLATES)} personajes."
        )
    return [_build_pj(template, reckless_p, charge_p)
            for template in PARTY_TEMPLATES[:size]]


def _build_party_random(size: int, rng: random.Random | None = None,
                        reckless_p: float | None = None,
                        charge_p: float | None = None) -> list:
    """Como :func:`_build_party`, pero elige PJ al azar sin repetir."""
    if size < 1 or size > len(PARTY_TEMPLATES_RANDOM):
        raise ValueError(
            f"El grupo debe tener entre 1 y "
            f"{len(PARTY_TEMPLATES_RANDOM)} personajes."
        )
    generador = rng if rng is not None else random
    plantillas = generador.sample(PARTY_TEMPLATES_RANDOM, size)
    return [_build_pj(template, reckless_p, charge_p)
            for template in plantillas]


def _build_party_by_class(class_name: str, size: int,
                          rng: random.Random | None = None,
                          reckless_p: float | None = None,
                          charge_p: float | None = None) -> list:
    """Construye un grupo usando solo plantillas de una clase (incluye subclases)."""
    class_name = class_name.lower()
    if class_name not in PARTY_TEMPLATES_BY_CLASS:
        raise ValueError(f"Clase desconocida: {class_name}. Disponibles: {list(PARTY_TEMPLATES_BY_CLASS.keys())}")
    
    class_data = PARTY_TEMPLATES_BY_CLASS[class_name]
    templates = []
    if class_data["base"]:
        templates.append(class_data["base"])
    templates.extend(class_data["subclasses"].values())
    
    if size < 1 or size > len(templates):
        raise ValueError(
            f"Para la clase {class_name}, el grupo debe tener entre 1 y {len(templates)} personajes."
        )
    
    generador = rng if rng is not None else random
    if size >= len(templates):
        chosen = templates
    else:
        chosen = generador.sample(templates, size)
    
    return [_build_pj(template, reckless_p, charge_p) for template in chosen]


def _build_party_by_subclasses(subclass_keys: list[str],
                                reckless_p: float | None = None,
                                charge_p: float | None = None) -> list:
    """Construye un grupo a partir de claves de subclase específicas."""
    templates = []
    for key in subclass_keys:
        found = False
        for class_data in PARTY_TEMPLATES_BY_CLASS.values():
            if key in class_data["subclasses"]:
                templates.append(class_data["subclasses"][key])
                found = True
                break
            if class_data["base"] and class_data["base"].get("subclass_name") == key:
                templates.append(class_data["base"])
                found = True
                break
        if not found:
            raise ValueError(f"Subclase desconocida: {key}")
    
    return [_build_pj(template, reckless_p, charge_p) for template in templates]


def _build_party_diverse(size: int, rng: random.Random | None = None,
                         reckless_p: float | None = None,
                         charge_p: float | None = None) -> list:
    """Grupo diverso: un personaje por clase distinta, subclase aleatoria."""
    generador = rng if rng is not None else random
    # Clases que tienen al menos una plantilla (base o subclases)
    classes_with_templates = [
        c for c, d in PARTY_TEMPLATES_BY_CLASS.items()
        if d["base"] or d["subclasses"]
    ]
    
    if size < 1 or size > len(classes_with_templates):
        raise ValueError(
            f"Grupo diverso: entre 1 y {len(classes_with_templates)} personajes "
            f"(clases disponibles: {', '.join(classes_with_templates)})"
        )
    
    chosen_classes = generador.sample(classes_with_templates, size)
    templates = []
    for cls in chosen_classes:
        class_data = PARTY_TEMPLATES_BY_CLASS[cls]
        options = []
        if class_data["base"]:
            options.append(class_data["base"])
        options.extend(class_data["subclasses"].values())
        templates.append(generador.choice(options))
    
    return [_build_pj(template, reckless_p, charge_p) for template in templates]


__all__ = [
    "_parse_monster_token",
    "_load_party",
    "_build_pj",
    "_build_party",
    "_build_party_random",
    "_build_party_by_class",
    "_build_party_by_subclasses",
    "_build_party_diverse",
]