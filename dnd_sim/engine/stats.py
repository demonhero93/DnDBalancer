"""Simulaciones repetidas y estadísticas."""

import json
import math
import random
import statistics

from ..core.log import LogColor, colorize
from ..model.combatant import Combatant
from .combat import run_combat


def _percentil(valores: list, p: float) -> int | float:
    """Percentil por rango más cercano (p entre 0 y 100)."""
    if not valores:
        return 0
    ordenados = sorted(valores)
    posicion = max(1, math.ceil(p / 100 * len(ordenados)))
    return ordenados[posicion - 1]


def _acumular_resultados(results: list) -> tuple:
    """Suma usos, condiciones, escapes y leyenda de todos los combates."""
    # Usos por acción (sumados en todos los combates) y objetivos por área.
    action_uses: dict[str, int] = {}
    area_hits: list[int] = []
    # Condiciones: veces aplicada cada una y turnos perdidos por incapacitación.
    conditions_applied: dict[str, int] = {}
    turns_lost: dict[str, int] = {}
    escape_attempts: dict[str, int] = {}
    escape_successes: dict[str, int] = {}
    attacks_at_range = 0
    # Leyenda: acciones legendarias usadas, puntos gastados y resistencias.
    legendary_actions: dict[str, int] = {}
    legendary_points = 0
    legendary_resistances = 0
    for r in results:
        for name, count in (getattr(r, "action_uses", None) or {}).items():
            action_uses[name] = action_uses.get(name, 0) + int(count)
        area_hits.extend(getattr(r, "area_targets_hit", None) or [])
        for name, count in (getattr(r, "conditions_applied", None) or {}).items():
            conditions_applied[name] = conditions_applied.get(name, 0) + int(count)
        for name, count in (getattr(r, "turns_lost_incapacitated", None) or {}).items():
            turns_lost[name] = turns_lost.get(name, 0) + int(count)
        for name, count in (getattr(r, "escape_attempts", None) or {}).items():
            escape_attempts[name] = escape_attempts.get(name, 0) + int(count)
        for name, count in (getattr(r, "escape_successes", None) or {}).items():
            escape_successes[name] = escape_successes.get(name, 0) + int(count)
        attacks_at_range += int(getattr(r, "attacks_vs_at_range", 0) or 0)
        for name, count in (getattr(r, "legendary_actions_used", None) or {}).items():
            legendary_actions[name] = legendary_actions.get(name, 0) + int(count)
        legendary_points += int(getattr(r, "legendary_points_spent", 0) or 0)
        legendary_resistances += int(getattr(r, "legendary_resistances_used", 0) or 0)
    return (
        action_uses,
        area_hits,
        conditions_applied,
        turns_lost,
        escape_attempts,
        escape_successes,
        attacks_at_range,
        legendary_actions,
        legendary_points,
        legendary_resistances,
    )


def _limites_de_acciones(combatants: list[Combatant]) -> dict[str, dict]:
    """Límite de uso de las acciones con uso limitado (vive en la acción)."""
    action_limits: dict[str, dict] = {}
    for c in combatants:
        for action in getattr(c, "actions", []) or []:
            usage = getattr(action, "usage", None)
            if usage is None:
                continue
            name = getattr(action, "name", "") or ""
            action_limits.setdefault(
                name,
                {
                    "kind": getattr(usage.kind, "value", str(usage.kind)),
                    "uses_max": usage.uses_max,
                    "recharge_dice": usage.recharge_dice,
                    "recharge_min": usage.recharge_min,
                },
            )
    return action_limits


