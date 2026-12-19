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
import random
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
    n_workers: int = 1  # 1 = monolítico (paridad CLI exacta); >1 divide n en lotes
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
    # Ejecución multi-worker
    expected_workers: int = 1
    worker_results: list[dict] = field(default_factory=list)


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
    """Mata todos los procesos de la tarea si siguen vivos y la marca cancelada."""
    procs = getattr(task, "_procs", None) or [task.process]
    any_alive = False
    t0 = time.monotonic()
    for proc in procs:
        if proc is None:
            continue
        if proc.is_alive():
            any_alive = True
            proc.terminate()
    for proc in procs:
        if proc is None:
            continue
        proc.join(timeout=5)
        if proc.is_alive():  # pragma: no cover - defensa
            proc.kill()
            proc.join(timeout=5)
    if any_alive:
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


def derive_seed(master_seed: int, index: int) -> int:
    """
    Deriva una sub-semilla determinística de ``master_seed`` para el lote
    ``index``. Misma master_seed + mismo índice siempre devuelve el mismo
    sub-seed, y índices distintos devuelven sub-seeds distintos (con
    probabilidad abrumadora). Esto permite dividir ``n`` combates entre varios
    procesos y que la mezcla de resultados sea reproducible.
    """
    rng = random.Random(master_seed)
    for _ in range(index + 1):
        rng.randint(0, 2**32 - 1)
    return rng.randint(0, 2**32 - 1)


def pct_sum_field(field: str, name: str, partials: list[dict], n_total: int) -> float:
    """Media ponderada de un campo anidado (p[field][name]) por n de cada lote."""
    return sum(float(p.get(field, {}).get(name, 0.0)) * int(p.get("n", 0)) for p in partials) / n_total


def _merge_stats(partials: list[dict]) -> dict:
    """
    Mezcla los stats parciales de varios lotes en un único dict idéntico (salvo
    redondeo insignificante) al que produciría simulate() monolítico con la
    misma master_seed.

    Se apoya en las distribuciones crudas expuestas por simulate()
    (rounds_dist, hp_left_dist, damage_*_dist) para recalcular percentiles y
    medias sobre la concatenación de todos los lotes, por lo que la mezcla es
    estadísticamente exacta. win_rate/draw_rate se reconstruyen por conteos
    enteros (rate * n_partial) para evitar pérdida de precisión.
    """
    if not partials:
        return {}
    if len(partials) == 1:
        return partials[0]

    n_total = sum(int(p.get("n", 0)) for p in partials)
    if n_total == 0:
        return partials[0]

    teams = partials[0].get("teams", {})

    def pct_sum(field: str) -> float:
        return sum(float(p.get(field, 0.0)) * int(p.get("n", 0)) for p in partials) / n_total

    def count_of_rate(rate_field: str, p: dict) -> int:
        return int(round(float(p.get(rate_field, 0.0)) * int(p.get("n", 0))))

    # win_rate / draw_rate por conteos enteros
    win_counts: dict[str, int] = {t: 0 for t in teams}
    draw_count = 0
    for p in partials:
        n_i = int(p.get("n", 0))
        for t in teams:
            win_counts[t] += int(round(float(p.get("win_rate", {}).get(t, 0.0)) * n_i))
        draw_count += int(round(float(p.get("draw_rate", 0.0)) * n_i))

    merged: dict = {
        "n": n_total,
        "win_rate": {t: win_counts[t] / n_total for t in teams},
        "draw_rate": draw_count / n_total,
        # Medias ponderadas por n (exactas)
        "rounds_avg": pct_sum("rounds_avg"),
        "rounds_median": _percentil_merged(partials, "rounds_dist", 50),
        "rounds_max": max(float(p.get("rounds_max", 0)) for p in partials),
        "rounds_std": _pstdev_merged(partials, "rounds_dist"),
        "rounds_p10": _percentil_merged(partials, "rounds_dist", 10),
        "rounds_p90": _percentil_merged(partials, "rounds_dist", 90),
        "any_pj_downed_rate": pct_sum("any_pj_downed_rate"),
        "multi_pj_downed_rate": pct_sum("multi_pj_downed_rate"),
        "attacks_vs_at_range_avg": pct_sum("attacks_vs_at_range_avg"),
        "legendary_points_spent_avg": pct_sum("legendary_points_spent_avg"),
        "legendary_resistances_used_avg": pct_sum("legendary_resistances_used_avg"),
        "area_targets_avg": pct_sum("area_targets_avg"),
        "action_limits": partials[0].get("action_limits"),
        "teams": teams,
    }

    # hp_left / damage por combatiente (medias ponderadas + distribuciones crudas)
    combatant_names = list(partials[0].get("hp_left_avg", {}).keys())
    for name in combatant_names:
        merged.setdefault("hp_left_avg", {})[name] = pct_sum_field("hp_left_avg", name, partials, n_total)
        merged.setdefault("damage_dealt_avg", {})[name] = pct_sum_field("damage_dealt_avg", name, partials, n_total)
        merged.setdefault("damage_received_avg", {})[name] = pct_sum_field("damage_received_avg", name, partials, n_total)
    merged["pj_downed_rate"] = {
        name: sum(float(p.get("pj_downed_rate", {}).get(name, 0.0)) * int(p.get("n", 0)) for p in partials) / n_total
        for name in combatant_names
    }

    # Distribuciones crudas concatenadas (percentiles exactos)
    merged["rounds_dist"] = [r for p in partials for r in p.get("rounds_dist", [])]
    for name in combatant_names:
        merged.setdefault("hp_left_dist", {})[name] = [v for p in partials for v in p.get("hp_left_dist", {}).get(name, [])]
        merged.setdefault("damage_dealt_dist", {})[name] = [v for p in partials for v in p.get("damage_dealt_dist", {}).get(name, [])]
        merged.setdefault("damage_received_dist", {})[name] = [v for p in partials for v in p.get("damage_received_dist", {}).get(name, [])]

    # hp_min_frac percentiles (no hay distribución cruda; media ponderada)
    for field in ("hp_min_frac_p5", "hp_min_frac_p10", "hp_min_frac_p25", "hp_min_frac_p10_by_name"):
        if field.endswith("_by_name"):
            merged[field] = {
                name: sum(float(p.get(field, {}).get(name, 0.0)) * int(p.get("n", 0)) for p in partials) / n_total
                for name in combatant_names
            }
        elif field in partials[0]:
            merged[field] = pct_sum(field)

    # Contadores totales aditivos
    merged["action_uses_total"] = _merge_counter_dicts([p.get("action_uses_total", {}) for p in partials])
    merged["area_uses_total"] = sum(int(p.get("area_uses_total", 0)) for p in partials)
    merged["legendary_actions_used_total"] = _merge_counter_dicts([p.get("legendary_actions_used_total", {}) for p in partials])
    for field in ("action_uses_avg", "conditions_applied_avg", "turns_lost_incapacitated_avg",
                  "escape_attempts_avg", "escape_successes_avg", "legendary_actions_used_avg"):
        if field in partials[0] and isinstance(partials[0][field], dict):
            merged[field] = {name: pct_sum_field(field, name, partials, n_total) for name in partials[0][field].keys()}

    merged["hp_max"] = partials[0].get("hp_max")
    merged["hp_left_pct_avg"] = partials[0].get("hp_left_pct_avg", {})
    return merged


