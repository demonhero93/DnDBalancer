"""Subclase Soulknife (Pícaro, PHB 2024).

Estado y rasgos de la subclase. Los dados de energía psiónica reutilizan
la tabla pura del Psi Warrior (``core.classes.fighter``): número y tamaño
dependen solo del nivel. Psychic Whispers y la mano libre son datos sin
efecto en el simulador; el resto de mecánicas se añade en pasos
posteriores.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes.fighter import psionic_dice_count, psionic_die_sides
from .....core.classes.rogue import MAX_LEVEL, MIN_LEVEL, ROGUE_SUBCLASS_LEVEL
from .....core.dice import roll_dice
from .....core.enums import AttackRange, DamageType
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....core.skills import normalize_skill
from .....model.actions import ActionType, CombatAction, _en_accion_de_ataque, _living_enemies
from .....model.attack import Attack
from ....conditions import Condition, RepeatSave, apply_condition, remove_condition
from ....saves import registrar_resistencia, saving_throw
from ....traits.base import Trait
from ...common import _contexto, _de
from ..features import RogueFeatures

#: Niveles de activación de los rasgos.
PSIONIC_POWER_LEVEL = 3
PSYCHIC_BLADES_LEVEL = 3
PSI_BOLSTERED_KNACK_LEVEL = 3
PSYCHIC_WHISPERS_LEVEL = 3
SOUL_BLADES_LEVEL = 9
PSYCHIC_VEIL_LEVEL = 13
REND_MIND_LEVEL = 17

#: Psychic Veil dura 1 hora; se aproxima a 600 rondas (dato sin efecto
#: práctico: ningún combate del simulador llega a esa duración).
PSYCHIC_VEIL_ROUNDS = 600


def hoja_psiquica(dados: str = "1d6") -> Attack:
    """Hoja psíquica: arma simple mágica, Finesse y arrojadiza."""
    return Attack(
        "Hoja Psíquica",
        dados,
        ability="dex",
        magical=True,
        damage_type=DamageType.PSYCHIC,
        range_type=AttackRange.MELEE_OR_RANGED,
        properties={"finesse", "thrown"},
    )


def _es_hoja_psiquica(atk: Any) -> bool:
    """¿El ataque es una hoja psíquica del Soulknife?"""
    return (
        getattr(atk, "name", "") == "Hoja Psíquica"
        and getattr(atk, "damage_type", None) is DamageType.PSYCHIC
    )


@dataclass
class SoulknifeFeatures(Trait):
    """Rasgos del Soulknife y reserva de dados psiónicos por combate."""

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    dados_restantes: int = 0
    dados_lados: int = 6
    veil_usos: int = 0
    _veil_activa: bool = field(default=False, repr=False, compare=False)
    rend_usos: int = 0

    def __post_init__(self) -> None:
        self.dados_lados = psionic_die_sides(self.level)
        if self.dados_restantes == 0:
            self.dados_restantes = psionic_dice_count(self.level)
        self.veil_usos = 1 if self.level >= PSYCHIC_VEIL_LEVEL else 0
        self.rend_usos = 1 if self.level >= REND_MIND_LEVEL else 0

    @property
    def psionic_power(self) -> bool:
        return self.level >= PSIONIC_POWER_LEVEL

    @property
    def psychic_blades(self) -> bool:
        return self.level >= PSYCHIC_BLADES_LEVEL

    @property
    def psi_bolstered_knack(self) -> bool:
        return self.level >= PSI_BOLSTERED_KNACK_LEVEL

    @property
    def psychic_whispers(self) -> bool:
        return self.level >= PSYCHIC_WHISPERS_LEVEL

    @property
    def soul_blades(self) -> bool:
        return self.level >= SOUL_BLADES_LEVEL

    @property
    def psychic_veil(self) -> bool:
        return self.level >= PSYCHIC_VEIL_LEVEL

    @property
    def rend_mind(self) -> bool:
        return self.level >= REND_MIND_LEVEL

    def reset(self) -> None:
        """Un combate nuevo: dados psiónicos y uso de Velo llenos."""
        self.dados_lados = psionic_die_sides(self.level)
        self.dados_restantes = psionic_dice_count(self.level)
        self.veil_usos = 1 if self.level >= PSYCHIC_VEIL_LEVEL else 0
        self._veil_activa = False
        self.rend_usos = 1 if self.level >= REND_MIND_LEVEL else 0

    def after_attack_roll(
        self, attacker: Any, target: Any, atk: Any, hit: bool, ctx: Any = None, rng: Any = None
    ) -> None:
        """Marca que este turno ya se atacó con la hoja psíquica."""
        if attacker is not self.owner or ctx is None:
            return
        if _es_hoja_psiquica(atk):
            ctx.psychic_blade_attacked = True

    def decidir_homing_strike(
        self,
        attacker: Any,
        target: Any,
        atk: Any,
        rango: Any,
        *,
        roll: int,
        total: int,
        ca: int,
        hit: bool,
        ctx: Any = None,
        rng: Any = None,
        log: Any = None,
    ) -> tuple[bool, int]:
        """Homing Strikes (9): dado psiónico a una hoja psíquica fallida.

        Se ofrece solo con la hoja, dados disponibles y sin 1 natural. El
        dado se gasta únicamente si convierte el fallo en impacto.
        """
        if (
            attacker is not self.owner
            or not self.soul_blades
            or hit
            or roll == 1
            or self.dados_restantes <= 0
            or rng is None
            or not _es_hoja_psiquica(atk)
        ):
            return hit, total
        if pick(rng, ("no", "si")) == "no":
            return hit, total
        dado = int(roll_dice(f"1d{self.dados_lados}", rng))
        total += dado
        if total < ca:
            return False, total
        self.dados_restantes -= 1
        _log_line(
            ctx,
            f"{getattr(attacker, 'name', attacker)} usa "
            f"Homing Strikes: +{dado} a la tirada "
            f"(total {total})",
        )
        return True, total

    def after_failed_check(self, target: Any, ability: Any, result: Any, ctx: Any = None):
        """Psi-Bolstered Knack: suma un dado psiónico a una prueba fallida.

        Solo con competencia (o Expertise) en la habilidad, dados
        disponibles y decisión afirmativa. El dado se gasta únicamente si
        el total pasa a superar la CD.
        """
        if (
            target is not self.owner
            or not self.psi_bolstered_knack
            or ctx is None
            or self.dados_restantes <= 0
        ):
            return None
        if getattr(result, "success", False):
            return None
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return None
        skill = getattr(result, "skill", None)
        if skill is None:
            return None
        nombre = normalize_skill(skill)
        competente = nombre in (getattr(self.owner, "skill_proficiencies", ()) or ()) or nombre in (
            getattr(self.owner, "skill_expertise", ()) or ()
        )
        if not competente:
            return None
        if pick(rng, ("no", "si")) == "no":
            return None
        dado = int(roll_dice(f"1d{self.dados_lados}", rng))
        total = int(result.total) + dado
        if total < int(result.dc):
            return None
        self.dados_restantes -= 1
        _log_line(
            ctx, f"{getattr(target, 'name', target)} usa Psi-Bolstered Knack: +{dado} en {nombre}"
        )
        return type(result)(
            ability=result.ability,
            dc=result.dc,
            rolls=list(result.rolls),
            bonus=int(result.bonus) + dado,
            total=total,
            success=True,
            mode=result.mode,
            skill=getattr(result, "skill", None),
        )

    def after_dealing_hit(
        self,
        target: Any,
        attacker: Any,
        rango: Any,
        ctx: Any = None,
        atk: Any = None,
        damage: Any = None,
    ) -> None:
        """Psychic Veil termina al dañar; después, Rend Mind."""
        if attacker is not self.owner or ctx is None:
            return
        self._terminar_veil(damage, ctx)
        self._aplicar_rend_mind(target, atk, damage, ctx)

    def _terminar_veil(self, damage: Any, ctx: Any) -> None:
        """Psychic Veil termina al infligir daño a una criatura."""
        if not self._veil_activa or not damage:
            return
        try:
            if not self.owner.conditions.has(Condition.INVISIBLE):
                return
        except Exception:
            return
        if remove_condition(self.owner, Condition.INVISIBLE, ctx):
            self._veil_activa = False
            _log_line(ctx, f"{self.owner.name} deja de estar invisible (Velo Psíquico)")

    def _aplicar_rend_mind(self, target: Any, atk: Any, damage: Any, ctx: Any) -> None:
        """Rend Mind (17): Stunned tras el Sneak Attack con la hoja.

        Se resuelve después de Cunning Strike porque este hook corre en el
        rasgo del Soulknife, posterior al RogueFeatures. Solo con daño de
        Sneak en ESTE ataque y con la hoja psíquica.
        """
        if (
            not self.rend_mind
            or atk is None
            or not _es_hoja_psiquica(atk)
            or int(damage or 0) <= 0
            or not getattr(target, "alive", True)
            or not getattr(ctx, "sneak_en_este_ataque", False)
        ):
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return
        opciones = ["no"]
        if self.rend_usos > 0:
            opciones.append("gratis")
        if self.dados_restantes >= 3:
            opciones.append("dados")
        if len(opciones) == 1:
            return
        elegido = pick(rng, opciones)
        if elegido == "no":
            return
        if elegido == "gratis":
            self.rend_usos -= 1
        else:
            self.dados_restantes -= 3
        owner = self.owner
        dc = 8 + int(owner.abilities.mod("dex")) + int(getattr(owner, "proficiency", 2) or 0)
        sr = saving_throw(target, "wis", dc, rng, ctx=ctx)
        sr = registrar_resistencia(ctx, target, sr)
        if sr.success:
            return
        apply_condition(
            target,
            Condition.STUNNED,
            ctx,
            source=owner,
            duration_rounds=10,
            repeat_save=RepeatSave("wis", dc),
        )
        _log_line(ctx, f"{target.name} queda Aturdido por Rend Mind (CD {dc})")


class PsychicBladeBonusAction(CombatAction):
    """Ataque adicional con una segunda hoja psíquica (1d4 + mod)."""

    def __init__(self, name: str = "Hoja Psíquica Adicional"):
        self.name = name
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    def can_use(self, *args, **kwargs) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        context = _contexto(args, kwargs)
        actor = getattr(context, "actor", None)
        rasgo = _de(actor, SoulknifeFeatures) if actor is not None else None
        if rasgo is None or not rasgo.psychic_blades:
            return False
        if not getattr(context, "psychic_blade_attacked", False):
            return False
        return bool(_living_enemies(context))

    def execute(self, context: Any) -> None:
        from .....core.randomness import pick
        from .....engine.combat import attack_roll

        enemies = _living_enemies(context)
        if not enemies:
            return
        target = pick(context.rng, enemies)
        with _en_accion_de_ataque(context, self.action_type):
            attack_roll(
                context.actor, target, hoja_psiquica("1d4"), context.rng, context.log, ctx=context
            )


class PsychicVeilAction(CombatAction):
    """Psychic Veil (13): acción de Magia para quedar Invisible."""

    def __init__(self, name: str = "Velo Psíquico"):
        self.name = name
        self.action_type = ActionType.ACTION
        self.usage = None

    def can_use(self, *args, **kwargs) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        context = _contexto(args, kwargs)
        actor = getattr(context, "actor", None)
        rasgo = _de(actor, SoulknifeFeatures) if actor is not None else None
        if rasgo is None or not rasgo.psychic_veil:
            return False
        try:
            if actor.conditions.has(Condition.INVISIBLE):
                return False
        except Exception:
            pass
        return rasgo.veil_usos > 0 or rasgo.dados_restantes > 0

    def execute(self, context: Any) -> None:
        actor = context.actor
        rasgo = _de(actor, SoulknifeFeatures)
        if rasgo is None or not rasgo.psychic_veil:
            return
        if rasgo.veil_usos > 0:
            rasgo.veil_usos -= 1
        elif rasgo.dados_restantes > 0:
            rasgo.dados_restantes -= 1
        else:
            return
        instancia = apply_condition(
            actor,
            Condition.INVISIBLE,
            context,
            source=actor,
            duration_rounds=PSYCHIC_VEIL_ROUNDS,
            break_on_attack=False,
        )
        if instancia is None:
            return
        rasgo._veil_activa = True
        _log_line(context, f"{actor.name} activa Velo Psíquico")


def apply_soulknife(
    pj: Any, level: int | None = None, rng: random.Random | None = None
) -> SoulknifeFeatures:
    """Aplica Soulknife a un Pícaro de nivel >= 3."""
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError("Primero aplica la clase pícaro con apply_rogue(pj).")
    lvl = rogue.level if level is None else int(level)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, lvl))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(f"Soulknife requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: llegó {lvl}.")
    rasgo = SoulknifeFeatures(name="Soulknife", level=lvl)
    rasgo.owner = pj
    pj.dynamic_weapons = list(getattr(pj, "dynamic_weapons", None) or []) + [hoja_psiquica()]
    pj.traits.append(rasgo)
    pj.actions = list(pj.actions) + [PsychicBladeBonusAction()]
    if lvl >= PSYCHIC_VEIL_LEVEL:
        pj.actions = list(pj.actions) + [PsychicVeilAction()]
    return rasgo


__all__ = [
    "PSIONIC_POWER_LEVEL",
    "PSYCHIC_BLADES_LEVEL",
    "PSI_BOLSTERED_KNACK_LEVEL",
    "PSYCHIC_WHISPERS_LEVEL",
    "SOUL_BLADES_LEVEL",
    "PSYCHIC_VEIL_LEVEL",
    "REND_MIND_LEVEL",
    "PSYCHIC_VEIL_ROUNDS",
    "SoulknifeFeatures",
    "hoja_psiquica",
    "PsychicBladeBonusAction",
    "PsychicVeilAction",
    "apply_soulknife",
]