def _metricas_de_riesgo(results: list, combatants: list[Combatant], pj_names: list[str]) -> tuple:
    """PV mínimos por combate, cola de distribución y PJ caídos."""
    min_frac: dict[str, list[float]] = {c.name: [] for c in combatants}
    grupo_frac: list[float] = []
    bajos_pj: dict[str, int] = dict.fromkeys(pj_names, 0)
    any_downed = 0
    multi_downed = 0
    for r in results:
        mins = getattr(r, "min_hp", None) or {}
        fracs: dict[str, tuple[int, float]] = {}
        for c in combatants:
            valor = int(mins.get(c.name, r.survivors.get(c.name, 0)))
            frac = (valor / c.max_hp) if c.max_hp else 1.0
            min_frac[c.name].append(frac)
            fracs[c.name] = (valor, frac)
        if pj_names:
            grupo_frac.append(min(fracs[name][1] for name in pj_names))
            con_cero = sum(1 for name in pj_names if fracs[name][0] <= 0)
            any_downed += con_cero >= 1
            multi_downed += con_cero >= 2
            for name in pj_names:
                bajos_pj[name] += fracs[name][0] <= 0
    return min_frac, grupo_frac, bajos_pj, any_downed, multi_downed


def _hp_metrics(results: list, combatants: list[Combatant], hp_max: dict) -> dict:
    """PV medios restantes absolutos y porcentaje del máximo."""
    media = {c.name: statistics.mean(r.survivors[c.name] for r in results) for c in combatants}
    return {
        "hp_left_avg": media,
        "hp_max": hp_max,
        "hp_left_pct_avg": {
            c.name: (media[c.name] / c.max_hp * 100) if c.max_hp else 0.0 for c in combatants
        },
    }


def simulate(combatants: list[Combatant], n: int = 1000, seed: int | None = None) -> dict:
    rng = random.Random(seed)
    results = [run_combat(combatants, rng) for _ in range(n)]
    teams = {c.team for c in combatants}
    rounds = [r.rounds for r in results]
    hp_max = {c.name: c.max_hp for c in combatants}
    (
        action_uses,
        area_hits,
        conditions_applied,
        turns_lost,
        escape_attempts,
        escape_successes,
        attacks_at_range,
        legendary_actions,
        legendary_points,
        legendary_resistances,
    ) = _acumular_resultados(results)
    action_limits = _limites_de_acciones(combatants)
    # Daño medio de combate por combatiente.
    damage_dealt_avg = {
        c.name: statistics.mean(r.damage_dealt.get(c.name, 0) for r in results) for c in combatants
    }
    damage_received_avg = {
        c.name: statistics.mean(r.damage_received.get(c.name, 0) for r in results)
        for c in combatants
    }
    # Riesgo real y cola de distribución: PV mínimos por combate (los
    # registra el daño en rules.damage) y percentiles de rondas.
    pj_names = [c.name for c in combatants if c.team == "PJ"]
    (min_frac, grupo_frac, bajos_pj, any_downed, multi_downed) = _metricas_de_riesgo(
        results, combatants, pj_names
    )
    return {
        "n": n,
        "win_rate": {t: sum(r.winner == t for r in results) / n for t in teams},
        "draw_rate": sum(r.winner == "Empate" for r in results) / n,
        "rounds_avg": statistics.mean(rounds),
        "rounds_median": statistics.median(rounds),
        "rounds_max": max(rounds),
        **_hp_metrics(results, combatants, hp_max),
        # Estadísticas de uso de acciones y de áreas.
        "action_uses_avg": {name: total / n for name, total in action_uses.items()},
        "action_uses_total": action_uses,
        "action_limits": action_limits,
        "area_uses_total": len(area_hits),
        "area_targets_avg": statistics.mean(area_hits) if area_hits else 0.0,
        # Daño medio de combate (infligido y recibido) por combatiente.
        "damage_dealt_avg": damage_dealt_avg,
        "damage_received_avg": damage_received_avg,
        "teams": {c.name: c.team for c in combatants},
        # Condiciones (media de aplicaciones por combate) y turnos perdidos.
        "conditions_applied_avg": {name: total / n for name, total in conditions_applied.items()},
        "turns_lost_incapacitated_avg": {name: total / n for name, total in turns_lost.items()},
        # Escapes (intentos y aciertos por combate) y ataques a distancia.
        "escape_attempts_avg": {name: total / n for name, total in escape_attempts.items()},
        "escape_successes_avg": {name: total / n for name, total in escape_successes.items()},
        "attacks_vs_at_range_avg": attacks_at_range / n,
        # Leyenda (medias por combate).
        "legendary_actions_used_avg": {
            name: total / n for name, total in legendary_actions.items()
        },
        "legendary_actions_used_total": legendary_actions,
        "legendary_points_spent_avg": legendary_points / n,
        "legendary_resistances_used_avg": legendary_resistances / n,
        # Riesgo: PJ a 0 PV en algún momento del combate (por nombre y
        # combates con 1+ o 2+ PJ a la vez).
        "any_pj_downed_rate": any_downed / n,
        "multi_pj_downed_rate": multi_downed / n,
        "pj_downed_rate": {name: total / n for name, total in bajos_pj.items()},
        # Cola de PV mínimos (fracción del máximo): percentiles de grupo
        # (mínimo entre los PJ de cada combate) y P10 por combatiente.
        "hp_min_frac_p5": _percentil(grupo_frac, 5),
        "hp_min_frac_p10": _percentil(grupo_frac, 10),
        "hp_min_frac_p25": _percentil(grupo_frac, 25),
        "hp_min_frac_p10_by_name": {
            name: _percentil(fracs, 10) for name, fracs in min_frac.items()
        },
        # Variabilidad de rondas: desviación típica y percentiles.
        "rounds_std": statistics.pstdev(rounds),
        "rounds_p10": _percentil(rounds, 10),
        "rounds_p50": _percentil(rounds, 50),
        "rounds_p90": _percentil(rounds, 90),
        "rounds_p99": _percentil(rounds, 99),
        # Distribuciones para gráficas (opcional, solo si se pide).
        "rounds_dist": rounds,
        "hp_left_dist": {c.name: [r.survivors[c.name] for r in results] for c in combatants},
        "damage_dealt_dist": {
            c.name: [r.damage_dealt.get(c.name, 0) for r in results] for c in combatants
        },
        "damage_received_dist": {
            c.name: [r.damage_received.get(c.name, 0) for r in results] for c in combatants
        },
    }


