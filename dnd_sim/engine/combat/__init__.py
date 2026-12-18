"""Motor de combate: ataques, iniciativa y bucle de rondas."""

from __future__ import annotations

from ...model.combatant import valid_targets  # noqa: F401  (reexport)
from .attack import _tag_modificadores, attack_roll, resolve_roll_mode  # noqa: F401  (reexport)
from .encounter import CombatResult, _invoke_policy, roll_initiative, run_combat  # noqa: F401  (reexport)
