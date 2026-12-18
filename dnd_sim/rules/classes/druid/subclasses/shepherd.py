"""Circle of the Shepherd (Círculo del Pastor) - XGE, adaptado a PHB 2024 levels 3, 6, 10, 14.

Features por nivel:
- 3: Speech of the Woods (dato: Sylvan, hablar con bestias/fey)
- 3: Spirit Totem (Bonus Action, 30ft radius, 3 tipos: Bear/Hawk/Unicorn, 1/short rest)
- 6: Mighty Summoner (+2 HP/HD, natural weapons = magical para bestias/fey invocadas)
- 10: Guardian Spirit (beast/fey en aura recupera HD/2 al fin de turno)
- 14: Faithful Summons (conjure animals 9th level, 4 CR2, 1 hour, no concentration, 1/long rest)

Límites del motor: no hay sistema de auras ni de invocaciones. Los efectos de
aura se aplican al invocar (aproximación) y los summons se quedan en
flag + log; `boost_summoned` expone Mighty Summoner para un pipeline futuro.
"""

from __future__ import annotations

from dataclasses import dataclass

from dnd_sim.core.classes import (
    SHEPHERD_FAITHFUL_SUMMONS_COUNT,
    SHEPHERD_FAITHFUL_SUMMONS_DURATION_ROUNDS,
    SHEPHERD_FAITHFUL_SUMMONS_MAX_CR,
    SHEPHERD_FAITHFUL_SUMMONS_SLOT_LEVEL,
    SHEPHERD_MIGHTY_SUMMONER_HP_PER_HD,
    SHEPHERD_TOTEM_BEAR_TEMP_HP_BASE,
    guardian_spirit_heal,
)
from dnd_sim.core.log import log_line as _log_line
from dnd_sim.rules.classes.common import _encadenar_hook

from ..features import DruidFeatures as _DruidFeatures


