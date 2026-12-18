"""Circle of the Dreams (Círculo de los Sueños) - XGE,
adaptado a PHB 2024 levels 3, 6, 10, 14.

Features por nivel:
- 3: Balm of the Summer Court (Bonus Action, pool d6 = nivel,
  gasto máx nivel//2, cura + 1 temp HP/dado)
- 6: Hearth of Moonlight and Shadow (dato/log only:
  +5 Stealth/Perception en descanso, fuego invisible)
- 10: Hidden Paths (dato only: teleport self 60ft BA /
  ally 30ft Action, usos = max(1, WIS mod), recarga long rest)
- 14: Walker in Dreams (dato only: dream/scrying/
  teleportation circle en short rest, 1/long rest)
"""

from __future__ import annotations

from dataclasses import dataclass

from dnd_sim.core.classes import balm_dice_pool, hidden_paths_uses
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.rules.classes.common import _encadenar_hook

from ..features import DruidFeatures


@dataclass
class DreamsFeatures(DruidFeatures):
    """Rasgos del Circle of the Dreams."""

    # Balm of the Summer Court (nivel 3)
    balm_dice_max: int = 0
    balm_dice_current: int = 0

    # Hearth of Moonlight and Shadow (nivel 6) - solo dato/log
    hearth_active: bool = False

    # Hidden Paths (nivel 10) - solo dato
    hidden_paths_uses: int = 0
    hidden_paths_max: int = 0

    # Walker in Dreams (nivel 14) - solo dato
    walker_in_dreams_used: bool = False

    def on_long_rest(self, actor, ctx=None, rng=None) -> None:
        """Recarga Balm, Hidden Paths y Walker in Dreams. Idempotente, por eso
        se encadena al trait base (patrón land/spores/stars)."""
        if actor is not self.owner:
            return
        if self.balm_dice_max:
            self.balm_dice_current = self.balm_dice_max
            _log_line(
                ctx,
                f"{actor.name} recupera pool de Balm of the Summer Court ({self.balm_dice_max} d6)",
            )
        if self.hidden_paths_max:
            self.hidden_paths_uses = self.hidden_paths_max
            _log_line(ctx, f"{actor.name} recupera usos de Hidden Paths ({self.hidden_paths_max})")
        if self.walker_in_dreams_used:
            self.walker_in_dreams_used = False
            _log_line(ctx, f"{actor.name} recupera Walker in Dreams")


def apply_dreams(pj, level: int | None = None, rng=None) -> DreamsFeatures:
    """Aplica Circle of the Dreams al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "dreams")

    trait.circle = "dreams"
    domain = DreamsFeatures(name="Circle of the Dreams", level=trait.level)
    domain.owner = pj
    domain.circle = "dreams"

    # Balm of the Summer Court (nivel 3): pool = nivel d6s, Bonus Action
    if trait.level >= 3:
        domain.balm_dice_max = balm_dice_pool(trait.level)
        domain.balm_dice_current = domain.balm_dice_max
        from .actions import BalmOfSummerCourtAction

        pj.actions.append(BalmOfSummerCourtAction())

    # Hearth of Moonlight and Shadow (nivel 6): dato/log only
    if trait.level >= 6:
        domain.hearth_active = True
        _log_line(
            None,
            f"{pj.name} gana Hearth of Moonlight and Shadow (+5 Stealth/Perception en descansos, fuego invisible)",  # noqa: E501
        )

    # Hidden Paths (nivel 10): dato only, usos = max(1, WIS mod)
    if trait.level >= 10:
        wis_mod = pj.abilities.mod("wis") if hasattr(pj, "abilities") else 0
        domain.hidden_paths_max = hidden_paths_uses(wis_mod)
        domain.hidden_paths_uses = domain.hidden_paths_max
        _log_line(
            None, f"{pj.name} gana Hidden Paths ({domain.hidden_paths_max} usos, recarga long rest)"
        )

    # Walker in Dreams (nivel 14): dato only
    if trait.level >= 14:
        domain.walker_in_dreams_used = False
        _log_line(
            None,
            f"{pj.name} gana Walker in Dreams (dream/scrying/teleportation circle en short rest, 1/long rest)",  # noqa: E501
        )

    # Recarga en long rest: un solo encadenamiento (DreamsFeatures.on_long_rest
    # cubre Balm + Hidden Paths + Walker; antes había closures nunca registrados)
    _encadenar_hook(trait, domain, "on_long_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["DreamsFeatures", "apply_dreams"]
