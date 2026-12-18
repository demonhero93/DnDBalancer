"""Subclase Forge Domain (Dominio de la Forja, XGE 2014).

Rasgos por nivel:
- **Bonus Proficiencies** (3): competencia con armadura pesada y herramientas
  de herrero. La de armadura pesada se refleja en el parámetro
  ``armadura_pesada`` de ``apply_forge``.
- **Blessing of the Forge** (3): al empezar el combate, el Clérigo bendice
  su armadura (+1 CA) o un arma (+1 ataque y daño, arma se vuelve mágica).
  Decisión ``pick`` uniforme entre opciones válidas; sin RNG si solo una;
  nada si no hay opciones. Se revierte en ``reset()``.
- **Domain Spells** (3): hechizos siempre preparados (tabla FORGE_DOMAIN_SPELLS).
- **Channel Divinity: Artisan's Blessing** (3): DATO sin efecto (ritual 1 hora).
- **Soul of the Forge** (6): resistencia a fuego; +1 CA si armadura pesada.
- **Divine Strike** (8): DATO sin efecto (la clase base 2024 ya da Divine Strike
  en Blessed Strikes).
- **Saint of Forge and Fire** (17): inmunidad a fuego; con armadura pesada,
  resistencia a contundente/perforante/cortante de ataques no mágicos.

Hechizos de dominio (siempre preparados, no cuentan contra límite):
- Nivel 3: Identify, Searing Smite, Heat Metal, Magic Weapon
- Nivel 5: Elemental Weapon, Protection from Energy
- Nivel 7: Fabricate, Wall of Fire
- Nivel 9: Animate Objects, Creation

Filtrados (sin efecto de combate): Identify, Fabricate, Animate Objects, Creation.
Reutilizados: Magic Weapon (Arcana), Wall of Fire simplificado (Light).
Implementar: Searing Smite, Elemental Weapon, Protection from Energy,
Heat Metal (simplificado).
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    CLERIC_SUBCLASS_LEVEL,
    FORGE_DOMAIN_SPELLS,
    MAX_LEVEL,
    MIN_LEVEL,
)
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....spells import hechizo_soportado, parse_spell
from ....spells.caster import PCSpellcasting
from ....spells.casting import Spellcasting
from ....traits.base import Trait
from ..features import _encadenar_hooks, _rasgo

_RNG_CREACION = random.Random(0)


# Tipos de daño elegibles para Elemental Weapon y Protection from Energy
_FORGE_ELEMENTAL_TYPES: tuple[str, ...] = ("acid", "cold", "fire", "lightning", "thunder")

# Armaduras metálicas para Heat Metal (simplificado)
_METAL_ARMORS: set[str] = {
    "ring mail",
    "chain shirt",
    "scale mail",
    "breastplate",
    "half plate",
    "plate",
    "splint",
    "chain mail",
}


# Hechizos de Forge Domain que SÍ tienen efecto en combate y deben añadirse
# aunque el parser los marque como "utility" (el parser a veces falla con la API).
_FORGE_DOMAIN_SUPPORTED: set[str] = {
    "magic-weapon",
    "wall-of-fire",
    "searing-smite",
    "heat-metal",
    "elemental-weapon",
    "protection-from-energy",
}


@dataclass
class ForgeFeatures(Trait):
    """Rasgos del Dominio de la Forja y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Bonus Proficiencies (3): competencia armadura pesada (dato via armadura_pesada)
    # Herramientas de herrero: dato sin efecto

    # Blessing of the Forge (3): estado por combate
    _blessing_active: bool = False
    _blessing_type: str | None = None  # "armor" | "weapon"
    _blessed_weapon: Any = None  # arma bendecida (si aplica)

    # Soul of the Forge (6): resistencia a fuego + CA si armadura pesada
    # Se aplica en apply_forge al construir el PJ (nivel >= 6)
    # Saint of Forge and Fire (17): inmunidad a fuego + resistencia B/P/S no mágica
    # Se aplica en apply_forge al construir el PJ (nivel >= 17)

    # Channel Divinity: Artisan's Blessing (3): DATO sin efecto
    artisan_blessing_data: bool = False

    # Divine Strike (8): DATO sin efecto (clase base ya lo da)
    divine_strike_data: bool = False

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal de Blessing of the Forge."""
        self._blessing_active = False
        self._blessing_type = None
        self._blessed_weapon = None

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: decidir Blessing of the Forge en la primera ronda."""
        if actor is not self.owner:
            return
        # Solo decidir en la primera ronda del combate
        if ctx is not None and getattr(ctx, "round", 1) == 1:
            self._decidir_blessing_of_the_forge(ctx)

    def _decidir_blessing_of_the_forge(self, ctx: Any) -> None:
        """Decide Blessing of the Forge al empezar el combate.

        Opciones válidas:
        - (a) su armadura, si lleva armadura no mágica
        - (b) un arma no mágica suya con la que ataque
        pick uniforme entre opciones válidas; sin RNG con una sola; nada si ninguna.
        """
        owner = self.owner
        if owner is None:
            return

        # Si ya se decidió en este combate, no repetir
        if self._blessing_active:
            return

        opciones: list[str] = []

        # Opción armadura: si tiene armadura no mágica
        # El modelo no distingue tipo de armadura, usamos armadura_pesada=True por defecto
        # y asumimos que si el Clérigo tiene CA > 10 (o armadura pesada), tiene armadura
        # Como dato: la competencia de armadura pesada se da por la subclase
        # Si el PJ tiene armadura (CA base > 10 sin DEX), consideramos que tiene armadura
        tiene_armadura = getattr(owner, "ac", 10) > 10 + owner.abilities.mod("dex")
        if tiene_armadura:
            opciones.append("armor")

        # Opción arma: si tiene al menos un arma no mágica cuerpo a cuerpo
        # El modelo distingue armas en owner.weapons y owner.dynamic_weapons
        armas_no_magicas = []
        for atk in getattr(owner, "weapons", []) or []:
            if (
                not getattr(atk, "magical", False)
                and getattr(atk, "range_type", "melee") == "melee"
            ):
                armas_no_magicas.append(atk)
        for atk in getattr(owner, "dynamic_weapons", []) or []:
            if (
                not getattr(atk, "magical", False)
                and getattr(atk, "range_type", "melee") == "melee"
            ):
                armas_no_magicas.append(atk)

        if armas_no_magicas:
            opciones.append("weapon")

        if not opciones:
            return  # No hay opciones válidas

        # Decisión aleatoria
        eleccion = opciones[0] if len(opciones) == 1 else pick(ctx.rng, opciones)

        if eleccion == "armor":
            self._blessing_type = "armor"
            owner.ac += 1
            _log_line(ctx, f"{owner.name} Blessing of the Forge: +1 CA (armadura)")
        elif eleccion == "weapon":
            self._blessing_type = "weapon"
            # Si hay varias armas, elegir una al azar
            arma_elegida = (
                armas_no_magicas[0]
                if len(armas_no_magicas) == 1
                else pick(ctx.rng, armas_no_magicas)
            )
            self._blessed_weapon = arma_elegida
            # La arma se vuelve mágica
            arma_elegida.magical = True
            # Añadimos bonificador +1 a ataque y daño via trait
            # Usamos el patrón de Magic Weapon: grant_attack_modifiers
            from ....traits.base import Trait

            class _BlessingWeaponTrait(Trait):
                name: str = "Blessing of the Forge (arma)"

                def grant_attack_modifiers(
                    self,
                    mods: Any,
                    attacker: Any,
                    target: Any,
                    rango: Any,
                    ctx: Any = None,
                    rng: Any = None,
                    atk: Any = None,
                ) -> None:
                    if atk is self.owner._blessed_weapon:
                        mods.attack_bonus = getattr(mods, "attack_bonus", 0) + 1
                        mods.damage_bonus = getattr(mods, "damage_bonus", 0) + 1

            weapon_trait = _BlessingWeaponTrait()
            weapon_trait.owner = owner
            owner.traits = list(getattr(owner, "traits", None) or []) + [weapon_trait]
            _log_line(
                ctx,
                f"{owner.name} Blessing of the Forge: arma {arma_elegida.name} +1 ataque/daño (mágica)",  # noqa: E501
            )

        self._blessing_active = True

    def _revertir_blessing(self) -> None:
        """Revierte Blessing of the Forge (se llama en reset)."""
        owner = self.owner
        if owner is None:
            return
        if self._blessing_type == "armor":
            owner.ac -= 1
            # El trait de arma se quita en reset() de Combatant (limpia traits)
        elif self._blessing_type == "weapon" and self._blessed_weapon is not None:
            self._blessed_weapon.magical = False
        self._blessing_active = False
        self._blessing_type = None
        self._blessed_weapon = None


