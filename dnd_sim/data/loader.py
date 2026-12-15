"""Carga de monstruos de la API como Combatant."""
from __future__ import annotations

import re
import warnings

# TODO: Multiataque es una acción de texto libre que aún no se parsea.

from ..core.abilities import Abilities
from ..model.actions import ActionType, AttackAction, MultiattackAction
from ..model.attack import Attack, ExtraDamage
from ..rules.attach import Attach
from ..rules.conditions import Condition, EXCLUDED_CONDITIONS
from ..core.dice import doblar_dados
from ..core.skills import normalize_skill
from ..rules.spells import SpellStateAction, StateEffect
from ..model.combatant import CombatantType, Monster
from ..rules.damage import DamageType
from ..rules.saves import SaveDamage, normalize_ability
from .api_client import get_monster
from .attach_parser import parse_attach_effects
from .condition_parser import parse_condition_effects, parse_range_type
from .legendary_parser import parse_legendary
from .lair_loader import load_lair
from .spell_parser import build_spell_actions
from .trait_parser import parse_traits
from .multiattack_parser import extract_multiattack_alternatives, resolve_multiattack
from .save_builder import (build_condition_action, build_save_action,
                           build_save_effect, damage_dice_of,
                           damage_options, damage_type_of)
from .usage_parser import UnknownUsageError, parse_usage


def _armor_class_value(raw) -> int:
    """Soporta ac como número o como lista de objetos con 'value'."""
    if isinstance(raw, bool):
        return int(raw)
    if isinstance(raw, (int, float)):
        return int(raw)
    if isinstance(raw, dict):
        if "value" in raw:
            return int(raw["value"])
        # Algunas variantes devuelven el valor bajo otra clave.
        for v in raw.values():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                return int(v)
        return 0
    if isinstance(raw, (list, tuple)):
        if not raw:
            return 0
        first = raw[0]
        if isinstance(first, dict):
            return int(first.get("value", 0))
        if isinstance(first, (int, float, bool)):
            return int(first)
        return _armor_class_value(first)
    return int(raw)


def _damage_type(entry: dict) -> str:
    """Alias del helper compartido (compatibilidad interna)."""
    return damage_type_of(entry)


#: Vocabulario cerrado de modificadores a daño NO mágico (verificado sobre
#: los fixtures de `cache/monsters/`): solo la forma plena de la ficha. Las
#: variantes «that aren't silvered/adamantine» exigen materiales y siguen
#: omitidas con `warnings.warn` (fuera de alcance, véase TODO.md).
_NONMAGICAL_TEXT = "bludgeoning, piercing, and slashing from nonmagical weapons"
_NONMAGICAL_BPS = frozenset({DamageType("bludgeoning"), DamageType("piercing"),
                             DamageType("slashing")})


def _parse_damage_modifiers(values) -> tuple[set, set]:
    """Convierte una lista de la API en ``(normales, no mágicas)``.

    Los tipos simples ('fire', 'poison', ...) van al primer set. La forma
    plena «bludgeoning, piercing, and slashing from nonmagical weapons»
    va al segundo como {B, P, S}: son las resistencias/inmunidades que
    solo aplican contra daño no mágico (`Combatant.nonmagical_*`). Los
    demás textos complejos se omiten con `warnings.warn`.
    """
    simples: set = set()
    nonmagical: set = set()
    for raw in values or []:
        text = str(raw).strip()
        if not text:
            continue
        simple = text.lower().replace(" ", "")
        try:
            simples.add(DamageType(simple))
            continue
        except ValueError:
            pass
        if text.lower() == _NONMAGICAL_TEXT:
            nonmagical |= _NONMAGICAL_BPS
            continue
        warnings.warn(
            f"Modificador de daño complejo ignorado (no soportado aún): {text!r}",
            stacklevel=2,
        )
    return simples, nonmagical


