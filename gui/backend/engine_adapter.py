"""Adaptador único entre la GUI y el motor + módulos raíz (party_*).

REGLA D2: Este es el ÚNICO módulo de la GUI que importa de:
- dnd_sim (API pública y subpaquetes internos)
- party_templates, party_builders (raíz)

Todos los demás módulos GUI deben importar SOLO de este adaptador.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

# API pública del motor (fachada)
from dnd_sim import (
    Abilities,
    Attack,
    AttackRange,
    Combatant,
    CombatantType,
    Monster,
    PlayerCharacter,
    apply_class,
    load_monster,
    run_combat,
    simulate,
)

# Internos necesarios (solo aquí, nunca en routes)
from dnd_sim.data.api_client import (
    API_BASE_URL,
    CACHE_DIR,
    MonsterNotFoundError,
    NetworkError,
)
from dnd_sim.data.class_spells import load_class_spell_list

# Módulos internos del motor (necesarios para reconstrucción en worker)
# CombatantType already imported from dnd_sim at line 21
# Módulos raíz (party_templates, party_builders)
from party_templates import PARTY_TEMPLATES_BY_CLASS, PARTY_TEMPLATES_RANDOM

# Índice inverso: nombre de plantilla -> (class_key, subclass_key_o_None).
# Cubre las plantillas _base_generic (ranger, sorcerer, wizard, bard,
# paladin, druid) que no declaran class_name/subclass_name, para que
# build_pj pueda aplicar la clase aunque la plantilla carezca de ellas.
_TEMPLATE_CLASS_BY_NAME: dict[str, tuple[str, str | None]] = {}
for _ck, _cd in PARTY_TEMPLATES_BY_CLASS.items():
    if _cd.get("base"):
        _TEMPLATE_CLASS_BY_NAME[_cd["base"]["name"]] = (
            _ck,
            _cd["base"].get("subclass_name"),
        )
    for _sk, _sv in (_cd.get("subclasses") or {}).items():
        _TEMPLATE_CLASS_BY_NAME[_sv["name"]] = (_ck, _sk)

# =============================================================================
# Construcción de PJ (replica party_builders con claves de plantilla)
# =============================================================================


@dataclass
class PJTemplate:
    """Plantilla con claves para serialización determinista."""

    class_name: str
    subclass_name: str
    data: dict


def build_pj(
    template_data: dict,
    reckless_p: float = 0.5,
    charge_p: float = 0.5,
    rng: random.Random | None = None,
) -> tuple[PlayerCharacter, PJTemplate]:
    """
    Construye un PJ y devuelve (pj, template_info) para trazabilidad.

    Equivalente a party_builders._build_pj pero devuelve también las claves
    de clase/subclase que la serialización necesita.
    """
    ataques = []
    for datos in template_data["attacks"]:
        nombre, dado, habilidad = datos[0], datos[1], datos[2]
        rango = datos[3] if len(datos) > 3 else "melee"
        ataques.append(Attack(nombre, dado, ability=habilidad, range_type=AttackRange(rango)))

    pj = PlayerCharacter(
        name=template_data["name"],
        max_hp=template_data["max_hp"],
        ac=template_data["ac"],
        level=template_data["level"],
        save_proficiencies=set(template_data.get("save_proficiencies", ())),
        skill_proficiencies=set(template_data.get("skill_proficiencies", ())),
        skill_expertise=set(template_data.get("skill_expertise", ())),
        abilities=Abilities(**template_data["abilities"]),
        attacks=ataques,
    )

    class_name = template_data.get("class_name", "")
    subclass_name = template_data.get("subclass_name") or None

    # Las plantillas _base_generic no declaran class_name/subclass_name:
    # resolverlas desde el índice inverso por nombre de plantilla.
    if not class_name and template_data.get("name") in _TEMPLATE_CLASS_BY_NAME:
        class_name, subclass_name = _TEMPLATE_CLASS_BY_NAME[template_data["name"]]

    if class_name:
        extra: dict = {}
        if template_data.get("spell_list"):
            extra["lista"] = load_class_spell_list(
                template_data["spell_list"], nivel_lanzador=template_data["level"]
            )
        if rng is not None:
            extra["rng"] = rng
        # Validar skills: el motor puede rechazar skills inválidas para la clase
        skills = template_data.get("skill_proficiencies", ())
        try:
            apply_class(
                pj, class_name, subclass_name, skills=skills, level=template_data["level"], **extra
            )
        except ValueError as e:
            # Filtrar skills inválidas y reintentar
            if "no es una habilidad de la clase" in str(e):
                import re

                match = re.search(r"opciones \[(.*?)\]", str(e))
                if match:
                    valid_skills = [s.strip().strip("'\"") for s in match.group(1).split(",")]
                    filtered_skills = tuple(s for s in skills if s in valid_skills)
                    apply_class(
                        pj,
                        class_name,
                        subclass_name,
                        skills=filtered_skills,
                        level=template_data["level"],
                        **extra,
                    )
                else:
                    raise
            else:
                raise
        # Guardar claves para serialización
        pj._class_key = class_name
        pj._subclass_key = subclass_name or ""

    # La clave de lista de hechizos vive en la plantilla, no en traits:
    # sin esto la serialización al worker pierde los hechizos de bardo/mago.
    if template_data.get("spell_list"):
        pj._spell_list_key = template_data["spell_list"]

    # Origen para la ficha (Fase 2): salen de la plantilla, no afectan al motor.
    pj._race = str(template_data.get("race") or "")
    pj._background = str(template_data.get("background") or "")
    pj._race_traits = list(template_data.get("race_traits") or ())
    pj._background_traits = list(template_data.get("background_traits") or ())

    if reckless_p is not None:
        from dnd_sim.rules.classes.barbarian.features import BarbarianFeatures

        for trait in getattr(pj, "traits", None) or []:
            if isinstance(trait, BarbarianFeatures):
                trait.reckless_probability = float(reckless_p)

    if charge_p is not None:
        for trait in getattr(pj, "traits", None) or []:
            if hasattr(trait, "charge_probability"):
                trait.charge_probability = float(charge_p)

    return pj, PJTemplate(class_name, subclass_name, template_data)


def select_templates(
    mode: str,
    size: int,
    class_key: str | None,
    subclass_keys: list[str],
    members: list[dict],
    rng: random.Random,
    exclude_class_keys: list[str] = [],  # Claves de clases/subclases a excluir
) -> list[dict]:
    """
    Réplica de la selección de party_builders.
    Devuelve lista de plantillas (dicts con class_name/subclass_name).
    
    exclude_class_keys: lista de "class_key: subclass_key" o solo "class_key" 
    para evitar que se eligan plantillas específicas.
    """
    if mode == "manual":
        return []

    if mode == "random":
        if not 1 <= size <= len(PARTY_TEMPLATES_RANDOM):
            raise ValueError(
                f"El grupo debe tener entre 1 y {len(PARTY_TEMPLATES_RANDOM)} personajes."
            )
        return rng.sample(PARTY_TEMPLATES_RANDOM, size)

    if mode == "diverse":
        # exclude_class_keys (5.2): "class_key" excluye la clase entera;
        # "class_key:subclass_key" excluye solo esa subclase — la clase se
        # puede repetir cuando no quedan clases libres.
        excluded_classes: set[str] = set()
        excluded_subclasses_by_class: dict[str, set[str]] = {}

        for ex in exclude_class_keys:
            if ":" in ex:
                ck, sk = ex.split(":", 1)
                excluded_subclasses_by_class.setdefault(ck.lower(), set()).add(sk.lower())
            else:
                excluded_classes.add(ex.lower())

        # Obtener clases con plantillas disponibles
        classes_with_templates = [
            c for c, d in PARTY_TEMPLATES_BY_CLASS.items() if d["base"] or d["subclasses"]
        ]

        def _options(cls: str) -> list[dict]:
            data = PARTY_TEMPLATES_BY_CLASS[cls]
            opts: list[dict] = []
            if data["base"]:
                opts.append(data["base"])
            opts.extend(data["subclasses"].values())
            return opts

        # Diverso exige subclase concreta: las bases sin subclass_name
        # (ranger, sorcerer, wizard, warlock, bard) no cuentan como subclase.
        def _subclass_options(cls: str) -> list[dict]:
            named = [o for o in _options(cls) if o.get("subclass_name")]
            return named or _options(cls)

        available_classes = [c for c in classes_with_templates if c not in excluded_classes]
        if not available_classes:
            # Todas las clases están en el grupo: se repiten (5.2).
            available_classes = list(classes_with_templates)

        if size <= len(available_classes):
            chosen_classes = rng.sample(available_classes, size)
        else:
            # Menos clases libres que PJ: se agotan las libres y el resto
            # repite clase libre con subclase que aún no esté en el grupo.
            chosen_classes = list(available_classes)
            rng.shuffle(chosen_classes)
            while len(chosen_classes) < size:
                chosen_classes.append(rng.choice(available_classes))

        templates: list[dict] = []
        picked_subclasses: set[str] = set()
        for cls in chosen_classes:
            excluded_subs = excluded_subclasses_by_class.get(cls, set())
            options = _subclass_options(cls)
            valid_options = [
                o for o in options
                if o.get("subclass_name", "") not in excluded_subs
                and o.get("subclass_name", "") not in picked_subclasses
            ]
            if not valid_options:
                # Sin opciones libres: se relajan las exclusiones (último recurso).
                valid_options = [
                    o for o in options if o.get("subclass_name", "") not in picked_subclasses
                ]
            if not valid_options:
                valid_options = options

            chosen = rng.choice(valid_options)
            picked_subclasses.add(chosen.get("subclass_name", ""))
            templates.append(chosen)

        return templates

    if mode == "by_class":
        class_key = (class_key or "").lower()
        if class_key not in PARTY_TEMPLATES_BY_CLASS:
            raise ValueError(
                f"Clase desconocida: {class_key}. Disponibles: {list(PARTY_TEMPLATES_BY_CLASS)}"
            )
        class_data = PARTY_TEMPLATES_BY_CLASS[class_key]
        templates = []
        if class_data["base"]:
            templates.append(class_data["base"])
        templates.extend(class_data["subclasses"].values())
        if not 1 <= size <= len(templates):
            raise ValueError(
                f"Para la clase {class_key}, el grupo debe tener entre 1 y {len(templates)} personajes."  # noqa: E501
            )
        if size >= len(templates):
            return templates
        return rng.sample(templates, size)

    # by_subclass
    templates = []
    for key in subclass_keys:
        found = None
        for class_data in PARTY_TEMPLATES_BY_CLASS.values():
            if key in class_data["subclasses"]:
                found = class_data["subclasses"][key]
                break
            if class_data["base"] and class_data["base"].get("subclass_name") == key:
                found = class_data["base"]
                break
        if found is None:
            raise ValueError(f"Subclase desconocida: {key}")
        templates.append(found)
    return templates


def build_party_from_templates(
    templates: list[dict], reckless_p: float, charge_p: float, rng: random.Random | None = None
) -> list[PlayerCharacter]:
    """Construye lista de PJ desde plantillas."""
    party = []
    for t in templates:
        pj, _ = build_pj(t, reckless_p, charge_p, rng)
        party.append(pj)
    return party


def _apply_overrides(template_base: dict, overrides: dict) -> dict:
    """
    Aplica overrides (schema v1 aditivo) con deep merge semántico.
    Valida contra límites de get_limits().

    Claves soportadas (D9):
    - level: int (reemplaza)
    - abilities: dict parcial (fuerza, destreza, constitución, inteligencia, sabiduría, carisma) - merge parcial
    - hp/max_hp: int (reemplaza)
    - ac: int (reemplaza)
    - attacks: list[dict] - REEMPLAZA lista completa
    - skills: list[str] - REEMPLAZA lista completa
    - save_proficiencies: list[str] - REEMPLAZA
    - skill_expertise: list[str] - REEMPLAZA
    - spell_list: list[str] - si apply_class soporta via lista=
    - race/background: SOLO LECTURA (motor no conectado aún)
    """
    from .engine_adapter import get_limits
    
    limits = get_limits()
    merged = {**template_base}
    
    # Claves válidas según schema v1
    valid_keys = {
        "level", "abilities", "hp", "max_hp", "ac",
        "attacks", "skills", "save_proficiencies",
        "skill_expertise", "spell_list", "race", "background"
    }
    
    for k, v in overrides.items():
        if k not in valid_keys:
            raise ValueError(f"Override key inválida: {k}. Válidas: {sorted(valid_keys)}")
        
        # Validación contra límites
        if k == "level":
            if not isinstance(v, int):
                raise ValueError("level debe ser int")
            lv = limits["level"]
            if not (lv["min"] <= v <= lv["max"]):
                raise ValueError(f"level fuera de rango [{lv['min']}, {lv['max']}]: {v}")
            merged["level"] = v
            
        elif k == "abilities":
            if not isinstance(v, dict):
                raise ValueError("abilities debe ser dict")
            # Merge parcial: mantener las no especificadas
            current = merged.get("abilities", {})
            for abil, val in v.items():
                if abil not in ["str", "dex", "con", "int", "wis", "cha"]:
                    raise ValueError(f"Habilidad inválida: {abil}. Válidas: str,dex,con,int,wis,cha")
                av = limits["abilities"]
                if not (av["min"] <= val <= av["max"]):
                    raise ValueError(f"{abil} fuera de rango [{av['min']}, {av['max']}]: {val}")
            merged["abilities"] = {**current, **v}
            
        elif k in ("hp", "max_hp"):
            if not isinstance(v, int):
                raise ValueError(f"{k} debe ser int")
            hv = limits["hp"]
            if not (hv["min"] <= v <= hv["max"]):
                raise ValueError(f"{k} fuera de rango [{hv['min']}, {hv['max']}]: {v}")
            merged[k] = v
            
        elif k == "ac":
            if not isinstance(v, int):
                raise ValueError("ac debe ser int")
            acv = limits["ac"]
            if not (acv["min"] <= v <= acv["max"]):
                raise ValueError(f"ac fuera de rango [{acv['min']}, {acv['max']}]: {v}")
            merged["ac"] = v
            
        elif k == "attacks":
            if not isinstance(v, list):
                raise ValueError("attacks debe ser lista")
            # Validar cada ataque
            for atk in v:
                if not isinstance(atk, dict):
                    raise ValueError("Cada ataque debe ser dict")
                required = ["name", "damage", "ability", "range"]
                for req in required:
                    if req not in atk:
                        raise ValueError(f"Ataque falta campo requerido: {req}")
                # Validar ability
                if atk["ability"] not in ["str", "dex"]:
                    raise ValueError(f"attack ability inválida: {atk['ability']}. Válidas: str, dex")
                # Validar range
                if atk["range"] not in ["melee", "ranged", "melee or ranged"]:
                    raise ValueError(f"attack range inválido: {atk['range']}")
                # Validar mastery si presente
                if "mastery" in atk and atk["mastery"]:
                    from dnd_sim.rules.mastery import EFECTOS, EFECTOS_SIN_EFECTO
                    valid_masteries = list(EFECTOS) + list(EFECTOS_SIN_EFECTO)
                    if atk["mastery"] not in valid_masteries:
                        raise ValueError(f"mastery inválida: {atk['mastery']}")
            merged["attacks"] = v
            
        elif k == "skills":
            if not isinstance(v, list):
                raise ValueError("skills debe ser lista de strings")
            merged["skill_proficiencies"] = v
            
        elif k == "save_proficiencies":
            if not isinstance(v, list):
                raise ValueError("save_proficiencies debe ser lista de strings")
            merged["save_proficiencies"] = v
            
        elif k == "skill_expertise":
            if not isinstance(v, list):
                raise ValueError("skill_expertise debe ser lista de strings")
            merged["skill_expertise"] = v
            
        elif k == "spell_list":
            if not isinstance(v, list):
                raise ValueError("spell_list debe ser lista de strings")
            merged["spell_list"] = v
            
        elif k in ("race", "background"):
            # Solo lectura: el motor aún no los conecta
            # Guardamos para info, pero no modificamos template
            pass
            
        else:
            # No debería llegar aquí por validación previa
            merged[k] = v
    
    return merged


def _apply_member_edits(templates: list[dict], members: list[dict]) -> list[dict]:
    """Aplica nivel y overrides (schema v1) por índice a templates seleccionados.

    Members vacío o más corto que templates → sin cambios (paridad CLI,
    que llama con members=[]). Copia cada template antes de editar para
    no mutar el registro de party_templates.
    """
    for i, m in enumerate(members):
        if i >= len(templates):
            break
        t = templates[i]
        if m.get("overrides"):
            t = _apply_overrides(t, m["overrides"])
        else:
            t = {**t}
        t["level"] = m["level"]
        templates[i] = t
    return templates


def build_party_from_recipe(
    mode: str,
    size: int,
    class_key: str | None,
    subclass_keys: list[str],
    members: list[dict],
    seed: int,
    reckless_p: float,
    charge_p: float,
    exclude_class_keys: list[str] = [],  # Claves de clases/subclases a excluir (formato "class:subclass" o "class")
) -> list[PlayerCharacter]:
    """
    Construye el grupo de PJ desde una receta (paridad exacta CLI).

    Usa random.Random(seed) directamente como la CLI (main.py:60).
    El orden de construcción importa por _RNG_CREACION compartido en fighter.
    """
    import random

    rng = random.Random(seed)

    if mode == "manual":
        from party_templates import PARTY_TEMPLATES_BY_CLASS, PARTY_TEMPLATES_RANDOM

        templates = []
        for m in members:
            ck = m["class_key"] or ""
            sk = m["subclass_key"] or ""
            template_base = None
            class_data = PARTY_TEMPLATES_BY_CLASS.get(ck)
            if class_data is not None:
                subclasses = class_data.get("subclasses") or {}
                if sk in subclasses:
                    template_base = subclasses[sk]
                elif (
                    class_data.get("base")
                    and (class_data["base"].get("subclass_name") or "") == sk
                ):
                    # Base sin entrada en subclasses (p.ej. druid/land)
                    template_base = class_data["base"]
            if template_base is None:
                # Miembros genéricos sin class_name: resolver por nombre de
                # plantilla original (template_name de la receta) + claves
                tname = m.get("template_name")
                if tname:
                    for t in PARTY_TEMPLATES_RANDOM:
                        if (
                            t["name"] == tname
                            and (t.get("class_name") or "") == ck
                            and (t.get("subclass_name") or "") == sk
                        ):
                            template_base = t
                            break
            if template_base is None:
                if class_data is None:
                    raise ValueError(f"Clase desconocida: {m['class_key']!r}")
                raise ValueError(
                    f"Subclase {m['subclass_key']!r} no disponible para la clase {m['class_key']!r}"
                )
            # Aplicar overrides con schema v1 antes de construir
            if m.get("overrides"):
                merged = _apply_overrides(template_base, m["overrides"])
            else:
                merged = {**template_base}
            merged["level"] = m["level"]
            templates.append(merged)
    elif mode == "random" or mode == "diverse" or mode == "by_class":
        # Paridad CLI: proceso fresco = _RNG_CREACION virgen (semilla 0) y
        # apply_class SIN rng (las clases dibujan de _RNG_CREACION, como main.py).
        _reset_rng_creacion()
        templates = select_templates(mode, size, class_key, subclass_keys, members, rng, exclude_class_keys)
        templates = _apply_member_edits(templates, members)
        return build_party_from_templates(templates, reckless_p, charge_p, None)
    elif mode == "by_subclass":
        # CLI NO pasa rng a _build_party_by_subclasses (usa random global)
        # Para paridad exacta, usamos el mismo estado global: NO pasar rng
        # a build_party_from_templates para que las clases usen su
        # _RNG_CREACION módulo (semilla 0), igual que el CLI.
        # IMPORTANTE: resetear _RNG_CREACION antes de construir para que
        # cada llamada sea determinista como un proceso CLI fresco.
        _reset_rng_creacion()
        import random as _random

        _random.seed(seed)
        templates = select_templates(mode, size, class_key, subclass_keys, members, rng, exclude_class_keys)
        templates = _apply_member_edits(templates, members)
        # IMPORTANTE: pasar None como rng para paridad con CLI
        return build_party_from_templates(templates, reckless_p, charge_p, None)
    else:
        raise ValueError(f"Modo desconocido: {mode}")

    # Construir PJs en orden (importante para _RNG_CREACION)
    return build_party_from_templates(templates, reckless_p, charge_p, rng)


def _reset_rng_creacion():
    """Resetea _RNG_CREACION de módulos usados en party generation a semilla 0.
    Paridad con CLI: cada ejecución CLI es un proceso fresco con _RNG_CREACION=0.
    """
    import importlib
    modules_to_reset = [
        "dnd_sim.rules.classes.fighter.features",
        "dnd_sim.rules.classes.fighter.subclasses.champion",
        "dnd_sim.rules.classes.fighter.subclasses.battle_master",
        "dnd_sim.rules.classes.cleric.features",
        "dnd_sim.rules.classes.cleric.subclasses.life",
        "dnd_sim.rules.classes.cleric.subclasses.war",
        "dnd_sim.rules.classes.rogue.features",
        "dnd_sim.rules.classes.rogue.subclasses.assassin",
        "dnd_sim.rules.classes.monk.features",
        "dnd_sim.rules.classes.barbarian.features",
        "dnd_sim.rules.classes.wizard.features",
        "dnd_sim.rules.classes.sorcerer.features",
        "dnd_sim.rules.classes.warlock.features",
        "dnd_sim.rules.classes.druid.features",
        "dnd_sim.rules.classes.paladin.features",
        "dnd_sim.rules.classes.ranger.features",
        "dnd_sim.rules.classes.bard.features",
    ]
    for mod_name in modules_to_reset:
        try:
            mod = importlib.import_module(mod_name)
            if hasattr(mod, "_RNG_CREACION"):
                mod._RNG_CREACION = __import__("random").Random(0)
        except ImportError:
            pass


# =============================================================================
# Serialización determinista para worker
# =============================================================================


def serialize_combatants_for_worker(combatants: list[Combatant]) -> list[dict]:
    """
    Serializa combatants para pasarlos al worker (spawn fresco).
    Incluye class_name/subclass_name/spell_list para que apply_class se llame en el worker.
    También serializa probabilidades de traits (reckless, charge) para restaurarlas.
    """
    result = []
    for c in combatants:
        if c.combatant_type == CombatantType.PLAYER:
            assert isinstance(c, PlayerCharacter)
            data = {
                "type": "PJ",
                "name": c.name,
                "max_hp": c.max_hp,
                "ac": c.ac,
                "level": c.level,
                "abilities": {
                    "str": c.abilities.str,
                    "dex": c.abilities.dex,
                    "con": c.abilities.con,
                    "int": c.abilities.int,
                    "wis": c.abilities.wis,
                    "cha": c.abilities.cha,
                },
                "attacks": [
                    {
                        "name": a.name,
                        "damage": a.damage,
                        "ability": a.ability,
                        "range": a.range_type.value,
                        "mastery": a.mastery,
                    }
                    for a in c.attacks
                    if isinstance(a, Attack)
                ],
            }
            # Clase/subclase: usamos las claves guardadas en el PJ
            if hasattr(c, "_class_key"):
                data["class_name"] = c._class_key
            if hasattr(c, "_subclass_key"):
                data["subclass_name"] = c._subclass_key
            # Hechizos y skills: la clave sale de la plantilla (la guardó
            # build_pj); el fallback a traits cubre PJs construidos sin build_pj.
            if getattr(c, "_spell_list_key", None):
                data["spell_list"] = c._spell_list_key
            for trait in getattr(c, "traits", []) or []:
                if "spell_list" not in data and hasattr(trait, "spell_list"):
                    data["spell_list"] = trait.spell_list
                # Serializar probabilidades de IA que el worker debe restaurar
                if hasattr(trait, "reckless_probability"):
                    data["reckless_probability"] = trait.reckless_probability
                if hasattr(trait, "charge_probability"):
                    data["charge_probability"] = trait.charge_probability
                # Serializar estado de Fighter (estilo, maestrias) para paridad CLI
                if hasattr(trait, "estilo") and trait.estilo:
                    data["fighter_estilo"] = trait.estilo
                if hasattr(trait, "maestrias") and trait.maestrias:
                    data["fighter_maestrias"] = list(trait.maestrias)
                if hasattr(trait, "estilos_extra") and trait.estilos_extra:
                    data["fighter_estilos_extra"] = list(trait.estilos_extra)
            if hasattr(c, "skill_proficiencies"):
                data["skill_proficiencies"] = list(c.skill_proficiencies)
            if hasattr(c, "save_proficiencies"):
                data["save_proficiencies"] = list(c.save_proficiencies)
            if hasattr(c, "skill_expertise"):
                data["skill_expertise"] = list(c.skill_expertise)
            result.append(data)
        else:
            assert isinstance(c, Monster)
            base_index = getattr(c, "index", None)
            if not base_index:
                import re

                base_index = re.sub(r"\s+\d+$", "", c.name).lower().replace(" ", "-")
            result.append(
                {
                    "type": "NPC",
                    "index": base_index,
                    "name": c.name,
                }
            )
    return result


def deserialize_combatants_from_worker(data_list: list[dict]) -> list[Combatant]:
    """
    Reconstruye combatants desde datos serializados (en worker fresco).
    Igual que CLI: aplica apply_class y load_monster en proceso limpio.
    Restaura probabilidades de traits (reckless, charge) tras apply_class.
    """
    combatants: list[Combatant] = []
    for c_data in data_list:
        if c_data["type"] == "PJ":
            abilities = Abilities(**c_data["abilities"])
            attacks = [
                Attack(
                    a["name"], a["damage"], ability=a["ability"], range_type=AttackRange(a["range"])
                )
                for a in c_data.get("attacks", [])
            ]
            pj = PlayerCharacter(
                name=c_data["name"],
                max_hp=c_data["max_hp"],
                ac=c_data["ac"],
                level=c_data["level"],
                abilities=abilities,
                attacks=attacks,
            )
            if c_data.get("class_name"):
                extra = {}
                if c_data.get("spell_list"):
                    extra["lista"] = load_class_spell_list(c_data["spell_list"], c_data["level"])
                apply_class(
                    pj,
                    c_data["class_name"],
                    c_data.get("subclass_name"),
                    skills=c_data.get("skill_proficiencies", ()),
                    level=c_data["level"],
                    **extra,
                )
            # Restaurar estado de Fighter (estilo, maestrias) para paridad CLI
            for trait in getattr(pj, "traits", []) or []:
                if hasattr(trait, "estilo") and "fighter_estilo" in c_data:
                    trait.estilo = c_data["fighter_estilo"]
                if hasattr(trait, "maestrias") and "fighter_maestrias" in c_data:
                    trait.maestrias = list(c_data["fighter_maestrias"])
                if hasattr(trait, "estilos_extra") and "fighter_estilos_extra" in c_data:
                    trait.estilos_extra = list(c_data["fighter_estilos_extra"])
            # Restaurar probabilidades de IA serializadas
            for trait in getattr(pj, "traits", []) or []:
                if hasattr(trait, "reckless_probability") and "reckless_probability" in c_data:
                    trait.reckless_probability = c_data["reckless_probability"]
                if hasattr(trait, "charge_probability") and "charge_probability" in c_data:
                    trait.charge_probability = c_data["charge_probability"]
            combatants.append(pj)
        else:
            monster = load_monster(c_data["index"])
            combatants.append(monster)
    return combatants


# =============================================================================
# Simulación (paridad CLI: seed maestra directa)
# =============================================================================


def run_simulation_parity(
    combatants: list[Combatant],
    n: int,
    seed: int,
    show_first_combat: bool,
    legendary_p: float,
    resistance_p: float,
    legendary_points: int | None,
    reckless_p: float,
    charge_p: float,
    utility_p: float,
) -> tuple[dict, list[str] | None]:
    """
    Ejecuta simulación con paridad exacta CLI:
    - simulate(combatants, n=n, seed=seed)  # semilla maestra directa
    - run_combat para primer log con random.Random(seed)
    - Aplica reckless/charge en traits (como party_builders)
    - utility_p: global del motor (ver set_utility_probability)
    """
    import random as _random

    # Aplicar parámetros IA a combatantes ya construidos
    for c in combatants:
        if c.combatant_type == CombatantType.PLAYER:
            for trait in getattr(c, "traits", []) or []:
                if hasattr(trait, "reckless_probability"):
                    trait.reckless_probability = reckless_p
                if hasattr(trait, "charge_probability"):
                    trait.charge_probability = charge_p
        else:
            if hasattr(c, "legendary") and c.legendary:
                c.legendary.use_probability = legendary_p
                c.legendary.resistance_probability = resistance_p
                if legendary_points is not None:
                    c.legendary.points_max = legendary_points
                    c.legendary.points_left = legendary_points

    # utility_p global (motor no lo expone en fachada -> [PENDIENTE A5])
    if utility_p != 0.05:
        from dnd_sim.rules import utility

        utility.UTILITY_ACTION_PROBABILITY = utility_p

    # Simulación con semilla maestra directa (paridad CLI)
    stats = simulate(combatants, n=n, seed=seed)

    first_log = None
    if n > 0 and show_first_combat:
        first_result = run_combat(combatants, _random.Random(seed), verbose=True)
        first_log = first_result.log

    return stats, first_log


# =============================================================================
# Configuración global motor (utility_p)
# =============================================================================


def set_utility_probability(p: float) -> None:
    """Setter para UTILITY_ACTION_PROBABILITY global del motor."""
    from dnd_sim.rules import utility

    utility.UTILITY_ACTION_PROBABILITY = p


def get_utility_probability() -> float:
    """Getter para UTILITY_ACTION_PROBABILITY."""
    from dnd_sim.rules import utility

    return utility.UTILITY_ACTION_PROBABILITY


# =============================================================================
# Catálogo (monstruos, clases, subclases) - para D3
# =============================================================================


def list_classes() -> dict:
    """Lista clases y subclases desde PARTY_TEMPLATES_BY_CLASS."""
    classes = []
    for class_key, class_data in PARTY_TEMPLATES_BY_CLASS.items():
        if class_key == "generic":
            continue  # "generic" es un contenedor de plantillas base, no una clase jugable
        base = class_data.get("base")
        subclasses = class_data.get("subclasses", {})
        classes.append(
            {
                "key": class_key,
                "name": base["name"] if base else class_key.capitalize(),
                "base_subclass": base.get("subclass_name") if base else None,
                "subclasses": [{"key": sk, "name": sv["name"]} for sk, sv in subclasses.items()],
            }
        )
    return {"classes": classes}


def list_subclasses(class_key: str) -> dict:
    """Lista subclases de una clase."""
    class_key = class_key.lower()
    if class_key == "generic":
        return {"error": f"Clase genérica no es una clase jugable", "subclasses": []}
    if class_key not in PARTY_TEMPLATES_BY_CLASS:
        return {"error": f"Clase desconocida: {class_key}", "subclasses": []}
    class_data = PARTY_TEMPLATES_BY_CLASS[class_key]
    base = class_data.get("base")
    subclasses = class_data.get("subclasses", {})
    result = []
    if base:
        result.append(
            {"key": base.get("subclass_name", "base"), "name": base["name"], "is_base": True}
        )
    for sk, sv in subclasses.items():
        result.append({"key": sk, "name": sv["name"], "is_base": False})
    return {"class": class_key, "subclasses": result}


def get_subclass_min_level(class_key: str, subclass_key: str) -> int | None:
    """Obtiene el min_level de una subclase desde el registro del motor."""
    from dnd_sim.rules.classes.base import CLASSES, normalize_class_name
    
    class_key = normalize_class_name(class_key)
    subclass_key = normalize_class_name(subclass_key)
    
    clase = CLASSES.get(class_key)
    if clase is None:
        return None
    sub = clase.subclasses.get(subclass_key)
    if sub is None:
        return None
    return sub.min_level


def get_limits() -> dict:
    """
    Devuelve los límites y valores válidos oficiales (fuente única D12).
    Usado por el frontend para validación en tiempo real y por tests.
    """
    from dnd_sim.core.classes import MIN_LEVEL, MAX_LEVEL
    from dnd_sim.core.enums import AttackRange
    from dnd_sim.rules.mastery import EFECTOS, EFECTOS_SIN_EFECTO, MAESTRIAS

    # Habilidades válidas para attack ability (D&D 5e)
    valid_attack_abilities = ["str", "dex"]

    # Valores de maestría válidos (claves PHB 2024)
    mastery_values = list(EFECTOS) + list(EFECTOS_SIN_EFECTO)

    # Attack range válidos
    attack_ranges = [r.value for r in AttackRange]

    return {
        "abilities": {
            "min": 1,
            "max": 30,
            "description": "Características (FUE, DES, CON, INT, SAB, CAR). Estándar 3-20, épico hasta 30."
        },
        "level": {
            "min": MIN_LEVEL,
            "max": MAX_LEVEL,
            "description": f"Nivel de personaje. Rango oficial {MIN_LEVEL}-{MAX_LEVEL}."
        },
        "hp": {
            "min": 1,
            "max": 999,
            "description": "Puntos de vida. Mínimo 1."
        },
        "ac": {
            "min": 1,
            "max": 30,
            "description": "Clase de armadura. Típico 10-20, máximo teórico 30."
        },
        "dice": {
            "pattern": r"^\d+d\d+(?:[+-]\d+)?$",
            "example": "1d8+3",
            "description": "Notación de dados: NdN[+/-N]. Ej: 1d8, 2d6+3."
        },
        "attack_ability": {
            "values": valid_attack_abilities,
            "description": "Habilidad usada para tiradas de ataque: str (fuerza) o dex (destreza)."
        },
        "attack_range": {
            "values": attack_ranges,
            "description": "Alcance del ataque: melee (cuerpo a cuerpo), ranged (a distancia), melee or ranged (ambos)."
        },
        "mastery": {
            "values": mastery_values,
            "description": "Claves de maestría PHB 2024. topples, vex, sap, graze, push, slow. push/slow sin efecto en sim."
        },
        "valid_masteries_by_weapon": {
            k: v for k, v in sorted(MAESTRIAS.items())
        },
    }


# =============================================================================
# Características de subclase (para GUI)
# =============================================================================


def get_subclass_features(
    class_key: str, 
    subclass_key: str | None, 
    level: int = 5
) -> dict:
    """
    Devuelve los nombres de las características que un PJ obtiene al elegir 
    esta subclase al nivel dado.
    
    - class_key: clave de clase (ej. "fighter")
    - subclass_key: clave de subclase (ej. "champion"), puede ser None para clase base
    - level: nivel del PJ (1-20)
    
    Returns:
        dict con "class_key", "subclass_key", "level" y "features" (lista de strings)
    """
    from dnd_sim.rules.classes.base import CLASSES, normalize_class_name
    
    class_key = normalize_class_name(class_key)
    if subclass_key:
        subclass_key = normalize_class_name(subclass_key)
    
    clase = CLASSES.get(class_key)
    if clase is None:
        return {"error": f"Clase desconocida: {class_key}"}
    
    # Obtener subclase si se especificó
    sub = None
    if subclass_key:
        sub = clase.subclasses.get(subclass_key)
        if sub is None:
            return {"error": f"Subclase {subclass_key} no disponible para la clase {class_key}"}
    
    # Validar nivel
    min_level = sub.min_level if sub else 1
    if level < min_level:
        return {"error": f"Nivel {level} requiere al menos {min_level} para esta subclase"}
    
    features = []
    
    # 1. Características base de clase (obtenidas al aplicar la clase)
    # Usamos build_pj para crear un PJ temporal y extraer los traits
    
    # Obtener template base
    template = None
    if sub and hasattr(sub, '__module__'):
        # Buscar en subclasses del registro
        for c_key, c_data in PARTY_TEMPLATES_BY_CLASS.items():
            if c_data.get("base", {}).get("class_name") == class_key:
                continue
            subclasses = c_data.get("subclasses") or {}
            if subclass_key and subclass_key in subclasses:
                template = subclasses[subclass_key]
                break
            elif subclass_key and c_data.get("base", {}).get("subclass_name") == subclass_key:
                template = c_data["base"]
                break
    
    # Si no encontramos template, usar uno genérico
    if template is None:
        template = {
            "name": f"Test {class_key}",
            "class_name": class_key,
            "subclass_name": subclass_key,
            "level": level,
            "max_hp": 50,
            "ac": 15,
            "abilities": {"str": 16, "dex": 14, "con": 14, "int": 10, "wis": 10, "cha": 8},
            "attacks": [("Espada", "1d8", "str", "melee")],
            "save_proficiencies": (),
            "skill_proficiencies": (),
        }
    
    # Crear PJ temporal para obtener traits
    try:
        # build_pj está definido en este mismo archivo, lo usamos directamente
        pj, _ = build_pj(template, reckless_p=0.5, charge_p=0.5, rng=None)
        
        # Aplicar la subclase si se especificó
        if subclass_key:
            from dnd_sim import apply_class
            # Necesitamos aplicar primero la clase, luego la subclase
            if not hasattr(pj, '_class_key'):
                pj._class_key = class_key
            if not hasattr(pj, '_subclass_key'):
                pj._subclass_key = subclass_key
            apply_class(pj, class_key, subclass_key, level=level)
        
        # Extraer nombres de traits
        for trait in getattr(pj, "traits", []) or []:
            if hasattr(trait, 'name') and trait.name:
                features.append(trait.name)
    except Exception:
        # Si falla, devolver lista vacía (el frontend manejará el error)
        pass
    
    # Devolver características únicas (en orden, manteniendo duplicados de nivel)
    unique_features = []
    seen = set()
    for f in features:
        if f not in seen:
            unique_features.append(f)
            seen.add(f)
    
    return {
        "class_key": class_key,
        "subclass_key": subclass_key,
        "level": level,
        "features": unique_features,
    }


# =============================================================================
# Rasgos de clase y subclase por nivel (Fase 7b-1)
# =============================================================================


def _find_template(class_key: str, subclass_key: str | None, level: int) -> dict:
    """Plantilla real para (clase, subclase) o genérica si no hay."""
    data = PARTY_TEMPLATES_BY_CLASS.get(class_key)
    if data:
        if subclass_key:
            subclasses = data.get("subclasses") or {}
            if subclass_key in subclasses:
                return dict(subclasses[subclass_key])
            base = data.get("base")
            if base and (base.get("subclass_name") or "") == subclass_key:
                return dict(base)
        else:
            base = data.get("base")
            if base:
                return dict(base)
    return {
        "name": f"Test {class_key}",
        "class_name": class_key,
        "subclass_name": subclass_key,
        "level": level,
        "max_hp": 50,
        "ac": 15,
        "abilities": {"str": 16, "dex": 14, "con": 14, "int": 10, "wis": 10, "cha": 8},
        "attacks": [("Espada", "1d8", "str", "melee")],
        "save_proficiencies": (),
        "skill_proficiencies": (),
    }


def get_traits_for_level(
    class_key: str,
    subclass_key: str | None,
    level: int = 5,
) -> dict:
    """
    Rasgos de clase y subclase (sin raza/trasfondo) para el alta de PJ de 7b-1.

    Misma lógica que collect_traits (Fase 2): construye un PJ temporal con
    build_pj y aplica apply_class; extrae traits con source class/subclass.

    - Si la clase no existe: {"traits": [], "missing": True}.
    - Si la subclase no existe en la clase: devuelve solo rasgos de clase,
      missing: True.
    - Si level < min_level de la subclase: devuelve solo rasgos de clase.
    - Ordenados por nivel de obtención, sin duplicados, solo hasta level.

    Returns:
        dict con "traits": [{"name": str, "source": "class"|"subclass"}] y "missing": bool
    """
    from dnd_sim.rules.classes.base import CLASSES, normalize_class_name

    class_key = normalize_class_name(class_key)
    if subclass_key:
        subclass_key = normalize_class_name(subclass_key)

    clase = CLASSES.get(class_key)
    if clase is None:
        return {"traits": [], "missing": True}

    missing = False
    sub = None
    if subclass_key:
        sub = clase.subclasses.get(subclass_key)
        if sub is None:
            missing = True  # subclase no existe en el catálogo

    # Nivel menor que el mínimo de la subclase → solo rasgos de clase
    if sub is not None and level < sub.min_level:
        sub = None

    template = _find_template(class_key, subclass_key if sub is not None else None, level)
    template["level"] = level
    if sub is None:
        # Solo rasgos de clase: el template base puede traer subclass_name,
        # que no debe aplicarse (ni forzar un nivel mínimo distinto).
        template["subclass_name"] = None

    try:
        pj, _ = build_pj(template, reckless_p=0.5, charge_p=0.5, rng=None)
    except Exception:
        return {"traits": [], "missing": True}

    traits: list[dict] = []
    seen: set[str] = set()
    for trait in getattr(pj, "traits", []) or []:
        name = getattr(trait, "name", "")
        if not name or name in seen:
            continue
        seen.add(name)
        source = "subclass" if ".subclasses." in type(trait).__module__ else "class"
        traits.append({"name": name, "source": source})

    return {"traits": traits, "missing": missing}


# =============================================================================
# Exports
# =============================================================================

__all__ = [
    # PJ construction
    "PJTemplate",
    "build_pj",
    "select_templates",
    "build_party_from_templates",
    "build_party_from_recipe",
    # Serialization
    "serialize_combatants_for_worker",
    "deserialize_combatants_for_worker",
    # Simulation parity
    "run_simulation_parity",
    # Utility global
    "set_utility_probability",
    "get_utility_probability",
    # Catalog
    "list_classes",
    "list_subclasses",
    "get_subclass_min_level",
    "get_subclass_features",
    "get_traits_for_level",
    "get_limits",
    # Re-exports API pública
    "Abilities",
    "Attack",
    "AttackRange",
    "Combatant",
    "CombatantType",
    "Monster",
    "PlayerCharacter",
    "apply_class",
    "load_monster",
    "run_combat",
    "simulate",
    # Internals (solo para uso en engine_adapter)
    "API_BASE_URL",
    "CACHE_DIR",
    "MonsterNotFoundError",
    "NetworkError",
    "load_class_spell_list",
]
