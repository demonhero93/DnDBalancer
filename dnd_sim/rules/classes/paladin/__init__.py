"""Paquete de la clase Paladín: código base + registro de sus subclases.

:mod:`features` concentra el código base (Divine Sense, Lay on Hands,
Divine Smite, Auras...). Este ``__init__`` reexporta la API
(``from dnd_sim.rules.classes.paladin import apply_paladin``) y declara
la clase en el registro genérico de :mod:`dnd_sim.rules.classes.base`.

Subclases PHB 2024: Oath of Devotion, Oath of the Ancients, Oath of Vengeance,
Oath of the Crown, Oath of Glory, Oath of the Watchers.
Subclases XGTE: Oath of Conquest, Oath of Redemption.
"""

from __future__ import annotations

from ....core.classes import (
    PALADIN_HALF_CASTER_CANTRIPS,
    paladin_prepared_spells,
)
from ....core.spellcasting import SpellcastingDef
from ..base import ClassDef, SubclassDef, register_class
from .actions import ChannelDivinityAction, DivineSmiteAction, LayOnHandsAction
from .features import PaladinFeatures, apply_paladin
from .subclasses import (
    AncientsFeatures,
    ConquestFeatures,
    CrownFeatures,
    DevotionFeatures,
    GloryFeatures,
    RedemptionFeatures,
    VengeanceFeatures,
    WatchersFeatures,
    apply_ancients,
    apply_conquest,
    apply_crown,
    apply_devotion,
    apply_glory,
    apply_redemption,
    apply_vengeance,
    apply_watchers,
)

#: Definición de lanzamiento del Paladín (PHB 2024): medio, CHA, lista ``paladin``.
PALADIN_SPELLS = SpellcastingDef(
    progresion="half",
    caracteristica="cha",
    lista_clase="paladin",
    trucos_conocidos={nivel: PALADIN_HALF_CASTER_CANTRIPS.get(nivel, 0) for nivel in range(1, 21)},
    preparados={nivel: paladin_prepared_spells(nivel) for nivel in range(1, 21)},
    escuelas=None,
    min_level=2,
)

#: Registro de la clase Paladín con sus subclases (claves normalizadas).
PALADIN_CLASS = register_class(
    ClassDef(
        name="paladin",
        apply=apply_paladin,
        subclasses={
            "devotion": SubclassDef(
                name="Oath of Devotion",
                class_name="paladin",
                min_level=3,
                apply=apply_devotion,
            ),
            "ancients": SubclassDef(
                name="Oath of the Ancients",
                class_name="paladin",
                min_level=3,
                apply=apply_ancients,
            ),
            "vengeance": SubclassDef(
                name="Oath of Vengeance",
                class_name="paladin",
                min_level=3,
                apply=apply_vengeance,
            ),
            "crown": SubclassDef(
                name="Oath of the Crown",
                class_name="paladin",
                min_level=3,
                apply=apply_crown,
            ),
            "glory": SubclassDef(
                name="Oath of Glory",
                class_name="paladin",
                min_level=3,
                apply=apply_glory,
            ),
            "watchers": SubclassDef(
                name="Oath of the Watchers",
                class_name="paladin",
                min_level=3,
                apply=apply_watchers,
            ),
            "conquest": SubclassDef(
                name="Oath of Conquest",
                class_name="paladin",
                min_level=3,
                apply=apply_conquest,
            ),
            "redemption": SubclassDef(
                name="Oath of Redemption",
                class_name="paladin",
                min_level=3,
                apply=apply_redemption,
            ),
        },
        spellcasting=PALADIN_SPELLS,
    )
)

__all__ = [
    "PALADIN_CLASS",
    "PALADIN_SPELLS",
    "PaladinFeatures",
    "apply_paladin",
    "AncientsFeatures",
    "apply_ancients",
    "ConquestFeatures",
    "apply_conquest",
    "CrownFeatures",
    "apply_crown",
    "DevotionFeatures",
    "apply_devotion",
    "GloryFeatures",
    "apply_glory",
    "RedemptionFeatures",
    "apply_redemption",
    "VengeanceFeatures",
    "apply_vengeance",
    "WatchersFeatures",
    "apply_watchers",
    "DivineSmiteAction",
    "ChannelDivinityAction",
    "LayOnHandsAction",
]
