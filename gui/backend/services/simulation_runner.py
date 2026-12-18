"""Ejecución de simulaciones en un proceso dedicado, con SSE, cancelación y TTL.

D1 (Hito 2): Semilla maestra directa (paridad CLI). Worker recibe receta y
reconstruye en proceso spawn fresco (evita _RNG_CREACION compartido).
Una sola simulación a la vez; las demás se rechazan con 409.

NOTA: Este módulo NO importa de engine_adapter para evitar ciclos.
Importa directamente de dnd_sim (API pública) y party_* (raíz).
"""

from __future__ import annotations

import contextlib
import multiprocessing as mp
import queue as queue_mod
import threading
import time
import uuid
from dataclasses import dataclass, field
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

# Módulos raíz (party_*)


@dataclass
class SimulationTask:
    """Tarea de simulación en curso."""

    task_id: str
    combatants: list[Combatant]
    combatants_data: list[dict]  # Serializados para el worker
    n: int
    master_seed: int
    show_first_combat: bool
    legendary_p: float
    resistance_p: float
    legendary_points: int | None
    reckless_p: float
    charge_p: float
    utility_p: float
    status: str = "pending"  # pending, running, done, cancelled, error
    created_at: datetime = field(default_factory=datetime.now)
    started_at: datetime | None = None
    completed_at: datetime | None = None
    process: Any = None  # multiprocessing.Process (spawn)
    result_queue: Any = None  # multiprocessing.Queue del worker
    # Resultados
    result: dict | None = None
    first_combat_log: list[str] | None = None
    error: str | None = None
    progress: int = 0  # 0-100 (0 durante la ejecución; el motor no expone progreso parcial)
    cancel_latency_ms: int | None = None


# Política de concurrencia (D1): una simulación a la vez.
_MAX_CONCURRENT = 1
_ACTIVE_STATUSES = ("pending", "running")

# Tareas terminadas se purgan tras este TTL para no crecer en memoria.
_TASK_TTL_HOURS = 24

_ctx = mp.get_context("spawn")


class SimulationBusyError(RuntimeError):
    """Ya hay una simulación en curso (política: una a la vez)."""


def active_task() -> SimulationTask | None:
    """Devuelve la tarea en curso, si la hay."""
    for task in _tasks.values():
        if task.status in _ACTIVE_STATUSES:
            return task
    return None


def shutdown_executor() -> None:
    """Termina los procesos de simulación vivos (lifespan del servidor).

    Garantiza que al apagar el servidor no quedan procesos huérfanos.
    """
    for task in list(_tasks.values()):
        if task.status in _ACTIVE_STATUSES:
            _terminate(task)


def _terminate(task: SimulationTask) -> None:
    """Mata el proceso de la tarea si sigue vivo y la marca cancelada."""
    proc = task.process
    if proc is not None and proc.is_alive():
        t0 = time.monotonic()
        proc.terminate()
        proc.join(timeout=5)
        if proc.is_alive():  # pragma: no cover - defensa
            proc.kill()
            proc.join(timeout=5)
        task.cancel_latency_ms = int((time.monotonic() - t0) * 1000)
    task.status = "cancelled"
    task.completed_at = datetime.now()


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
                    }
                    for a in c.attacks
                    if isinstance(a, Attack)
                ],
            }
            # Clase/subclase/hechizos: buscamos en traits (apply_class los pone ahí)
            for trait in getattr(c, "traits", []) or []:
                if hasattr(trait, "class_name"):
                    data["class_name"] = trait.class_name
                if hasattr(trait, "subclass_name"):
                    data["subclass_name"] = trait.subclass_name
                if hasattr(trait, "spell_list"):
                    data["spell_list"] = trait.spell_list
                # Serializar estado de Fighter (estilo, maestrias) para paridad CLI
                if hasattr(trait, "estilo") and trait.estilo:
                    data["fighter_estilo"] = trait.estilo
                if hasattr(trait, "maestrias") and trait.maestrias:
                    data["fighter_maestrias"] = list(trait.maestrias)
                if hasattr(trait, "estilos_extra") and trait.estilos_extra:
                    data["fighter_estilos_extra"] = list(trait.estilos_extra)
            if hasattr(c, "skill_proficiencies"):
                data["skill_proficiencies"] = list(c.skill_proficiencies)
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
            for trait in getattr(pj, "traits", None) or []:
                if hasattr(trait, "estilo") and "fighter_estilo" in c_data:
                    trait.estilo = c_data["fighter_estilo"]
                if hasattr(trait, "maestrias") and "fighter_maestrias" in c_data:
                    trait.maestrias = list(c_data["fighter_maestrias"])
                if hasattr(trait, "estilos_extra") and "fighter_estilos_extra" in c_data:
                    trait.estilos_extra = list(c_data["fighter_estilos_extra"])
            # Restaurar atk.mastery en TODOS los ataques desde datos serializados.
            # apply_class se llama sin rng (usa _RNG_CREACION para elegir maestrias
            # de fighter, barbaro, etc.); el mastery por ataque se serializa ahora.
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


