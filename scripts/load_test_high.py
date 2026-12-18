#!/usr/bin/env python3
"""High count load test for complex enemies."""

import random
import time

from dnd_sim import load_monster
from dnd_sim.engine.stats import simulate
from party_builders import _build_party_random


def build_test_party():
    rng = random.Random(42)
    return _build_party_random(4, rng)


def run_load_test(enemy_count: int, enemy_type: str, simulations: int = 1000) -> float:
    party = build_test_party()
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


def find_max(enemy_type: str):
    print(f"\n=== {enemy_type.upper()} ===")
    for count in [30, 40, 50, 60, 80, 100]:
        try:
            elapsed = run_load_test(count, enemy_type)
            status = "OK" if elapsed < 60 else "LIMIT"
            print(f"  {count:3d} enemies: {elapsed:.2f}s [{status}]")
            if elapsed >= 60:
                break
        except Exception as e:
            print(f"  {count:3d} enemies: ERROR - {e}")
            break


if __name__ == "__main__":
    find_max("ogre")
    find_max("troll")
    find_max("wolf")
