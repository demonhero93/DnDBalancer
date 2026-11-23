"""O3: migra constructores de test idénticos a tests/helpers (temporal)."""
import ast
import collections
import pathlib
import re
import sys

NAMES = {"_abilities", "_barbaro", "_mon", "_monstruo", "_pj", "_ctx"}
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
            if isinstance(node, ast.FunctionDef) and node.name in NAMES:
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
    reg = {}
    helper_body = {}
    local_helper = {}  # (file, local) -> helper
    counters = collections.Counter()
    for name in ORDER:
        members_by_hash = [(h, locs) for (n, h), locs in groups.items()
                           if n == name and len(locs) >= 2]
        members_by_hash.sort(key=lambda kv: -len(kv[1]))
        for h, locs in members_by_hash:
            seg0 = locs[0][3]
            refs = sorted({r for r in re.findall(r"\b_[a-z]\w*\b", seg0)
                           if r != name and r in NAMES})
            parts = collections.defaultdict(list)
            for f, ln, end, seg in locs:
                res = tuple(local_helper.get((f, r)) for r in refs)
                if any(x is None for x in res):
                    continue
                parts[res].append((f, ln, end, seg))
            for res, ms in parts.items():
                if len(ms) < 2:
                    continue
                counters[name] += 1
                helper = f"{name[1:]}_{counters[name]}"
                seg = ms[0][3]
                for r, target in zip(refs, res):
                    seg = re.sub(rf"\b{re.escape(r)}\b", target, seg)
                reg[(name, h, res)] = helper
                helper_body[helper] = (name, seg, [m[0] for m in ms])
                for f, _, _, _ in ms:
                    local_helper[(f, name)] = helper
    return reg, helper_body, local_helper


def hits_for(path, reg, local_helper):
    src, _ = read(path)
    tree = ast.parse(src)
    hits = []
    for node in tree.body:
        if not (isinstance(node, ast.FunctionDef) and node.name in NAMES):
            continue
        seg = ast.get_source_segment(src, node)
        refs = sorted({r for r in re.findall(r"\b_[a-z]\w*\b", seg)
                       if r != node.name and r in NAMES})
        res = tuple(local_helper.get((path, r)) for r in refs)
        helper = reg.get((node.name, hash(seg), res))
        if helper:
            hits.append((node.lineno, node.end_lineno, node.name, helper))
    return src, hits


def transform_file(path, reg, local_helper):
    src, bom = read(path)
    _, hits = hits_for(path, reg, local_helper)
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
REG, HELPER_BODY, LOCAL_HELPER = build_registry(groups_all)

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
    n = transform_file(t, REG, LOCAL_HELPER)
    print(f"{t}: {n}")
    total += n
print(f"total: {total}")