def _parse_condition_immunities(values) -> set[Condition]:
    """Convierte ``condition_immunities`` de la API en un set de ``Condition``.

    Cada entrada es un dict con ``index``/``name``. Las condiciones no
    modeladas (``EXCLUDED_CONDITIONS``; la API llama ``exhaustion`` a lo
    que el catálogo nombra ``exhausted``) se omiten sin aviso. Una
    condición desconocida emite ``warnings.warn`` y se ignora.
    """
    resultado: set[Condition] = set()
    for raw in values or []:
        if isinstance(raw, dict):
            text = str(raw.get("index") or raw.get("name") or "").strip()
        else:
            text = str(raw).strip()
        clave = text.lower()
        if not clave:
            continue
        if clave in EXCLUDED_CONDITIONS or clave == "exhaustion":
            continue
        try:
            resultado.add(Condition(clave))
        except ValueError:
            warnings.warn(
                f"Condición inmune desconocida ignorada: {text!r}",
                stacklevel=2,
            )
    return resultado


def _norm_name(value: str) -> str:
    return "".join(str(value).lower().split())


# Acciones de estado propias sin daño ni salvación (vocabulario cerrado):
# nombre de la acción -> (condición, duración en rondas). Comparten la
# máquina de los hechizos de estado (``SpellStateAction`` + ``StateEffect``)
# y el estado con el hechizo homónimo (véase ``dnd_sim.data.spell_parser``:
# SPELL_STATES). Duración ``None`` = hasta que ocurra un evento (la
# invisibilidad termina cuando el invisible ataca:
# ``dnd_sim.engine.combat.attack_roll``).
_STATE_BUFF_ACTIONS: dict[str, tuple[Condition, int | None]] = {
    # «For 1 minute» = 10 rondas; la reversión al quedar incapacitado no
    # se modela.
    "enlarge": (Condition.ENLARGED, 10),
    # «Until it attacks, casts a spell, or uses its Enlarge»: sin rondas.
    "invisibility": (Condition.INVISIBLE, None),
}


def _extract_multiattack_alternatives(raw_action: dict) -> list[list[dict]]:
    """Alternativas del multiataque (delegado al parser de la API)."""
    return extract_multiattack_alternatives(raw_action)


def _parse_save_action(action: dict, monster_name: str):
    name = str(action.get("name") or "")
    try:
        usage = parse_usage(action.get("usage"), monster_name, name)
    except UnknownUsageError:
        return None
    dc_info = action.get("dc")
    damage_list = action.get("damage") or []
    eff = build_save_effect(dc_info, damage_list[0])
    if eff is None:
        return None
    return build_save_action(action, eff, usage)


def _parse_condition_action(action: dict, monster_name: str) -> list:
    name = str(action.get("name") or "")
    usage = action.get("usage")
    dc_info = action.get("dc")
    try:
        parsed_usage = parse_usage(usage, monster_name, name)
    except UnknownUsageError:
        return []
    effects = parse_condition_effects(action, monster_name, dc_info)
    if not effects:
        return []
    return [build_condition_action(action, effect, parsed_usage)
            for effect in effects]


def _parse_condition_attack(action: dict, monster_name: str,
                            name: str, desc: str, attack_bonus: int):
    effects = parse_condition_effects(action, monster_name)
    if not effects:
        return None
    try:
        usage = parse_usage(action.get("usage"), monster_name, name)
    except UnknownUsageError:
        return None
    return Attack(
        name=action.get("name", "Ataque"),
        damage="0",
        ability="str",
        proficient=True,
        attack_bonus=int(attack_bonus),
        damage_bonus=0,
        damage_type=_damage_type({"damage_type": {"index": "slashing"}}),
        usage=usage,
        range_type=parse_range_type(desc, monster_name, name),
        condition_riders=effects,
    )


def _parse_state_action(action: dict, monster_name: str,
                        name: str) -> tuple[bool, SpellStateAction | None]:
    state = _STATE_BUFF_ACTIONS.get(_norm_name(name))
    if state is None:
        return False, None
    condition, rounds = state
    try:
        usage = parse_usage(action.get("usage"), monster_name, name)
    except UnknownUsageError:
        return True, None
    return True, SpellStateAction(
        effect=StateEffect(condition=condition, duration_rounds=rounds,
                           target="self"),
        name=name,
        usage=usage,
    )


def _extra_damage(entries: list) -> list[ExtraDamage]:
    extra_damage = []
    for entry in entries:
        if damage_options(entry):
            continue
        dice = damage_dice_of(entry)
        if not dice:
            continue
        try:
            extra_damage.append(
                ExtraDamage(damage=str(dice), damage_type=_damage_type(entry)))
        except Exception:
            continue
    return extra_damage


