"""Subclase Mastermind (XGE) del Pícaro sobre las reglas 2024.

Rasgos por nivel de Pícaro (3 / 9 / 13 / 17):

- **Master of Intrigue** (3): dato sin efecto salvo las competencias de
  herramienta (disguise kit y forgery kit); los idiomas, el juego y la
  imitación del habla no se modelan.
- **Master of Tactics** (3): acción adicional de Help; concede Ventaja
  al siguiente ataque de un aliado contra un enemigo elegido.
- **Insightful Manipulator** (9): dato sin efecto; no hay observación
  fuera de combate ni comparación de características.
- **Misdirection** (13): reacción para redirigir un ataque a la criatura
  que da cobertura.
- **Soul of Deceit** (17): dato sin efecto; no hay lectura de mentes ni
  magia de verdad forzada.

Crear el rasgo no consume RNG.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.backgrounds import normalize_tool
from .....core.classes.rogue import (
    MAX_LEVEL,
    MIN_LEVEL,
    ROGUE_SUBCLASS_LEVEL,
)
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from .....model.actions import ActionType, CombatAction
from ...common import _contexto, _de
from ....traits.base import Trait
from ....traits.offense import aliados_capaces
from ..features import RogueFeatures

#: Nivel de Master of Tactics (3).
MASTER_OF_TACTICS_LEVEL = 3

#: Nivel de Insightful Manipulator (9).
INSIGHTFUL_MANIPULATOR_LEVEL = 9

#: Nivel de Misdirection (13).
MISDIRECTION_LEVEL = 13

#: Nivel de Soul of Deceit (17).
SOUL_OF_DECEIT_LEVEL = 17

#: Herramientas que concede Master of Intrigue (3).
MASTERMIND_TOOLS: tuple[str, ...] = ("Disguise Kit", "Forgery Kit")


@dataclass
class MastermindFeatures(Trait):
    """Rasgos de la subclase Mastermind.

    ``level`` es el nivel de Pícaro. Los rasgos con efecto consultan el
    nivel y el dueño; los datos sin efecto solo se exponen para la ficha.
    """

    level: int = ROGUE_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)
    # Master of Tactics (3): aliado y enemigo de la ayuda vigente.
    ayuda_aliado: Any = field(default=None, repr=False, compare=False)
    ayuda_objetivo: Any = field(default=None, repr=False, compare=False)
    ayuda_hasta: int = 0

    def reset(self) -> None:
        """Un combate nuevo empieza sin marca de Master of Tactics."""
        self._limpiar_ayuda()

    def _limpiar_ayuda(self) -> None:
        self.ayuda_aliado = None
        self.ayuda_objetivo = None
        self.ayuda_hasta = 0

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """La ayuda caduca al inicio del siguiente turno del Mastermind."""
        if actor is self.owner:
            self._limpiar_ayuda()

    # --- Master of Tactics (3) -------------------------------------------

    def ayuda_activa(self, ctx: Any) -> bool:
        """¿Sigue vigente la marca de Help y ambos participantes viven?"""
        if self.ayuda_aliado is None or self.ayuda_objetivo is None:
            return False
        if not getattr(self.ayuda_aliado, "alive", False):
            self._limpiar_ayuda()
            return False
        if not getattr(self.ayuda_objetivo, "alive", False):
            self._limpiar_ayuda()
            return False
        if ctx is not None:
            ronda = int(getattr(ctx, "round", 0) or 0)
            if ronda > self.ayuda_hasta:
                self._limpiar_ayuda()
                return False
        return True

    def conceder_ayuda(self, aliado: Any, objetivo: Any, ctx: Any) -> None:
        """Marca al aliado contra ese enemigo (sustituye la ayuda anterior)."""
        ronda = int(getattr(ctx, "round", 0) or 0) if ctx is not None else 0
        self.ayuda_aliado = aliado
        self.ayuda_objetivo = objetivo
        # La marca vive hasta el inicio del siguiente turno del Mastermind;
        # on_turn_start la limpia y el límite por ronda evita que sobreviva
        # si el Mastermind ya no llega a actuar.
        self.ayuda_hasta = ronda + 1

    def grant_attack_modifiers(self, mods: Any, attacker: Any, target: Any,
                               rango: Any, ctx: Any = None,
                               rng: Any = None, atk: Any = None) -> None:
        """Ventaja al aliado ayudado en su primer ataque contra el objetivo.

        Se consume la marca en la primera tirada (acierte o falle); el
        modo final lo resuelve el motor, así que se cancela con
        Desventaja por las reglas normales. Sin marca no se toca nada.
        """
        if (self.level < MASTER_OF_TACTICS_LEVEL or self.owner is None
                or attacker is None or target is None):
            return
        if not self.ayuda_activa(ctx):
            return
        if attacker is not self.ayuda_aliado or target is not self.ayuda_objetivo:
            return
        mods.advantage_sources.append("Master of Tactics")
        _log_line(ctx, f"{getattr(attacker, 'name', attacker)} ataca con "
                       f"ventaja a {getattr(target, 'name', target)} "
                       f"(Master of Tactics)")
        self._limpiar_ayuda()

    # --- Misdirection (13) -----------------------------------------------

    def redirigir_ataque_antes_de_tirada(self, attacker: Any, target: Any,
                                         atk: Any, *, ctx: Any = None,
                                         rng: Any = None,
                                         log: Any = None) -> Any:
        """Misdirection: reacción para que el ataque impacte a quien da cobertura.

        Se consulta antes de los modificadores y del d20. Candidatos: los
        combatientes vivos distintos del Mastermind y del atacante, de
        cualquier bando. Un único ``pick`` decide si hay cobertura (con
        N candidatos, probabilidad N/(N+1)) y quién la da; solo si la hay
        se decide con otro ``pick`` usar la reacción. Sin candidatos, sin
        reacción o sin cobertura no se consume RNG ni cambia el objetivo.
        """
        if (self.level < MISDIRECTION_LEVEL or self.owner is None
                or attacker is None or not self.owner.alive
                or not self.owner.can_react):
            return None
        estado = getattr(self.owner, "state", None)
        if estado is None or bool(getattr(estado, "reaction_used", False)):
            return None
        candidatos = [
            otro for otro in (getattr(ctx, "combatants", None) or [])
            if otro is not self.owner and otro is not attacker
            and getattr(otro, "alive", False)
        ]
        if not candidatos or rng is None:
            return None
        elegido = pick(rng, ["sin cobertura", *candidatos])
        if not hasattr(elegido, "alive"):
            return None
        if pick(rng, ("no", "si")) != "si":
            return None
        estado.reaction_used = True
        _log_line(ctx, f"{getattr(self.owner, 'name', 'Pícaro')} redirige el "
                       f"ataque de {getattr(attacker, 'name', attacker)} a "
                       f"{getattr(elegido, 'name', elegido)} (Misdirection)")
        return elegido

    @property
    def master_of_intrigue(self) -> bool:
        """Master of Intrigue (3): dato sin efecto (idiomas, juego)."""
        return self.level >= ROGUE_SUBCLASS_LEVEL
    def master_of_tactics(self) -> bool:
        """Master of Tactics (3): acción adicional de Help."""
        return self.level >= MASTER_OF_TACTICS_LEVEL

    @property
    def insightful_manipulator(self) -> bool:
        """Insightful Manipulator (9): dato sin efecto."""
        return self.level >= INSIGHTFUL_MANIPULATOR_LEVEL

    @property
    def misdirection(self) -> bool:
        """Misdirection (13): reacción para redirigir un ataque."""
        return self.level >= MISDIRECTION_LEVEL

    @property
    def soul_of_deceit(self) -> bool:
        """Soul of Deceit (17): dato sin efecto."""
        return self.level >= SOUL_OF_DECEIT_LEVEL


class MasterOfTacticsAction(CombatAction):
    """Master of Tactics (3): acción bonus de Help a un aliado.

    Se ofrece solo si hay al menos un aliado capaz y un enemigo vivo y
    hostil. El aliado y el enemigo se eligen con ``pick`` uniforme (sin
    gastar RNG si solo hay uno). La marca concede Ventaja al siguiente
    ataque del aliado contra ese enemigo.
    """

    def __init__(self) -> None:
        self.name = "Ayuda Táctica"
        self.action_type = ActionType.BONUS_ACTION
        self.usage = None

    @staticmethod
    def _enemigos_validos(trait: MastermindFeatures, ctx: Any) -> list:
        actor = trait.owner
        if actor is None or ctx is None:
            return []
        validos = []
        for otro in getattr(ctx, "combatants", None) or []:
            if otro is actor or not getattr(otro, "alive", False):
                continue
            try:
                if not actor.is_hostile_to(otro):
                    continue
            except Exception:
                continue
            validos.append(otro)
        return validos

    def _elegible(self, ctx: Any) -> bool:
        actor = getattr(ctx, "actor", None)
        trait = _de(actor, MastermindFeatures)
        if trait is None or trait.level < MASTER_OF_TACTICS_LEVEL:
            return False
        if not aliados_capaces(actor, ctx):
            return False
        return bool(self._enemigos_validos(trait, ctx))

    def can_use(self, *args: Any, **kwargs: Any) -> bool:
        if not super().can_use(*args, **kwargs):
            return False
        ctx = _contexto(args, kwargs)
        if getattr(ctx, "rng", None) is None:
            return False
        return self._elegible(ctx)

    def execute(self, context: Any) -> None:
        actor = getattr(context, "actor", None)
        trait = _de(actor, MastermindFeatures)
        rng = getattr(context, "rng", None)
        if trait is None or trait.level < MASTER_OF_TACTICS_LEVEL or rng is None:
            return
        aliados = aliados_capaces(actor, context)
        enemigos = self._enemigos_validos(trait, context)
        if not aliados or not enemigos:
            return
        aliado = pick(rng, aliados)
        objetivo = pick(rng, enemigos)
        trait.conceder_ayuda(aliado, objetivo, context)
        _log_line(context, f"{getattr(actor, 'name', 'Pícaro')} ayuda a "
                           f"{getattr(aliado, 'name', aliado)} contra "
                           f"{getattr(objetivo, 'name', objetivo)} "
                           f"(Master of Tactics)")


def apply_mastermind(pj: Any, level: int | None = None,
                     rng: random.Random | None = None) -> MastermindFeatures:
    """Aplica la subclase Mastermind a un PJ Pícaro.

    Exige que ``pj`` ya tenga :class:`RogueFeatures`
    (:func:`apply_rogue`) y nivel >= 3. Añade Disguise Kit y Forgery Kit
    a las competencias de herramienta. No impone competencias de
    habilidad. ``rng`` se acepta por el patrón de las demás subclases y
    no se usa: la subclase no elige nada al crearse.
    """
    _ = rng
    rogue = _de(pj, RogueFeatures)
    if rogue is None:
        raise ValueError(
            "Primero aplica la clase pícaro con apply_rogue(pj)."
        )
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = MIN_LEVEL if lvl is None else max(MIN_LEVEL, min(MAX_LEVEL, int(lvl)))
    if lvl < ROGUE_SUBCLASS_LEVEL:
        raise ValueError(
            f"Mastermind requiere nivel >= {ROGUE_SUBCLASS_LEVEL}: "
            f"llegó {lvl}."
        )
    pj.tool_proficiencies = (
        set(getattr(pj, "tool_proficiencies", None) or set())
        | {normalize_tool(nombre) for nombre in MASTERMIND_TOOLS}
    )
    trait = MastermindFeatures(name="Mastermind", level=lvl)
    trait.owner = pj
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(getattr(pj, "actions", None) or [])
    pj.actions.append(MasterOfTacticsAction())
    return trait


__all__ = [
    "INSIGHTFUL_MANIPULATOR_LEVEL",
    "MASTERMIND_TOOLS",
    "MASTER_OF_TACTICS_LEVEL",
    "MISDIRECTION_LEVEL",
    "MasterOfTacticsAction",
    "MastermindFeatures",
    "SOUL_OF_DECEIT_LEVEL",
    "apply_mastermind",
]
