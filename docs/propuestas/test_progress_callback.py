"""Test para el parámetro opcional `progress` en _run_simulation_batch.

Este test verifica que:
1. Llamar con progress=None produce el mismo resultado que sin el parámetro.
2. Llamar con una función de callback produce el mismo resultado.
3. El callback se invoca con (n, n) al finalizar.

Este test se ejecuta en un worktree temporal donde el parche
docs/propuestas/progress-callback.patch está aplicado. NO se aplica
al working tree principal.
"""

import sys
import os

# Añadir el directorio raíz al path para importar los módulos del proyecto
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from unittest.mock import MagicMock
from gui.backend.services.simulation_runner import _run_simulation_batch
from gui.backend.engine_adapter import build_party_from_recipe, serialize_combatants_for_worker
from dnd_sim import load_monster


def build_test_combatants_data():
    """Construye datos serializados de combatants para un encuentro simple."""
    party = build_party_from_recipe("random", 2, None, [], [], 1, 0.5, 0.5)
    monsters = []
    for spec in ["troll:1"]:
        idx, cnt = spec.split(":") if ":" in spec else (spec, 1)
        for i in range(int(cnt)):
            m = load_monster(idx)
            if int(cnt) > 1:
                m.name = f"{m.name} {i+1}"
            monsters.append(m)

    combatants = party + monsters
    return serialize_combatants_for_worker(combatants)


def test_progress_none_equals_no_progress():
    """El resultado con progress=None es idéntico al de no pasar progress."""
    combatants_data = build_test_combatants_data()

    # Sin el parámetro progress
    stats_no_progress, log_no_progress = _run_simulation_batch(
        combatants_data=combatants_data,
        n=10,
        seed=1,
        legendary_p=1.0,
        resistance_p=1.0,
        legendary_points=None,
        reckless_p=0.5,
        charge_p=0.5,
        utility_p=0.05,
        show_first_combat=False,
    )

    # Con progress=None explícito
    stats_explicit_none, log_explicit_none = _run_simulation_batch(
        combatants_data=combatants_data,
        n=10,
        seed=1,
        legendary_p=1.0,
        resistance_p=1.0,
        legendary_points=None,
        reckless_p=0.5,
        charge_p=0.5,
        utility_p=0.05,
        show_first_combat=False,
        progress=None,
    )

    assert stats_no_progress == stats_explicit_none, (
        f"Stats difieren con progress=None vs sin parámetro:\n"
        f"  sin: {stats_no_progress}\n"
        f"  con: {stats_explicit_none}"
    )
    assert log_no_progress == log_explicit_none


def test_progress_callback_equals_no_progress():
    """El resultado con una función de callback es idéntico al de no pasarla."""
    combatants_data = build_test_combatants_data()

    # Sin progress
    stats_no_progress, log_no_progress = _run_simulation_batch(
        combatants_data=combatants_data,
        n=10,
        seed=1,
        legendary_p=1.0,
        resistance_p=1.0,
        legendary_points=None,
        reckless_p=0.5,
        charge_p=0.5,
        utility_p=0.05,
        show_first_combat=False,
    )

    # Con progress callback
    calls = []
    def mock_progress(done, total):
        calls.append((done, total))

    stats_with_progress, log_with_progress = _run_simulation_batch(
        combatants_data=combatants_data,
        n=10,
        seed=1,
        legendary_p=1.0,
        resistance_p=1.0,
        legendary_points=None,
        reckless_p=0.5,
        charge_p=0.5,
        utility_p=0.05,
        show_first_combat=False,
        progress=mock_progress,
    )

    assert stats_no_progress == stats_with_progress, (
        f"Stats difieren con progress callback vs sin:\n"
        f"  sin: {stats_no_progress}\n"
        f"  con: {stats_with_progress}"
    )
    assert log_no_progress == log_with_progress

    # Verificar que el callback se invocó al menos una vez con (n, n)
    assert len(calls) > 0, "El callback de progreso no fue invocado"
    assert (10, 10) in calls, f"El callback no recibió (10, 10); llamadas: {calls}"


if __name__ == "__main__":
    test_progress_none_equals_no_progress()
    print("OK: test_progress_none_equals_no_progress")
    test_progress_callback_equals_no_progress()
    print("OK: test_progress_callback_equals_no_progress")
    print("Todos los tests pasaron.")
