"""Ejecución de simulación en proceso worker (spawn fresco) para paridad CLI/API.

Esta función replica la lógica del worker de la GUI para que el CLI
también ejecute la simulación en un proceso separado, garantizando
paridad exacta (mismo RNG, mismo estado _RNG_CREACION virgen).
"""

from __future__ import annotations

import contextlib
import multiprocessing as mp
import queue as queue_mod
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from typing import Any

# API pública del motor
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

# Módulos internos necesarios para reconstrucción
from dnd_sim.data.class_spells import load_class_spell_list


@dataclass
class WorkerResult:
    """Resultado del worker."""
    stats: dict
    first_combat_log: list[str] | None
    error: str | None = None


def serialize_combatants_for_worker(combatants: list[Combatant]) -> list[dict]:
    """
    Serializa combatants para pasarlos al worker (spawn fresco).
    Incluye class_name/subclass_name/spell_list para que apply_class se llame en el worker.
    También serializa estado de Fighter (estilo, maestrias) para paridad CLI.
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
            # Clase/subclase: prioridad a _class_key/_subclass_key en el PJ (engine_adapter)
            # Fallback: buscamos en traits (apply_class los pone ahí)
            fighter_trait = None
            if hasattr(c, "_class_key"):
                data["class_name"] = c._class_key
            if hasattr(c, "_subclass_key"):
                data["subclass_name"] = c._subclass_key
            if "class_name" not in data or "subclass_name" not in data:
                for trait in getattr(c, "traits", []) or []:
                    if "class_name" not in data and hasattr(trait, "class_name"):
                        data["class_name"] = trait.class_name
                    if "subclass_name" not in data and hasattr(trait, "subclass_name"):
                        data["subclass_name"] = trait.subclass_name
            for trait in getattr(c, "traits", []) or []:
                if hasattr(trait, "spell_list"):
                    data["spell_list"] = trait.spell_list
                    break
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


def _run_simulation_batch(
    combatants_data: list[dict],
    n: int,
    seed: int,
    legendary_p: float,
    resistance_p: float,
    legendary_points: int | None,
    reckless_p: float,
    charge_p: float,
    utility_p: float,
    show_first_combat: bool,
) -> tuple[dict, list[str] | None]:
    """
    Función que se ejecuta en el proceso worker.
    Recibe combatants serializados y devuelve (stats_dict, first_combat_log).
    Reconstruye todo en proceso limpio (evita _RNG_CREACION compartido).
    """
    import random as _random

    # Reconstruir combatants desde datos serializados
    combatants: list[Combatant] = []
    for c_data in combatants_data:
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
                save_proficiencies=set(c_data.get("save_proficiencies", ())),
                skill_proficiencies=set(c_data.get("skill_proficiencies", ())),
                skill_expertise=set(c_data.get("skill_expertise", ())),
                abilities=abilities,
                attacks=attacks,
            )
            if c_data.get("class_name"):
                extra = {}
                if c_data.get("spell_list"):
                    extra["lista"] = load_class_spell_list(
                        c_data["spell_list"], nivel_lanzador=c_data["level"]
                    )
                # Validar skills: el motor puede rechazar skills inválidas para la clase
                skills = c_data.get("skill_proficiencies", ())
                try:
                    apply_class(
                        pj,
                        c_data["class_name"],
                        c_data.get("subclass_name"),
                        skills=skills,
                        level=c_data["level"],
                        **extra,
                    )
                except ValueError as e:
                    if "no es una habilidad de la clase" in str(e):
                        import re

                        match = re.search(r"opciones \[(.*?)\]", str(e))
                        if match:
                            valid_skills = [
                                s.strip().strip("'\"") for s in match.group(1).split(",")
                            ]
                            filtered_skills = tuple(s for s in skills if s in valid_skills)
                            apply_class(
                                pj,
                                c_data["class_name"],
                                c_data.get("subclass_name"),
                                skills=filtered_skills,
                                level=c_data["level"],
                                **extra,
                            )
                        else:
                            raise
                    else:
                        raise
            # Restaurar estado de Fighter (estilo, maestrias) para paridad CLI
            for trait in getattr(pj, "traits", []) or []:
                if hasattr(trait, "estilo") and "fighter_estilo" in c_data:
                    trait.estilo = c_data["fighter_estilo"]
                if hasattr(trait, "maestrias") and "fighter_maestrias" in c_data:
                    trait.maestrias = list(c_data["fighter_maestrias"])
                if hasattr(trait, "estilos_extra") and "fighter_estilos_extra" in c_data:
                    trait.estilos_extra = list(c_data["fighter_estilos_extra"])
            # Restaurar atk.mastery en TODOS los ataques desde datos serializados.
            serialized_attacks = c_data.get("attacks", [])
            for i, atk in enumerate(getattr(pj, "attacks", None) or []):
                if i < len(serialized_attacks):
                    atk.mastery = serialized_attacks[i].get("mastery", "")
            # Parámetros de IA que party_builders aplica en traits
            for trait in getattr(pj, "traits", None) or []:
                if hasattr(trait, "reckless_probability"):
                    trait.reckless_probability = float(reckless_p)
                if hasattr(trait, "charge_probability"):
                    trait.charge_probability = float(charge_p)
            combatants.append(pj)
        else:
            # Monstruo: recargar desde API (usar cache)
            monster = load_monster(c_data["index"])
            monster.name = c_data["name"]
            # Aplicar configuración legendaria
            if hasattr(monster, "legendary") and monster.legendary:
                monster.legendary.use_probability = legendary_p
                monster.legendary.resistance_probability = resistance_p
                if legendary_points is not None:
                    monster.legendary.points_max = legendary_points
                    monster.legendary.points_left = legendary_points
            combatants.append(monster)

    # utility_p global (motor no lo expone en fachada -> [PENDIENTE A5])
    if utility_p != 0.05:
        from dnd_sim.rules import utility

        utility.UTILITY_ACTION_PROBABILITY = utility_p

    # Simulación con semilla maestra directa (paridad CLI)
    stats = simulate(combatants, n=n, seed=seed)

    # Primer combate si se pide
    first_log = None
    if n > 0 and show_first_combat:
        first_result = run_combat(combatants, _random.Random(seed), verbose=True)
        first_log = first_result.log

    return stats, first_log


def _worker_main(payload: dict, out_queue: Any) -> None:
    """Punto de entrada del proceso worker (spawn fresco)."""
    # Forzar UTF-8 en Windows para evitar UnicodeEncodeError en prints
    import sys

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    try:
        stats, first_log = _run_simulation_batch(**payload)
        message: tuple = ("done", stats, first_log)
    except BaseException as exc:  # noqa: BLE001 - todo error viaja al padre
        message = ("error", f"{type(exc).__name__}: {exc}")
    try:
        out_queue.put(message)
        out_queue.close()
        out_queue.join_thread()
    except Exception:  # pragma: no cover - el padre ya no escucha
        pass


def _monitor_worker(process: mp.Process, queue: mp.Queue, timeout_seconds: int = 300) -> WorkerResult:
    """Vigila el proceso worker y devuelve el resultado."""
    message: tuple | None = None
    try:
        start_time = time.monotonic()
        while process.is_alive():
            try:
                message = queue.get(timeout=0.5)
                break
            except queue_mod.Empty:
                if time.monotonic() - start_time > timeout_seconds:
                    process.terminate()
                    process.join(timeout=5)
                    return WorkerResult(stats={}, first_combat_log=None, error="Timeout en simulación")
                continue
        # Último drenaje tras la muerte del hijo
        while message is None:
            try:
                message = queue.get_nowait()
            except queue_mod.Empty:
                break
    finally:
        with contextlib.suppress(Exception):
            queue.close()

    if message is None:
        return WorkerResult(stats={}, first_combat_log=None, error="El proceso de simulación terminó sin enviar resultado.")
    if message[0] == "done":
        stats, first_log = message[1], message[2]
        return WorkerResult(stats=stats, first_combat_log=first_log)
    else:
        return WorkerResult(stats={}, first_combat_log=None, error=str(message[1]))


def run_simulation_in_worker(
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
) -> WorkerResult:
    """
    Ejecuta la simulación en un proceso worker dedicado (spawn fresco).
    Garantiza paridad con la API GUI: mismo proceso limpio, mismo RNG.
    """
    # Serializar combatants para el worker
    combatants_data = serialize_combatants_for_worker(combatants)

    # Preparar payload
    payload = {
        "combatants_data": combatants_data,
        "n": n,
        "seed": seed,
        "legendary_p": legendary_p,
        "resistance_p": resistance_p,
        "legendary_points": legendary_points,
        "reckless_p": reckless_p,
        "charge_p": charge_p,
        "utility_p": utility_p,
        "show_first_combat": show_first_combat,
    }

    # Contexto spawn (requerido en Windows)
    ctx = mp.get_context("spawn")
    out_queue = ctx.Queue()
    process = ctx.Process(
        target=_worker_main,
        args=(payload, out_queue),
        daemon=True,
        name=f"dndsim-worker-{seed}",
    )
    process.start()

    # Vigilar y obtener resultado
    result = _monitor_worker(process, out_queue)

    # Asegurar limpieza
    if process.is_alive():
        process.terminate()
        process.join(timeout=5)

    return result


__all__ = [
    "WorkerResult",
    "serialize_combatants_for_worker",
    "run_simulation_in_worker",
]