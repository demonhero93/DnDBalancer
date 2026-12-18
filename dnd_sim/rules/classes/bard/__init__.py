"""Paquete de la clase Bard (Bardo): código base + subclases.

:mod:`features` concentra el código base (Spellcasting, Bardic Inspiration,
Jack of All Trades, Song of Rest, Countercharm, Magical Secrets...).
Este ``__init__`` reexporta la API (``from dnd_sim.rules.classes.bard import apply_bard``)
y declara la clase en el registro genérico de
:mod:`dnd_sim.rules.classes.base` con su tabla de subclases.

Subclases: College of Lore, College of Valor, College of Creation, College of Dance,
College of Eloquence, College of Glamour, College of Spirits, College of Swords,
College of Whispers.
"""

from __future__ import annotations

from ....core.classes.bard import (
    bard_cantrips_known,
    bard_prepared_spells,
)
from ....core.spellcasting import SpellcastingDef
from ..base import ClassDef, SubclassDef, register_class
from .actions import BardicInspirationAction, CountercharmAction, SongOfRestAction
from .features import BardFeatures, apply_bard
from .subclasses import (
    CreationFeatures,
    DanceFeatures,
    EloquenceFeatures,
    GlamourFeatures,
    LoreFeatures,
    SpiritsFeatures,
    SwordsFeatures,
    ValorFeatures,
    WhispersFeatures,
    apply_creation,
    apply_dance,
    apply_eloquence,
    apply_glamour,
    apply_lore,
    apply_spirits,
    apply_swords,
    apply_valor,
    apply_whispers,
)
from .utils import (
    chain_hook,
    chain_hook_any,
    chain_hook_void,
    get_bard_features,
    get_bardic_inspiration_die,
)

#: Definición de lanzamiento del Bardo (PHB 2024): completo, CHA, lista ``bard``.
BARD_SPELLS = SpellcastingDef(
    progresion="full",
    caracteristica="cha",
    lista_clase="bard",
    trucos_conocidos={nivel: bard_cantrips_known(nivel) for nivel in range(1, 21)},
    preparados={nivel: bard_prepared_spells(nivel) for nivel in range(1, 21)},
    escuelas=None,
    min_level=1,
)

#: Registro de la clase Bard con sus subclases (claves normalizadas).
BARD_CLASS = register_class(
    ClassDef(
        name="bard",
        apply=apply_bard,
        subclasses={
            "lore": SubclassDef(
                name="College of Lore",
                class_name="bard",
                min_level=3,
                apply=apply_lore,
            ),
            "valor": SubclassDef(
                name="College of Valor",
                class_name="bard",
                min_level=3,
                apply=apply_valor,
            ),
            "creation": SubclassDef(
                name="College of Creation",
                class_name="bard",
                min_level=3,
                apply=apply_creation,
            ),
            "dance": SubclassDef(
                name="College of Dance",
                class_name="bard",
                min_level=3,
                apply=apply_dance,
            ),
            "eloquence": SubclassDef(
                name="College of Eloquence",
                class_name="bard",
                min_level=3,
                apply=apply_eloquence,
            ),
            "glamour": SubclassDef(
                name="College of Glamour",
                class_name="bard",
                min_level=3,
                apply=apply_glamour,
            ),
            "spirits": SubclassDef(
                name="College of Spirits",
                class_name="bard",
                min_level=3,
                apply=apply_spirits,
            ),
            "swords": SubclassDef(
                name="College of Swords",
                class_name="bard",
                min_level=3,
                apply=apply_swords,
            ),
            "whispers": SubclassDef(
                name="College of Whispers",
                class_name="bard",
                min_level=3,
                apply=apply_whispers,
            ),
        },
        spellcasting=BARD_SPELLS,
    )
)

__all__ = [
    "BARD_CLASS",
    "BardFeatures",
    "apply_bard",
    "BARD_SPELLS",
    "BardicInspirationAction",
    "CountercharmAction",
    "SongOfRestAction",
    "LoreFeatures",
    "apply_lore",
    "ValorFeatures",
    "apply_valor",
    "CreationFeatures",
    "apply_creation",
    "DanceFeatures",
    "apply_dance",
    "EloquenceFeatures",
    "apply_eloquence",
    "GlamourFeatures",
    "apply_glamour",
    "SpiritsFeatures",
    "apply_spirits",
    "SwordsFeatures",
    "apply_swords",
    "WhispersFeatures",
    "apply_whispers",
    "get_bard_features",
    "get_bardic_inspiration_die",
    "chain_hook",
    "chain_hook_void",
    "chain_hook_any",
]
