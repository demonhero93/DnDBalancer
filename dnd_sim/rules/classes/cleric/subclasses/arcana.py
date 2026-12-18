"""Subclase Arcana Domain (Dominio Arcano, SCAG 2014).

Rasgos por nivel:
- **Arcane Initiate** (3): dos trucos de la lista de Wizard. Se añaden a los
  trucos del Clérigo (usan CD/ataque de SAB, escalan por nivel de personaje,
  reciben Potent Spellcasting si el PJ lo eligió). Validación: exactamente dos,
  distintos, nivel 0, de la lista de Wizard.
- **Domain Spells** (3): hechizos siempre preparados (tabla ARCANA_DOMAIN_SPELLS).
  Los no soportados por `hechizo_soportado` se filtran (Detect Magic,
  Nystul's Magic Aura, Magic Circle, Arcane Eye, Leomund's Secret Chest,
  Planar Binding, Teleportation Circle). Dispel Magic se filtra si el motor
  no registra efectos de hechizo con nivel.
- **Channel Divinity: Arcane Abjuration** (3): acción, gasta 1 uso de Canalizar
  Divinidad. Afecta a celestial, elemental, fey, fiend (NO no-muertos).
  Salvación SAB contra CD de conjuros. Fallo sin destierro: "turned" (Asustado
  + Incapacitado, termina al recibir daño o a las 10 rondas). Fallo con
  destierro (nivel 5+, CR ≤ umbral): desterrado 10 rondas (desaparece, no
  actúa, no es objetivo, rompe concentración, reaparece con mismos PG).
- **Spell Breaker** (6): DATO. Requiere que el motor registre efectos de
  hechizo activos con nivel, origen y permita terminar uno. Si no, queda
  como dato sin efecto (documentado en TODO.md).
- **Potent Spellcasting** (8): **Sí tiene efecto**. La clase base 2024 da +SAB
  a daño de trucos de Clérigo vía Blessed Strikes (opción Potent Spellcasting).
  Los trucos de Wizard de **Arcane Initiate también reciben el bonificador**
  (PHB 2024: "cuentan como trucos de Clérigo para ti"). Un Clérigo que eligió
  Divine Strike NO obtiene bonificador. Se aplica en `_validar_arcane_initiate`.
- **Arcane Mastery** (17): cuatro hechizos de Wizard (niveles 6, 7, 8, 9) como
  parámetro del PJ. Se añaden a hechizos de dominio (siempre preparados, no
  cuentan contra límite). Validación: exactamente cuatro, niveles 6/7/8/9
  distintos, de la lista de Wizard, nivel Clérigo >= 17. Los no soportados
  se filtran.

Decisiones de simulación:
- Sin posiciones: "a ≤30 pies" = cobertura 1.0 (todos los enemigos válidos).
- "Turned" = mismo efecto que Turn Undead (Asustado + Incapacitado, ends_on_damage).
- Destierro: estado nuevo mínimo y aditivo. Criatura desterrada: `banished=True`,
  `alive=True` (cuenta para fin de combate), `can_act=False`, no es objetivo
  válido, no recibe daño de áreas, rompe concentración. Reaparece a las
  10 rondas (`ctx.round >= banished_until_round`).
- Spell Breaker / Dispel Magic: DATO (motor no registra efectos con nivel).
- **Potent Spellcasting + Arcane Initiate**: Trucos de Wizard de Arcane Initiate
  reciben `damage_bonus_from_ability = True` si el Clérigo tiene
  `blessed_strikes="potent_spellcasting"` y nivel ≥ 8. Se aplica en
  `_validar_arcane_initiate`.
- Trucos de Wizard: se convierten en trucos de Clérigo (usan SAB, escalan,
  reciben bonificadores de clase base).
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    ARCANA_ABJURATION_TYPES,
    ARCANA_DOMAIN_SPELLS,
    CLERIC_SUBCLASS_LEVEL,
    MAX_LEVEL,
    MIN_LEVEL,
    arcana_banishment_cr_threshold,
    spell_save_dc,
)
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....conditions import Condition, apply_condition
from ....spells import hechizo_soportado
from ....spells.caster import PCSpellcasting
from ....traits.base import Trait
from ..features import ClericFeatures, _rasgo

_RNG_CREACION = random.Random(0)


@dataclass
class ArcanaFeatures(Trait):
    """Rasgos del Dominio Arcano y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Arcane Initiate (3): dos trucos de Wizard (índices en arcane_initiate_cantrips)
    arcane_initiate_cantrips: tuple[str, str] = field(default_factory=tuple)

    # Arcane Mastery (17): cuatro hechizos de Wizard (índices)
    arcane_mastery_spells: tuple[str, str, str, str] = field(default_factory=tuple)

    # Spell Breaker (6): DATO sin efecto. Requiere registro de efectos de hechizo
    # con nivel, origen y capacidad de terminar uno individualmente.
    # Dispel Magic (hechizo de dominio nivel 3): DATO filtrado por hechizo_soportado.
    spell_breaker_data: bool = True
    dispel_magic_data: bool = True

    # Potent Spellcasting (8): DATO sin efecto. La clase base 2024 ya da el
    # bonificador de SAB a trucos vía Blessed Strikes (opción Potent Spellcasting).
    potent_spellcasting_data: bool = True

    # Estado para Arcane Abjuration: lista de (objetivo, datos)
    _abjuration_targets: list = field(default_factory=list, repr=False)

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self._abjuration_targets.clear()

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: comprobar fin de destierro."""
        self._comprobar_fin_destierro(ctx)

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Comprobar fin de destierro al final de cualquier turno."""
        self._comprobar_fin_destierro(ctx)

    def _comprobar_fin_destierro(self, ctx: Any = None) -> None:
        """Reaparece criaturas desterradas tras 10 rondas."""
        if not ctx or not hasattr(ctx, "round"):
            return
        ronda_actual = ctx.round
        reaparecer = []
        # Iterar sobre copia para poder modificar la lista original
        for objetivo, datos in list(self._abjuration_targets):
            if ronda_actual >= datos.get("hasta_ronda", 0):
                reaparecer.append((objetivo, datos))
        for objetivo, datos in reaparecer:
            self._reaparecer_desterrado(objetivo, ctx)
            self._abjuration_targets.remove((objetivo, datos))

    def _reaparecer_desterrado(self, objetivo: Any, ctx: Any = None) -> None:
        """Restaura criatura desterrada: reaparece con mismos PG, puede actuar."""
        objetivo.banished = False
        # can_act es propiedad computada: al quitar banished, vuelve a True
        # HP se mantiene (no cambió mientras desterrado)
        _log_line(
            ctx, f"{objetivo.name} reaparece del destierro (HP {objetivo.hp}/{objetivo.max_hp})"
        )

    def _esta_afectado_por_abjuration(self, objetivo: Any) -> bool:
        """Verifica si un objetivo ya está afectado por Arcane Abjuration."""
        return any(obj is objetivo for obj, _ in self._abjuration_targets)

    def arcane_abjuration_types(self) -> set[str]:
        """Tipos de criatura afectados por Arcane Abjuration."""
        return ARCANA_ABJURATION_TYPES

    def can_arcane_abjuration(self, ctx: Any, rng: Any) -> bool:
        """¿Hay criaturas elegibles para Arcane Abjuration?"""
        if self.level < 3 or rng is None:
            return False
        # Verificar usos de Canalizar Divinidad en el rasgo base
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        # Verificar que el Clérigo no esté incapacitado
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        # Debe haber al menos una criatura elegible viva no ya afectada
        return bool(self._elegibles_arcane_abjuration(ctx))

    def _elegibles_arcane_abjuration(self, ctx: Any) -> list[Any]:
        """Enemigos de tipo celestial/elemental/fey/fiend vivos, no ya afectados."""
        if not ctx or not hasattr(ctx, "combatants"):
            return []
        owner = self.owner
        tipos = self.arcane_abjuration_types()
        res = []
        for c in ctx.combatants:
            if c is owner:
                continue
            if not getattr(c, "alive", True):
                continue
            if getattr(c, "creature_type", "") not in tipos:
                continue
            # Excluir ya afectados por Arcane Abjuration (desterrados o "turned")
            if self._esta_afectado_por_abjuration(c):
                continue
            # Debe ser hostil (enemigo)
            try:
                if not owner.is_hostile_to(c):
                    continue
            except Exception:
                pass
            res.append(c)
        return res

    def apply_arcane_abjuration(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Arcane Abjuration: elige objetivo, salvación SAB, efecto."""
        owner = self.owner
        elegibles = self._elegibles_arcane_abjuration(ctx)
        if not elegibles:
            return

        objetivo = pick(rng, elegibles) if len(elegibles) > 1 else elegibles[0]

        # CD de conjuros del Clérigo
        wis_mod = owner.abilities.mod("wis") if owner else 0
        dc = spell_save_dc(self.level, wis_mod)

        # Salvación de Sabiduría
        from ....saves import registrar_resistencia, saving_throw

        sr = saving_throw(objetivo, "wis", dc, rng, ctx=ctx, magical=True)
        sr = registrar_resistencia(ctx, objetivo, sr)

        if sr.success:
            _log_line(
                ctx,
                f"{owner.name} Arcane Abjuration en {objetivo.name}: "
                f"salva SAB {sr.total} vs CD {dc}",
            )
            return

        # Fallo: comprobar destierro (nivel 5+)
        umbral_cr = arcana_banishment_cr_threshold(self.level)
        cr_objetivo = _cr_to_float(getattr(objetivo, "challenge_rating", "0"))

        if self.level >= 5 and cr_objetivo <= umbral_cr:
            # DESTIERRO: desaparece 10 rondas
            self._aplicar_destierro(objetivo, ctx, cr_objetivo)
        else:
            # "TURNED": Asustado + Incapacitado 10 rondas (termina al daño)
            apply_condition(
                objetivo,
                Condition.FRIGHTENED,
                ctx,
                source=owner,
                duration_rounds=10,
                ends_on_damage=True,
            )
            apply_condition(
                objetivo,
                Condition.INCAPACITATED,
                ctx,
                source=owner,
                duration_rounds=10,
                ends_on_damage=True,
            )
            self._abjuration_targets.append(
                (objetivo, {"tipo": "turned", "hasta_ronda": ctx.round + 9})
            )
            _log_line(
                ctx,
                f"{owner.name} Arcane Abjuration en {objetivo.name}: "
                f"falla SAB {sr.total} vs CD {dc} -> Asustado+Incapacitado (turned)",
            )

    def _aplicar_destierro(self, objetivo: Any, ctx: Any, cr: float) -> None:
        """Aplica destierro: criatura desaparece 10 rondas."""
        owner = self.owner
        objetivo.banished = True
        # Rompe concentración si la tenía
        tracker = getattr(objetivo, "conditions", None)
        if tracker:
            for inst in list(tracker.instances):
                if inst.condition is Condition.CONCENTRATION:
                    tracker.remove_instance(inst)
                    _log_line(ctx, f"  {objetivo.name} pierde la concentración (desterrado)")
        # Registrar para reaparecer en ronda actual + 10
        self._abjuration_targets.append(
            (objetivo, {"tipo": "banished", "hasta_ronda": ctx.round + 9})
        )
        _log_line(
            ctx,
            f"{owner.name} Arcane Abjuration en {objetivo.name}: "
            f"falla SAB (CR {cr} ≤ umbral) -> DESTERRADO 10 rondas",
        )


def _cr_to_float(cr: str) -> float:
    """Convierte un CR string (ej. '1/2', '1/4', '5') a float."""
    if not cr:
        return 0.0
    cr = cr.strip()
    if "/" in cr:
        num, den = cr.split("/")
        try:
            return float(num) / float(den)
        except (ValueError, ZeroDivisionError):
            return 0.0
    try:
        return float(cr)
    except ValueError:
        return 0.0


def apply_arcana(
    pj: Any,
    level: int | None = None,
    rng: Any = None,
    lista: Any = None,
    arcane_initiate_cantrips: list[str] | None = None,
    arcane_mastery_spells: list[str] | None = None,
) -> ArcanaFeatures:
    """Aplica el Dominio Arcano al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``ArcanaFeatures`` en ``pj.traits``.
    - Añade opción "Arcane Abjuration" a Channel Divinity (en actions.py se engancha).

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    - ``arcane_initiate_cantrips``: dos índices de trucos de Wizard (nivel 3+).
    - ``arcane_mastery_spells``: cuatro índices de hechizos de Wizard niveles 6,7,8,9 (nivel 17+).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Arcana Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Validar y procesar Arcane Initiate (nivel 3+)
    initiate_cantrips = ()
    if lvl >= 3:
        if arcane_initiate_cantrips is None:
            raise ValueError(
                "Arcana Domain nivel 3+ requiere arcane_initiate_cantrips (2 índices de trucos de Wizard)"  # noqa: E501
            )
        initiate_cantrips = _validar_arcane_initiate(pj, arcane_initiate_cantrips, lista)

    # Validar y procesar Arcane Mastery (nivel 17+)
    mastery_spells = ()
    if lvl >= 17:
        if arcane_mastery_spells is None:
            raise ValueError(
                "Arcana Domain nivel 17+ requiere arcane_mastery_spells (4 índices de hechizos de Wizard niveles 6,7,8,9)"  # noqa: E501
            )
        mastery_spells = _validar_arcane_mastery(pj, arcane_mastery_spells, lista)

    # Añadir hechizos de dominio al caster (niveles 3, 5, 7, 9)
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista, initiate_cantrips, mastery_spells)

    # Crear rasgo de dominio
    trait = ArcanaFeatures(name="Arcana Domain", level=lvl)
    trait.owner = pj
    trait.arcane_initiate_cantrips = initiate_cantrips
    trait.arcane_mastery_spells = mastery_spells
    # Datos sin efecto (flags)
    trait.spell_breaker_data = lvl >= 6
    trait.dispel_magic_data = lvl >= 5
    trait.potent_spellcasting_data = lvl >= 8

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _validar_arcane_initiate(pj: Any, indices: list[str], lista_clase: Any) -> tuple[str, str]:
    """Valida dos trucos de Wizard: exactamente dos, distintos, nivel 0, en lista Wizard."""
    if not isinstance(indices, (list, tuple)) or len(indices) != 2:
        raise ValueError(
            f"Arcane Initiate requiere exactamente 2 trucos: {len(indices) if isinstance(indices, (list, tuple)) else 'no lista'} dados"  # noqa: E501
        )
    if indices[0] == indices[1]:
        raise ValueError("Arcane Initiate: los dos trucos deben ser distintos")

    # Cargar lista de Wizard para validar (caché en data/)
    from .....data.class_spells import load_class_spell_list

    # Usar lista pasada si está disponible, si no cargar (tests usan fixture)
    wizard_spells = None
    if hasattr(pj, "_wizard_spell_list_cache"):
        wizard_spells = pj._wizard_spell_list_cache
    else:
        try:
            wizard_spells = load_class_spell_list("wizard", nivel_lanzador=1)
            pj._wizard_spell_list_cache = wizard_spells
        except Exception:
            # En tests sin red, usar lista_clase si es de wizard o fallback
            wizard_spells = []

    wizard_cantrip_indices = {
        s.index for s in wizard_spells if int(getattr(s, "level", 0) or 0) == 0
    }

    for idx in indices:
        if idx not in wizard_cantrip_indices:
            raise ValueError(f"Arcane Initiate: '{idx}' no es un truco de Wizard (nivel 0) válido")

    # Añadir los trucos al caster del PJ como trucos de Clérigo
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None:
        # Verificar si el Clérigo tiene Potent Spellcasting (blessed_strikes = "potent_spellcasting")  # noqa: E501
        rasgo_base = None
        for trait in getattr(pj, "traits", None) or ():
            if hasattr(trait, "blessed_strikes"):
                rasgo_base = trait
                break
        tiene_potent = (
            rasgo_base is not None
            and rasgo_base.blessed_strikes == "potent_spellcasting"
            and getattr(pj, "level", 0) >= 8
        )

        for idx in indices:
            spell = next((s for s in wizard_spells if s.index == idx), None)
            if spell and spell not in caster.trucos:
                caster.trucos.append(spell)
                # Si el Clérigo tiene Potent Spellcasting, aplicar a los trucos de Arcane Initiate
                if tiene_potent:
                    spell.damage_bonus_from_ability = True
                # Crear PJSpellAction para el truco
                from ....spells.caster import PJSpellAction

                pj_action = PJSpellAction(spell=spell, caster=caster)
                if not any(getattr(a, "spell", None) is spell for a in pj.actions):
                    pj.actions.append(pj_action)

    return (indices[0], indices[1])