# =============================================================================
# HELPERS DE COLOR PARA REPORTES
# =============================================================================


def _win_color(team: str, enabled: bool) -> str:
    """Color según equipo ganador."""
    if not enabled:
        return ""
    if team == "PJ":
        return LogColor.PJ
    if team == "NPC":
        return LogColor.NPC
    return LogColor.ATTACK  # Empate


def _pct_color(pct: float, enabled: bool) -> str:
    """Color según porcentaje: verde≥50, amarillo≥25, rojo<25."""
    if not enabled:
        return ""
    if pct >= 50:
        return LogColor.PJ
    if pct >= 25:
        return LogColor.ATTACK
    return LogColor.DAMAGE


def _hp_frac_color(frac: float, enabled: bool) -> str:
    """Color según fracción HP: verde≥0.5, amarillo≥0.2, rojo<0.2."""
    if not enabled:
        return ""
    if frac >= 0.5:
        return LogColor.PJ
    if frac >= 0.2:
        return LogColor.ATTACK
    return LogColor.DAMAGE


def _risk_color(rate: float, enabled: bool) -> str:
    """Color riesgo: verde<25%, amarillo<50%, rojo≥50%."""
    if not enabled:
        return ""
    if rate < 0.25:
        return LogColor.PJ
    if rate < 0.5:
        return LogColor.ATTACK
    return LogColor.DAMAGE


def _fmt_pct(value: float, enabled: bool = True) -> str:
    """Formatea porcentaje con color."""
    pct = value * 100
    c = _pct_color(pct, enabled)
    return colorize(f"{pct:.1f}%", c, enabled)


def _fmt_hp_pct(value: float, enabled: bool = True) -> str:
    """Formatea HP % con color."""
    c = _pct_color(value, enabled)
    return colorize(f"{value:.1f}%", c, enabled)


