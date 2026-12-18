"""Derivación determinista de semillas para reproducibilidad."""

from __future__ import annotations

import random


def derive_seeds(master_seed: int) -> tuple[int, int]:
    """
    Deriva sub-semillas determinísticamente a partir de la semilla maestra.

    Args:
        master_seed: Semilla principal del encuentro (int32)

    Returns:
        Tupla (party_seed, sim_seed) para generación de grupo y simulación.
    """
    rng = random.Random(master_seed)
    # Usar rangos grandes para evitar colisiones
    party_seed = rng.randrange(2**31)
    sim_seed = rng.randrange(2**31)
    return party_seed, sim_seed


def derive_batch_seeds(master_seed: int, num_batches: int) -> list[int]:
    """
    Deriva semillas para múltiples lotes de simulación paralela.

    Args:
        master_seed: Semilla principal
        num_batches: Número de lotes

    Returns:
        Lista de semillas, una por lote.
    """
    rng = random.Random(master_seed)
    return [rng.randrange(2**31) for _ in range(num_batches)]


__all__ = ["derive_seeds", "derive_batch_seeds"]
