"""Factory helpers para subclases: abstracción de boilerplate común.

Reduce duplicación en los ~60 archivos de subclase. Cada subclase típicamente:
1. Define *_FEATURES dict (nivel -> nombres features)
2. Define *Features dataclass (hereda Trait, level/owner, hooks)
3. Define apply_* function (valida base, crea trait, encadena hooks)

Este módulo provee:
- SubclassTrait: base con level/owner/reset común
- apply_subclass: función genérica para el patrón apply_*
- Helpers para validación y creación de traits
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any, Callable, TypeVar, Generic, Optional
from collections.abc import Sequence

from ...rules.traits.base import Trait
from .common import _de

T = TypeVar("T", bound=Trait)
B = TypeVar("B", bound=Trait)  # Base class trait type


# =============================================================================
# Constantes de nivel por clase (evitan importar desde core.classes)
# =============================================================================

class SubclassLevels:
    """Niveles mínimos de subclase por clase (PHB 2024)."""
    BARBARIAN = 3
    BARD = 3
    CLERIC = 3
    DRUID = 3
    FIGHTER = 3
    MONK = 3
    PALADIN = 3
    RANGER = 3
    ROGUE = 3
    # Clases con subclase en nivel 1 (ninguna en PHB 2024)
    # Sorcerer/Wizard/Warlock usan origen/pacto nivel 1/2/3


MIN_LEVEL = 1
MAX_LEVEL = 20


# =============================================================================
# Base trait para subclases
# =============================================================================

@dataclass
class SubclassTrait(Trait):
    """Base para traits de subclase: level/owner + helpers comunes.

    Todas las subclases deben heredar de esta (o de Trait directamente).
    Proporciona:
    - level: nivel del personaje (clamp automático en apply)
    - owner: referencia al Combatant/PJ
    - reset(): limpieza por combate (override en subclases con estado)
    - _base_trait(): acceso al trait de clase base
    """

    level: int = MIN_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    def __post_init__(self):
        # Clamp level al rango válido
        self.level = max(MIN_LEVEL, min(MAX_LEVEL, int(self.level)))

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal. Override en subclases."""
        pass

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno. Override en subclases con flags por turno."""
        pass

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Limpieza al final de cualquier turno."""
        pass

    def _base_trait(self, base_cls: type[B]) -> Optional[B]:
        """Obtiene el trait de la clase base del owner."""
        if self.owner is None:
            return None
        return _de(self.owner, base_cls)


# =============================================================================
# Helpers de validación y creación
# =============================================================================

def validate_base_trait(pj: Any, base_cls: type[B], class_name: str, apply_func_name: str | None = None) -> B:
    """Valida que el PJ tenga el trait de clase base requerido.

    Args:
        pj: el personaje
        base_cls: clase del trait base (ej. BarbarianFeatures)
        class_name: nombre legible para error (ej. "bárbaro")
        apply_func_name: nombre de la función apply (ej. "apply_barbarian").
                        Si None, se deriva de class_name (sin acentos).

    Returns:
        El trait base encontrado

    Raises:
        ValueError: si no tiene el trait base
    """
    trait = _de(pj, base_cls)
    if trait is None:
        func_name = apply_func_name or class_name.lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
        raise ValueError(
            f"Primero aplica la clase {class_name} con {func_name}(pj)."
        )
    return trait


def validate_subclass_level(
    level: int | None,
    min_level: int,
    subclass_name: str,
    pj: Any | None = None
) -> int:
    """Valida y clampa el nivel para una subclase.

    Args:
        level: nivel propuesto (None = usar pj.level si disponible, o min_level)
        min_level: nivel mínimo de la subclase
        subclass_name: nombre para errores
        pj: personaje opcional del cual leer level si level es None

    Returns:
        Nivel clampeado [MIN_LEVEL, MAX_LEVEL]
    """
    if level is None:
        if pj is not None:
            lvl = getattr(pj, "level", min_level)
        else:
            lvl = min_level
    else:
        lvl = level
    lvl = int(lvl)
    return max(MIN_LEVEL, min(MAX_LEVEL, lvl))


def create_subclass_trait(
    trait_cls: type[T],
    name: str,
    level: int,
    owner: Any,
    **extra_kwargs
) -> T:
    """Crea y configura un trait de subclase.

    Args:
        trait_cls: clase del trait (ej. BerserkerFeatures)
        name: nombre para el trait (ej. "Berserker", "Champion")
        level: nivel del personaje
        owner: el Combatant/PJ
        **extra_kwargs: kwargs adicionales para el constructor

    Returns:
        Instancia configurada del trait
    """
    trait = trait_cls(name=name, level=level, **extra_kwargs)
    trait.owner = owner
    return trait


