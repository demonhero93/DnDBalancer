"""CLI parsing y comandos de lista para main.py."""

from __future__ import annotations

import argparse
import os
import sys

from dnd_sim.core.log import LogColor, colorize
from party_templates import PARTY_TEMPLATES_BY_CLASS


def _print_classes_list() -> None:
    """Imprime todas las clases y sus subclases disponibles."""
    print(f"\n{colorize('CLASES Y SUBCLASES DISPONIBLES', LogColor.BOLD, True)}")
    print("=" * 60)
    for class_name, class_data in PARTY_TEMPLATES_BY_CLASS.items():
        base = class_data["base"]
        subs = class_data["subclasses"]
        print(f"\n{colorize(class_name.upper(), LogColor.BOLD, True)}")
        if base:
            base_name = base["name"]
            sub_name = base.get("subclass_name", "—")
            print(f"  {colorize('→ Base:', LogColor.DIM, True)} {base_name} (subclase: {sub_name})")
        for key, tmpl in subs.items():
            bullet = colorize("•", LogColor.PJ, True)
            name = f"{tmpl['name']:<30}"
            bracket = colorize(f"[{key}]", LogColor.DIM, True)
            print(f"  {bullet} {name} {bracket}")
    print()


def _print_subclasses_list(class_name: str) -> None:
    """Imprime las subclases de una clase específica."""
    class_name = class_name.lower()
    if class_name not in PARTY_TEMPLATES_BY_CLASS:
        print(f"Clase desconocida: {class_name}")
        return

    class_data = PARTY_TEMPLATES_BY_CLASS[class_name]
    print(f"\n{colorize(f'SUBCLASES DE {class_name.upper()}', LogColor.BOLD, True)}")
    print("=" * 60)
    if class_data["base"]:
        base = class_data["base"]
        base_name = base["name"]
        sub_name = base.get("subclass_name", "—")
        print(f"  {colorize('→ Base:', LogColor.DIM, True)} {base_name} [{sub_name}]")
    for key, tmpl in class_data["subclasses"].items():
        bullet = colorize("•", LogColor.PJ, True)
        name = f"{tmpl['name']:<30}"
        bracket = colorize(f"[{key}]", LogColor.DIM, True)
        print(f"  {bullet} {name} {bracket}")
    print()


