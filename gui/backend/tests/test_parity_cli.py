"""Tests de paridad CLI vs API (D1).

Verifica que la API produce resultados idénticos a la CLI para los mismos
parámetros. Ejecutar con: python -m pytest gui/backend/tests/test_parity_cli.py -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Añadir root al path para importar main.py (CLI)
sys.path.insert(0, str(Path(__file__).parents[3]))

from gui.backend.main import create_app


@pytest.fixture(scope="module")
def client() -> TestClient:
    return TestClient(create_app())


def run_cli_simulation(
    party_spec: list[str],
    monster_spec: list[str],
    n: int = 200,
    seed: int = 1,
    reckless_p: float = 0.5,
    charge_p: float = 0.5,
    utility_p: float = 0.05,
    legendary_p: float = 1.0,
    resistance_p: float = 1.0,
    legendary_points: int | None = None,
) -> dict:
    """Ejecuta main.py --json-report y devuelve el dict de resultados.

    El CLI imprime el log coloreado + el JSON al final. Extraemos el JSON final.
    """
    cmd = [
        sys.executable,
        "main.py",
        "--json-report",
        "--simulations",
        str(n),
        "--seed",
        str(seed),
        "--reckless-p",
        str(reckless_p),
        "--charge-p",
        str(charge_p),
        "--utility-p",
        str(utility_p),
        "--legendary-p",
        str(legendary_p),
        "--resistance-p",
        str(resistance_p),
    ]
    if legendary_points is not None:
        cmd.extend(["--legendary-points", str(legendary_points)])

    # Party: un --party-subclass por valor (action="append")
    if party_spec:
        for s in party_spec:
            cmd.extend(["--party-subclass", s])
    # Monsters (usar --monster repetido, no una sola vez con lista)
    if monster_spec:
        for m in monster_spec:
            cmd.extend(["--monster", m])

    result = subprocess.run(
        cmd,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        cwd=Path(__file__).parents[3],
    )
    if result.returncode != 0:
        raise RuntimeError(f"CLI falló: {result.stderr}")

    # El JSON es lo último que se imprime (print_report con json_output=True)
    # Buscar el JSON completo: empieza con '{' en una línea nueva al final
    stdout = result.stdout
    # Estrategia: el JSON está al final, intentamos parsear desde cada '{'
    # hacia adelante hasta que uno funcione (el outermost)
    # O mejor: buscar la última línea que empieza con '{' (sin indentación)
    lines = stdout.splitlines()
    json_start_idx = -1
    for i in range(len(lines) - 1, -1, -1):
        if lines[i].lstrip().startswith("{") and not lines[i].startswith(" "):
            json_start_idx = i
            break
    if json_start_idx == -1:
        # Fallback: buscar el último '{' en todo el texto
        last_brace = stdout.rfind("{")
        if last_brace == -1:
            raise RuntimeError("No se encontró JSON en salida CLI")
        json_str = stdout[last_brace:]
    else:
        json_str = "\n".join(lines[json_start_idx:])

    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        # Debug: guardar stdout para inspección
        debug_path = Path(__file__).parent / "cli_debug_output.txt"
        debug_path.write_text(stdout, encoding="utf-8")
        raise RuntimeError(f"Error parseando JSON: {e}\nGuardado en {debug_path}") from e


def start_api_simulation(
    client: TestClient,
    party_recipe: dict,
    enemies: list[dict],
    n: int = 200,
    seed: int = 1,
    reckless_p: float = 0.5,
    charge_p: float = 0.5,
    utility_p: float = 0.05,
    legendary_p: float = 1.0,
    resistance_p: float = 1.0,
    legendary_points: int | None = None,
    show_first_combat: bool = False,
    n_workers: int = 1,
) -> dict:
    """Inicia simulación via API y espera a que termine (polling)."""
    # Update recipe with latest parameters
    recipe = dict(party_recipe)
    recipe["reckless_p"] = reckless_p
    recipe["charge_p"] = charge_p
    resp = client.post(
        "/api/simulate",
        json={
            "party_recipe": recipe,
            "enemies": enemies,
            "n": n,
            "seed": seed,
            "show_first_combat": show_first_combat,
            "reckless_p": reckless_p,
            "charge_p": charge_p,
            "utility_p": utility_p,
            "legendary_p": legendary_p,
            "resistance_p": resistance_p,
            "legendary_points": legendary_points,
            "n_workers": n_workers,
        },
    )
    assert resp.status_code == 200, f"Error iniciando simulación: {resp.text}"
    task_id = resp.json()["task_id"]

    # Polling hasta done
    for _ in range(120):  # max 60s
        resp = client.get(f"/api/simulate/{task_id}")
        assert resp.status_code == 200
        data = resp.json()
        if data["status"] == "done":
            return data["result"]
        elif data["status"] == "error":
            raise RuntimeError(f"Simulación falló: {data['error']}")
        time.sleep(0.5)
    raise TimeoutError("Simulación no terminó a tiempo")


def compare_results(cli_result: dict, api_result: dict, test_name: str) -> None:
    """Compara resultados CLI vs API con tolerancia numérica."""
    # Campos clave a comparar
    key_fields = [
        "n",
        "win_rate",
        "draw_rate",
        "rounds_avg",
        "rounds_median",
        "rounds_max",
        "hp_left_avg",
        "damage_dealt_avg",
        "damage_received_avg",
        "teams",
        "conditions_applied_avg",
        "any_pj_downed_rate",
        "pj_downed_rate",
        "rounds_dist",
        "hp_left_dist",
        "damage_dealt_dist",
        "damage_received_dist",
    ]

    for field in key_fields:
        cli_val = cli_result.get(field)
        api_val = api_result.get(field)
        # Los campos _dist son opcionales: CLI los filtra en json_output
        if cli_val is None or api_val is None:
            continue

        if isinstance(cli_val, dict):
            for k in cli_val:
                assert k in api_val, f"{test_name}: clave {k} faltante en API"
                cv, av = cli_val[k], api_val[k]
                if isinstance(cv, float):
                    assert abs(cv - av) < 0.01, f"{test_name}: {field}.{k} diff: CLI={cv} API={av}"
                else:
                    assert cv == av, f"{test_name}: {field}.{k} diff: CLI={cv} API={av}"
        elif isinstance(cli_val, float):
            assert abs(cli_val - api_val) < 0.01, (
                f"{test_name}: {field} diff: CLI={cli_val} API={api_val}"
            )
        elif isinstance(cli_val, list):
            assert cli_val == api_val, f"{test_name}: {field} lista distinta"
        else:
            assert cli_val == api_val, f"{test_name}: {field} diff: CLI={cli_val} API={api_val}"


class TestParityCLI:
    """Tests de paridad CLI vs API.

    El bug _RNG_CREACION está corregido: ambos usan RNG explícito pasado a apply_class.
    """

    # (i) Encuentro default semilla 1 n=200 vs main.py --json-report
    def test_parity_default_encounter(self, client: TestClient) -> None:
        """Encuentro por defecto: 4 PJ aleatorios + troll:1 goblin-minion:3 goblin-boss:1, seed=1, n=200."""  # noqa: E501
        # CLI usa party aleatorio (--party 4 por defecto)
        cli_result = run_cli_simulation(
            party_spec=[],  # --party 4 por defecto
            monster_spec=["troll:1", "goblin-minion:3", "goblin-boss:1"],
            n=200,
            seed=1,
        )

        # API: necesitamos construir el mismo party aleatorio
        # Usamos /api/party/generate con seed=1, mode=random, size=4
        party_resp = client.post(
            "/api/party/generate",
            json={
                "mode": "random",
                "size": 4,
                "seed": 1,
                "reckless_p": 0.5,
                "charge_p": 0.5,
            },
        )
        assert party_resp.status_code == 200, party_resp.text
        party_data = party_resp.json()
        party_recipe = party_data["recipe"]

        enemies = [
            {"index": "troll", "count": 1},
            {"index": "goblin-minion", "count": 3},
            {"index": "goblin-boss", "count": 1},
        ]

        api_result = start_api_simulation(client, party_recipe, enemies, n=200, seed=1)
        compare_results(cli_result, api_result, "default_encounter")

    # (ii) Grupo 2 guerreros + 1 lanzador
    def test_parity_2fighters_1caster(self, client: TestClient) -> None:
        """2 fighters (champion) + 1 cleric (life), vs troll, seed=1, n=200."""
        party_spec = ["champion", "champion", "life"]
        monster_spec = ["troll:1"]

        cli_result = run_cli_simulation(
            party_spec=party_spec,
            monster_spec=monster_spec,
            n=200,
            seed=1,
        )

        party_resp = client.post(
            "/api/party/generate",
            json={
                "mode": "by_subclass",
                "subclass_keys": party_spec,
                "seed": 1,
                "reckless_p": 0.5,
                "charge_p": 0.5,
            },
        )
        assert party_resp.status_code == 200, party_resp.text
        party_recipe = party_resp.json()["recipe"]

        enemies = [{"index": "troll", "count": 1}]
        api_result = start_api_simulation(client, party_recipe, enemies, n=200, seed=1)
        compare_results(cli_result, api_result, "2fighters_1caster")

    # (iii) 2 ejecuciones seguidas idénticas (consistencia interna API)
    def test_parity_two_consecutive_runs(self, client: TestClient) -> None:
        """Dos ejecuciones API seguidas con misma semilla = mismos resultados."""
        party_resp = client.post(
            "/api/party/generate",
            json={
                "mode": "random",
                "size": 3,
                "seed": 42,
                "reckless_p": 0.5,
                "charge_p": 0.5,
            },
        )
        assert party_resp.status_code == 200
        party_recipe = party_resp.json()["recipe"]

        enemies = [{"index": "goblin-minion", "count": 2}]

        api_result1 = start_api_simulation(client, party_recipe, enemies, n=100, seed=42)
        api_result2 = start_api_simulation(client, party_recipe, enemies, n=100, seed=42)

        compare_results(api_result1, api_result2, "two_consecutive_runs")

    # (iv) Params no default
    @pytest.mark.parametrize(
        "params",
        [
            {"reckless_p": 0.8, "charge_p": 0.5, "utility_p": 0.05},
            {"reckless_p": 0.5, "charge_p": 0.8, "utility_p": 0.05},
            {"reckless_p": 0.5, "charge_p": 0.5, "utility_p": 0.2},
            {"reckless_p": 0.0, "charge_p": 0.0, "utility_p": 0.0},
            {"reckless_p": 1.0, "charge_p": 1.0, "utility_p": 1.0},
        ],
    )
    def test_parity_non_default_params(self, client: TestClient, params: dict) -> None:
        """Paridad con reckless/charge/utility_p no default."""
        party_spec = ["champion", "life"]
        monster_spec = ["ogre:1"]

        cli_result = run_cli_simulation(
            party_spec=party_spec,
            monster_spec=monster_spec,
            n=100,
            seed=7,
            **params,
        )

        party_resp = client.post(
            "/api/party/generate",
            json={
                "mode": "by_subclass",
                "subclass_keys": party_spec,
                "seed": 7,
                **params,
            },
        )
        assert party_resp.status_code == 200
        party_recipe = party_resp.json()["recipe"]

        enemies = [{"index": "ogre", "count": 1}]
        api_result = start_api_simulation(client, party_recipe, enemies, n=100, seed=7, **params)
        compare_results(cli_result, api_result, f"non_default_{params}")

    # (v) Huella grupo idéntica API vs CLI (party generation only, sin simulación)
    def test_party_fingerprint_worker_vs_cli(self, client: TestClient) -> None:
        """El grupo generado por /api/party/generate tiene misma huella que CLI.

        CLI NO pasa rng a _build_party_by_subclasses (usa _RNG_CREACION módulo).
        API ahora tampoco pasa rng (paridad exacta).
        """
        seed = 123

        # CLI party - _build_party_by_subclasses NO acepta rng (usa _RNG_CREACION global)
        from party_builders import _build_party_by_subclasses

        cli_party = _build_party_by_subclasses(["champion", "battle_master", "life"], 0.5, 0.5)
        cli_fingerprint = [(p.name, p.max_hp, p.ac, p.level, p.abilities.str) for p in cli_party]

        # API party
        party_resp = client.post(
            "/api/party/generate",
            json={
                "mode": "by_subclass",
                "subclass_keys": ["champion", "battle_master", "life"],
                "seed": seed,
                "reckless_p": 0.5,
                "charge_p": 0.5,
            },
        )
        assert party_resp.status_code == 200
        api_members = party_resp.json()["members"]
        api_fingerprint = [
            (m["name"], m["hp"], m["ac"], m["level"], m["abilities"]["str"]) for m in api_members
        ]

        assert cli_fingerprint == api_fingerprint, (
            f"Huella distinta: CLI={cli_fingerprint} API={api_fingerprint}"
        )

    # (vi) Reproducibilidad al paralelizar: dividir n entre varios lotes con
    # sub-semillas derivadas de la misma master_seed da un resultado mezclado
    # determinista (idéntico al repetir la misma división).
    def test_paralelizacion_mezcla_determinista(self) -> None:
        """_merge_stats sobre lotes con sub-semillas derivadas es reproducible."""
        from dnd_sim import PlayerCharacter, Abilities, Attack, AttackRange, simulate
        from gui.backend.services.simulation_runner import derive_seed, _merge_stats

        pj = PlayerCharacter(
            "Test", max_hp=30, ac=16, level=5,
            abilities=Abilities(str=16, dex=14, con=12, int=10, wis=13, cha=11),
            attacks=[Attack("Espada", "1d8+3", ability="str", range_type=AttackRange.MELEE)],
        )
        master_seed = 123
        n_total = 200

        # Referencia monolítico (misma seed directa)
        ref = simulate([pj], n=n_total, seed=master_seed)

        # División en 2 lotes con sub-semillas derivadas
        s1 = simulate([pj], n=n_total // 2, seed=derive_seed(master_seed, 0))
        s2 = simulate([pj], n=n_total // 2, seed=derive_seed(master_seed, 1))
        merged = _merge_stats([s1, s2])

        # n total se conserva
        assert merged["n"] == n_total
        # Reproducibilidad: repetir la misma división da el mismo mezclado
        s1b = simulate([pj], n=n_total // 2, seed=derive_seed(master_seed, 0))
        s2b = simulate([pj], n=n_total // 2, seed=derive_seed(master_seed, 1))
        merged2 = _merge_stats([s1b, s2b])
        assert merged == merged2, f"No reproducible: {merged} != {merged2}"

        # sub-semillas distintas por índice
        assert derive_seed(master_seed, 0) != derive_seed(master_seed, 1)
        # y son deterministas
        assert derive_seed(master_seed, 0) == derive_seed(master_seed, 0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
