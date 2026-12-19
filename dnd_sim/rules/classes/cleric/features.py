"""Clase Cleric (Clérigo, PHB 2024): rasgos base y acciones.

Este módulo concentra el código base del clérigo. Los rasgos de combate
(Channel Divinity, Divine Spark, Turn Undead, Sear Undead, Blessed Strikes,
Divine Intervention...) se añaden en pasos posteriores; la subclase vive
en :mod:`subclasses` y de momento está vacía. ``apply_cleric`` es la
puerta de entrada y equivale a ``apply_class(pj, "cleric")``.

Decisiones de simulación documentadas:

- **Competencias de arma y armadura** (sencillas, armaduras ligera/media,
  escudos; Divine Order Protector añade marciales y pesadas): el modelo
  de PJ no guarda competencias de arma/armadura; son dato sin efecto
  (mismo criterio que Fighter/Rogue).
- **Spellcasting** (nivel 1): lanzador completo con Sabiduría, lista
  ``cleric``, 3 trucos (4 a nivel 4, 5 a nivel 10), hechizos preparados
  según tabla. Usa la infraestructura común de lanzador de PJ
  (``SpellcastingDef`` + ``aplicar_lanzamiento``).
- **Divine Order** (nivel 1): elección fija del PJ (``divine_order="protector"``
  o ``"thaumaturge"``). Protector = competencias marciales+pesadas (dato).
  Thaumaturge = +1 truco conocido, bonificador SAB a Arcanos/Religión (dato,
  el motor no usa esas pruebas en combate).
- **Channel Divinity** (nivel 2): reserva de usos (2/3/4 según nivel),
  recarga en ``reset()``. Cada uso elige un efecto con ``pick`` uniforme:
  Divine Spark (curar/dañar), Turn Undead (y Sear Undead a nivel 5+).
- **Sear Undead** (nivel 5): al usar Turn Undead, si el Clérigo es nivel 5+,
  los no-muertos que fallan la salvación SAB reciben daño radiante =
  mod SAB d8 (mín 1d8), tirado una vez y aplicado a todos los que fallan.
  Se implementa en ``_turn_undead`` (actions.py). No gasta acción extra.
- **Blessed Strikes** (nivel 7): elección fija del PJ
  (``blessed_strikes="divine_strike"`` o ``"potent_spellcasting"``).
  Divine Strike: 1/turno al impactar con arma, +1d8 necrótico/radiante
  (``pick``). Potent Spellcasting: +mod SAB a daño de trucos de Clérigo.
  **Los trucos de Wizard de Arcane Initiate (Arcana Domain) TAMBIÉN
  reciben el bonificador** pues "cuentan como trucos de Clérigo" (PHB 2024).
- **Divine Intervention** (nivel 10): 1/combate, hechizo de Clérigo ≤5 sin
  Reacción y soportado, sin gastar espacio ni componentes. Usa
  ``aplicar_lanzamiento`` con bandera "sin espacio".
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from ....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    CLERIC_ASI_LEVELS,
    CLERIC_EPIC_BOON_LEVEL,
    CLERIC_SAVES,
    CLERIC_SKILLS,
    CLERIC_SUBCLASS_LEVEL,
    CLERIC_SUBCLASS_FEATURE_LEVELS,
    channel_divinity_uses,
    cleric_cantrips_known,
    cleric_prepared_spells,
    divine_spark_dice,
    divine_strike_dice,
    spell_save_dc,
    spell_attack_bonus,
)
from ....core.dice import roll_dice
from ....core.log import log_line as _log_line
from ....core.randomness import pick, sample
from ....core.spellcasting import SpellcastingDef
from ....core.skills import normalize_skill
from ...spells import aplicar_lanzamiento, hechizo_soportado
from ...spells.caster import PJSpellAction
from ...traits.base import Trait
from ...conditions import Condition, apply_condition
from ..common import _de, _es_aliado_vivo, _cobertura, asignar_maestrias

_RNG_CREACION = random.Random(0)


@dataclass
class ClericFeatures(Trait):
    """Rasgos de la clase Clérigo.

    ``level`` manda en las tablas; ``owner`` es el combatiente dueño y
    los hooks comprueban que el actor es él antes de actuar.
    """

    # Nivel del personaje (manda en las tablas de features).
    level: int = MIN_LEVEL
    asi_levels: tuple[int, ...] = CLERIC_ASI_LEVELS
    epic_boon_level: int = CLERIC_EPIC_BOON_LEVEL

    # Habilidades elegidas (2 a elegir de la lista de la clase).
    skills_chosen: list[str] = field(default_factory=list)
    # Armas con Maestría elegidas.
    maestrias: list[str] = field(default_factory=list)

    # Divine Order (nivel 1): "protector" | "thaumaturge".
    divine_order: str = "protector"
    # Blessed Strikes (nivel 7): "divine_strike" | "potent_spellcasting".
    blessed_strikes: str = "divine_strike"

    # Divine Strike damage types: tupla de (tipo_interno, tipo_display).
    # Base Clérigo: necrótico/radiante. Subclases pueden sobrescribir.
    divine_strike_damage_types: tuple[tuple[str, str], ...] = (
        ("necrotic", "necrótico"),
        ("radiant", "radiante"),
    )

    # Canalizar Divinidad (nivel 2).
    channel_divinity_max: int = 0
    channel_divinity_current: int = 0

    # Divine Strike (una vez por turno).
    divine_strike_used_this_turn: bool = False

    # Divine Intervention (nivel 10): un uso por combate.
    divine_intervention_used: bool = False

    # Cache de valores calculados (se recalculan en reset si cambia nivel/WIS).
    _cached_spell_save_dc: int | None = None
    _cached_divine_spark_dice: str | None = None
    _cached_wis_mod: int | None = None

    # Dueño (para que ``reset`` pueda apagar los flags en el combatiente).
    owner: Any = field(default=None, repr=False, compare=False)

    def reset(self) -> None:
        """Un combate nuevo: recarga Canalizar Divinidad y limpia flags por turno."""
        self.channel_divinity_current = self.channel_divinity_max
        self.divine_strike_used_this_turn = False
        self.divine_intervention_used = False
        # Invalidar cache (nivel/WIS pueden haber cambiado si se recalculan)
        self._cached_spell_save_dc = None
        self._cached_divine_spark_dice = None
        self._cached_wis_mod = None

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicia flags de 'una vez por turno' al empezar el turno propio."""
        if actor is not self.owner:
            return
        self.divine_strike_used_this_turn = False

    def grant_damage_resistance(self, mods: Any, target: Any, damage_type: Any,
                                source: Any = None, ctx: Any = None) -> None:
        """Hook: subclases pueden añadir resistencias a daño (p.ej. Avatar of Battle).
        Base no hace nada; se encadena via `_encadenar_hooks` modo 'accumulate'.
        """
        pass

    def grant_ac_modifiers(self, mods: Any, target: Any, ctx: Any = None) -> None:
        """Hook: subclases pueden modificar CA (p.ej. Warding Bond +1).
        Base no hace nada; se encadena via `_encadenar_hooks` modo 'accumulate'.
        """
        pass

    # --- Spellcasting: CD y ataque de conjuro (delegado a spellcasting_pc) ---

    # --- Divine Order (nivel 1) ---
    # Solo dato: las competencias se aplican en apply_cleric.

    # --- Channel Divinity (nivel 2) ---
    def can_use_channel_divinity(self, ctx: Any = None, rng: Any = None) -> bool:
        """¿Queda algún uso de Canalizar Divinidad?"""
        return (self.level >= 2
                and self.channel_divinity_current > 0
                and rng is not None)

    def use_channel_divinity(self, rng: Any) -> None:
        """Gasta un uso de Canalizar Divinidad."""
        if self.channel_divinity_current > 0:
            self.channel_divinity_current -= 1

    @property
    def spell_save_dc(self) -> int:
        """CD de conjuros cacheada: 8 + mod SAB + competencia."""
        if self._cached_spell_save_dc is None and self.owner is not None:
            wis_mod = self.owner.abilities.mod("wis")
            self._cached_wis_mod = wis_mod
            self._cached_spell_save_dc = 8 + wis_mod + self._proficiency_bonus(self.level)
        return self._cached_spell_save_dc or 0

    @property
    def divine_spark_dice(self) -> str:
        """Dados de Divine Spark cacheados por nivel."""
        if self._cached_divine_spark_dice is None:
            from ....core.classes import divine_spark_dice as _divine_spark_dice
            self._cached_divine_spark_dice = _divine_spark_dice(self.level)
        return self._cached_divine_spark_dice or "1d8"

    def _proficiency_bonus(self, level: int) -> int:
        """Bono de competencia sin importar otro módulo de ``core``."""
        return 2 + (min(max(level, 1), 20) - 1) // 4

    # --- Divine Spark (acción Mágica) ---
    def divine_spark_heal_amount(self, rng: Any) -> int:
        """Cantidad de curación/daño: Xd8 + mod SAB (mod se suma una vez)."""
        dice = self.divine_spark_dice
        roll = roll_dice(dice, rng)
        wis_mod = self._cached_wis_mod if self._cached_wis_mod is not None else (self.owner.abilities.mod("wis") if self.owner else 0)
        return roll + wis_mod

    # --- Turn Undead (acción Mágica) ---
    # Se implementa en actions.py como acción aparte.

    # --- Blessed Strikes (nivel 7) ---
    def can_divine_strike(self, attacker: Any, atk: Any, ctx: Any = None,
                          rng: Any = None) -> bool:
        """¿Puede usar Divine Strike en este impacto?

        Requisitos: nivel >= 7, opción divine_strike, dueño del rasgo,
        flag de turno libre, arma (no hechizo), objetivo vivo.
        """
        if (self.level < 7
                or self.blessed_strikes != "divine_strike"
                or attacker is not self.owner
                or self.divine_strike_used_this_turn
                or rng is None
                or atk is None
                or getattr(atk, "spell_attack", False)):
            return False
        # Solo arma (no truco/hechizo). El motor ya distingue spell_attack.
        return True

    def apply_divine_strike(self, target: Any, ctx: Any = None,
                            rng: Any = None) -> tuple[int, str]:
        """Aplica Divine Strike: +Xd8 daño (pick de divine_strike_damage_types).

        **Comportamiento base (ClericFeatures)**: usa ``divine_strike_damage_types``
        (por defecto necrótico/radiante). El crítico duplica los dados.
        Retorna tupla (daño, tipo_interno).

        **Subclases**: sobrescriben ``divine_strike_damage_types`` en ``apply_*``
        (Life=radiante, Trickery=radiante/psíquico, War=radiante/necrótico,
        Twilight=radiante). **No** sobrescriben ``after_dealing_hit`` salvo
        lógica adicional (p.ej. War Priest). El hook base llama a este método.
        """
        from ....core.classes import divine_strike_dice
        dice = divine_strike_dice(self.level)  # "1d8" o "2d8"
        if dice == "0d8":
            return 0, ""
        tipo_interno, _ = pick(rng, self.divine_strike_damage_types)
        crit = bool(getattr(ctx, "crit", False)) if ctx else False
        daño = roll_dice(dice, rng, crit=crit)
        self.divine_strike_used_this_turn = True
        # Improved Blessed Strikes (nivel 14): PG temporales = 2 * mod SAB
        if self.level >= 14:
            wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
            temp_hp = max(1, 2 * wis_mod)
            actual = int(getattr(self.owner, "temp_hp", 0) or 0)
            self.owner.temp_hp = max(actual, temp_hp)
            _log_line(ctx, f"  Improved Blessed Strikes: {self.owner.name} gana "
                           f"{temp_hp} PG temporales (total {self.owner.temp_hp})")
        return daño, tipo_interno

    def after_dealing_hit(self, target: Any, attacker: Any, rango: Any,
                          ctx: Any = None, atk: Any = None,
                          damage: int | None = None) -> None:
        """Divine Strike: una vez por turno al impactar con arma."""
        if not self.can_divine_strike(attacker, atk, ctx, getattr(ctx, "rng", None)):
            return
        if int(damage or 0) <= 0:
            return
        rng = getattr(ctx, "rng", None)
        if rng is None:
            return
        daño_extra, tipo_interno = self.apply_divine_strike(target, ctx, rng)
        if daño_extra > 0:
            from ...damage import apply_damage_modifiers, inflict_damage
            from ....core.enums import DamageType, parse_damage_type
            dt = parse_damage_type(tipo_interno)
            daño_final = apply_damage_modifiers(daño_extra, dt, target, magical=True)
            inflict_damage(target, daño_final, dt, source=attacker, ctx=ctx, rng=rng, magical=True)
            # Mostrar tipo display
            tipo_display = next((disp for intn, disp in self.divine_strike_damage_types if intn == tipo_interno), tipo_interno)
            _log_line(ctx, f"{attacker.name} Divine Strike ({tipo_display}): {daño_final} daño extra")

    # --- Divine Intervention (nivel 10) ---
    def can_divine_intervention(self, rng: Any) -> bool:
        """¿Puede usar Divine Intervention? (1/combate, nivel >= 10)."""
        return (self.level >= 10
                and not self.divine_intervention_used
                and rng is not None)

    # --- Helpers ---
    def _es_aliado_vivo(self, criatura: Any) -> bool:
        return _es_aliado_vivo(self.owner, criatura)


