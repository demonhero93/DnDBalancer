"""Ejecuta las verificaciones del repo y limita su resumen a una línea por control."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "tools" / "baseline.json"
EXCEPCION_CAPA = (
    "dnd_sim.model.combatant (capa 1) -> "
    "dnd_sim.rules.conditions (capa 2)"
)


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
    resultado = ejecutar([
        sys.executable, "-m", "pytest", "--collect-only", "-q",
        "-p", "no:cacheprovider",
    ])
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
        linea.strip()
        for linea in resultado.stdout.splitlines()
        if re.match(r"\s+dnd_sim\..+ -> dnd_sim\.", linea)
    ]
    return violaciones == [EXCEPCION_CAPA]


def comprobar(nombre: str, argumentos: list[str], *, utf8: bool = False) -> bool:
    try:
        resultado = ejecutar(argumentos, utf8=utf8)
    except OSError as error:
        linea(nombre, False, error.__class__.__name__)
        return False
    linea(nombre, resultado.returncode == 0,
          f"exit {resultado.returncode}" if resultado.returncode else "")
    return resultado.returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rapido", action="store_true",
                        help="omite la suite completa")
    parser.add_argument("--actualizar-baseline", action="store_true",
                        help="guarda el nuevo recuento si aumenta")
    args = parser.parse_args()
    fallos = 0

    fallos += not comprobar("arquitectura", [
        sys.executable, "-m", "pytest",
        "tests/arquitectura/test_arquitectura.py", "-q",
    ])
    if not args.rapido:
        fallos += not comprobar("suite", [sys.executable, "-m", "pytest", "-q"])

    try:
        actual, error = contar_tests()
        if actual is None:
            linea("recuento", False, error)
            fallos += 1
        else:
            correcto, detalle = comprobar_baseline(
                actual, args.actualizar_baseline)
            linea("recuento", correcto, detalle)
            fallos += not correcto
    except OSError as error:
        linea("recuento", False, error.__class__.__name__)
        fallos += 1

    try:
        correcto = capas_ok()
        linea("capas", correcto, "violación o excepción inesperada" if not correcto else "")
        fallos += not correcto
    except OSError as error:
        linea("capas", False, error.__class__.__name__)
        fallos += 1

    fallos += not comprobar("dorado", [
        sys.executable, "tools/dorado.py", "--comparar",
    ])
    fallos += not comprobar("dorado datos", [
        sys.executable, "tools/dorado_datos.py", "--comparar",
    ])
    fallos += not comprobar("mapa", [
        sys.executable, "tools/mapa.py", "--check",
    ], utf8=True)
    fallos += not comprobar("puntos", [
        sys.executable, "tools/puntos.py", "--check",
    ])
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
