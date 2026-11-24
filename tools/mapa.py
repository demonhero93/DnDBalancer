"""Genera MAPA.md: una línea por módulo de dnd_sim (paso O1 del plan).

Uso:
    python tools/mapa.py            # reescribe MAPA.md
    python tools/mapa.py --stdout   # imprime sin escribir
    python tools/mapa.py --check    # comprueba MAPA.md sin escribir

Cada línea: ruta · nº líneas · primera frase del docstring · hasta 6
nombres públicos (`def`/`class` sin guion bajo a nivel de módulo).
Se conserva como parte de la verificación habitual.
"""
from __future__ import annotations

import argparse
import ast
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PAQUETE = RAIZ / "dnd_sim"
SALIDA = RAIZ / "MAPA.md"
MAX_NOMBRES = 6


def _primera_frase(docstring: str | None) -> str:
    if not docstring:
        return "(sin docstring)"
    linea = " ".join(docstring.strip().split())
    for fin in (". ", "。"):
        if fin in linea:
            return linea.split(fin)[0].strip() + "."
    return linea


def _nombres_publicos(arbol: ast.Module) -> list[str]:
    nombres: list[str] = []
    for nodo in arbol.body:
        if isinstance(nodo, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not nodo.name.startswith("_"):
                nombres.append(nodo.name)
        elif isinstance(nodo, ast.Assign):
            for objetivo in nodo.targets:
                if (isinstance(objetivo, ast.Name)
                        and not objetivo.id.startswith("_")
                        and objetivo.id.isupper()):
                    nombres.append(objetivo.id)
    return nombres[:MAX_NOMBRES]


def generar() -> str:
    lineas = [
        "# MAPA de dnd_sim",
        "",
        "Generado por `python tools/mapa.py`. Una línea por módulo: "
        "ruta · líneas · primera frase del docstring · nombres públicos "
        f"(máx {MAX_NOMBRES}). Localiza antes de leer.",
        "",
    ]
    rutas = sorted(
        p for p in PAQUETE.rglob("*.py")
        if "__pycache__" not in p.parts and p.name != "__init__.py"
    )
    # Los __init__ de fachada importan aparte al final.
    inits = sorted(
        p for p in PAQUETE.rglob("__init__.py")
        if "__pycache__" not in p.parts
    )
    for ruta in [*rutas, *inits]:
        texto = ruta.read_text(encoding="utf-8")
        try:
            arbol = ast.parse(texto)
        except SyntaxError:
            lineas.append(f"- {ruta.relative_to(RAIZ).as_posix()} · "
                          f"{len(texto.splitlines())} · (syntax error)")
            continue
        doc = _primera_frase(ast.get_docstring(arbol))
        nombres = ", ".join(_nombres_publicos(arbol)) or "—"
        rel = ruta.relative_to(RAIZ).as_posix()
        lineas.append(f"- {rel} · {len(texto.splitlines())} · {doc} · {nombres}")
    return "\n".join(lineas) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modo = parser.add_mutually_exclusive_group()
    modo.add_argument("--stdout", action="store_true",
                      help="imprime el mapa sin escribirlo")
    modo.add_argument("--check", action="store_true",
                      help="falla si MAPA.md no coincide con el mapa generado")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    contenido = generar()
    if args.check:
        if not SALIDA.exists() or SALIDA.read_text(encoding="utf-8") != contenido:
            print("Desactualizado: ejecuta python tools/mapa.py para escribir MAPA.md")
            return 1
        print("OK MAPA.md")
        return 0
    if args.stdout:
        print(contenido, end="")
        return 0
    SALIDA.write_text(contenido, encoding="utf-8", newline="\n")
    n = contenido.count("\n- ")
    print(f"OK {SALIDA.name}: {n} módulos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