def _save_riders(rider_entries: list, dc_info, desc: str) -> list[SaveDamage]:
    riders = []
    for entry in rider_entries:
        dc_info_entry = (entry.get("dc")
                         if isinstance(entry.get("dc"), dict) else None)
        if not dc_info_entry:
            continue
        dc_type = dc_info_entry.get("dc_type") or {}
        dc_abbr = dc_type.get("index") if isinstance(dc_type, dict) else dc_type
        ability = normalize_ability(dc_abbr) if dc_abbr else "dex"
        success_type = str(dc_info_entry.get("success_type") or "none").lower()
        on_success = "half" if success_type == "half" else "none"
        dice = damage_dice_of(entry)
        if not dice:
            continue
        riders.append(SaveDamage(
            ability=ability,
            dc=int(dc_info_entry.get("dc_value", 0)),
            damage=str(dice),
            damage_type=_damage_type(entry),
            on_success=on_success,
        ))

    if riders or isinstance(dc_info, dict):
        return riders
    match = re.search(r"DC\s*(\d+)\s+(\w+)\s+saving throw", desc, re.I)
    if not match:
        return riders
    damage_match = re.search(
        r"taking\s+(?:\d+\s*\()?\s*(\d+d\d+(?:\s*[+-]\s*\d+)?)"
        r"\s*\)?\s+(\w+)\s+damage", desc, re.I)
    if not damage_match:
        return riders
    try:
        ability = normalize_ability(match.group(2))
    except Exception:
        ability = "con"
    dice = damage_match.group(1).replace(" ", "")
    damage_type = damage_match.group(2).lower()
    on_success = "half" if "half as much" in desc.lower() else "none"
    try:
        riders.append(SaveDamage(
            ability=ability,
            dc=int(match.group(1)),
            damage=dice,
            damage_type=damage_type,
            on_success=on_success,
        ))
    except Exception:
        pass
    return riders


def _parse_regular_attack(action: dict, monster_name: str, name: str,
                          desc: str, attack_bonus, damage_list: list,
                          dc_info):
    if attack_bonus is None or not damage_list:
        return None
    rider_entries = [entry for entry in damage_list
                     if isinstance(entry, dict) and "dc" in entry]
    main_candidates = [entry for entry in damage_list
                       if not (isinstance(entry, dict) and "dc" in entry)]
    if not main_candidates:
        main_candidates = [damage_list[0]]
    first_damage = main_candidates[0]
    damage_dice = damage_dice_of(first_damage)
    if not damage_dice:
        return None
    extra_damage = _extra_damage(main_candidates[1:])
    riders = _save_riders(rider_entries, dc_info, desc)
    try:
        usage = parse_usage(action.get("usage"), monster_name, name)
    except UnknownUsageError:
        return None
    condition_riders = parse_condition_effects(
        action, monster_name, dc_info if isinstance(dc_info, dict) else None)
    on_hit_effects = parse_attach_effects(action, monster_name)
    if on_hit_effects:
        condition_riders = []
    return Attack(
        name=action.get("name", "Ataque"),
        damage=str(damage_dice),
        ability="str",
        proficient=True,
        attack_bonus=int(attack_bonus),
        damage_bonus=0,
        damage_type=_damage_type(first_damage),
        save_riders=riders,
        usage=usage,
        range_type=parse_range_type(desc, monster_name, name),
        condition_riders=condition_riders,
        on_hit_effects=on_hit_effects,
        extra_damage=extra_damage,
    )


