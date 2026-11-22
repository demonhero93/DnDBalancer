"""Mide líneas y funciones largas del código fuente (paso O0 del plan).

Uso:
    python tools/medir.py            # resumen: top ficheros y funciones largas
    python tools/medir.py --json     # lo mismo, en JSON (para difs)

No toca código: solo lee con `ast` y `wc` equivalentes. Se conserva como
herramienta de verificación del plan de optimización.
"""
from __future__ import annotations

import argparse
import ast
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PAQUETES = ("dnd_sim", "tests", "tools")
# Umbral orientativo del plan: función > 80 líneas (anotar justificación).
UMBRAL_FUNCION = 80
# Fichero > 400 líneas (anotar justificación).
UMBRAL_FICHERO = 400


def _lineas_fichero(ruta: pathlib.Path) -> int:
    return len(ruta.read_text(encoding="utf-8").splitlines())


def _funciones(ruta: pathlib.Path) -> list[tuple[str, int, int]]:
    """[(nombre, línea inicio, nº líneas)] de funciones/métodos del fichero."""
    try:
        arbol = ast.parse(ruta.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return []
    salida: list[tuple[str, int, int]] = []
    for nodo in ast.walk(arbol):
        if isinstance(nodo, (ast.FunctionDef, ast.AsyncFunctionDef)):
            fin = max(
                (h.end_lineno for h in ast.walk(nodo) if hasattr(h, "end_lineno")
                 and h is not nodo) or [nodo.end_lineno]
            )
            # Longitud real: desde `def` hasta la última línea del cuerpo.
            fin = nodo.end_lineno or nodo.lineno
            salida.append((nodo.name, nodo.lineno, fin - nodo.lineno + 1))
    return salida


def medir() -> dict:
    ficheros: list[dict] = []
    funciones: list[dict] = []
    for paquete in PAQUETES:
        base = RAIZ / paquete
        if not base.is_dir():
            continue
        for ruta in sorted(base.rglob("*.py")):
            if "__pycache__" in ruta.parts:
                continue
            rel = ruta.relative_to(RAIZ).as_posix()
            n = _lineas_fichero(ruta)
            ficheros.append({"ruta": rel, "lineas": n})
            for nombre, linea, largo in _funciones(ruta):
                funciones.append({"ruta": rel, "linea": linea,
                                  "funcion": nombre, "lineas": largo})
    ficheros.sort(key=lambda f: f["lineas"], reverse=True)
    funciones.sort(key=lambda f: f["lineas"], reverse=True)
    return {
        "totales": {
            "ficheros": len(ficheros),
            "lineas": sum(f["lineas"] for f in ficheros),
            "funciones_sobre_umbral": sum(
                1 for f in funciones if f["lineas"] > UMBRAL_FUNCION),
            "ficheros_sobre_umbral": sum(
                1 for f in ficheros if f["lineas"] > UMBRAL_FICHERO),
        },
        "top_ficheros": ficheros[:15],
        "top_funciones": funciones[:15],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true",
                        help="salida JSON en vez de texto")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    datos = medir()
    if args.json:
        json.dump(datos, sys.stdout, ensure_ascii=False, indent=2)
        print()
        return 0
    t = datos["totales"]
    print(f"ficheros {t['ficheros']} · líneas {t['lineas']} · "
          f"ficheros >{UMBRAL_FICHERO} líneas: {t['ficheros_sobre_umbral']} · "
          f"funciones >{UMBRAL_FUNCION} líneas: {t['funciones_sobre_umbral']}")
    print("\nTop 15 ficheros:")
    for f in datos["top_ficheros"]:
        marca = " !" if f["lineas"] > UMBRAL_FICHERO else ""
        print(f"  {f['lineas']:5d}  {f['ruta']}{marca}")
    print("\nTop 15 funciones:")
    for f in datos["top_funciones"]:
        marca = " !" if f["lineas"] > UMBRAL_FUNCION else ""
        print(f"  {f['lineas']:5d}  {f['ruta']}:{f['linea']} "
              f"{f['funcion']}{marca}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
