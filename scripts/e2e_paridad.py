"""E2E paridad CLI vs API: JSON enteros. Resultados a e2e_resultado.txt."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient
from gui.backend.main import create_app

OUT = Path("e2e_resultado.txt")


def log(txt: str) -> None:
    with OUT.open("a", encoding="utf-8") as f:
        f.write(txt + "\n")
    print(txt)


def run_cli(party_spec, monster_spec, n, seed, reckless_p=0.5, charge_p=0.5,
            utility_p=0.05, legendary_p=1.0, resistance_p=1.0, legendary_points=None):
    cmd = [sys.executable, "-m", "scripts.main", "--json-report",
           "--simulations", str(n), "--seed", str(seed),
           "--reckless-p", str(reckless_p), "--charge-p", str(charge_p),
           "--utility-p", str(utility_p), "--legendary-p", str(legendary_p),
           "--resistance-p", str(resistance_p)]
    if legendary_points is not None:
        cmd += ["--legendary-points", str(legendary_points)]
    for s in party_spec:
        cmd += ["--party-subclass", s]
    for m in monster_spec:
        cmd += ["--monster", m]
    project_root = ROOT.parent
    res = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace", cwd=project_root)
    if res.returncode != 0:
        raise RuntimeError(f"CLI falló rc={res.returncode}: {res.stderr[-500:]}")
    txt = res.stdout
    # El JSON del reporte es el bloque que empieza con '{' al inicio de línea al final
    lines = txt.splitlines()
    idx = -1
    for i in range(len(lines) - 1, -1, -1):
        if lines[i].lstrip().startswith("{") and not lines[i].startswith(" "):
            idx = i
            break
    if idx == -1:
        raise RuntimeError("No JSON en CLI")
    return json.loads("\n".join(lines[idx:]))


def run_api(client, party_recipe, enemies, n, seed, **params):
    recipe = dict(party_recipe)
    recipe.update(params)
    resp = client.post("/api/simulate", json={
        "party_recipe": recipe, "enemies": enemies, "n": n, "seed": seed,
        "show_first_combat": False, **params})
    assert resp.status_code == 200, resp.text
    task_id = resp.json()["task_id"]
    import time
    for _ in range(400):
        data = client.get(f"/api/simulate/{task_id}").json()
        if data["status"] == "done":
            return data["result"]
        if data["status"] == "error":
            raise RuntimeError(f"API error: {data['error']}")
        time.sleep(0.25)
    raise TimeoutError("API no terminó")


def party_by_subclass(client, keys, seed):
    resp = client.post("/api/party/generate", json={
        "mode": "by_subclass", "subclass_keys": keys, "seed": seed,
        "reckless_p": 0.5, "charge_p": 0.5})
    assert resp.status_code == 200, resp.text
    return resp.json()["recipe"]


def party_random(client, size, seed):
    resp = client.post("/api/party/generate", json={
        "mode": "random", "size": size, "seed": seed,
        "reckless_p": 0.5, "charge_p": 0.5})
    assert resp.status_code == 200, resp.text
    return resp.json()["recipe"]


def diff_json(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k.endswith("_dist"):
                continue  # CLI no emite *_dist; diferencia estructural documentada
            if k not in a:
                log(f"FALTA EN CLI {path}.{k} (solo API)")
            elif k not in b:
                log(f"FALTA EN API {path}.{k} (solo CLI)")
            else:
                diff_json(a[k], b[k], f"{path}.{k}")
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            log(f"LONGITUD DISTINTA {path}: CLI={len(a)} API={len(b)}")
        else:
            for i, (x, y) in enumerate(zip(a, b)):
                diff_json(x, y, f"{path}[{i}]")
    elif a != b:
        log(f"DIFERENCIA {path}: CLI={a!r} API={b!r}")


def main():
    OUT.write_text("", encoding="utf-8")
    client = TestClient(create_app())
    # Todos los casos usan by_subclass con subclases válidas (coherente con
    # test_parity_cli: mode=random genera subclases que el motor CLI no reconoce).
    casos = [
        ("default_seed1", ["champion", "champion", "champion", "champion"],
         ["troll:1", "goblin-minion:3", "goblin-boss:1"], 1000, 1),
        ("seed7", ["champion", "life"],
         ["troll:1", "goblin-minion:3", "goblin-boss:1"], 1000, 7),
        ("2fighters_1caster_seed1", ["champion", "champion", "life"],
         ["troll:1"], 1000, 1),
    ]
    for nombre, party_spec, monster_spec, n, seed in casos:
        log(f"=== {nombre} (n={n}, seed={seed}) ===")
        cli = run_cli(party_spec, monster_spec, n, seed)
        recipe = party_by_subclass(client, party_spec, seed)
        enemies = [{"index": m.split(":")[0], "count": int(m.split(":")[1]) if ":" in m else 1}
                   for m in monster_spec]
        api = run_api(client, recipe, enemies, n, seed)
        diff_json(cli, api)
        log(f"--- fin {nombre} ---")
    client.close()
    log("E2E COMPLETADO")


if __name__ == "__main__":
    main()