def _parse_attack_actions(data: dict, monster_name: str) -> tuple[list[Attack], list]:
    """Construye ataques y acciones por rama (ataque, salvacion o condicion)."""
    attacks = []
    save_actions: list = []
    for action in data.get("actions") or []:
        name = str(action.get("name") or "")
        desc = str(action.get("desc") or "")
        if "multiattack" in name.lower() or "multiattack" in desc.lower():
            continue
        attack_bonus = action.get("attack_bonus")
        damage_list = action.get("damage") or []
        dc_info = action.get("dc")

        if attack_bonus is None and isinstance(dc_info, dict) and damage_list:
            # Si hay varias entradas de dano en area se usa la primera.
            action_entry = _parse_save_action(action, monster_name)
            if action_entry is not None:
                save_actions.append(action_entry)
            continue
        if attack_bonus is None and isinstance(dc_info, dict) and not damage_list:
            save_actions.extend(_parse_condition_action(action, monster_name))
            continue
        if attack_bonus is not None and not damage_list:
            attack = _parse_condition_attack(
                action, monster_name, name, desc, attack_bonus)
            if attack is not None:
                attacks.append(attack)
            continue
        if (attack_bonus is None and not damage_list
                and not isinstance(dc_info, dict)):
            handled, state_action = _parse_state_action(
                action, monster_name, name)
            if handled:
                if state_action is not None:
                    save_actions.append(state_action)
                continue
        attack = _parse_regular_attack(
            action, monster_name, name, desc, attack_bonus, damage_list, dc_info)
        if attack is not None:
            attacks.append(attack)
    return attacks, save_actions


def _parse_multiattack(data: dict, attacks: list[Attack], save_actions: list,
                       monster_name: str) -> tuple[MultiattackAction | None, list]:
    """Resuelve la segunda pasada de acciones estructuradas de multiataque."""
    # Segunda pasada: Multiataque estructurado.
    multiattack = None
    for action in data.get("actions") or []:
        action_name = str(action.get("name") or "")
        desc = str(action.get("desc") or "")
        is_multi = "multiattack" in action_name.lower() or "multiattack" in desc.lower()
        if not is_multi:
            continue

        alternatives_raw = _extract_multiattack_alternatives(action)
        if not alternatives_raw:
            # Solo texto libre: no parseamos con regex frágiles.
            warnings.warn(
                f"Multiattack en texto libre no parseado para {monster_name!r}: "
                f"{desc!r}. Se usan ataques sueltos. "
                f"# TODO: parsear si la API aporta datos estructurados.",
                stacklevel=2,
            )
            continue

        # Resolver action_name contra los ataques extraídos (tolerante a
        # mayúsculas/espacios). Error explícito si no coincide.
        # Resolver las entradas contra los ataques y acciones del monstruo.
        try:
            alternatives = resolve_multiattack(alternatives_raw, attacks,
                                               save_actions, monster_name)
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"El Multiataque de {monster_name!r} es inválido: {exc}. "
                f"Texto: {desc!r}"
            ) from exc

        # Convención: los ataques referenciados dejan de competir como acciones
        # sueltas; solo viven dentro del Multiataque. Lo mismo con las
        # acciones (p. ej. el Aliento de la quimera, que sustituye a un
        # ataque dentro del multiataque).
        referenced = {e.attack_name for alt in alternatives for e in alt
                      if not getattr(e, "is_action", False)}
        for atk in attacks:
            if atk.name in referenced:
                atk.only_in_multiattack = True

        referenced_actions = {e.attack_name for alt in alternatives for e in alt
                              if getattr(e, "is_action", False)}
        action_entries = {}
        if referenced_actions:
            action_entries = {getattr(a, "name", ""): a for a in save_actions
                              if getattr(a, "name", "") in referenced_actions}
            # No se ofrece como acción suelta (solo dentro del multiataque).
            save_actions = [a for a in save_actions
                            if getattr(a, "name", "") not in referenced_actions]

        multiattack = MultiattackAction(options=alternatives,
                                        action_entries=action_entries)
        break

    return multiattack, save_actions


def _parse_proficiencies(data: dict) -> tuple[dict, dict, set[str]]:
    """Separa salvaciones y habilidades de la ficha en sus overrides."""
    save_overrides = {}
    skill_overrides = {}
    skill_proficiencies: set[str] = set()
    for prof in data.get("proficiencies") or []:
        if not isinstance(prof, dict):
            continue
        prof_obj = prof.get("proficiency") if isinstance(prof.get("proficiency"), dict) else None
        idx = prof.get("index")
        if idx is None and isinstance(prof_obj, dict):
            idx = prof_obj.get("index")
        if not isinstance(idx, str):
            continue
        if idx.startswith("saving-throw-"):
            kind = "save"
            name = idx[len("saving-throw-"):]
            try:
                name = normalize_ability(name)
            except Exception:
                pass
        elif idx.startswith("skill-"):
            kind = "skill"
            name = idx[len("skill-"):]
            try:
                name = normalize_skill(name)
            except Exception:
                pass
        else:
            continue
        value = prof.get("value")
        if value is None and isinstance(prof_obj, dict):
            value = prof_obj.get("value")
        if value is None:
            continue
        if kind == "save":
            save_overrides[name] = int(value)
        else:
            skill_overrides[name] = int(value)
            skill_proficiencies.add(name)
    return save_overrides, skill_overrides, skill_proficiencies


