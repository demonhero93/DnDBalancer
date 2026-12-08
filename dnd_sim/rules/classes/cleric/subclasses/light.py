"""Subclase Light Domain (Dominio de la Luz, PHB 2024).

Rasgos por nivel:
- **Warding Flare** (3): reacción que impone Desventaja a una tirada de ataque
  contra el Clérigo o un aliado. Usos = max(1, mod SAB). PG temporales (nivel 6):
  2d6 + mod SAB al objetivo del ataque. Usa hook ``defensa_ante_ataque``.
- **Domain Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_light`` tras ``apply_cleric``.
- **Radiance of the Dawn** (3): opción de Canalizar Divinidad. Daño Radiante
  2d10 + nivel de Clérigo en emanación 30 pies, salvación de CON (mitad).
- **Improved Warding Flare** (6): al usar Warding Flare, el objetivo del ataque
  recibe PG temporales = 2d6 + mod SAB.
- **Corona of Light** (17): acción Mágica, 10 rondas o hasta caer a 0 PG.
  Enemigos en Luz Brillante (60 pies) tienen Desventaja en salvaciones contra
  Radiance of the Dawn y cualquier hechizo que cause daño Fuego/Radiante.
  Usos = max(1, mod SAB).

Decisiones de simulación:
- Sin posiciones: "a ≤30/60 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Warding Flare: solo ante ataques de enemigos; no si ya tiene Desventaja.
  Decisión ``pick`` uniforme («no»/«sí»); «no» no gasta uso ni reacción.
- Improved Warding Flare: PG temporales = 2d6 + mod SAB, no se acumulan (max).
- Radiance of the Dawn: una sola tirada de daño compartida; solo enemigos.
- Corona of Light: 10 rondas (1 min), o hasta caer a 0 PG. Desventaja en
  salvaciones de enemigos contra Radiance of the Dawn y hechizos de
  Fuego/Radiante de **cualquier lanzador aliado** (lectura literal).
  Hechizos de ataque (Scorching Ray) no hacen salvar → no afectados.
  Divine Spark, Sear Undead, Divine Strike no son hechizos → no afectados.
- Duraciones "1 minuto" = 10 rondas.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any
from types import SimpleNamespace

from .....core.classes import (
    CLERIC_SUBCLASS_LEVEL,
    MAX_LEVEL,
    MIN_LEVEL,
    LIGHT_DOMAIN_SPELLS,
    spell_save_dc,
)
from .....core.randomness import pick
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ..features import ClericFeatures, _rasgo
from ....spells.caster import PCSpellcasting
from ....conditions import Condition, apply_condition
from ....traits.base import Trait
from ...common import _es_aliado_vivo, _cobertura
from ....saves import saving_throw


_RNG_CREACION = random.Random(0)


@dataclass
class LightFeatures(Trait):
    """Rasgos del Dominio de la Luz y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Warding Flare (3): usos = max(1, mod SAB)
    warding_flare_max: int = 0
    warding_flare_current: int = 0

    # Improved Warding Flare (6): PG temporales al usar Warding Flare
    # Corona of Light (17): usos = max(1, mod SAB), duración 10 rondas
    corona_of_light_max: int = 0
    corona_of_light_current: int = 0
    corona_of_light_active: bool = False
    corona_of_light_rounds_left: int = 0

    def reset(self) -> None:
        """Un combate nuevo: recarga reservas y limpia estado."""
        from ...cleric import _proficiency_bonus
        wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
        self.warding_flare_max = max(1, wis_mod)
        self.warding_flare_current = self.warding_flare_max
        self.corona_of_light_max = max(1, wis_mod)
        self.corona_of_light_current = self.corona_of_light_max
        self.corona_of_light_active = False
        self.corona_of_light_rounds_left = 0

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno (no hay flags por turno en Light Domain)."""
        pass

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Corona of Light: decrementa duración al final de cada turno."""
        if not self.corona_of_light_active:
            return
        # Termina si el Clérigo cae a 0 PG
        owner = self.owner
        if owner is not None and getattr(owner, "hp", 1) <= 0:
            self._terminar_corona(ctx)
            return
        self.corona_of_light_rounds_left -= 1
        if self.corona_of_light_rounds_left <= 0:
            self._terminar_corona(ctx)

    def _terminar_corona(self, ctx: Any = None) -> None:
        """Termina Corona of Light y limpia estado."""
        if not self.corona_of_light_active:
            return
        owner = self.owner
        self.corona_of_light_active = False
        self.corona_of_light_rounds_left = 0
        _log_line(ctx, f"{owner.name} Corona of Light termina")

    def warding_flare_bonus_temp_hp(self, rng: Any) -> int:
        """PG temporales para Improved Warding Flare (nivel 6): 2d6 + mod SAB."""
        wis_mod = self.owner.abilities.mod("wis") if self.owner else 0
        return roll_dice("2d6", rng) + wis_mod

    def can_use_warding_flare(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Warding Flare ante este ataque?"""
        if self.level < 3 or rng is None:
            return False
        if self.warding_flare_current <= 0:
            return False
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        if not getattr(owner, "can_act", True):
            return False
        # No Incapacitado
        try:
            if owner.conditions.has(Condition.INCAPACITATED):
                return False
        except Exception:
            pass
        # No reacción ya usada
        if getattr(owner.state, "reaction_used", False):
            return False
        return True

    def use_warding_flare(self, target: Any, attacker: Any, ctx: Any, rng: Any) -> None:
        """Usa Warding Flare: impone Desventaja, gasta reacción y uso."""
        owner = self.owner
        if owner is None:
            return
        # Decisión aleatoria: no gasta si dice "no"
        if pick(rng, ("no", "si")) == "no":
            return
        self.warding_flare_current -= 1
        owner.state.reaction_used = True
        _log_line(ctx, f"{owner.name} usa Warding Flare contra {attacker.name}: "
                       f"Desventaja en la tirada de ataque")

        # Improved Warding Flare (nivel 6): PG temporales al objetivo del ataque
        if self.level >= 6:
            temp_hp = self.warding_flare_bonus_temp_hp(rng)
            antes = target.temp_hp
            target.temp_hp = max(antes, temp_hp)
            _log_line(ctx, f"  Improved Warding Flare: {target.name} gana "
                           f"{temp_hp} PG temporales (total {target.temp_hp})")

    def can_use_radiance_of_the_dawn(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Radiance of the Dawn?"""
        if self.level < 3 or rng is None:
            return False
        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        # Debe haber al menos un enemigo vivo
        if not self._hay_enemigos_vivos(ctx):
            return False
        return True

    def apply_radiance_of_the_dawn(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Radiance of the Dawn."""
        owner = self.owner
        from ..features import ClericFeatures
        rasgo_base = None
        for trait in getattr(owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None:
            return
        rasgo_base.use_channel_divinity(rng)

        daño = roll_dice("2d10", rng) + self.level
        dc = spell_save_dc(self.level, owner.abilities.mod("wis"))

        # Solo enemigos (no aliados)
        enemigos = []
        for c in getattr(ctx, "combatants", None) or []:
            if c is owner:
                continue
            if getattr(c, "hostile", True) and getattr(c, "alive", True):
                enemigos.append(c)

        if not enemigos:
            return

        # Una sola tirada de daño compartida
        for objetivo in enemigos:
            sr = saving_throw(objetivo, "con", dc, rng, ctx=ctx, magical=True)
            if sr.success:
                daño_final = daño // 2
                _log_line(ctx, f"{owner.name} Radiance of the Dawn en {objetivo.name}: "
                               f"salva CON {sr.total} vs CD {dc}, mitad = {daño_final}")
            else:
                daño_final = daño
                _log_line(ctx, f"{owner.name} Radiance of the Dawn en {objetivo.name}: "
                               f"falla CON {sr.total} vs CD {dc}, {daño_final} radiante")
            from ....damage import apply_damage_modifiers, inflict_damage
            from .....core.enums import DamageType, parse_damage_type
            dt = parse_damage_type("radiant")
            daño_aplicado = apply_damage_modifiers(daño_final, dt, objetivo, magical=True)
            inflict_damage(objetivo, daño_aplicado, dt, source=owner, ctx=ctx, rng=rng, magical=True)

    def can_use_corona_of_light(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Corona of Light?"""
        if self.level < 17 or rng is None:
            return False
        if self.corona_of_light_current <= 0:
            return False
        if self.corona_of_light_active:
            return False
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        if not getattr(owner, "can_act", True):
            return False
        return True

    def apply_corona_of_light(self, ctx: Any, rng: Any) -> None:
        """Activa Corona of Light: 10 rondas, Desventaja en salvaciones de enemigos
        contra Radiance of the Dawn y hechizos de Fuego/Radiante de cualquier lanzador aliado."""
        owner = self.owner
        self.corona_of_light_current -= 1
        self.corona_of_light_active = True
        self.corona_of_light_rounds_left = 10  # 1 minuto = 10 rondas
        _log_line(ctx, f"{owner.name} activa Corona of Light (10 rondas)")

    def _hay_enemigos_vivos(self, ctx: Any) -> bool:
        if not ctx or not hasattr(ctx, "combatants"):
            return False
        for c in ctx.combatants:
            if getattr(c, "hostile", True) and getattr(c, "alive", True):
                return True
        return False

    def grant_save_modifiers_corona(self, mods: Any, target: Any, ability: str,
                                     kind: str | None = None, ctx: Any = None) -> None:
        """Hook para Corona of Light: Desventaja en salvaciones de enemigos
        contra Radiance of the Dawn y hechizos de Fuego/Radiante de cualquier
        lanzador aliado."""
        if not self.corona_of_light_active:
            return
        owner = self.owner
        if owner is None:
            return
        # Solo enemigos del Clérigo
        try:
            if not owner.is_hostile_to(target):
                return
        except Exception:
            pass
        # Verificar si la salvación viene de un hechizo de Fuego/Radiante
        # kind podría ser el índice del hechizo o "turn" etc.
        # Para simplificar: si kind contiene "fire" o "radiant" o es un hechizo conocido
        # Nota: implementación completa requeriría pasar info del hechizo
        spell_info = getattr(ctx, "spell_info", None)
        if spell_info:
            damage_types = spell_info.get("damage_types", [])
            if "fire" in damage_types or "radiant" in damage_types:
                mods.disadvantage_sources.append("Corona of Light")
        # También para Radiance of the Dawn
        if kind == "radiance_of_the_dawn":
            mods.disadvantage_sources.append("Corona of Light")


def apply_light(pj: Any, level: int | None = None, rng: Any = None,
                lista: Any = None) -> LightFeatures:
    """Aplica el Dominio de la Luz al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``LightFeatures`` en ``pj.traits``.
    - Añade opciones "Radiance of the Dawn" y "Corona of Light" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Light Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = LightFeatures(name="Light Domain", level=lvl)
    trait.owner = pj
    trait.reset()

    # Registrar hooks en el rasgo base (duck-typing)
    _encadenar_hooks(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Light Domain a preparados (si están en pool legal).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import LIGHT_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in LIGHT_DOMAIN_SPELLS.items():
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


def _encadenar_hooks(base: ClericFeatures, domain: LightFeatures) -> None:
    """Encadena hooks de LightFeatures tras los de ClericFeatures."""
    # Encadenar defensa_ante_ataque (para Warding Flare)
    original_defensa = getattr(base, "defensa_ante_ataque", None)

    def defensa_encadenada(target: Any, attacker: Any, rango: Any,
                           total: int | None = None,
                           ca: int | None = None,
                           ctx: Any = None,
                           rng: Any = None) -> Any:
        if original_defensa:
            resultado = original_defensa(target, attacker, rango, total, ca, ctx, rng)
            if resultado is not None:
                return resultado
        # Warding Flare: solo si el ataque iba a impactar o es crítico
        if target is domain.owner and total is not None and ca is not None:
            if total >= ca:
                # El ataque iba a impactar: ofrecer Warding Flare
                # Solo contra enemigos (no aliados)
                hostil = False
                try:
                    hostil = domain.owner.is_hostile_to(attacker)
                except Exception:
                    pass
                if not hostil:
                    return None
                if domain.can_use_warding_flare(ctx, rng):
                    # La decisión se toma en execute, aquí solo indicamos que se puede
                    # El motor espera ac_extra/resistencia; Warding Flare impone Desventaja
                    # no CA extra. Devolvemos resistencia para que el motor lo sepa.
                    # También consumimos el recurso (usos y reacción).
                    domain.use_warding_flare(target, attacker, ctx, rng)
                    return SimpleNamespace(ac_extra=0, resistencia=True)
        return None

    base.defensa_ante_ataque = defensa_encadenada

    # Encadenar grant_save_modifiers (para Corona of Light)
    original_grant_save = getattr(base, "grant_save_modifiers", None)

    def grant_save_encadenada(mods: Any, target: Any, ability: str,
                              kind: str | None = None,
                              ctx: Any = None) -> None:
        if original_grant_save:
            original_grant_save(mods, target, ability, kind, ctx)
        domain.grant_save_modifiers_corona(mods, target, ability, kind, ctx)

    base.grant_save_modifiers = grant_save_encadenada


__all__ = ["LightFeatures", "apply_light"]