def _fmt_frac(value: float, enabled: bool = True) -> str:
    """Formatea fracción (0-1) con color HP."""
    c = _hp_frac_color(value, enabled)
    return colorize(f"{value:.2f}", c, enabled)


def _fmt_risk(value: float, enabled: bool = True) -> str:
    """Formatea riesgo (0-1) con color riesgo."""
    c = _risk_color(value, enabled)
    return colorize(f"{value * 100:.1f}%", c, enabled)


# =============================================================================
# PRINT REPORT
# =============================================================================


def print_report(stats: dict, json_output: bool = False, color: bool = True) -> None:
    """Imprime reporte de simulación.

    Args:
        stats: Diccionario devuelto por simulate().
        json_output: Si True, imprime JSON estructurado para gráficas.
        color: Si True, usa colores ANSI.
    """
    if json_output:
        # Filtrar claves serializables (excluir distribuciones grandes si se quiere)
        serializable = {k: v for k, v in stats.items() if not k.endswith("_dist")}
        print(json.dumps(serializable, indent=2, default=str))
        return

    print(f"\n=== {stats['n']} simulaciones ===")
    for team, rate in stats["win_rate"].items():
        c = _win_color(team, color)
        print(f"Victorias {team}: {colorize(f'{rate:.1%}', c, color)}")
    draw_rate = stats["draw_rate"]
    print(f"Empates: {colorize(f'{draw_rate:.1%}', LogColor.ATTACK, color)}")
    rounds_avg = stats["rounds_avg"]
    rounds_median = stats["rounds_median"]
    rounds_max = stats["rounds_max"]
    print(
        f"Rondas: media {colorize(f'{rounds_avg:.1f}', LogColor.BOLD, color)} "
        f"| mediana {colorize(str(rounds_median), LogColor.BOLD, color)} "
        f"| máx {colorize(str(rounds_max), LogColor.BOLD, color)}"
    )

    for name, hp in stats["hp_left_avg"].items():
        max_hp = (stats.get("hp_max") or {}).get(name, 0)
        pct = (hp / max_hp * 100) if max_hp else 0.0
        hp_str = colorize(f"{hp:.1f}", LogColor.BOLD, color)
        pct_str = _fmt_hp_pct(pct, color)
        max_str = colorize(str(max_hp), LogColor.DIM, color)
        print(f"HP medio restante de {name}: {hp_str} ({pct_str} de {max_str})")

    # Daño medio de combate, separado en PJ y monstruos.
    equipos = stats.get("teams") or {}
    print("\nDaño medio de combate:")
    for team, etiqueta in (("PJ", "PJ"), ("NPC", "Monstruos")):
        miembros = [name for name, equipo in equipos.items() if equipo == team]
        if not miembros:
            continue
        team_color = LogColor.PJ if team == "PJ" else LogColor.NPC
        print(f"  {colorize(etiqueta + ':', team_color, color)}")
        for name in miembros:
            infligido = (stats.get("damage_dealt_avg") or {}).get(name, 0.0)
            recibido = (stats.get("damage_received_avg") or {}).get(name, 0.0)
            inf_str = colorize(f"{infligido:.1f}", LogColor.PJ, color)
            rec_str = colorize(f"{recibido:.1f}", LogColor.DAMAGE, color)
            print(f"    {name}: {inf_str} infligido | {rec_str} recibido")

    if stats.get("area_uses_total"):
        print(
            f"Áreas por combate: {stats['area_uses_total'] / stats['n']:.2f} "
            f"| objetivos medios por área: {stats['area_targets_avg']:.2f}"
        )

    condiciones = stats.get("conditions_applied_avg") or {}
    if condiciones:
        print("Condiciones (media de aplicaciones por combate):")
        for name, avg in sorted(condiciones.items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"  {name}: {colorize(f'{avg:.2f}', LogColor.CONDITION, color)}")
    perdidos = stats.get("turns_lost_incapacitated_avg") or {}
    if perdidos:
        print("Turnos perdidos por incapacitación (media):")
        for name, avg in sorted(perdidos.items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"  {name}: {colorize(f'{avg:.2f}', LogColor.CONDITION, color)}")

    intentos = stats.get("escape_attempts_avg") or {}
    if intentos:
        print("Intentos de escape (media por combate):")
        for name, avg in sorted(intentos.items(), key=lambda kv: (-kv[1], kv[0])):
            exitos = (stats.get("escape_successes_avg") or {}).get(name, 0.0)
            print(f"  {name}: {avg:.2f} intentos | {exitos:.2f} exitos")
    if stats.get("attacks_vs_at_range_avg"):
        avg = stats["attacks_vs_at_range_avg"]
        print(f"Ataques contra objetivos a distancia: {avg:.2f} por combate")

    acciones_legendarias = stats.get("legendary_actions_used_avg") or {}
    if acciones_legendarias:
        print("Acciones legendarias (media de usos por combate):")
        for name, avg in sorted(acciones_legendarias.items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"  {name}: {colorize(f'{avg:.2f}', LogColor.LEGENDARY, color)}")
        print(
            f"Puntos legendarios gastados: {stats.get('legendary_points_spent_avg', 0.0):.2f} "
            f"por combate"
        )
        print(
            f"Resistencias legendarias gastadas: "
            f"{stats.get('legendary_resistances_used_avg', 0.0):.2f} por combate"
        )

    # Métricas clave de dificultad: riesgo, cola de PV mínimos y rondas.
    pj = [name for name, equipo in equipos.items() if equipo == "PJ"]
    if pj:
        print(f"\n=== Dificultad: métricas clave (n={stats['n']}) ===")
        print("Riesgo")
        any_rate = stats.get("any_pj_downed_rate", 0.0)
        multi_rate = stats.get("multi_pj_downed_rate", 0.0)
        any_str = _fmt_risk(any_rate, color)
        multi_str = _fmt_risk(multi_rate, color)
        desglose = " | ".join(
            f"{name} {_fmt_risk((stats.get('pj_downed_rate') or {}).get(name, 0.0), color)}"
            for name in pj
        )
        print(f"  {'Algún PJ a 0 PV:':<27}{any_str}   ({desglose})")
        print(f"  {'2+ PJ a 0 PV:':<27}{multi_str}")
        print("PV mínimos (fracción del máximo)")
        p5 = _fmt_frac(stats.get("hp_min_frac_p5", 0.0), color)
        p10 = _fmt_frac(stats.get("hp_min_frac_p10", 0.0), color)
        p25 = _fmt_frac(stats.get("hp_min_frac_p25", 0.0), color)
        print(f"  {'Grupo  P5 / P10 / P25:':<27}{p5} / {p10} / {p25}")
        por_nombre = stats.get("hp_min_frac_p10_by_name") or {}
        for name in pj:
            val = por_nombre.get(name, 0.0)
            print(f"  {name + ' P10:':<27}{_fmt_frac(val, color)}")
        print("Rondas")
        avg_str = colorize(f"{stats['rounds_avg']:.1f}", LogColor.BOLD, color)
        std_str = colorize(f"{stats.get('rounds_std', 0.0):.1f}", LogColor.BOLD, color)
        p10 = colorize(str(stats.get("rounds_p10", 0)), LogColor.BOLD, color)
        p50 = colorize(str(stats.get("rounds_p50", 0)), LogColor.BOLD, color)
        p90 = colorize(str(stats.get("rounds_p90", 0)), LogColor.BOLD, color)
        p99 = colorize(str(stats.get("rounds_p99", 0)), LogColor.BOLD, color)
        print(f"  {'media / std:':<27}{avg_str} / {std_str}")
        print(f"  {'P10 / P50 / P90 / P99:':<27}{p10} / {p50} / {p90} / {p99}")


__all__ = ["simulate", "print_report", "_percentil"]