def _apply_enlarged_damage(data: dict, attacks: list[Attack]) -> None:
    """Duplica los dados de ataque si la ficha lo dice (Enlarge del duergar)."""
    # La propia ficha trae los dados duplicados («or 11 (2d8 + 2) ...
    # while enlarged»), así que se duplican los dados normales en lugar de
    # parsear prosa numérica.
    if re.search(r"doubles its damage dice",
                 " ".join(str(a.get("desc") or "")
                          for a in data.get("actions") or []),
                 re.I):
        for atk in attacks:
            dados = str(atk.damage or "").strip()
            if "d" in dados.lower():
                atk.enlarged_damage = doblar_dados(dados)


def _parse_monster_attacks(
        data: dict, monster_name: str) -> tuple[list[Attack], list, object]:
    """Extrae ataques, acciones de salvacion y multiataque del monstruo."""
    attacks, save_actions = _parse_attack_actions(data, monster_name)
    _apply_enlarged_damage(data, attacks)
    if not attacks:
        raise ValueError(
            f"El monstruo {monster_name!r} no tiene ataques válidos."
        )
    multiattack, save_actions = _parse_multiattack(
        data, attacks, save_actions, monster_name)
    return attacks, save_actions, multiattack


def _build_legendary(data: dict, index: str, attacks: list[Attack],
                     save_actions: list, multiattack) -> object:
    """Envuelve acciones ya cargadas y anade las de guarida."""
    legendary_candidates = [
        AttackAction(atk, action_type=ActionType.ACTION) for atk in attacks
    ] + list(save_actions)
    if multiattack is not None:
        legendary_candidates += list(
            (getattr(multiattack, "action_entries", None) or {}).values()
        )
    legendary = parse_legendary(data, legendary_candidates)
    # Sin fichero en ``data/lairs/<index>.json`` el monstruo no tiene
    # guarida; solo los legendarios alojan ese estado.
    # TODO: criaturas no legendarias con guarida de la ficha.
    if legendary is not None:
        legendary.lair_actions = load_lair(
            str(data.get("index") or index))
    return legendary


def _build_traits(data: dict, monster_name: str,
                  attacks: list[Attack]) -> tuple[list, bool]:
    """Rasgos pasivos, enganche, armas magicas y resistencia a la magia."""
    traits = parse_traits(data)
    # El enganche vive en la descripcion del Bite (cloaker), no en
    # special_abilities; anade su rasgo.
    if any(getattr(a, "on_hit_effects", None) for a in attacks):
        traits.append(Attach())

    nombres_habilidades = {
        str(sa.get("name") or "").strip().lower()
        for sa in (data.get("special_abilities") or [])
    }
    # «Magic Weapons» (vocabulario cerrado): todos los ataques cuentan como
    # magicos; legendarias y multiataque heredan el flag sin coste.
    if "magic weapons" in nombres_habilidades:
        for a in attacks:
            a.magical = True

    # «Magic Resistance»/«Greater Magic Resistance» (rakshasa es el mismo
    # rasgo renombrado en 2024): ventaja en salvaciones contra efectos
    # magicos; lo consume save_modifiers con magical=True.
    magic_resistance = bool(nombres_habilidades & {
        "magic resistance", "greater magic resistance"})

    # «Limited Magic Immunity» (rakshasa): no se modela (fuera de alcance).
    if "limited magic immunity" in nombres_habilidades:
        warnings.warn(
            f"[{monster_name}] Limited Magic Immunity sin modelar: "
            "inmunidad a hechizos de nivel 6 y ventaja contra el resto. "
            "# TODO: modelar si procede."
        )
    return traits, magic_resistance