def _monitor(task: SimulationTask) -> None:
    """Hilo de vigilancia: drena la cola mientras el hijo vive (evita
    deadlock de ``Queue`` con resultados grandes) y fija el estado final."""
    proc = task.process
    q = task.result_queue
    if proc is None or q is None:
        return
    message: tuple | None = None
    try:
        while proc.is_alive():
            try:
                message = q.get(timeout=0.2)
            except queue_mod.Empty:
                continue
        # Último drenaje tras la muerte del hijo
        while True:
            try:
                message = q.get_nowait()
            except queue_mod.Empty:
                break
    finally:
        with contextlib.suppress(Exception):
            q.close()

    if task.status == "cancelled":
        return  # la cancelación ya resolvió la tarea
    if message is None:
        task.error = "El proceso de simulación terminó sin enviar resultado."
        task.status = "error"
    elif message[0] == "done":
        stats, first_log = message[1], message[2]
        task.result = stats
        task.first_combat_log = first_log if task.show_first_combat else None
        task.status = "done"
        task.progress = 100
    else:
        task.error = str(message[1])
        task.status = "error"
    task.completed_at = datetime.now()


# Almacén de tareas en memoria
_tasks: dict[str, SimulationTask] = {}


def create_simulation_task(
    combatants: list[Combatant],
    combatants_data: list[dict],
    n: int,
    master_seed: int,
    show_first_combat: bool,
    legendary_p: float,
    resistance_p: float,
    legendary_points: int | None,
    reckless_p: float,
    charge_p: float,
    utility_p: float,
) -> SimulationTask:
    """Crea una nueva tarea de simulación (purga antes las caducadas)."""
    cleanup_old_tasks(_TASK_TTL_HOURS)
    task_id = str(uuid.uuid4())[:8]
    task = SimulationTask(
        task_id=task_id,
        combatants=combatants,
        combatants_data=combatants_data,
        n=n,
        master_seed=master_seed,
        show_first_combat=show_first_combat,
        legendary_p=legendary_p,
        resistance_p=resistance_p,
        legendary_points=legendary_points,
        reckless_p=reckless_p,
        charge_p=charge_p,
        utility_p=utility_p,
    )
    _tasks[task_id] = task
    return task


def get_task(task_id: str) -> SimulationTask | None:
    """Obtiene una tarea por ID."""
    return _tasks.get(task_id)


def drop_task(task_id: str) -> None:
    """Elimina una tarea del almacén (p.ej. si no llegó a arrancar)."""
    _tasks.pop(task_id, None)


def start_task(task: SimulationTask) -> None:
    """Inicia la ejecución de la tarea en un proceso dedicado (spawn)."""
    en_curso = active_task()
    if en_curso is not None and en_curso.task_id != task.task_id:
        raise SimulationBusyError("Ya hay una simulación en curso; cancela o espera a que termine.")

    task.status = "running"
    task.started_at = datetime.now()

    # D1: Semilla maestra directa (paridad CLI) - NO derive_seeds
    # El worker usa master_seed directamente como seed de simulate()
    # Usa combatants_data ya serializados (receta completa para worker)
    payload = {
        "combatants_data": task.combatants_data,
        "n": task.n,
        "seed": task.master_seed,  # semilla maestra directa
        "legendary_p": task.legendary_p,
        "resistance_p": task.resistance_p,
        "legendary_points": task.legendary_points,
        "reckless_p": task.reckless_p,
        "charge_p": task.charge_p,
        "utility_p": task.utility_p,
        "show_first_combat": task.show_first_combat,
    }

    out_queue = _ctx.Queue()
    proc = _ctx.Process(
        target=_worker_main,
        args=(payload, out_queue),
        daemon=True,
        name=f"dndsim-{task.task_id}",
    )
    proc.start()
    task.process = proc
    task.result_queue = out_queue

    threading.Thread(
        target=_monitor, args=(task,), daemon=True, name=f"dndsim-mon-{task.task_id}"
    ).start()


def cancel_task(task: SimulationTask) -> bool:
    """Cancela una tarea en curso (mata el proceso). `False` si ya terminó."""
    if task.status not in _ACTIVE_STATUSES:
        return False
    _terminate(task)
    return True


def cleanup_old_tasks(max_age_hours: int = _TASK_TTL_HOURS) -> None:
    """Purga tareas terminadas más antiguas que ``max_age_hours``."""
    now = datetime.now()
    to_remove = [
        tid
        for tid, task in _tasks.items()
        if task.completed_at and (now - task.completed_at).total_seconds() > max_age_hours * 3600
    ]
    for tid in to_remove:
        del _tasks[tid]


__all__ = [
    "SimulationTask",
    "SimulationBusyError",
    "shutdown_executor",
    "active_task",
    "create_simulation_task",
    "get_task",
    "drop_task",
    "start_task",
    "cancel_task",
    "cleanup_old_tasks",
]
