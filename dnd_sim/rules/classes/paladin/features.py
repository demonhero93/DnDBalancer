"""Rasgos base del Paladín (PHB 2024)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ....core.classes.third_caster import (
    ThirdCasterFeatures,
    ConcentrationTrait,
    make_partial_caster_def,
)
from ....core.classes.paladin import (
    PALADIN_SAVES,
    PALADIN_SKILLS,
    PALADIN_STYLES,
    PALADIN_FEATURES,
    channel_divinity_uses,
    paladin_prepared_spells,
    paladin_extra_attacks_for,
)
from dnd_sim.rules.spells import ClassSpellList
from dnd_sim.rules.spells.caster import aplicar_lanzamiento
from ....core.randomness import pick
from ...traits.base import Trait
from ...conditions import Condition


@dataclass
class PaladinFeatures(Trait, ThirdCasterFeatures, ConcentrationTrait):
    """Rasgos base del Paladín (nivel 1+)."""

    # Paladín es half caster, nivel 2+
    caster_class: str = "paladin"

    #: Nivel del personaje (manda en las tablas de features).
    level: int = 1
    #: Combatiente dueño del rasgo.
    owner: Any = field(default=None, repr=False, compare=False)

    def __post_init__(self):
        ConcentrationTrait.__init__(self)
        # Asegurar que owner se propague
        if self.owner is not None:
            self.owner = self.owner
        # Inicializar channel_divinity_max
        self.channel_divinity_max = channel_divinity_uses(self.level)
        self.channel_divinity_used = 0
        # Inicializar resto de estado (reset sin llamar a super().reset())
        self.divine_sense_used = 0
        self.lay_on_hands_pool = 5 * self.level
        self.cleansing_touch_used = 0
        self.divine_sense_active = False

    @property
    def spellcasting(self) -> bool:
        """True si el nivel alcanza el mínimo para lanzar conjuros (nivel 2)."""
        return self.level >= 2

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        super().reset()
        self.divine_sense_used = 0
        self.lay_on_hands_pool = 5 * self.level
        self.channel_divinity_used = 0
        self.channel_divinity_max = channel_divinity_uses(self.level)
        self.cleansing_touch_used = 0
        self.divine_sense_active = False

    @property
    def channel_divinity_current(self) -> int:
        """Usos restantes de Canalizar Divinidad."""
        return max(0, self.channel_divinity_max - self.channel_divinity_used)

    @channel_divinity_current.setter
    def channel_divinity_current(self, value: int) -> None:
        """Permite establecer usos restantes (para tests)."""
        self.channel_divinity_used = max(0, self.channel_divinity_max - value)

    # --- Divine Sense (1) ---
    def can_divine_sense(self) -> bool:
        return self.level >= 1 and self.divine_sense_used < 2

    def use_divine_sense(self, ctx: Any) -> bool:
        if not self.can_divine_sense():
            return False
        self.divine_sense_used += 1
        self.divine_sense_active = True
        return True

    # --- Lay on Hands (1) ---
    def can_lay_on_hands(self, amount: int) -> bool:
        return self.level >= 1 and self.lay_on_hands_pool >= amount

    def use_lay_on_hands(self, amount: int) -> bool:
        if not self.can_lay_on_hands(amount):
            return False
        self.lay_on_hands_pool -= amount
        return True

    # --- Channel Divinity (3) ---
    def can_channel_divinity(self) -> bool:
        max_uses = channel_divinity_uses(self.level)
        return self.level >= 3 and self.channel_divinity_used < max_uses

    def use_channel_divinity(self) -> bool:
        if not self.can_channel_divinity():
            return False
        self.channel_divinity_used += 1
        return True

    # --- Aura of Protection (6) ---
    def aura_of_protection_bonus(self) -> int:
        if self.level < 6:
            return 0
        owner = self.owner
        if owner is None:
            return 0
        cha_mod = getattr(owner.abilities, "mod", lambda x: 0)("cha")
        return max(1, cha_mod)

    # --- Aura of Courage (10) ---
    def aura_of_courage_radius(self) -> int:
        return 10 if self.level >= 10 else 0

    # --- Cleansing Touch (14) ---
    def can_cleansing_touch(self) -> bool:
        return self.level >= 14 and self.cleansing_touch_used < self.aura_of_protection_bonus()

    def use_cleansing_touch(self) -> bool:
        if not self.can_cleansing_touch():
            return False
        self.cleansing_touch_used += 1
        return True


def apply_paladin(
    pj: Any,
    level: int | None = None,
    *,
    style: str = "Defense",
    subclass: str | None = None,
    lista: Any = None,
    rng: Any = None,
    skills: tuple[str, ...] = (),
    **kwargs,
) -> Any:
    """Aplica la clase Paladín a un PJ nivel 1-20.

    Args:
        pj: PlayerCharacter a modificar.
        level: Nivel del PJ (1-20). Si None, usa pj.level.
        style: Estilo de combate (Blessed Warrior, Defense, Dueling, etc.).
        subclass: Subclase a aplicar (opcional).
        lista: Lista de hechizos de la clase (opcional, la carga apply_class).
        rng: Generador aleatorio (opcional, semilla 0 por defecto).
    """
    from ....core.classes.paladin import PALADIN_SAVES, PALADIN_SKILLS
    from ....core.randomness import random

    lvl = level if level is not None else getattr(pj, "level", 1)
    lvl = max(1, min(20, int(lvl)))
    pj.level = lvl

    rng = random.Random(0) if rng is None else rng

    # Salvaciones
    pj.save_proficiencies = set(PALADIN_SAVES)

    # Habilidades: elegir 2
    from ....core.skills import normalize_skill
    for habilidad in skills:
        nombre = normalize_skill(habilidad)
        if nombre not in PALADIN_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Paladín: "
                f"opciones {sorted(PALADIN_SKILLS)}."
            )
    pj.skill_proficiencies = set(list(PALADIN_SKILLS)[:2])

    # Estilo de combate
    pj.fighting_style = style

    # Rasgo base
    trait = PaladinFeatures(level=lvl, owner=pj)
    pj.traits.append(trait)

    # Spellcasting (nivel 2+)
    if lvl >= 2:
        from . import PALADIN_SPELLS
        from ...spells import aplicar_lanzamiento
        # La lista de clase se carga en data/ y se pasa vía apply_class(..., lista=...).
        # Si no se pasa lista, solo se crean los espacios de conjuros.
        aplicar_lanzamiento(pj, lvl, PALADIN_SPELLS, lista, rng=rng)

    # Acciones de clase
    from .actions import ChannelDivinityAction, DivineSmiteAction, LayOnHandsAction
    from ....model.actions import MultiattackAction, AttackEntry
    acciones = []
    if lvl >= 1:
        acciones.append(LayOnHandsAction())
    if lvl >= 2:
        acciones.append(DivineSmiteAction())
    if lvl >= 3:
        acciones.append(ChannelDivinityAction())
    if lvl >= 5:
        # Extra Attack: sustituye ataques por MultiattackAction
        from ....model.actions import AttackAction
        ataques = [a for a in pj.attacks
                   if not getattr(a, "only_in_multiattack", False)] or list(pj.attacks)
        if ataques:
            entradas = [
                AttackEntry(ataques[i % len(ataques)].name, count=1)
                for i in range(paladin_extra_attacks_for(lvl))
            ]
            multi = MultiattackAction([entradas])
            # Conservar acciones que no sean AttackAction, y añadir las nuevas acciones de clase
            restantes = [a for a in pj.actions if not isinstance(a, AttackAction)]
            restantes.extend(acciones)  # Incluir LayOnHands, DivineSmite, ChannelDivinity
            restantes.append(multi)
            pj.actions = restantes
        else:
            # Sin ataques base: solo añadimos las otras acciones
            pj.actions = list(pj.actions) + acciones
    else:
        pj.actions = list(pj.actions) + acciones

    # Subclase
    if subclass:
        from .subclasses import get_paladin_subclass
        sub_cls = get_paladin_subclass(subclass)
        if sub_cls:
            sub_cls(pj, lvl)

    return trait


def _encadenar_hook(base: Any, subclass_trait: Any, hook_name: str) -> None:
    """Encadena un hook de la subclase tras el del rasgo base (duck-typing, modo 'chain')."""
    original = getattr(base, hook_name, None)
    sub_hook = getattr(subclass_trait, hook_name, None)

    if sub_hook is None:
        return

    def encadenado(*args: Any, **kwargs: Any) -> None:
        if original:
            original(*args, **kwargs)
        sub_hook(*args, **kwargs)

    setattr(base, hook_name, encadenado)


def _encadenar_hooks(
    base: Any,
    subclass_trait: Any,
    hooks_config: dict[str, str],
) -> None:
    """Encadena múltiples hooks de la subclase al rasgo base según configuración.

    Args:
        base: Rasgo base (PaladinFeatures) que ya tiene los hooks.
        subclass_trait: Rasgo de subclase con los hooks a encadenar.
        hooks_config: Dict {hook_name: modo} donde modo ∈ {
            "chain": void-return, llama base luego subclass (por defecto),
            "short_circuit": retorno valor, devuelve 1º no-None (defensa_ante_ataque),
            "accumulate": muta objeto pasado (grant_*_modifiers),
            "modify": valor de entrada/salida, pipea retorno (modify_incoming_damage),
        }
    """
    for hook_name, mode in hooks_config.items():
        original = getattr(base, hook_name, None)
        sub_hook = getattr(subclass_trait, hook_name, None)

        if sub_hook is None:
            continue

        # sub_hook es un método ligado a `subclass_trait`. Al llamar desde el hook
        # encadenado en `base`, el chained function es un plain function (instance attr).
        # El motor llama con args normales. Tanto original (bound) como sh (bound to subclass)
        # esperan los MISMOS args. NO quitar args[0].
        # CRÍTICO: capturar sub_hook en default args para evitar closure bug del loop.
        def make_short_circuit(orig, sh=sub_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    res = orig(*args, **kwargs)
                    if res is not None:
                        return res
                return sh(*args, **kwargs)
            return encadenado

        def make_accumulate(orig, sh=sub_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    orig(*args, **kwargs)
                sh(*args, **kwargs)
            return encadenado

        def make_modify(orig, sh=sub_hook):
            def encadenado(target, amount, damage_type, source, ctx=None):
                val = sh(target, amount, damage_type, source, ctx)
                if val is not None:
                    amount = val
                if orig:
                    val2 = orig(target, amount, damage_type, source, ctx)
                    if val2 is not None:
                        amount = val2
                return amount
            return encadenado

        def make_chain(orig, sh=sub_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    orig(*args, **kwargs)
                sh(*args, **kwargs)
            return encadenado

        if mode == "short_circuit":
            setattr(base, hook_name, make_short_circuit(original))
        elif mode == "accumulate":
            setattr(base, hook_name, make_accumulate(original))
        elif mode == "modify":
            setattr(base, hook_name, make_modify(original))
        else:  # "chain"
            setattr(base, hook_name, make_chain(original))


def _añadir_hechizos_dominio_genérico(
    pj: Any,
    caster: Any,
    nivel: int,
    lista_clase: Any,
    domain_spells_table: dict[int, list[str]],
) -> None:
    """Añade hechizos de dominio/juramento a preparados (si están en pool legal y soportados).

    Función genérica para evitar duplicación en cada subclase.

    Args:
        pj: El personaje jugador
        caster: El caster del PJ (spellcasting_pc)
        nivel: Nivel de Paladín del PJ
        lista_clase: Lista de hechizos de la clase Paladín
        domain_spells_table: Tabla de hechizos de juramento (ej. DEVOTION_OATH_SPELLS)
    """
    from dnd_sim.rules.spells import hechizo_soportado
    from dnd_sim.rules.spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in domain_spells_table.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Buscar en lista_clase los hechizos con esos índices
    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and hechizo_soportado(spell):
            # Verificar que no esté ya preparado
            ya_preparado = any(getattr(s, "index", None) == idx
                               for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)


def _rasgo(actor: Any) -> PaladinFeatures | None:
    """Primer ``PaladinFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, PaladinFeatures):
            return trait
    return None