def _rasgo(actor: Any) -> ClericFeatures | None:
    """Primer ``ClericFeatures`` del actor (o ``None``)."""
    for trait in getattr(actor, "traits", None) or ():
        if isinstance(trait, ClericFeatures):
            return trait
    return None


def _validar_habilidades(skills) -> set[str]:
    nuevas = set()
    for habilidad in skills or ():
        nombre = normalize_skill(habilidad)
        if nombre not in CLERIC_SKILLS:
            raise ValueError(
                f"{habilidad!r} no es una habilidad de la clase Clérigo: "
                f"opciones {sorted(CLERIC_SKILLS)}."
            )
        nuevas.add(nombre)
    return nuevas


def _elegir_habilidades(pj, skills, rng) -> list[str]:
    """Valida o elige al azar 2 habilidades de la lista de la clase."""
    elegidas = list(_validar_habilidades(skills))
    if len(elegidas) > 2:
        raise ValueError(f"Clérigo elige 2 habilidades: {len(elegidas)} indicadas.")
    if len(elegidas) < 2:
        restantes = [s for s in CLERIC_SKILLS if s not in elegidas]
        elegidas += [str(x) for x in sample(rng, sorted(restantes), 2 - len(elegidas))]
    return elegidas


def apply_cleric(pj, skills=(), level=None, rng=None,
                 divine_order: str = "protector",
                 blessed_strikes: str = "divine_strike",
                 lista=None) -> ClericFeatures:
    """Aplica la clase Clérigo a ``pj`` (niveles 1-20, sin subclase).

    Competencias: salvaciones de Sabiduría y Carisma, las 2 habilidades
    indicadas (validadas contra la lista de la clase). No toca PG, CA
    ni ataques: el PJ llega con sus características finales.

    Parámetros de build (D2, D6):
    - ``divine_order``: "protector" | "thaumaturge" (fijo, no aleatorio).
    - ``blessed_strikes``: "divine_strike" | "potent_spellcasting" (fijo).
    - ``lista``: lista de hechizos de la clase (opcional, la carga apply_class).
    """
    # Import diferido para evitar ciclo: actions.py importa features.py
    from .actions import ChannelDivinityAction, DivineInterventionAction
    from ...spells import aplicar_lanzamiento
    from . import CLERIC_SPELLS

    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    pj.save_proficiencies = (
        set(pj.save_proficiencies or set()) | set(CLERIC_SAVES)
    )

    elegidas = _elegir_habilidades(pj, skills, rng if rng is not None else _RNG_CREACION)
    pj.skill_proficiencies = (
        set(pj.skill_proficiencies or set()) | set(elegidas)
    )

    trait = ClericFeatures(name="Clérigo", level=lvl)
    trait.owner = pj
    trait.skills_chosen = elegidas
    trait.divine_order = divine_order
    trait.blessed_strikes = blessed_strikes
    trait.channel_divinity_max = channel_divinity_uses(lvl)
    trait.channel_divinity_current = trait.channel_divinity_max
    # Divine Strike (nivel 7+): flag para daño en arma si blessed_strikes="divine_strike"
    trait.divine_strike_data = (blessed_strikes == "divine_strike" and lvl >= 7)

    # Maestría con armas (PHB 2024: 2 armas sencillas, no escala).
    # El Clérigo elige de sus armas sencillas (o marciales si Protector).
    trait.maestrias = asignar_maestrias(
        pj, rng if rng is not None else _RNG_CREACION, 2)

    # Divine Order (nivel 1): competencias según elección.
    if divine_order == "protector":
        # Competencias marciales y armadura pesada: dato sin efecto en el modelo.
        pass
    elif divine_order == "thaumaturge":
        # +1 truco conocido y bonificador SAB a Arcanos/Religión: dato sin efecto.
        pass
    else:
        raise ValueError(f"divine_order inválido: {divine_order!r}")

    # Spellcasting (nivel 1): lanzador completo con SAB, lista cleric.
    # La lista de clase se carga en data/ y se pasa vía apply_class(..., lista=...).
    # Si no se pasa lista, solo se crean los espacios de conjuros.
    aplicar_lanzamiento(pj, lvl, CLERIC_SPELLS, lista, rng=rng)

    # Potent Spellcasting (nivel 8): +mod SAB a daño de trucos de Clérigo.
    if blessed_strikes == "potent_spellcasting" and lvl >= 8:
        caster = getattr(pj, "spellcasting_pc", None)
        if caster is not None:
            for spell in caster.trucos:
                spell.damage_bonus_from_ability = True

    # Acciones bonus por nivel
    acciones = []
    if lvl >= 2:
        # Canalizar Divinidad (acción Mágica)
        acciones.append(ChannelDivinityAction())
    if lvl >= 10:
        # Intervención Divina (acción Mágica, 1/combate)
        acciones.append(DivineInterventionAction())

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    pj.actions = list(pj.actions) + acciones
    return trait