def _colorize_log_line(line: str, color_enabled: bool) -> str:
    """Aplica color a una línea de log según su contenido."""
    if not color_enabled:
        return line

    # Rondas
    if line.startswith("-- Ronda"):
        return colorize(line, LogColor.ROUND)

    # Ataques y resultados
    if " -> " in line and " con " in line:
        if "crítico" in line.lower() or "crítico" in line:
            return colorize(line, LogColor.CRIT)
        if "falla" in line:
            return colorize(line, LogColor.MISS)
        if "impacta" in line or "acierta" in line:
            return colorize(line, LogColor.HIT)
        return colorize(line, LogColor.ATTACK)

    # Daño
    if "recibe" in line and "PV" in line:
        if "cura" in line.lower() or "recupera" in line.lower():
            return colorize(line, LogColor.HEAL)
        return colorize(line, LogColor.DAMAGE)

    # Curación
    if "recupera" in line and "PV" in line:
        return colorize(line, LogColor.HEAL)

    # Condiciones
    if any(word in line for word in ["queda ", "aplica ", "elimina ", "termina "]):
        if "Aturdido" in line or "Incapacitado" in line or "Inconsciente" in line:
            return colorize(line, LogColor.CONDITION)
        return colorize(line, LogColor.CONDITION)

    # Salvaciones
    if "salvación" in line.lower():
        if "supera" in line:
            return colorize(line, LogColor.SAVE_SUCCESS)
        if "falla" in line:
            return colorize(line, LogColor.SAVE_FAIL)
        return colorize(line, LogColor.SAVE)

    # Muerte/caída
    if "cae" in line and ("muere" in line or "inconsciente" in line or "0 PV" in line):
        return colorize(line, LogColor.DEATH)

    # Acciones legendarias
    if "legendaria" in line.lower() or "Legendaria" in line:
        return colorize(line, LogColor.LEGENDARY)

    # Furia
    if "Furia" in line or "temeridad" in line:
        return colorize(line, LogColor.RAGE)

    # Hechizos
    if "lanza " in line.lower() or "conjura " in line.lower():
        return colorize(line, LogColor.SPELL)

    # Utilitarias (Esquivar, etc.)
    if "esquiva" in line.lower():
        return colorize(line, LogColor.UTILITY)

    # Ganador
    if line.startswith("Ganador:"):
        if "PJ" in line:
            return colorize(line, LogColor.PJ)
        if "NPC" in line:
            return colorize(line, LogColor.NPC)
        return colorize(line, LogColor.BOLD)

    return line


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simulador de combate D&D 5e")
    parser.add_argument(
        "--monster",
        "-m",
        action="append",
        default=[],
        help="Monstruo a cargar desde la API (formato index o index:cantidad). "
        "Repetible. Ej: --monster owlbear --monster goblin:3",
    )
    parser.add_argument(
        "-n",
        "--simulations",
        type=int,
        default=1000,
        help="Número de simulaciones (default: 1000).",
    )
    parser.add_argument("--seed", type=int, default=1, help="Semilla RNG.")
    parser.add_argument("--verbose", action="store_true", help="Muestra el primer combate.")
    parser.add_argument(
        "--party",
        type=int,
        default=4,
        help="Número de personajes jugador del grupo (1-6). Default: 4.",
    )
    parser.add_argument(
        "--party-class",
        type=str,
        default=None,
        help="Filtrar grupo por clase (barbarian, fighter, rogue, monk, cleric, generic). "
        "Elige al azar entre base y subclases de esa clase.",
    )
    parser.add_argument(
        "--party-subclass",
        action="append",
        default=[],
        help="Subclase específica para el grupo (repetible). "
        "Ej: --party-subclass ancestral_guardian --party-subclass berserker",
    )
    parser.add_argument(
        "--party-diverse",
        "-d",
        type=int,
        default=None,
        help="Grupo diverso: N personajes de clases distintas con subclase aleatoria cada uno.",
    )
    parser.add_argument(
        "--list-classes",
        action="store_true",
        help="Lista todas las clases y subclases disponibles y sale.",
    )
    parser.add_argument(
        "--list-subclasses",
        type=str,
        default=None,
        help="Lista las subclases de una clase específica y sale.",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Desactiva colores en la salida.",
    )
    parser.add_argument(
        "--json-report",
        action="store_true",
        help="Imprime reporte en JSON (para gráficas/parseo).",
    )
    parser.add_argument(
        "--legendary-p",
        type=float,
        default=1.0,
        help="Probabilidad de que un monstruo legítimo use una acción "
        "legendaria en cada disparo (0.0-1.0). Default: 1.0.",
    )
    parser.add_argument(
        "--resistance-p",
        type=float,
        default=1.0,
        help="Probabilidad de que un monstruo Legendary Resistance convierta "
        "un fallo de salvación en éxito (0.0-1.0). Default: 1.0.",
    )
    parser.add_argument(
        "--legendary-points",
        type=int,
        default=None,
        help="Puntos legendarios finales por monstruo (fija el valor sin "
        "sumar el bonus de guarida). Default: base + 1.",
    )
    parser.add_argument(
        "--reckless-p",
        type=float,
        default=None,
        help="Probabilidad de que un bárbaro use Ataque Temerario en cada "
        "turno (0.0-1.0). Default: 0.5 (constante "
        "RECKLESS_USE_PROBABILITY).",
    )
    parser.add_argument(
        "--charge-p",
        type=float,
        default=None,
        help="Probabilidad de que un Cavalier simule un movimiento de "
        "carga en Ferocious Charger (0.0-1.0). Default: 0.5 "
        "(constante CHARGE_MOVE_PROBABILITY).",
    )
    parser.add_argument(
        "--utility-p",
        type=float,
        default=None,
        help="Probabilidad de usar una utilitaria (Esquivar/Agarrar/"
        "Empujar) en vez del ataque o acción previsto (0.0-1.0). "
        "Default: 0.05 (constante UTILITY_ACTION_PROBABILITY).",
    )
    return parser


def handle_list_commands(args) -> bool:
    """Maneja comandos de lista. Retorna True si debe salir."""
    if args.list_classes:
        _print_classes_list()
        return True

    if args.list_subclasses:
        _print_subclasses_list(args.list_subclasses)
        return True

    return False


def setup_colors(args) -> tuple[bool, bool]:
    """Configura colores y encoding. Retorna (color_enabled, windows_ansi_enabled)."""
    color_enabled = not args.no_color and os.environ.get("NO_COLOR") is None
    windows_ansi = False

    # En Windows, verificar si la terminal soporta ANSI
    if sys.platform == "win32":
        try:
            import ctypes

            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
            windows_ansi = True
        except Exception:
            pass

    return color_enabled, windows_ansi


__all__ = [
    "build_parser",
    "handle_list_commands",
    "setup_colors",
    "_colorize_log_line",
]