@dataclass
class ShepherdFeatures(_DruidFeatures):
    """Rasgos del Circle of the Shepherd."""

    # Speech of the Woods (nivel 3) - solo dato
    speech_of_the_woods: bool = False

    # Spirit Totem (nivel 3)
    spirit_totem_active: bool = False
    spirit_totem_type: str | None = None  # "bear", "hawk", "unicorn"
    spirit_totem_uses: int = 0
    spirit_totem_max_uses: int = 1  # 1 por short rest
    spirit_totem_rounds_remaining: int = 0
    spirit_totem_position: tuple[int, int] | None = None  # (x, y) en grid

    # Mighty Summoner (nivel 6)
    mighty_summoner: bool = False

    # Guardian Spirit (nivel 10)
    guardian_spirit: bool = False

    # Faithful Summons (nivel 14)
    faithful_summons_used: bool = False

    # ------------------------------------------------------------------
    # Hooks de descanso (idempotentes: encadenables al trait base)
    # ------------------------------------------------------------------
    def on_short_rest(self, actor, ctx=None, rng=None) -> None:
        if actor is not self.owner:
            return
        self._reset_totem(ctx)

    def on_long_rest(self, actor, ctx=None, rng=None) -> None:
        if actor is not self.owner:
            return
        self._reset_totem(ctx)
        self.faithful_summons_used = False

    def _reset_totem(self, ctx=None) -> None:
        self.spirit_totem_uses = self.spirit_totem_max_uses
        self.spirit_totem_active = False
        self.spirit_totem_type = None
        self.spirit_totem_rounds_remaining = 0
        self.spirit_totem_position = None
        _log_line(ctx, f"{self.owner.name} recupera uso de Spirit Totem")

    # ------------------------------------------------------------------
    # Fin de turno: duración del tótem
    # ------------------------------------------------------------------
    def on_turn_end(self, actor, ctx=None) -> None:
        """Solo en el dominio: encadenarlo al trait base lo ejecutaría dos
        veces, porque el motor despacha ``on_turn_end`` a todos los traits."""
        if actor is not self.owner or not self.spirit_totem_active:
            return
        self.spirit_totem_rounds_remaining -= 1
        if self.spirit_totem_rounds_remaining <= 0:
            self.spirit_totem_active = False
            self.spirit_totem_type = None
            self.spirit_totem_position = None
            _log_line(ctx, f"{actor.name} Spirit Totem se disipa")

    # ------------------------------------------------------------------
    # Faithful Summons (nivel 14)
    # ------------------------------------------------------------------
    def on_reduced_to_zero_hp(
        self, owner, amount, damage_type=None, source=None, crit=False, ctx=None, rng=None
    ):
        """Dispara Faithful Summons al caer a 0 PV. Devuelve None: el PJ muere
        igual; la feature solo invoca (gasta su uso). No encadenar al base
        (mismo motivo que on_turn_end)."""
        if owner is not self.owner or self.level < 14 or self.faithful_summons_used:
            return None
        self.faithful_summons_used = True
        _log_line(
            ctx,
            f"{owner.name} Faithful Summons: convoca {SHEPHERD_FAITHFUL_SUMMONS_COUNT} "
            f"bestias CR <= {SHEPHERD_FAITHFUL_SUMMONS_MAX_CR} (slot "
            f"{SHEPHERD_FAITHFUL_SUMMONS_SLOT_LEVEL}, "
            f"{SHEPHERD_FAITHFUL_SUMMONS_DURATION_ROUNDS} rondas, sin concentración)",
        )
        # shortcut: el motor no tiene pipeline de invocación; el spawn de las
        # bestias no está modelado, solo el gasto del uso (1/long rest).
        return None

    # ------------------------------------------------------------------
    # Spirit Totem: efectos de aura al invocar (aproximación sin auras)
    # ------------------------------------------------------------------
    def aplicar_aura(self, ctx=None) -> None:
        if self.spirit_totem_type == "bear":
            temp = SHEPHERD_TOTEM_BEAR_TEMP_HP_BASE + self.level
            owner = self.owner
            owner.temp_hp = max(int(getattr(owner, "temp_hp", 0) or 0), temp)
            _log_line(ctx, f"{owner.name} Bear Spirit: {temp} temp HP, ventaja FUE en el aura")
        elif self.spirit_totem_type == "hawk":
            _log_line(
                ctx,
                f"{self.owner.name} Hawk Spirit: ventaja Perception y reacción de ventaja en el aura",  # noqa: E501
            )
        elif self.spirit_totem_type == "unicorn":
            _log_line(
                ctx,
                f"{self.owner.name} Unicorn Spirit: detectar criaturas con ventaja; "
                f"hechizos curativos curan {self.level} extra por criatura en el aura",
            )
        if self.guardian_spirit:
            _log_line(
                ctx,
                f"{self.owner.name} Guardian Spirit: bestias/fey invocadas en el aura "
                f"curan {guardian_spirit_heal(self.level)} al fin de su turno",
            )

    # ------------------------------------------------------------------
    # Mighty Summoner (nivel 6)
    # ------------------------------------------------------------------
    def boost_summoned(self, summoned, ctx=None) -> bool:
        """Bonifica una bestia/fey invocada por el druida. Devuelve False si
        no aplica (feature apagada o tipo de criatura no cubierto).

        shortcut: el motor no despacha invocaciones; no hay llamador en el
        combate. Subir a pipeline de summons cuando exista.
        """
        if not self.mighty_summoner:
            return False
        if str(getattr(summoned, "creature_type", "")).lower() not in ("beast", "fey"):
            return False
        hd = int(getattr(summoned, "hit_dice", 0) or 0)
        if hd:
            bonus = hd * SHEPHERD_MIGHTY_SUMMONER_HP_PER_HD
            summoned.max_hp = int(getattr(summoned, "max_hp", 0)) + bonus
            summoned.hp = int(getattr(summoned, "hp", 0)) + bonus
            _log_line(
                ctx,
                f"{getattr(summoned, 'name', summoned)} Mighty Summoner: +{bonus} PG ({hd} HD)",
            )
        for attr in ("attacks", "weapons", "dynamic_weapons"):
            for atk in getattr(summoned, attr, None) or []:
                atk.magical = True
        return True


def apply_shepherd(pj, level: int | None = None, rng=None) -> ShepherdFeatures:
    """Aplica Circle of the Shepherd al PJ (requiere nivel >= 3)."""
    from ..features import _dominio_druid

    trait = _dominio_druid(pj, "shepherd")

    trait.circle = "shepherd"
    domain = ShepherdFeatures(name="Circle of the Shepherd", level=trait.level)
    domain.owner = pj
    domain.circle = "shepherd"

    # Speech of the Woods (nivel 3): dato/log only
    if trait.level >= 3:
        domain.speech_of_the_woods = True
        _log_line(None, f"{pj.name} gana Speech of the Woods (habla Sylvan, bestias/fey entienden)")
        domain.spirit_totem_max_uses = 1
        domain.spirit_totem_uses = 1
        from .actions import SpiritTotemAction

        pj.actions.append(SpiritTotemAction())

    # Mighty Summoner (nivel 6): +2 PG/HD, armas naturales mágicas
    if trait.level >= 6:
        domain.mighty_summoner = True

    # Guardian Spirit (nivel 10): curación en aura (log al invocar tótem)
    if trait.level >= 10:
        domain.guardian_spirit = True

    # Faithful Summons (nivel 14): trigger en on_reduced_to_zero_hp
    if trait.level >= 14:
        domain.faithful_summons_used = False

    # Descansos: solo estos dos se encadenan al base (son idempotentes y el
    # motor no los despacha a todos los traits). on_turn_end y
    # on_reduced_to_zero_hp viven SOLO en el dominio para no duplicarlos.
    _encadenar_hook(trait, domain, "on_short_rest")
    _encadenar_hook(trait, domain, "on_long_rest")

    pj.traits.append(domain)
    return domain


__all__ = ["ShepherdFeatures", "apply_shepherd"]