def _encadenar_hook(base: Any, domain: Any, hook_name: str) -> None:
    """Encadena un hook del dominio tras el del rasgo base (modo 'chain': void-return).

    Args:
        base: Rasgo base (ClericFeatures) que ya tiene el hook.
        domain: Rasgo de dominio (ej. LifeFeatures) con el hook a encadenar.
        hook_name: Nombre del método hook (ej. "after_spell_cast", "on_turn_start").
    """
    original = getattr(base, hook_name, None)
    domain_hook = getattr(domain, hook_name, None)

    if domain_hook is None:
        return

    def encadenado(*args: Any, **kwargs: Any) -> None:
        if original:
            original(*args, **kwargs)
        domain_hook(*args, **kwargs)

    setattr(base, hook_name, encadenado)


def _encadenar_hooks(
    base: Any,
    domain: Any,
    hooks_config: dict[str, str],
) -> None:
    """Encadena múltiples hooks del dominio al rasgo base según configuración.

    Args:
        base: Rasgo base (ClericFeatures) que ya tiene los hooks.
        domain: Rasgo de dominio con los hooks a encadenar.
        hooks_config: Dict {hook_name: modo} donde modo ∈ {
            "chain": void-return, llama base luego domain (por defecto),
            "short_circuit": retorno valor, devuelve 1º no-None (defensa_ante_ataque),
            "accumulate": muta objeto pasado (grant_*_modifiers),
            "modify": valor de entrada/salida, pipea retorno (modify_incoming_damage),
        }
    """
    for hook_name, mode in hooks_config.items():
        original = getattr(base, hook_name, None)
        domain_hook = getattr(domain, hook_name, None)

        if domain_hook is None:
            continue

        # domain_hook es un método ligado a `domain`. Al llamar desde el hook encadenado
        # en `base`, el chained function es un plain function (instance attr, no class method).
        # El motor llama con args normales (target, attacker, rango, ...). Tanto original
        # (bound method) como dh (bound to domain) esperan los MISMOS args. NO quitar args[0].
        # CRÍTICO: capturar domain_hook en default args para evitar closure bug del loop.
        def make_short_circuit(orig, dh=domain_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    res = orig(*args, **kwargs)
                    if res is not None:
                        return res
                return dh(*args, **kwargs)
            return encadenado

        def make_accumulate(orig, dh=domain_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    orig(*args, **kwargs)
                dh(*args, **kwargs)
            return encadenado

        def make_modify(orig, dh=domain_hook):
            def encadenado(target, amount, damage_type, source, ctx=None):
                val = dh(target, amount, damage_type, source, ctx)
                if val is not None:
                    amount = val
                if orig:
                    val2 = orig(target, amount, damage_type, source, ctx)
                    if val2 is not None:
                        amount = val2
                return amount
            return encadenado

        def make_chain(orig, dh=domain_hook):
            def encadenado(*args, **kwargs):
                if orig:
                    orig(*args, **kwargs)
                dh(*args, **kwargs)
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
    """Añade hechizos de dominio a preparados (si están en pool legal y soportados).

    Función genérica para evitar duplicación en cada subclase.

    Args:
        pj: El personaje jugador
        caster: El caster del PJ (spellcasting_pc)
        nivel: Nivel de Clérigo del PJ
        lista_clase: Lista de hechizos de la clase Clérigo
        domain_spells_table: Tabla de hechizos de dominio (ej. LIFE_DOMAIN_SPELLS)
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
                # También crear PJSpellAction para el hechizo y añadir a pj.actions
                pj_action = PJSpellAction(spell=spell, caster=caster)
                ya_accion = any(getattr(a, "spell", None) is spell
                                for a in pj.actions)
                if not ya_accion:
                    pj.actions.append(pj_action)


__all__ = ["ClericFeatures", "apply_cleric", "_añadir_hechizos_dominio_genérico", "_encadenar_hook", "_encadenar_hooks"]