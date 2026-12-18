#!/usr/bin/env python3
"""Load test: find max enemies that complete 1000 simulations in < 60s."""

import random
import time

from dnd_sim import load_monster
from dnd_sim.engine.stats import simulate
from party_builders import _build_party_random


def build_test_party():
    """Build a standard party of 4 PCs."""
    rng = random.Random(42)
    return _build_party_random(4, rng)


def run_load_test(enemy_count: int, enemy_type: str = "zombie", simulations: int = 1000) -> float:
    """Run simulation and return elapsed time in seconds."""
    party = build_test_party()

    # Load enemies
    enemies = []
    for i in range(1, enemy_count + 1):
        monster = load_monster(enemy_type)
        monster.name = f"{monster.name} {i}"
        enemies.append(monster)

    combatants = party + enemies

    start = time.perf_counter()
    simulate(combatants, n=simulations, seed=12345)
    elapsed = time.perf_counter() - start

    return elapsed


def find_max_enemies():
    """Binary search to find max enemies."""
    simulations = 1000
    time_limit = 60.0  # 1 minute

    # Initial range
    low = 1
    high = 200  # Initial upper bound
    best = 0

    print(f"=== Load test: {simulations} simulations, limit {time_limit}s ===")
    print("Enemy type: zombie (simple, good baseline)")
    print()

    # First, find an upper bound that fails
    print("--- Phase 1: find upper bound ---")
    test_counts = [1, 2, 4, 8, 16, 32, 64, 100, 150, 200]

    for count in test_counts:
        elapsed = run_load_test(count)
        status = "OK" if elapsed < time_limit else "LIMIT"
        print(f"  {count:3d} enemies: {elapsed:.2f}s [{status}]")
        if elapsed >= time_limit:
            high = count
            break
        best = count
        low = count + 1

    # If all passed, extend further
    if best == test_counts[-1]:
        print("  All initial tests passed, extending...")
        while True:
            high *= 2
            elapsed = run_load_test(high)
            status = "OK" if elapsed < time_limit else "LIMIT"
            print(f"  {high:3d} enemies: {elapsed:.2f}s [{status}]")
            if elapsed >= time_limit:
                low = best + 1
                break
            best = high
            low = high + 1

    # Binary search
    print(f"\n--- Phase 2: binary search [{low}, {high}] ---")
    while low <= high:
        mid = (low + high) // 2
        elapsed = run_load_test(mid)
        status = "OK" if elapsed < time_limit else "LIMIT"
        print(f"  {mid:3d} enemies: {elapsed:.2f}s [{status}]")

        if elapsed < time_limit:
            best = mid
            low = mid + 1
        else:
            high = mid - 1

    print("\n=== RESULT ===")
    print(f"Max enemies (zombie): {best}")
    print(f"Time for {best} enemies: {run_load_test(best):.2f}s")
    print(f"Time for {best + 1} enemies: {run_load_test(best + 1):.2f}s")

    return best


if __name__ == "__main__":
    find_max_enemies()