def _validar_arcane_mastery(
    pj: Any, indices: list[str], lista_clase: Any
) -> tuple[str, str, str, str]:
    """Valida cuatro hechizos de Wizard: exactamente 4, niveles 6,7,8,9 distintos, en lista Wizard."""  # noqa: E501
    if not isinstance(indices, (list, tuple)) or len(indices) != 4:
        raise ValueError(
            f"Arcane Mastery requiere exactamente 4 hechizos: {len(indices) if isinstance(indices, (list, tuple)) else 'no lista'} dados"  # noqa: E501
        )

    # Cargar lista de Wizard
    from .....data.class_spells import load_class_spell_list

    wizard_spells = None
    if hasattr(pj, "_wizard_spell_list_cache"):
        wizard_spells = pj._wizard_spell_list_cache
    else:
        try:
            wizard_spells = load_class_spell_list("wizard", nivel_lanzador=17)
            pj._wizard_spell_list_cache = wizard_spells
        except Exception:
            wizard_spells = []

    wizard_spell_map = {s.index: s for s in wizard_spells}
    niveles_vistos = set()

    for idx in indices:
        if idx not in wizard_spell_map:
            raise ValueError(f"Arcane Mastery: '{idx}' no es un hechizo de Wizard válido")
        spell = wizard_spell_map[idx]
        nivel = int(getattr(spell, "level", 0) or 0)
        if nivel not in (6, 7, 8, 9):
            raise ValueError(f"Arcane Mastery: '{idx}' es nivel {nivel}, debe ser 6, 7, 8 o 9")
        if nivel in niveles_vistos:
            raise ValueError(
                f"Arcane Mastery: nivel {nivel} repetido (se necesita uno de cada 6,7,8,9)"
            )
        niveles_vistos.add(nivel)

    if niveles_vistos != {6, 7, 8, 9}:
        raise ValueError(f"Arcane Mastery: faltan niveles { {6, 7, 8, 9} - niveles_vistos }")

    return (indices[0], indices[1], indices[2], indices[3])