def load_monster(index: str, team: str = "NPC", combatant_type=None) -> Monster:
    """Convierte un monstruo de la API en un Combatant listo para simular."""
    data = get_monster(index)
    monster_name = data.get("name", index)

    abilities = Abilities(
        str=int(data.get("strength", 10)),
        dex=int(data.get("dexterity", 10)),
        con=int(data.get("constitution", 10)),
        int=int(data.get("intelligence", 10)),
        wis=int(data.get("wisdom", 10)),
        cha=int(data.get("charisma", 10)),
    )

    # Salvaciones y habilidades del monstruo (totales de la ficha).
    save_overrides, skill_overrides, skill_proficiencies = \
        _parse_proficiencies(data)

    attacks, save_actions, multiattack = _parse_monster_attacks(
        data, monster_name)

    if combatant_type is None:
        combatant_type = CombatantType.PLAYER if team == "PJ" else CombatantType.NPC
    if isinstance(combatant_type, str):
        combatant_type = CombatantType(combatant_type)

    # Acciones de salvación y riders se conservan.
    # save_actions ya construidas pasan al Monster como actions adicionales.
    extra_actions = list(save_actions)

    # Acciones legendarias y de guarida: envuelven acciones ya cargadas.
    legendary = _build_legendary(data, index, attacks, save_actions, multiattack)

    # Hechizos del monstruo: cantrips (a voluntad) y hechizos con slot de
    # todos los niveles (0-9); cada nivel comparte su propio pool de slots.
    extra_actions += build_spell_actions(data, monster_name)

    # Rasgos pasivos, enganche, armas magicas y resistencia a la magia.
    traits, magic_resistance = _build_traits(data, monster_name, attacks)

    resistances, res_nonmag = _parse_damage_modifiers(data.get("damage_resistances"))
    vulnerabilities, _ = _parse_damage_modifiers(data.get("damage_vulnerabilities"))
    immunities, imm_nonmag = _parse_damage_modifiers(data.get("damage_immunities"))
    condition_immunities = _parse_condition_immunities(
        data.get("condition_immunities"))

    # Parsear hit_dice de la API (ej. "11d10+22" -> 11)
    hit_dice_str = str(data.get("hit_dice") or "0")
    hit_dice = 0
    if "d" in hit_dice_str:
        try:
            hit_dice = int(hit_dice_str.split("d")[0])
        except (ValueError, IndexError):
            hit_dice = 0

    # Parse speed from API data (e.g., {"walk": "30 ft.", "fly": "60 ft."})
    speed_data = data.get("speed") or {}
    speed = {}
    if isinstance(speed_data, dict):
        for mode, value in speed_data.items():
            if isinstance(value, str):
                # Parse "30 ft." -> 30
                try:
                    speed[mode.strip().lower()] = int(value.split()[0])
                except (ValueError, IndexError):
                    pass
    elif isinstance(speed_data, str):
        # Simple string like "30 ft."
        try:
            speed["walk"] = int(speed_data.split()[0])
        except (ValueError, IndexError):
            pass

    return Monster(
        name=monster_name,
        combatant_type=combatant_type,
        max_hp=int(data.get("hit_points", data.get("hit_points", 1))),
        ac=_armor_class_value(data.get("armor_class", 10)),
        size=str(data.get("size") or "medium"),
        abilities=abilities,
        attacks=attacks,
        proficiency=int(data.get("proficiency_bonus", 2)),
        resistances=resistances,
        vulnerabilities=vulnerabilities,
        immunities=immunities,
        nonmagical_resistances=res_nonmag,
        nonmagical_immunities=imm_nonmag,
        magic_resistance=magic_resistance,
        condition_immunities=condition_immunities,
        multiattack=multiattack,
        save_overrides=save_overrides,
        skill_overrides=skill_overrides,
        skill_proficiencies=skill_proficiencies,
        actions=extra_actions,
        legendary=legendary,
        traits=traits,
        creature_type=str(data.get("type") or "").strip().lower(),
        challenge_rating=str(data.get("challenge_rating") or "0"),
        hit_dice=hit_dice,
        speed=speed,
    )
