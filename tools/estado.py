"""Imprime el estado cuantitativo actual de módulos y tests del repositorio."""
from __future__ import annotations

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "dnd_sim"
TESTS = ROOT / "tests"
LAYERS = ("core", "model", "rules", "engine", "data")


def _python_files(directory: Path) -> list[Path]:
    return sorted(
        path for path in directory.rglob("*.py")
        if "__pycache__" not in path.parts
    )


def _line_count(paths: list[Path]) -> int:
    return sum(len(path.read_text(encoding="utf-8").splitlines()) for path in paths)


def _collected_tests() -> int:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "--collect-only", "-q",
         "-p", "no:cacheprovider"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    output = result.stdout + "\n" + result.stderr
    match = re.search(r"(\d+)\s+tests? collected", output)
    if result.returncode != 0 or match is None:
        raise RuntimeError(
            "No se pudo obtener la colección de pytest:\n" + output[-4000:])
    return int(match.group(1))


def report() -> str:
    modules = _python_files(PACKAGE)
    groups: dict[str, list[Path]] = defaultdict(list)
    for path in modules:
        relative = path.relative_to(PACKAGE)
        group = relative.parts[0] if relative.parts[0] in LAYERS else "fachada/raíz"
        groups[group].append(path)

    test_files = _python_files(TESTS)
    lines = [
        "Estado cuantitativo de dnd_sim",
        f"Módulos: {len(modules)} | Líneas: {_line_count(modules)}",
        "",
        "Por capa:",
    ]
    for group in (*LAYERS, "fachada/raíz"):
        files = groups.get(group, [])
        noun = "módulo" if len(files) == 1 else "módulos"
        lines.append(
            f"  {group}: {len(files)} {noun} | {_line_count(files)} líneas")
    lines.extend([
        "",
        f"Tests: {len(test_files)} ficheros Python | "
        f"{_line_count(test_files)} líneas | {_collected_tests()} recolectados",
    ])
    return "\n".join(lines)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(report())
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
