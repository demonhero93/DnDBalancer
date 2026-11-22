"""Comparación dorada (paso O0 del plan): red de seguridad del RNG.

Guarda o compara las estadísticas completas de tres combates
representativos con semilla fija. Cualquier refactor que cambie el orden
de consumo de RNG altera la salida y `--comparar` lo detecta.

Uso:
    python tools/dorado.py --guardar    # crea tools/dorado.json
    python tools/dorado.py --comparar   # imprime OK o la primera diferencia

Sin red: los monstruos salen de `cache/` (ya descargados).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys
import warnings

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

# Avisos de datos sin efecto (hechizos ignorados etc.) ensucian la salida.
warnings.filterwarnings("ignore")

from dnd_sim.data.loader import load_monster  # noqa: E402
from dnd_sim.engine.stats import simulate  # noqa: E402

RUTA_JSON = RAIZ / "tools" / "dorado.json"
N = 300  # combates por escenario: suficiente y rápido (~segundos)

# Tres escenarios representativos: bárbaro puro, lanzador (EK) y
# legendario con guarida. Semillas fijas.
ESCENARIOS = {
    "barbaro_vs_gladiador": {"seed": 12345, "party": ["Barbaro"],
                             "monster": "gladiator"},
    "ek_vs_ogro": {"seed": 67890, "party": ["Eldrich_Knight"],
                   "monster": "ogre"},
    "grupo_vs_lich": {"seed": 24680, "party": ["Eldrich_Knight", "Barbaro"],
                      "monster": "lich"},
}


def _combatientes(nombre_party: list[str], monstruo: str) -> list:
    """PJ de `main.PARTY_TEMPLATES` por nombre + monstruo de cache."""
    import main  # importa la CLI aquí para no arrastrar sus avisos
    por_nombre = {t["name"]: t for t in main.PARTY_TEMPLATES}
    pjs = []
    for nombre in nombre_party:
        plantilla = por_nombre[nombre]
        # _build_party construye de la plantilla 0..n-1; para elegir por
        # nombre reconstruimos solo esa entrada.
        idx = [t["name"] for t in main.PARTY_TEMPLATES].index(nombre)
        pjs.append(main._build_party(idx + 1)[idx])
    pjs.append(load_monster(monstruo))
    return pjs


def calcular() -> dict:
    salida: dict = {}
    for nombre, esc in ESCENARIOS.items():
        combatientes = _combatientes(esc["party"], esc["monster"])
        salida[nombre] = simulate(combatientes, n=N, seed=esc["seed"])
    return salida


def _primera_diferencia(esperado: dict, actual: dict, camino: str = "") -> str | None:
    """Devuelve la ruta de la primera diferencia o None si son iguales."""
    if isinstance(esperado, dict) and isinstance(actual, dict):
        for clave in sorted(set(esperado) | set(actual)):
            sub = f"{camino}.{clave}" if camino else str(clave)
            if clave not in esperado:
                return f"{sub}: solo en la salida nueva"
            if clave not in actual:
                return f"{sub}: falta en la salida nueva"
            dif = _primera_diferencia(esperado[clave], actual[clave], sub)
            if dif:
                return dif
        return None
    if isinstance(esperado, list) and isinstance(actual, list):
        if len(esperado) != len(actual):
            return f"{camino}: longitudes {len(esperado)} != {len(actual)}"
        for i, (a, b) in enumerate(zip(esperado, actual)):
            dif = _primera_diferencia(a, b, f"{camino}[{i}]")
            if dif:
                return dif
        return None
    if esperado != actual:
        return f"{camino}: {esperado!r} != {actual!r}"
    return None


def guardar() -> int:
    datos = calcular()
    RUTA_JSON.write_text(
        json.dumps(datos, ensure_ascii=False, indent=2, sort_keys=True),
        encoding="utf-8")
    print(f"OK guardado {RUTA_JSON.relative_to(RAIZ)} "
          f"({len(datos)} escenarios, n={N})")
    return 0


def comparar() -> int:
    if not RUTA_JSON.exists():
        print("FALTA: tools/dorado.json no existe; ejecuta --guardar "
              "antes de tocar código fuente.", file=sys.stderr)
        return 1
    esperado = json.loads(RUTA_JSON.read_text(encoding="utf-8"))
    actual = calcular()
    dif = _primera_diferencia(esperado, actual)
    if dif is None:
        print("OK")
        return 0
    print(f"DIFF: {dif}", file=sys.stderr)
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--guardar", action="store_true",
                       help="guarda la referencia en tools/dorado.json")
    grupo.add_argument("--comparar", action="store_true",
                       help="repite y compara con la referencia")
    args = parser.parse_args()
    return guardar() if args.guardar else comparar()


if __name__ == "__main__":
    raise SystemExit(main())