# Hechizos de Arcana Domain que SÍ tienen efecto en combate y deben añadirse
# aunque el parser los marque como "utility" (el parser a veces falla con la API).
_ARCANA_DOMAIN_SUPPORTED: set[str] = {
    "magic-missile",
    "magic-weapon",
    # Detect Magic, Nystul's Magic Aura, Dispel Magic, Magic Circle, Arcane Eye,
    # Leomund's Secret Chest, Planar Binding, Teleportation Circle: NO soportados
}


def _añadir_hechizos_dominio(
    pj: Any,
    caster: PCSpellcasting,
    nivel: int,
    lista_clase: Any,
    initiate_cantrips: tuple[str, str],
    mastery_spells: tuple[str, str, str, str],
) -> None:
    """Añade hechizos de Arcana Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9, 17 (Arcane Mastery).

    Para Arcana Domain, los hechizos de dominio son de la lista de Wizard,
    no de Clérigo. Se buscan en lista_clase (cleric) y en la lista de Wizard.
    """
    from .....data.class_spells import load_class_spell_list
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in ARCANA_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Añadir Arcane Mastery spells (nivel 17)
    if nivel >= 17:
        domain_indices.update(mastery_spells)

    # Cargar lista de Wizard para buscar hechizos de dominio que son de Wizard
    wizard_spells = None
    if hasattr(pj, "_wizard_spell_list_cache"):
        wizard_spells = pj._wizard_spell_list_cache
    else:
        try:
            wizard_spells = load_class_spell_list("wizard", nivel_lanzador=nivel)
            pj._wizard_spell_list_cache = wizard_spells
        except Exception:
            wizard_spells = []

    # Buscar en lista_clase (cleric) Y en wizard_spells
    # Para Arcana Domain, usar lista blanca de hechizos soportados (_ARCANA_DOMAIN_SUPPORTED)
    # en lugar de hechizo_soportado, porque el parser a veces falla con la API.
    for spell_list in (lista_clase, wizard_spells):
        if not spell_list:
            continue
        for spell in spell_list:
            idx = getattr(spell, "index", None)
            if idx in domain_indices and (
                hechizo_soportado(spell) or idx in _ARCANA_DOMAIN_SUPPORTED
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


__all__ = ["ArcanaFeatures", "apply_arcana"]