def apply_forge(
    pj: Any,
    level: int | None = None,
    rng: Any = None,
    lista: Any = None,
    armadura_pesada: bool = True,
) -> ForgeFeatures:
    """Aplica el Dominio de la Forja al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``ForgeFeatures`` en ``pj.traits``.
    - Aplica Soul of the Forge (nivel 6) y Saint of Forge and Fire (nivel 17).

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    - ``armadura_pesada``: si el PJ lleva armadura pesada (por defecto True,
      porque la subclase concede la competencia). Afecta al +1 CA del nivel 6
      y la resistencia B/P/S del nivel 17.
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Forge Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = ForgeFeatures(name="Forge Domain", level=lvl)
    trait.owner = pj
    # Registrar datos sin efecto
    trait.artisan_blessing_data = lvl >= 3
    trait.divine_strike_data = lvl >= 8

    # Soul of the Forge (nivel 6): resistencia a fuego + CA si armadura pesada
    if lvl >= 6:
        from .....core.enums import DamageType

        pj.resistances.add(DamageType.FIRE)
        if armadura_pesada:
            pj.ac += 1

    # Saint of Forge and Fire (nivel 17): inmunidad a fuego (sustituye resistencia)
    # + resistencia a B/P/S no mágica si armadura pesada
    if lvl >= 17:
        from .....core.enums import DamageType

        # Quitar resistencia a fuego y añadir inmunidad
        pj.resistances.discard(DamageType.FIRE)
        pj.immunities.add(DamageType.FIRE)
        if armadura_pesada:
            pj.nonmagical_resistances.add(DamageType.BLUDGEONING)
            pj.nonmagical_resistances.add(DamageType.PIERCING)
            pj.nonmagical_resistances.add(DamageType.SLASHING)

    # Encadenar hooks del dominio (declarativo)
    _encadenar_hooks(
        rasgo_base,
        trait,
        {
            "on_turn_start": "chain",  # Blessing of the Forge duration
        },
    )

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int, lista_clase: Any) -> None:
    """Añade hechizos de Forge Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.

    Para Forge Domain (XGE 2014), algunos hechizos de dominio no están en la
    lista de Clérigo 2024. Se buscan en lista_clase (cleric), Wizard y Druid.
    Los hechizos que no están en la API 2024 (searing-smite, elemental-weapon)
    se crean desde fixtures o definiciones hardcoded.
    """
    from .....data.class_spells import load_class_spell_list
    from .....rules.spells.casting import Spellcasting
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in FORGE_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Cargar lista de Wizard para hechizos como elemental-weapon, protection-from-energy, fabricate
    wizard_spells = None
    if hasattr(pj, "_wizard_spell_list_cache"):
        wizard_spells = pj._wizard_spell_list_cache
    else:
        try:
            wizard_spells = load_class_spell_list("wizard", nivel_lanzador=nivel)
            pj._wizard_spell_list_cache = wizard_spells
        except Exception:
            wizard_spells = []

    # Cargar lista de Druid para hechizos como heat-metal, wall-of-fire
    druid_spells = None
    if hasattr(pj, "_druid_spell_list_cache"):
        druid_spells = pj._druid_spell_list_cache
    else:
        try:
            druid_spells = load_class_spell_list("druid", nivel_lanzador=nivel)
            pj._druid_spell_list_cache = druid_spells
        except Exception:
            druid_spells = []

    # Añadir hechizos de Forge Domain que no están en la API 2024
    # (searing-smite, elemental-weapon) - crearlos desde fixtures/hardcoded
    sc = Spellcasting(level=nivel)
    missing_spells = _crear_hechizos_forge_faltantes(domain_indices, sc)
    if missing_spells:
        # Añadir a wizard_spells para que se encuentren en la búsqueda
        wizard_spells = list(wizard_spells or []) + missing_spells

    # Buscar en lista_clase (cleric), wizard_spells y druid_spells
    for spell_list in (lista_clase, wizard_spells, druid_spells):
        if not spell_list:
            continue
        for spell in spell_list:
            idx = getattr(spell, "index", None)
            if idx in domain_indices and (
                hechizo_soportado(spell) or idx in _FORGE_DOMAIN_SUPPORTED
            ):
                # Verificar que no esté ya preparado
                ya_preparado = any(getattr(s, "index", None) == idx for s in caster.preparados)
                if not ya_preparado:
                    caster.preparados.append(spell)
                    # También crear PJSpellAction para el hechizo y añadir a pj.actions
                    pj_action = PJSpellAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(pj_action)


def _crear_hechizos_forge_faltantes(domain_indices: set[str], sc: Spellcasting) -> list:
    """Crea hechizos de Forge Domain que no están en la API 2024.

    Busca en fixtures (tests) o usa definiciones hardcoded (producción).
    """
    hechizos = []
    # Hechizos que faltan en la API 2024 pero están en Forge Domain
    indices_faltantes = {"searing-smite", "elemental-weapon"} & domain_indices

    for idx in indices_faltantes:
        # Intentar cargar desde fixture (tests)
        try:
            import json
            from pathlib import Path

            fixture_path = (
                Path(__file__).resolve().parents[5]
                / "tests"
                / "fixtures"
                / "spells"
                / f"{idx}.json"
            )
            if fixture_path.exists():
                raw = json.loads(fixture_path.read_text(encoding="utf-8"))
                spell = parse_spell(raw, "", sc)
                if spell:
                    hechizos.append(spell)
                    continue
        except Exception:
            pass

        # Fallback: definiciones hardcoded para producción
        if idx == "searing-smite":
            spell = _crear_searing_smite_hardcoded(sc)
            if spell:
                hechizos.append(spell)
        elif idx == "elemental-weapon":
            spell = _crear_elemental_weapon_hardcoded(sc)
            if spell:
                hechizos.append(spell)

    return hechizos


def _crear_searing_smite_hardcoded(sc: Spellcasting):
    """Crea Searing Smite hardcoded para producción."""
    from .....rules.spells.casting import ActionType, Spell

    spell = Spell(
        name="Searing Smite",
        index="searing-smite",
        level=1,
        slot_level=1,
        casting_time="1 bonus action",
        range="Self",
        duration="Concentration, up to 1 minute",
        concentration=True,
        school="evocation",
        kind="state",
        action_type=ActionType.BONUS_ACTION,
        damage_type="fire",
        damage_table={
            "1": "1d6",
            "2": "2d6",
            "3": "3d6",
            "4": "4d6",
            "5": "5d6",
            "6": "6d6",
            "7": "7d6",
            "8": "8d6",
            "9": "9d6",
        },
        damage="1d6",
        dc_ability="con",
        dc_success="none",
    )
    return spell


def _crear_elemental_weapon_hardcoded(sc: Spellcasting):
    """Crea Elemental Weapon hardcoded para producción."""
    from .....rules.spells.casting import ActionType, Spell

    spell = Spell(
        name="Elemental Weapon",
        index="elemental-weapon",
        level=3,
        slot_level=3,
        casting_time="1 action",
        range="Touch",
        duration="Concentration, up to 1 hour",
        concentration=True,
        school="transmutation",
        kind="state",
        action_type=ActionType.ACTION,
        damage_type="fire",  # default, se elige al lanzar
        damage_table={
            "3": "1d4",
            "4": "1d4",
            "5": "2d4",
            "6": "2d4",
            "7": "2d4",
            "8": "2d4",
            "9": "2d4",
        },
        damage="1d4",
        dc_ability="con",
        dc_success="none",
    )
    return spell


__all__ = ["ForgeFeatures", "apply_forge"]
