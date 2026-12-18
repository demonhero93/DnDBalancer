"""Huella dorada de las salidas de los parsers para datos JSON locales."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import sys
import warnings
from dataclasses import fields, is_dataclass
from enum import Enum
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "cache"
FIXTURES = ROOT / "tests" / "fixtures"
REFERENCE = ROOT / "tools" / "dorado_datos.json"
sys.path.insert(0, str(ROOT))


def _leer(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _es_monstruo(data: object) -> bool:
    return (
        isinstance(data, dict)
        and ("hit_points" in data or "actions" in data)
        and ("name" in data or "index" in data)
    )


def _es_hechizo(data: object) -> bool:
    return (
        isinstance(data, dict)
        and "casting_time" in data
        and "level" in data
        and "description" in data
    )


def _entradas() -> list[tuple[str, str, Path]]:
    entradas: list[tuple[str, str, Path]] = []
    for path in sorted(CACHE.rglob("*.json")):
        relative = path.relative_to(CACHE)
        if relative.parts[0] not in {"monsters", "spells"}:
            continue
        kind = "monstruo" if relative.parts[0] == "monsters" else "hechizo"
        entradas.append((f"cache/{relative.as_posix()}", kind, path))

    for path in sorted(FIXTURES.rglob("*.json")):
        data = _leer(path)
        relative = path.relative_to(FIXTURES)
        if "spells" in relative.parts:
            if not _es_hechizo(data):
                raise ValueError(f"Fixture de hechizo invalido: {relative}")
            kind = "hechizo"
        elif _es_monstruo(data):
            kind = "monstruo"
        else:
            continue
        entradas.append((f"tests/fixtures/{relative.as_posix()}", kind, path))

    for key, kind, path in entradas:
        data = _leer(path)
        valido = _es_monstruo(data) if kind == "monstruo" else _es_hechizo(data)
        if not valido:
            raise ValueError(f"Entrada {kind} invalida: {key}")
    return entradas


def _canonico(value: object, visitados: set[int] | None = None) -> object:
    if visitados is None:
        visitados = set()
    if isinstance(value, Enum):
        return _canonico(value.value, visitados)
    if is_dataclass(value) and not isinstance(value, type):
        identidad = id(value)
        if identidad in visitados:
            return {"$ref": type(value).__name__}
        visitados.add(identidad)
        return {
            field.name: _canonico(getattr(value, field.name), visitados) for field in fields(value)
        }
    if isinstance(value, dict):
        identidad = id(value)
        if identidad in visitados:
            return {"$ref": "dict"}
        visitados.add(identidad)
        return {str(key): _canonico(value[key], visitados) for key in sorted(value, key=str)}
    if isinstance(value, (set, frozenset)):
        identidad = id(value)
        if identidad in visitados:
            return {"$ref": type(value).__name__}
        visitados.add(identidad)
        items = [_canonico(item, set()) for item in value]
        return sorted(
            items,
            key=lambda item: json.dumps(
                item, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            ),
        )
    if isinstance(value, (list, tuple)):
        identidad = id(value)
        if identidad in visitados:
            return {"$ref": type(value).__name__}
        visitados.add(identidad)
        return [_canonico(item, visitados) for item in value]
    if isinstance(value, Path):
        return value.as_posix()
    if isinstance(value, bytes):
        return value.hex()
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"Float no canonico: {value}")
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if hasattr(value, "__dict__"):
        identidad = id(value)
        if identidad in visitados:
            return {"$ref": type(value).__name__}
        visitados.add(identidad)
        return {key: _canonico(item, visitados) for key, item in sorted(vars(value).items())}
    raise TypeError(f"Tipo sin serializador canonico: {type(value).__name__}")


def _json_canonico(value: object) -> str:
    return json.dumps(
        _canonico(value), ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    )


def _get_spell_local(index: str) -> dict:
    for base in (CACHE / "spells", FIXTURES / "spells"):
        path = base / f"{index}.json"
        if path.is_file():
            data = _leer(path)
            if isinstance(data, dict):
                return data
            raise ValueError(f"JSON de hechizo no es un objeto: {path}")
    raise FileNotFoundError(f"Hechizo ausente en los datos locales: {index}")


def _resultado_monstruo(path: Path, kind: str) -> object:
    from dnd_sim.data import loader

    index = path.stem
    if kind == "fixture":
        raw = _leer(path)
        with patch.object(loader, "get_monster", return_value=raw):
            return loader.load_monster(index)
    return loader.load_monster(index)


def _resultado_hechizo(path: Path) -> object:
    from dnd_sim.data.spell_parser import parse_spell

    raw = _leer(path)
    return parse_spell(raw, monster_name=path.stem)


def generar() -> dict:
    entradas: dict[str, dict[str, str]] = {}
    resumen = {
        "monstruos_cache": 0,
        "monstruos_fixtures": 0,
        "hechizos_cache": 0,
        "hechizos_fixtures": 0,
        "errores_parser": 0,
    }
    # Ni load_monster ni los hechizos referenciados por monstruos pueden salir
    # a la red: get_monster lee el cache y get_spell se limita a archivos locales.
    with (
        patch("urllib.request.urlopen", side_effect=AssertionError("red desactivada")),
        patch("dnd_sim.data.api_client.get_spell", side_effect=_get_spell_local),
        warnings.catch_warnings(),
    ):
        warnings.simplefilter("ignore")
        for key, kind, path in _entradas():
            fuente = "fixtures" if key.startswith("tests/fixtures/") else "cache"
            categoria = f"{kind}s_{fuente}"
            resumen[categoria] += 1
            try:
                if kind == "monstruo":
                    resultado = _resultado_monstruo(
                        path, "fixture" if fuente == "fixtures" else "cache"
                    )
                else:
                    resultado = _resultado_hechizo(path)
                serializado = _json_canonico(resultado)
                error_parser = None
            except AssertionError:
                # La AssertionError del bloqueo de urlopen significa que algun
                # camino intento usar red; nunca se congela como salida dorada.
                raise
            except Exception as error:
                error_parser = type(error).__name__
                resumen["errores_parser"] += 1
                serializado = _json_canonico(
                    {"error": {"tipo": type(error).__name__, "mensaje": str(error)}}
                )
            entradas[key] = {
                "kind": kind,
                "sha256": hashlib.sha256(serializado.encode("utf-8")).hexdigest(),
            }
            if error_parser:
                entradas[key]["parser_error"] = error_parser
    return {
        "version": 1,
        "summary": {**resumen, "total": len(entradas)},
        "entries": {key: entradas[key] for key in sorted(entradas)},
    }


def _primera_diferencia(esperado: dict, actual: dict) -> str | None:
    antes = esperado.get("entries", {})
    despues = actual.get("entries", {})
    for key in sorted(set(antes) | set(despues)):
        if antes.get(key) != despues.get(key):
            return key
    if esperado.get("version") != actual.get("version"):
        return "version"
    if esperado.get("summary") != actual.get("summary"):
        return "resumen"
    return None


def guardar() -> int:
    actual = generar()
    REFERENCE.write_text(
        json.dumps(actual, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    total = actual["summary"]["total"]
    print(f"OK guardado {REFERENCE.relative_to(ROOT)} ({total} entradas)")
    return 0


def comparar() -> int:
    if not REFERENCE.exists():
        print("FALTA: tools/dorado_datos.json; ejecuta --guardar")
        return 1
    esperado = json.loads(REFERENCE.read_text(encoding="utf-8"))
    actual = generar()
    diferencia = _primera_diferencia(esperado, actual)
    if diferencia is not None:
        print(f"DIFF: {diferencia}")
        return 1
    print("OK")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modo = parser.add_mutually_exclusive_group(required=True)
    modo.add_argument(
        "--guardar", action="store_true", help="genera hashes de las salidas de parsers"
    )
    modo.add_argument("--comparar", action="store_true", help="compara con tools/dorado_datos.json")
    args = parser.parse_args()
    os.chdir(ROOT)
    try:
        return guardar() if args.guardar else comparar()
    except Exception as error:
        print(f"FALLO: {type(error).__name__}: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
