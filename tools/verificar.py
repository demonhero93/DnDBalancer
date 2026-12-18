"""Ejecuta las verificaciones del repo y limita su resumen a una línea por control."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tools" / "baseline.json"
EXCEPCION_CAPA = "dnd_sim.model.combatant (capa 1) -> dnd_sim.rules.conditions (capa 2)"
POR_DEFECTO = (
    "arquitectura",
    "suite",
    "recuento",
    "capas",
    "dorado",
    "dorado-datos",
    "mapa",
    "puntos",
    "ruff",
    "mypy",
    "vulture",
)

Resultado = tuple[bool, str]
Ejecutable = Callable[[], Resultado]


def ejecutar(argumentos: list[str], *, utf8: bool = False) -> subprocess.CompletedProcess:
    entorno = os.environ.copy()
    if utf8:
        entorno["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        argumentos,
        cwd=ROOT,
        env=entorno,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def linea(nombre: str, correcto: bool, detalle: str = "") -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    estado = "OK" if correcto else "FALLA"
    sufijo = f" — {detalle}" if detalle else ""
    print(f"{estado} {nombre}{sufijo}")


def contar_tests() -> tuple[int | None, str]:
    resultado = ejecutar(
        [
            sys.executable,
            "-m",
            "pytest",
            "--collect-only",
            "-q",
            "-p",
            "no:cacheprovider",
        ]
    )
    salida = resultado.stdout + "\n" + resultado.stderr
    coincidencia = re.search(r"(\d+)\s+tests?\s+collected", salida, re.IGNORECASE)
    if resultado.returncode or coincidencia is None:
        return None, "no se pudo recolectar"
    return int(coincidencia.group(1)), ""


def comprobar_baseline(actual: int, actualizar: bool) -> tuple[bool, str]:
    try:
        baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
        esperado = baseline["tests"]
        if type(esperado) is not int or esperado < 0:
            raise ValueError("'tests' debe ser un entero no negativo")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        return False, f"baseline inválido ({error.__class__.__name__})"

    if actual < esperado:
        return False, f"{actual} < baseline {esperado}"
    if actual > esperado and actualizar:
        try:
            BASELINE.write_text(
                json.dumps({"tests": actual}, indent=2) + "\n",
                encoding="utf-8",
                newline="\n",
            )
        except OSError as error:
            return False, f"no se pudo actualizar baseline ({error.__class__.__name__})"
        return True, f"{actual} (baseline actualizado)"
    if actual > esperado:
        return True, f"{actual} (baseline {esperado}; usa --actualizar-baseline)"
    return True, str(actual)


def capas_ok() -> bool:
    resultado = ejecutar([sys.executable, "tools/capas.py"], utf8=True)
    if resultado.returncode:
        return False
    violaciones = [
        linea_.strip()
        for linea_ in resultado.stdout.splitlines()
        if re.match(r"\s+dnd_sim\..+ -> dnd_sim\.", linea_)
    ]
    return violaciones == [EXCEPCION_CAPA]


def comprobar(argumentos: list[str], *, utf8: bool = False) -> Resultado:
    try:
        resultado = ejecutar(argumentos, utf8=utf8)
    except OSError as error:
        return False, error.__class__.__name__
    if resultado.returncode:
        return False, f"exit {resultado.returncode}"
    return True, ""


def comprobar_recuento(actualizar: bool) -> Resultado:
    actual, error = contar_tests()
    if actual is None:
        return False, error
    return comprobar_baseline(actual, actualizar)


def comprobar_capas() -> Resultado:
    try:
        correcto = capas_ok()
    except OSError as error:
        return False, error.__class__.__name__
    return correcto, "" if correcto else "violación o excepción inesperada"


def pytest_carpeta(ruta: str) -> Resultado:
    return comprobar([sys.executable, "-m", "pytest", ruta, "-q"])


def construir(actualizar: bool) -> dict[str, tuple[str, Ejecutable]]:
    """Registro de verificaciones: nombre -> (descripción, ejecutor)."""
    return {
        "arquitectura": (
            "reglas de arquitectura (tests/arquitectura)",
            lambda: pytest_carpeta("tests/arquitectura"),
        ),
        "suite": (
            "suite completa (lenta)",
            lambda: comprobar([sys.executable, "-m", "pytest", "-q"]),
        ),
        "recuento": (
            "tests recogidos vs baseline",
            lambda: comprobar_recuento(actualizar),
        ),
        "capas": ("orden de importaciones (tools/capas.py)", comprobar_capas),
        "dorado": (
            "golden files (tools/dorado.py --comparar)",
            lambda: comprobar([sys.executable, "tools/dorado.py", "--comparar"]),
        ),
        "dorado-datos": (
            "golden de datos (tools/dorado_datos.py --comparar)",
            lambda: comprobar([sys.executable, "tools/dorado_datos.py", "--comparar"]),
        ),
        "mapa": (
            "mapa de módulos (tools/mapa.py --check)",
            lambda: comprobar([sys.executable, "tools/mapa.py", "--check"], utf8=True),
        ),
        "puntos": (
            "puntos (tools/puntos.py --check)",
            lambda: comprobar([sys.executable, "tools/puntos.py", "--check"]),
        ),
        "motor": ("tests del motor (tests/motor)", lambda: pytest_carpeta("tests/motor")),
        "reglas": ("tests de reglas (tests/reglas)", lambda: pytest_carpeta("tests/reglas")),
        "clases": ("tests de clases (tests/clases)", lambda: pytest_carpeta("tests/clases")),
        "datos": ("tests de datos (tests/datos)", lambda: pytest_carpeta("tests/datos")),
        "herramientas": (
            "tests de tools y test_debug",
            lambda: comprobar(
                [
                    sys.executable,
                    "-m",
                    "pytest",
                    "tests/tools",
                    "tests/test_debug.py",
                    "-q",
                ]
            ),
        ),
        "gui": ("tests de la GUI (gui/backend/tests)", lambda: pytest_carpeta("gui/backend/tests")),
        "ruff": (
            "lint ruff (repo con deuda pendiente)",
            lambda: comprobar([sys.executable, "-m", "ruff", "check", "."]),
        ),
        "mypy": (
            "type checking mypy",
            lambda: comprobar(
                [
                    sys.executable,
                    "-m",
                    "mypy",
                    "dnd_sim",
                    "gui/backend",
                    "--config-file",
                    "pyproject.toml",
                ]
            ),
        ),
        "vulture": (
            "dead code detection vulture",
            lambda: comprobar(
                [
                    sys.executable,
                    "-m",
                    "vulture",
                    "dnd_sim",
                    "gui/backend",
                    "--min-confidence",
                    "80",
                ]
            ),
        ),
    }


def seguro(ejecutor: Ejecutable) -> Resultado:
    try:
        return ejecutor()
    except OSError as error:
        return False, error.__class__.__name__


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rapido", action="store_true", help="omite la suite completa")
    parser.add_argument(
        "--actualizar-baseline", action="store_true", help="guarda el nuevo recuento si aumenta"
    )
    parser.add_argument(
        "--solo",
        action="append",
        metavar="NOMBRE",
        help="ejecuta solo estas verificaciones (repetible o separadas por comas; ver --listar)",
    )
    parser.add_argument(
        "--listar", action="store_true", help="muestra las verificaciones disponibles"
    )
    args = parser.parse_args()

    checks = construir(args.actualizar_baseline)
    if args.listar:
        for nombre, (descripcion, _) in checks.items():
            print(f"{nombre} — {descripcion}")
        return 0

    if args.solo:
        nombres: list[str] = []
        for valor in args.solo:
            nombres += [parte.strip() for parte in valor.split(",") if parte.strip()]
        if not nombres:
            parser.error("--solo requiere al menos un nombre; usa --listar")
        desconocidos = [nombre for nombre in nombres if nombre not in checks]
        if desconocidos:
            parser.error(
                "verificaciones desconocidas: " + ", ".join(desconocidos) + "; usa --listar"
            )
        seleccion = list(dict.fromkeys(nombres))
    else:
        seleccion = [nombre for nombre in POR_DEFECTO if not (args.rapido and nombre == "suite")]

    fallos = 0
    with ThreadPoolExecutor(max_workers=len(seleccion)) as pool:
        futuros = {pool.submit(seguro, checks[nombre][1]): nombre for nombre in seleccion}
        for futuro in as_completed(futuros):
            nombre = futuros[futuro]
            correcto, detalle = futuro.result()
            linea(nombre, correcto, detalle)
            fallos += not correcto
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