def _pct_sum_field(field: str, name: str, partials: list[dict], n_total: int) -> float:
    return sum(float(p.get(field, {}).get(name, 0.0)) * int(p.get("n", 0)) for p in partials) / n_total


def _percentil_merged(partials: list[dict], dist_field: str, q: int) -> float:
    vals: list[float] = []
    for p in partials:
        vals.extend(p.get(dist_field, []))
    if not vals:
        return 0.0
    vals.sort()
    k = (len(vals) - 1) * q / 100
    f = int(k)
    c = min(f + 1, len(vals) - 1)
    if f == c:
        return float(vals[f])
    d0 = vals[f] * (c - k)
    d1 = vals[c] * (k - f)
    return d0 + d1


def _pstdev_merged(partials: list[dict], dist_field: str) -> float:
    import statistics as _statistics
    vals: list[float] = []
    for p in partials:
        vals.extend(p.get(dist_field, []))
    return _statistics.pstdev(vals) if vals else 0.0


def _merge_counter_dicts(dicts: list[dict]) -> dict:
    out: dict = {}
    for d in dicts:
        for k, v in d.items():
            out[k] = out.get(k, 0) + int(v)
    return out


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
    """Hilo de vigilancia: drena las colas mientras haya procesos vivos
    (evita deadlock de ``Queue`` con resultados grandes), acumula los
    resultados de cada worker y, al terminar todos, mezcla y fija el estado."""
    procs = getattr(task, "_procs", None) or [task.process]
    queues = getattr(task, "result_queues", None) or [task.result_queue]
    if not procs or not queues:
        return
    expected = max(1, int(getattr(task, "expected_workers", 1) or 1))
    message: tuple | None = None
    try:
        # Drenar de todas las colas hasta recibir un mensaje por cada worker
        # o que todos los procesos mueran.
        while len(task.worker_results) < expected and any(p.is_alive() for p in procs if p is not None):
            progressed = False
            for q in queues:
                try:
                    message = q.get(timeout=0.05)
                except queue_mod.Empty:
                    continue
                task.worker_results.append(message)
                progressed = True
            if not progressed:
                # Breve espera ocupada para no saturar la CPU
                time.sleep(0.01)
        # Último drenaje de todas las colas tras la muerte de los hijos
        while len(task.worker_results) < expected:
            progressed = False
            for q in queues:
                try:
                    message = q.get_nowait()
                except queue_mod.Empty:
                    continue
                task.worker_results.append(message)
                progressed = True
            if not progressed:
                break
    finally:
        for q in queues:
            with contextlib.suppress(Exception):
                q.close()

    if task.status == "cancelled":
        return  # la cancelación ya resolvió la tarea

    done = [m for m in task.worker_results if m[0] == "done"]
    errors = [m for m in task.worker_results if m[0] == "error"]

    if errors:
        task.error = str(errors[0][1])
        task.status = "error"
        task.progress = 100
        task.completed_at = datetime.now()
        return
    if not done:
        task.error = "Los procesos de simulación terminaron sin enviar resultado."
        task.status = "error"
        task.progress = 100
        task.completed_at = datetime.now()
        return

    partials = [m[1] for m in done]
    if len(partials) == 1:
        task.result = partials[0]
        task.first_combat_log = done[0][2] if task.show_first_combat else None
    else:
        task.result = _merge_stats(partials)
        # El log del primer combate solo lo trae el lote 0 (show_first_combat solo en i=0)
        task.first_combat_log = done[0][2] if task.show_first_combat else None

    task.status = "done"
    task.progress = 100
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
    n_workers: int = 1,
) -> SimulationTask:
    """Crea una nueva tarea de simulación (purga antes las caducadas).

    ``n_workers`` = 1 (default) ejecuta monolítico con master_seed directa
    (paridad CLI exacta). >1 divide ``n`` en lotes con sub-seeds derivadas.
    """
    cleanup_old_tasks(_TASK_TTL_HOURS)
    task_id = str(uuid.uuid4())[:8]
    task = SimulationTask(
        task_id=task_id,
        combatants=combatants,
        combatants_data=combatants_data,
        n=n,
        master_seed=master_seed,
        n_workers=max(1, int(n_workers)),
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
    """Inicia la ejecución de la tarea en uno o más procesos (spawn).

    n_workers == 1: un proceso con master_seed directa (paridad CLI exacta).
    n_workers > 1: divide ``n`` en lotes, cada proceso con sub-seed derivada
    de master_seed; los resultados se mezclan al final (_monitor).
    """
    en_curso = active_task()
    if en_curso is not None and en_curso.task_id != task.task_id:
        raise SimulationBusyError("Ya hay una simulación en curso; cancela o espera a que termine.")

    task.status = "running"
    task.started_at = datetime.now()

    n_workers = max(1, int(task.n_workers))
    task.expected_workers = n_workers
    task.worker_results = []

    base_n = task.n // n_workers
    resto = task.n % n_workers

    procs = []
    queues = []
    for i in range(n_workers):
        n_i = base_n + (1 if i < resto else 0)
        # n_workers == 1: semilla maestra directa (paridad CLI exacta).
        # n_workers > 1: sub-seed derivada de master_seed por lote.
        seed_i = task.master_seed if n_workers == 1 else derive_seed(task.master_seed, i)
        payload = {
            "combatants_data": task.combatants_data,
            "n": n_i,
            "seed": seed_i,
            "legendary_p": task.legendary_p,
            "resistance_p": task.resistance_p,
            "legendary_points": task.legendary_points,
            "reckless_p": task.reckless_p,
            "charge_p": task.charge_p,
            "utility_p": task.utility_p,
            "show_first_combat": task.show_first_combat and i == 0,  # solo lote 0 trae el log
        }
        out_queue = _ctx.Queue()
        proc = _ctx.Process(
            target=_worker_main,
            args=(payload, out_queue),
            daemon=True,
            name=f"dndsim-{task.task_id}-w{i}",
        )
        proc.start()
        procs.append(proc)
        queues.append(out_queue)

    # Guardar referencia al primer proceso (compatibilidad con _terminate)
    task.process = procs[0] if procs else None
    task._procs = procs  # lista de todos los procesos (atributo auxiliar)
    task.result_queues = queues  # una cola por worker (evita deadlock de cola compartida)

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