def attach_trait(pj: Any, trait: Trait) -> None:
    """Añade un trait a la lista de traits del personaje."""
    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]


def attach_actions(pj: Any, *actions: Any) -> None:
    """Añade acciones a la lista de acciones del personaje."""
    pj.actions = list(getattr(pj, "actions", None) or []) + list(actions)


# =============================================================================
# Función genérica apply_subclass
# =============================================================================

def apply_subclass(
    pj: Any,
    *,
    base_cls: type[B],
    trait_cls: type[T],
    class_name: str,
    subclass_name: str,
    min_level: int,
    level: int | None = None,
    rng: random.Random | None = None,
    extra_actions: Sequence[Any] = (),
    configure_trait: Callable[[T, Any], None] | None = None,
    chain_hooks: Callable[[B, T], None] | None = None,
    **trait_kwargs
) -> T:
    """Aplica una subclase a un PJ: patrón genérico compartido.

    Maneja el boilerplate común:
    1. Valida trait de clase base existe
    2. Valida/clampa nivel
    3. Crea trait de subclase con owner
    4. Llama configure_trait opcional para setup específico
    5. Encadena hooks opcional con chain_hooks
    6. Añade trait y acciones al PJ

    Args:
        pj: el personaje (Combatant/PlayerCharacter)
        base_cls: clase del trait base (ej. BarbarianFeatures)
        trait_cls: clase del trait de subclase (ej. BerserkerFeatures)
        class_name: nombre de la clase base (ej. "bárbaro")
        subclass_name: nombre de la subclase (ej. "Berserker")
        min_level: nivel mínimo de la subclase (ej. 3)
        level: nivel del personaje (None = pj.level o min_level)
        rng: generador aleatorio para elecciones aleatorias
        extra_actions: acciones extra a añadir al PJ
        configure_trait: callback (trait, pj) -> None para setup específico
        chain_hooks: callback (base_trait, subclass_trait) -> None para encadenar hooks
        **trait_kwargs: kwargs extra para el constructor del trait

    Returns:
        El trait de subclase creado y configurado
    """
    # 1. Validar trait base
    base_trait = validate_base_trait(pj, base_cls, class_name)

    # 2. Validar nivel
    lvl = validate_subclass_level(level, min_level, subclass_name)

    # 3. Crear trait de subclase
    trait = create_subclass_trait(trait_cls, subclass_name, lvl, pj, **trait_kwargs)

    # 4. Configuración específica de la subclase
    if configure_trait is not None:
        configure_trait(trait, pj)

    # 5. Encadenar hooks con el trait base
    if chain_hooks is not None:
        chain_hooks(base_trait, trait)

    # 6. Añadir al PJ
    attach_trait(pj, trait)

    # 7. Añadir acciones extra
    if extra_actions:
        attach_actions(pj, *extra_actions)

    return trait


# =============================================================================
# Helpers para hooks comunes
# =============================================================================

def chain_hook(base_trait: B, hook_name: str, hook_fn: Callable) -> None:
    """Encadena un hook en el trait base (patrón chain_hook de bard/utils)."""
    existing = getattr(base_trait, hook_name, None)
    if existing is None:
        setattr(base_trait, hook_name, hook_fn)
    else:
        def chained(*args, **kwargs):
            existing(*args, **kwargs)
            hook_fn(*args, **kwargs)
        setattr(base_trait, hook_name, chained)


def chain_hooks(base_trait: B, subclass_trait: T, hooks: dict[str, str]) -> None:
    """Encadena múltiples hooks de forma declarativa.

    Args:
        base_trait: trait de la clase base
        subclass_trait: trait de la subclase
        hooks: dict {hook_name_in_base: method_name_in_subclass}
               donde method_name es un método de subclass_trait
    """
    for base_hook, method_name in hooks.items():
        method = getattr(subclass_trait, method_name, None)
        if method is not None:
            chain_hook(base_trait, base_hook, method)


# =============================================================================
# RNG de creación con semilla fija (patrón común)
# =============================================================================

_RNG_CREACION = random.Random(0)

def get_creation_rng(rng: random.Random | None = None) -> random.Random:
    """Retorna RNG para creación: el pasado o uno con semilla fija."""
    return rng if rng is not None else _RNG_CREACION


# =============================================================================
# Exportaciones
# =============================================================================

__all__ = [
    # Constantes
    "SubclassLevels",
    "MIN_LEVEL",
    "MAX_LEVEL",
    # Base trait
    "SubclassTrait",
    # Validación y creación
    "validate_base_trait",
    "validate_subclass_level",
    "create_subclass_trait",
    "attach_trait",
    "attach_actions",
    # apply genérico
    "apply_subclass",
    # Hooks
    "chain_hook",
    "chain_hooks",
    # RNG
    "get_creation_rng",
]