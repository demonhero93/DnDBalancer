"""O3: migra constructores de test idénticos a tests/helpers (temporal)."""
import ast
import collections
import pathlib
import re
import sys

NAMES = {
    "_abilities", "_barbaro", "_mon", "_monstruo", "_pj", "_ctx",
    "_RngSi", "_RngNo", "_RngFalla", "_firmas", "_load_fixture",
}
ORDER = ["_abilities", "_barbaro", "_mon", "_monstruo", "_pj", "_ctx"]


def read(path):
    raw = pathlib.Path(path).read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    # normaliza fin de línea: hash estable entre CRLF/LF
    return raw.decode("utf-8-sig").replace("\r\n", "\n"), bom


def write(path, src, bom):
    data = src.encode("utf-8")
    if bom:
        data = b"\xef\xbb\xbf" + data
    pathlib.Path(path).write_bytes(data)


def scan():
    defs = {}
    groups = collections.defaultdict(list)
    for p in sorted(pathlib.Path("tests").rglob("*.py")):
        if "__pycache__" in p.parts or p.name == "conftest.py":
            continue
        if "helpers" in p.parts:
            continue
        src, _ = read(p)
        try:
            tree = ast.parse(src)
        except SyntaxError as e:
            print(f"PARSE FAIL {p}: {e}")
            continue
        file_defs = []
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in NAMES:
                seg = ast.get_source_segment(src, node)
                item = (str(p), node.lineno, node.end_lineno, seg)
                file_defs.append(item)
                groups[(node.name, hash(seg))].append(item)
        defs[str(p)] = file_defs
    return defs, groups


def build_registry(groups):
    """(name, hash, resolución) -> helper; helper_body[helper] = (name, seg, files).

    `resolución` = tupla de helpers a los que resuelven los locales
    referenciados (p. ej. `_abilities`) en ese archivo. Si un locale se
    queda sin helper, el miembro no migra.
    """
    helper_files = {}
    helper_path = pathlib.Path("tests/helpers/__init__.py")
    for line in helper_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("# "):
            continue
        parts = line.split()
        if len(parts) < 9 or parts[3] not in NAMES or "ficheros:" not in line:
            continue
        helper = parts[1]
        original = parts[3]
        files = {name.strip() for name in line.rsplit(": ", 1)[1].split(",")}
        helper_files[helper] = (original, files)

    reg = {}
    for (name, body_hash), locs in groups.items():
        for path, _, _, _ in locs:
            basename = pathlib.Path(path).name
            matches = [helper for helper, (original, files) in helper_files.items()
                       if original == name and basename in files]
            if len(matches) == 1:
                reg[(pathlib.Path(path).as_posix(), name, body_hash)] = matches[0]
            elif len(matches) > 1:
                raise ValueError(f"helpers ambiguos para {path}: {matches}")
    return reg


def hits_for(path, reg):
    src, _ = read(path)
    tree = ast.parse(src)
    hits = []
    for node in tree.body:
        if not (isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in NAMES):
            continue
        seg = ast.get_source_segment(src, node)
        helper = reg.get((pathlib.Path(path).as_posix(), node.name, hash(seg)))
        if helper:
            hits.append((node.lineno, node.end_lineno, node.name, helper))
    return src, hits


def transform_file(path, reg):
    src, bom = read(path)
    _, hits = hits_for(path, reg)
    if not hits:
        return 0
    lines = src.splitlines(keepends=True)
    import_line = ("from helpers import " + ", ".join(
        f"{hp} as {nm}" for _, _, nm, hp in hits) + "\n")
    hit_ranges = {s: (s, e) for s, e, _, _ in hits}
    out = []
    emitted = False
    i = 0
    while i < len(lines):
        lineno = i + 1
        if lineno in hit_ranges:
            s, e = hit_ranges[lineno]
            if not emitted:
                out.append(import_line)
                emitted = True
            i = e
            continue
        out.append(lines[i])
        i += 1
    write(path, "".join(out), bom)
    return len(hits)


defs_all, groups_all = scan()
REG = build_registry(groups_all)

if "--write-helpers" in sys.argv:
    print("tests/helpers/__init__.py conserva el registro estable; no se regenera")
    sys.exit(0)

if "--write-helpers" in sys.argv:
    imports = (
        "from __future__ import annotations\n"
        "\n"
        "import random\n"
        "from types import SimpleNamespace\n"
        "\n"
        "from dnd_sim import Abilities, Attack, BarbarianFeatures, Monster, PlayerCharacter\n"
        "from dnd_sim.model.actions import CombatContext, TurnResources\n"
        "\n"
        "\n"
    )
    doc = (
        '"""Constructores de test compartidos (O3).\n'
        "\n"
        "Cuerpos idénticos a los que había copiados en cada fichero de tests;\n"
        "cada fichero los usa vía `from helpers import X as _n`.\n"
        '"""\n'
        "\n"
        "\n"
    )
    chunks = [doc, imports]
    for helper in sorted(HELPER_BODY, key=lambda k: (HELPER_BODY[k][0], k)):
        name, seg, files = HELPER_BODY[helper]
        uniq = sorted({pathlib.Path(f).name for f in files})
        chunks.append(f"# {helper} — {name} idéntico en {len(files)} ficheros: "
                      f"{', '.join(uniq)}\n")
        seg = re.sub(rf"\bdef {re.escape(name)}\b", f"def {helper}", seg, count=1)
        chunks.append(seg.rstrip() + "\n\n\n")
    pathlib.Path("tests/helpers").mkdir(exist_ok=True)
    pathlib.Path("tests/helpers/__init__.py").write_text(
        "".join(chunks), encoding="utf-8", newline="\n")
    print(f"helpers: {len(HELPER_BODY)} funciones")
    for h in sorted(HELPER_BODY, key=lambda k: (HELPER_BODY[k][0], k)):
        print(f"  {h} x{len(HELPER_BODY[h][2])}")
    mig = sorted({f for v in HELPER_BODY.values() for f in v[2]})
    print(f"files migrables: {len(mig)}")
    sys.exit(0)

total = 0
for t in [a for a in sys.argv[1:] if not a.startswith("--")]:
    if "--dry-run" in sys.argv:
        _, hits = hits_for(t, REG)
        n = len(hits)
        if n:
            print(f"{t}: {', '.join(helper for _, _, _, helper in hits)}")
    else:
        n = transform_file(t, REG)
    print(f"{t}: {n}")
    total += n
print(f"total: {total}")
