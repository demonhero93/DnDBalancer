"""Subclase Peace Domain (Dominio de la Paz, TCoE 2021).

Rasgos por nivel:
- **Implement of Peace** (3): competencia con armadura pesada + Insight/Performance/Persuasion.
  Dato sin efecto (no hay pruebas de habilidad en combate).
- **Emboldening Bond** (3): acción, gasta 1 uso CD. Forma vínculo entre aliados a ≤30 ft
  (hasta PB criaturas). 10 minutos (100 rondas). Una vez por turno, un aliado vinculado
  puede añadir 1d4 a tirada de ataque, salvación o prueba de car. Usa hooks
  ``grant_attack_modifiers`` / ``grant_save_modifiers``.
- **Domain Spells** (3): hechizos de dominio siempre preparados (tabla
  PEACE_DOMAIN_SPELLS). No cuentan contra el límite de preparados.
- **Channel Divinity: Balm of Peace** (3): acción, gasta 1 uso CD. El Clérigo y aliados
  a ≤30 ft (cobertura 1.0) recuperan PG = 2d6 + mod SAB + nivel de Clérigo.
  Reparto aleatorio del pool entre válidos (algoritmo similar a Preserve Life).
- **Protective Bond** (6): reacción cuando un aliado vinculado recibe daño a ≤30 ft.
  El Clérigo (u otro aliado vinculado) recibe el daño en su lugar. Usa
  ``modify_incoming_damage`` en el objetivo original para redirigir.
- **Potent Spellcasting** (8): +mod SAB a daño de trucos de Clérigo.
  Dato (conflicta con Blessed Strikes Divine Strike).
- **Expansive Bond** (17): rango del vínculo aumenta a 60 ft; Protective Bond da
  Resistencia al daño al receptor del daño redirigido.

Hechizos de dominio (implementados en este archivo):
- **Sanctuary** (bonus action): hasta 1 min, el objetivo tiene ventaja en salvaciones
  y los ataques contra él requieren salvación SAB (CD del Clérigo) o fallan.
  Intercepta en ``defensa_ante_ataque`` antes de la tirada de ataque.
- **Warding Bond** (action): 1 hora, +1 CA/salvaciones, Resistencia al daño.
  Cuando el objetivo recibe daño, el Clérigo recibe el mismo daño (reflexión).
  Usa ``after_damage_taken`` en el objetivo protegido.
- **Beacon of Hope** (concentración): 1 min, aliados a 30 ft: curación máxima
  (dados al máximo), ventaja en salvaciones de Sabiduría y tiradas de muerte.
  Intercepta en ``HealEffect.amount`` via flag ``beacon_of_hope`` + hooks.
- **Aura of Purity** (concentración): 1 min, aliados a 30 ft: Resistencia a veneno,
  Inmunidad a Envenenado, Ventaja en salvaciones contra Envenenado/Paralizado/
  Aturdido/Inconsciente/Encantado/Asustado.

Decisiones de simulación:
- Sin posiciones: "a ≤30/60 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Emboldening Bond: usa ``grant_attack_modifiers`` / ``grant_save_modifiers`` hooks
  con flag ``emboldening_bond`` en el rasgo. Una vez por turno por aliado vinculado
  (flag ``emboldening_bond_used`` en el aliado, reset en ``on_turn_start``).
- Balm of Peace: pool = 2d6 + mod SAB + nivel. Reparto igualitario aleatorio
  entre válidos (no bloodied, solo vivos). Diferente de Preserve Life: no hay topes
  por PG máximos, solo pool total.
- Protective Bond: reacción (state.reaction_used). Redirección via
  ``modify_incoming_damage`` que devuelve 0 para el objetivo original y aplica
  daño al protector via ``inflict_damage``.
- Expansive Bond (17): Protective Bond da Resistencia al protector.
- Sanctuary: intercepta en ``defensa_ante_ataque``. Si el atacante falla salvación SAB,
  el ataque falla (devolvemos ``SimpleNamespace(ac_extra=999, resistencia=False)``
  o similar para indicar fallo automático). Solo contra enemigos.
- Warding Bond: duración 1 hora = 600 rondas (no se simula expiración en combate).
  Reflejo: ``after_damage_taken`` en objetivo → inflige mismo daño al Clérigo.
- Beacon of Hope: flag ``beacon_of_hope`` en rasgo + hook ``grant_save_modifiers``
  para ventaja en SAB/muerte + ``HealEffect.amount`` lee ``supreme_healing``-like flag.
- Aura of Purity: flag ``aura_of_purity_active`` + hook ``grant_save_modifiers``
  para ventaja vs condiciones + ``modify_incoming_damage`` para resistencia veneno
  + inmunidad Envenenado (Condition.IMMUNE_POISONED no existe, se modela vía
  ``conditions.has(Condition.POISONED)`` check en apply_condition o hook).

Filtrados (dato sin efecto): Sending, Otiluke's Resilient Sphere, Rary's Telepathic Bond.
Reutilizados: Heroism (Order), Aid (Life), Greater Restoration (Life).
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
    PEACE_DOMAIN_SPELLS,
    spell_save_dc,
    _proficiency_bonus,
)
from .....core.randomness import pick, sample
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from ....spells import aplicar_lanzamiento, hechizo_soportado
from ..features import ClericFeatures, _rasgo
from ....spells.caster import PCSpellcasting
from ....conditions import Condition, apply_condition, remove_condition
from ....traits.base import Trait
from ...common import _es_aliado_vivo, _cobertura

_RNG_CREACION = random.Random(0)


# Hechizos de Peace Domain que SÍ tienen efecto en combate y deben añadirse
# aunque el parser los marque como "utility" (el parser a veces falla con la API).
_PEACE_DOMAIN_SUPPORTED: set[str] = {
    "heroism",
    "aid",
    "warding-bond",
    "sanctuary",
    "beacon-of-hope",
    "aura-of-purity",
    "greater-restoration",  # ya existente (Life Domain)
}


@dataclass
class PeaceFeatures(Trait):
    """Rasgos del Dominio de la Paz y estado por combate."""

    level: int = CLERIC_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Implement of Peace (3): competencia armadura pesada + Insight/Performance/Persuasion (dato)
    implement_of_peace_data: bool = False

    # Emboldening Bond (3): vínculos activos {aliado: set(otros_vinculados)}
    # Duración: 10 minutos = 100 rondas
    _emboldening_bonds: dict = field(default_factory=dict, repr=False)
    _emboldening_bond_rounds_left: int = 0

    # Channel Divinity: Balm of Peace (3)
    balm_of_peace_data: bool = False

    # Protective Bond (6): redirección de daño a aliado vinculado
    protective_bond_data: bool = False

    # Potent Spellcasting (8): +mod SAB a daño de trucos (dato, conflictua con Divine Strike)
    potent_spellcasting_data: bool = False

    # Expansive Bond (17): rango 60 ft + Resistencia en Protective Bond
    expansive_bond_data: bool = False

    # Spells state
    _sanctuary_target: Any = field(default=None, repr=False)
    _sanctuary_rounds_left: int = 0
    _warding_bond_target: Any = field(default=None, repr=False)
    _warding_bond_rounds_left: int = 0
    _beacon_of_hope_active: bool = False
    _beacon_of_hope_rounds_left: int = 0
    _aura_of_purity_active: bool = False
    _aura_of_purity_rounds_left: int = 0

    def reset(self) -> None:
        """Un combate nuevo: recarga reservas y limpia estado."""
        self._emboldening_bonds.clear()
        self._emboldening_bond_rounds_left = 0
        self._sanctuary_target = None
        self._sanctuary_rounds_left = 0
        self._warding_bond_target = None
        self._warding_bond_rounds_left = 0
        self._beacon_of_hope_active = False
        self._beacon_of_hope_rounds_left = 0
        self._aura_of_purity_active = False
        self._aura_of_purity_rounds_left = 0

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Reinicio por turno: limpia flag 'una vez por turno' de Emboldening Bond para el actor."""
        # Solo resetear si el actor está vinculado
        if not self._emboldening_bonds:
            return
        actor_id = id(actor)
        if actor_id not in self._emboldening_bonds:
            return
        if hasattr(actor, "state"):
            actor.state.emboldening_bond_used_this_turn = False

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Decrementa duraciones de hechizos/concentración al final de cada turno."""
        owner = self.owner
        if owner is None:
            return

        # Sanctuary: 1 min = 10 rondas
        if self._sanctuary_target is not None and self._sanctuary_rounds_left > 0:
            self._sanctuary_rounds_left -= 1
            if self._sanctuary_rounds_left <= 0:
                _log_line(ctx, f"{owner.name} Sanctuary en {self._sanctuary_target.name} termina")
                if hasattr(self._sanctuary_target, "has_sanctuary"):
                    self._sanctuary_target.has_sanctuary = False
                self._sanctuary_target = None

        # Warding Bond: 1 hora = 600 rondas (no expira en combate típico)
        if self._warding_bond_target is not None and self._warding_bond_rounds_left > 0:
            self._warding_bond_rounds_left -= 1
            if self._warding_bond_rounds_left <= 0:
                _log_line(ctx, f"{owner.name} Warding Bond en {self._warding_bond_target.name} termina")
                if hasattr(self._warding_bond_target, "has_warding_bond"):
                    self._warding_bond_target.has_warding_bond = False
                self._warding_bond_target = None

        # Beacon of Hope: concentración, 1 min = 10 rondas
        if self._beacon_of_hope_active:
            # Termina si el Clérigo cae a 0 PG o pierde concentración
            if getattr(owner, "hp", 1) <= 0:
                self._terminar_beacon(ctx)
                return
            self._beacon_of_hope_rounds_left -= 1
            if self._beacon_of_hope_rounds_left <= 0:
                self._terminar_beacon(ctx)

        # Aura of Purity: concentración, 1 min = 10 rondas
        if self._aura_of_purity_active:
            if getattr(owner, "hp", 1) <= 0:
                self._terminar_aura(ctx)
                return
            self._aura_of_purity_rounds_left -= 1
            if self._aura_of_purity_rounds_left <= 0:
                self._terminar_aura(ctx)

        # Emboldening Bond: 10 min = 100 rondas
        if self._emboldening_bond_rounds_left > 0:
            self._emboldening_bond_rounds_left -= 1
            if self._emboldening_bond_rounds_left <= 0:
                self._terminar_emboldening_bond(ctx)

    def _terminar_emboldening_bond(self, ctx: Any = None) -> None:
        owner = self.owner
        self._emboldening_bonds.clear()
        self._emboldening_bond_rounds_left = 0
        _log_line(ctx, f"{owner.name} Emboldening Bond termina")

    def _terminar_beacon(self, ctx: Any = None) -> None:
        owner = self.owner
        self._beacon_of_hope_active = False
        self._beacon_of_hope_rounds_left = 0
        if owner:
            owner.beacon_of_hope_active = False
        _log_line(ctx, f"{owner.name} Beacon of Hope termina")

    def _terminar_aura(self, ctx: Any = None) -> None:
        owner = self.owner
        self._aura_of_purity_active = False
        self._aura_of_purity_rounds_left = 0
        if owner:
            owner.aura_of_purity_active = False
        _log_line(ctx, f"{owner.name} Aura of Purity termina")

    # --- Emboldening Bond (nivel 3) ---
    def can_emboldening_bond(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Emboldening Bond? (nivel 3+, uso CD, aliados válidos)."""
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
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        # Debe haber al menos 2 aliados válidos (incluido el Clérigo) para formar vínculo
        return len(self._aliados_para_vinculo(owner, ctx)) >= 2

    def _aliados_para_vinculo(self, owner: Any, ctx: Any) -> list[Any]:
        """Aliados vivos a ≤30 ft (cobertura 1.0), incluido el Clérigo. Máximo PB."""
        if not ctx or not hasattr(ctx, "combatants"):
            return []
        res = []
        pb = _proficiency_bonus(self.level)
        for c in ctx.combatants:
            if not getattr(c, "alive", True):
                continue
            # Aliado (no hostil)
            try:
                if owner.is_hostile_to(c):
                    continue
            except Exception:
                continue
            res.append(c)
            if len(res) >= pb:
                break
        return res

    def _ally_key(self, ally: Any) -> int:
        """Clave hashable para aliados (id del objeto)."""
        return id(ally)

    def apply_emboldening_bond(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Emboldening Bond: forma vínculos entre hasta PB aliados."""
        owner = self.owner
        aliados = self._aliados_para_vinculo(owner, ctx)
        if len(aliados) < 2:
            return

        # Gasta uso de CD (lo hace la acción ChannelDivinityAction)
        # Formar vínculos: cada aliado vinculado a todos los demás en el grupo
        for aliado in aliados:
            otros = [a for a in aliados if a is not aliado]
            self._emboldening_bonds[self._ally_key(aliado)] = {self._ally_key(a) for a in otros}
            # Flag para "una vez por turno"
            if not hasattr(aliado, "state"):
                from types import SimpleNamespace
                aliado.state = SimpleNamespace()
            aliado.state.emboldening_bond_used_this_turn = False

        self._emboldening_bond_rounds_left = 100  # 10 minutos
        _log_line(ctx, f"{owner.name} usa Emboldening Bond: {len(aliados)} aliados vinculados por 10 min")

    def _get_vinculados(self, target: Any) -> set[int] | None:
        """Obtiene el set de IDs de aliados vinculados al target."""
        return self._emboldening_bonds.get(self._ally_key(target))

    def grant_attack_modifiers_emboldening(self, mods: Any, attacker: Any, target: Any,
                                            ctx: Any = None, rng: Any = None) -> None:
        """Hook: Emboldening Bond añade 1d4 a tiradas de ataque de aliados vinculados."""
        if not self._emboldening_bonds:
            return
        # El atacante debe estar vinculado
        vinculados = self._get_vinculados(attacker)
        if not vinculados:
            return
        # Una vez por turno por aliado
        if getattr(attacker.state, "emboldening_bond_used_this_turn", False):
            return
        # Debe ser un ataque (no hechizo sin tirada)
        # Decisión aleatoria: pick uniforme
        if rng is None or pick(rng, ("no", "si")) == "no":
            return
        attacker.state.emboldening_bond_used_this_turn = True
        mods.attack_bonus_sources.append("Emboldening Bond")
        # 1d4 se suma en el motor via bonus dice (el motor suma bonus dice si hay fuentes)
        _log_line(ctx, f"Emboldening Bond: {attacker.name} añade 1d4 a ataque")

    def grant_save_modifiers_emboldening(self, mods: Any, target: Any, ability: str,
                                          kind: str | None = None, ctx: Any = None,
                                          rng: Any = None) -> None:
        """Hook: Emboldening Bond añade 1d4 a salvaciones de aliados vinculados."""
        if not self._emboldening_bonds:
            return
        vinculados = self._get_vinculados(target)
        if not vinculados:
            return
        if getattr(target.state, "emboldening_bond_used_this_turn", False):
            return
        if rng is None or pick(rng, ("no", "si")) == "no":
            return
        target.state.emboldening_bond_used_this_turn = True
        mods.save_bonus_sources.append("Emboldening Bond")
        _log_line(ctx, f"Emboldening Bond: {target.name} añade 1d4 a salvación de {ability}")

    # --- Channel Divinity: Balm of Peace (nivel 3) ---
    def can_balm_of_peace(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Balm of Peace? (nivel 3+, uso CD, aliados vivos)."""
        if self.level < 3 or rng is None:
            return False
        rasgo_base = None
        for trait in getattr(self.owner, "traits", None) or ():
            if isinstance(trait, ClericFeatures):
                rasgo_base = trait
                break
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return False
        return bool(self._aliados_para_balm(owner, ctx))

    def _aliados_para_balm(self, owner: Any, ctx: Any) -> list[Any]:
        """Aliados vivos a ≤30 ft (cobertura 1.0), incluido el Clérigo."""
        if not ctx or not hasattr(ctx, "combatants"):
            return []
        res = []
        for c in ctx.combatants:
            if not getattr(c, "alive", True):
                continue
            try:
                if owner.is_hostile_to(c):
                    continue
            except Exception:
                continue
            res.append(c)
        return res

    def apply_balm_of_peace(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Balm of Peace: repara pool 2d6 + mod SAB + nivel entre aliados."""
        owner = self.owner
        pool = roll_dice("2d6", rng) + (owner.abilities.mod("wis") if owner else 0) + self.level
        candidatos = self._aliados_para_balm(owner, ctx)
        if not candidatos or pool <= 0:
            return

        # Reparto aleatorio igualitario: dividir pool en cuotas iguales, resto al azar
        n = len(candidatos)
        base = pool // n
        resto = pool % n
        indices_resto = sample(rng, list(range(n)), resto) if resto > 0 else []

        for i, c in enumerate(candidatos):
            curar = base + (1 if i in indices_resto else 0)
            if curar <= 0:
                continue
            antes = c.hp
            c.hp = min(c.max_hp, antes + curar)
            if antes <= 0:
                remove_condition(c, Condition.UNCONSCIOUS, ctx)
            _log_line(ctx, f"{owner.name} Balm of Peace en {c.name}: +{curar} PG (HP {c.hp}/{c.max_hp})")

    # --- Protective Bond (nivel 6) ---
    def can_protective_bond(self, target: Any, attacker: Any, daño: int,
                            ctx: Any = None, rng: Any = None) -> bool:
        """¿Puede usar Protective Bond para redirigir este daño?
        - Nivel 6+
        - Objetivo está vinculado por Emboldening Bond
        - Clérigo (u otro vinculado) tiene reacción libre
        - Daño > 0
        """
        if self.level < 6 or rng is None:
            return False
        if daño <= 0:
            return False
        owner = self.owner
        if owner is None:
            return False

        # Verificar que el objetivo está en un vínculo activo
        vinculados_del_objetivo = self._get_vinculados(target)
        if not vinculados_del_objetivo:
            return False

        # Buscar un protector elegible (Clérigo u otro vinculado) con reacción libre
        # Preferir al Clérigo, luego otros vinculados
        protectores_posibles = [owner]
        if ctx and hasattr(ctx, "combatants"):
            for ally_id in vinculados_del_objetivo:
                for c in ctx.combatants:
                    if id(c) == ally_id:
                        protectores_posibles.append(c)
                        break

        for protector in protectores_posibles:
            if protector is target:
                continue
            if not getattr(protector, "alive", True):
                continue
            if getattr(protector.state, "reaction_used", False):
                continue
            try:
                if protector.conditions.has(Condition.INCAPACITATED):
                    continue
            except Exception:
                pass
            return True
        return False

    def apply_protective_bond(self, target: Any, attacker: Any, daño: int,
                              ctx: Any = None, rng: Any = None) -> int:
        """Redirige el daño a un protector vinculado.
        Devuelve 0 (daño original anulado) y aplica daño al protector.
        El motor usa el valor devuelto como daño final para el objetivo original.
        """
        owner = self.owner
        vinculados_del_objetivo = self._get_vinculados(target)
        if not vinculados_del_objetivo:
            return daño  # no hay vínculo, daño normal

        # Elegir protector: preferir Clérigo, luego pick uniforme entre otros
        protectores = [owner]
        if ctx and hasattr(ctx, "combatants"):
            for ally_id in vinculados_del_objetivo:
                for c in ctx.combatants:
                    if id(c) == ally_id:
                        protectores.append(c)
                        break

        protectores = [p for p in protectores
                       if p is not target and getattr(p, "alive", True)
                       and not getattr(p.state, "reaction_used", False)]
        if not protectores:
            return daño

        protector = owner if owner in protectores else pick(rng, protectores)

        # Consumir reacción del protector
        protector.state.reaction_used = True

        # Expansive Bond (17): el protector gana Resistencia al daño
        resistencia = self.level >= 17

        # Aplicar daño al protector
        from ....damage import apply_damage_modifiers, inflict_damage
        from .....core.enums import DamageType, parse_damage_type

        # Determinar tipo de daño (del contexto o asumir no mágico)
        dt = getattr(ctx, "damage_type", None)
        if dt is None:
            dt = DamageType.BLUDGEONING  # default
        elif isinstance(dt, str):
            dt = parse_damage_type(dt)

        daño_final = apply_damage_modifiers(daño, dt, protector, magical=getattr(ctx, "magical", False))
        if resistencia:
            daño_final //= 2
            _log_line(ctx, f"  Expansive Bond: {protector.name} tiene Resistencia, daño reducido a {daño_final}")

        inflict_damage(protector, daño_final, dt, source=attacker, ctx=ctx, rng=rng, magical=getattr(ctx, "magical", False))
        _log_line(ctx, f"{owner.name} Protective Bond: {protector.name} recibe {daño_final} daño en lugar de {target.name}")

        return 0  # daño original anulado

    # --- Sanctuary (hechizo) ---
    def apply_sanctuary(self, target: Any, ctx: Any, rng: Any) -> None:
        """Aplica Sanctuary al objetivo: 10 rondas, ventaja en salvaciones,
        ataques contra él requieren salvación SAB o fallan."""
        owner = self.owner
        self._sanctuary_target = target
        self._sanctuary_rounds_left = 10  # 1 minuto = 10 rondas
        target.has_sanctuary = True
        # Ventaja en salvaciones se maneja en grant_save_modifiers_sanctuary
        _log_line(ctx, f"{owner.name} lanza Sanctuary en {target.name} (10 rondas)")

    def defensa_ante_ataque_sanctuary(self, target: Any, attacker: Any, rango: Any,
                                       total: int | None = None, ca: int | None = None,
                                       ctx: Any = None, rng: Any = None) -> Any:
        """Hook: Sanctuary intercepta ataques contra el objetivo protegido."""
        if self._sanctuary_target is not target:
            return None
        owner = self.owner
        if owner is None:
            return None
        # Solo contra enemigos
        try:
            if not owner.is_hostile_to(attacker):
                return None
        except Exception:
            return None
        # El atacante debe hacer salvación SAB
        dc = spell_save_dc(self.level, owner.abilities.mod("wis"))
        sr = saving_throw(attacker, "wis", dc, rng, ctx=ctx, magical=True)
        if sr.success:
            _log_line(ctx, f"Sanctuary: {attacker.name} salva SAB {sr.total} vs CD {dc}, ataca normal")
            return None
        # Fallo: ataque falla automáticamente
        _log_line(ctx, f"Sanctuary: {attacker.name} falla SAB {sr.total} vs CD {dc}, ataque falla")
        return SimpleNamespace(ac_extra=999, resistencia=False, ataque_falla=True)

    def grant_save_modifiers_sanctuary(self, mods: Any, target: Any, ability: str,
                                        kind: str | None = None, ctx: Any = None) -> None:
        """Hook: Sanctuary da ventaja en salvaciones al objetivo."""
        if self._sanctuary_target is target:
            mods.advantage_sources.append("Sanctuary")

    # --- Warding Bond (hechizo) ---
    def apply_warding_bond(self, target: Any, ctx: Any, rng: Any) -> None:
        """Aplica Warding Bond: +1 CA/salvaciones, Resistencia, daño reflejado al Clérigo."""
        owner = self.owner
        self._warding_bond_target = target
        self._warding_bond_rounds_left = 600  # 1 hora = 600 rondas
        target.has_warding_bond = True
        _log_line(ctx, f"{owner.name} lanza Warding Bond en {target.name} (1 hora)")

    def grant_ac_modifiers_warding_bond(self, mods: Any, target: Any, ctx: Any = None) -> None:
        """Hook: Warding Bond da +1 CA."""
        if self._warding_bond_target is target:
            mods.ac_bonus += 1

    def grant_save_modifiers_warding_bond(self, mods: Any, target: Any, ability: str,
                                           kind: str | None = None, ctx: Any = None) -> None:
        """Hook: Warding Bond da +1 a salvaciones."""
        if self._warding_bond_target is target:
            mods.save_bonus += 1

    def modify_incoming_damage_warding_bond(self, damage: int, damage_type: Any,
                                             target: Any, attacker: Any,
                                             ctx: Any = None) -> int:
        """Hook: Warding Bond da Resistencia al daño (mitad)."""
        if self._warding_bond_target is target:
            return damage // 2
        return damage

    def after_damage_taken_warding_bond(self, target: Any, attacker: Any,
                                         damage: int, damage_type: Any,
                                         ctx: Any = None, rng: Any = None) -> None:
        """Hook: Warding Bond refleja el daño al Clérigo (después de Resistencia)."""
        if self._warding_bond_target is not target:
            return
        owner = self.owner
        if owner is None or not getattr(owner, "alive", True):
            return
        if damage <= 0:
            return
        # El Clérigo recibe el mismo daño (tipo original, sin Resistencia)
        from ....damage import apply_damage_modifiers, inflict_damage
        from .....core.enums import DamageType, parse_damage_type

        dt = damage_type if isinstance(damage_type, DamageType) else parse_damage_type(str(damage_type))
        daño_reflejado = apply_damage_modifiers(damage, dt, owner, magical=getattr(ctx, "magical", False))
        inflict_damage(owner, daño_reflejado, dt, source=attacker, ctx=ctx, rng=rng, magical=getattr(ctx, "magical", False))
        _log_line(ctx, f"Warding Bond: {owner.name} recibe {daño_reflejado} daño reflejado de {target.name}")

    # --- Beacon of Hope (hechizo) ---
    def apply_beacon_of_hope(self, ctx: Any, rng: Any) -> None:
        """Activa Beacon of Hope: 10 rondas, curación máxima, ventaja SAB/muerte."""
        owner = self.owner
        self._beacon_of_hope_active = True
        self._beacon_of_hope_rounds_left = 10  # 1 minuto = 10 rondas
        owner.beacon_of_hope_active = True
        _log_line(ctx, f"{owner.name} activa Beacon of Hope (10 rondas)")

    def _es_aliado_en_rango_beacon(self, criatura: Any, ctx: Any) -> bool:
        """Aliado a ≤30 ft del Clérigo (cobertura 1.0)."""
        owner = self.owner
        if owner is None or criatura is owner:
            return True
        try:
            if owner.is_hostile_to(criatura):
                return False
        except Exception:
            return False
        return getattr(criatura, "alive", True)

    def grant_save_modifiers_beacon(self, mods: Any, target: Any, ability: str,
                                     kind: str | None = None, ctx: Any = None) -> None:
        """Hook: Beacon of Hope da ventaja en salvaciones de SAB y tiradas de muerte."""
        if not self._beacon_of_hope_active:
            return
        if not self._es_aliado_en_rango_beacon(target, ctx):
            return
        if ability == "wis" or kind == "death_save":
            mods.advantage_sources.append("Beacon of Hope")

    def heal_amount_beacon(self, amount: int, target: Any, ctx: Any = None) -> int:
        """Hook: Beacon of Hope hace que los dados de curación sean máximos.
        Se usa en HealEffect.amount comprobando flag en el rasgo del lanzador.
        """
        # Este hook no se usa directamente; HealEffect lee beacon_of_hope flag
        return amount

    # --- Aura of Purity (hechizo) ---
    def apply_aura_of_purity(self, ctx: Any, rng: Any) -> None:
        """Activa Aura of Purity: 10 rondas, Resistencia veneno, Inmune Envenenado,
        Ventaja en salvaciones vs Envenenado/Paralizado/Aturdido/Inconsciente/Encantado/Asustado."""
        owner = self.owner
        self._aura_of_purity_active = True
        self._aura_of_purity_rounds_left = 10  # 1 minuto = 10 rondas
        owner.aura_of_purity_active = True
        _log_line(ctx, f"{owner.name} activa Aura of Purity (10 rondas)")

    def _es_aliado_en_rango_aura(self, criatura: Any, ctx: Any) -> bool:
        """Aliado a ≤30 ft del Clérigo (cobertura 1.0)."""
        return self._es_aliado_en_rango_beacon(criatura, ctx)  # mismo rango

    def grant_save_modifiers_aura(self, mods: Any, target: Any, ability: str,
                                   kind: str | None = None, ctx: Any = None) -> None:
        """Hook: Aura of Purity da ventaja en salvaciones vs condiciones."""
        if not self._aura_of_purity_active:
            return
        if not self._es_aliado_en_rango_aura(target, ctx):
            return
        # Ventaja en salvaciones contra: Envenenado, Paralizado, Aturdido, Inconsciente, Encantado, Asustado
        # kind puede indicar la condición que obliga la salvación
        condiciones_con_ventaja = {"poisoned", "paralyzed", "stunned", "unconscious", "charmed", "frightened"}
        if kind and kind.lower() in condiciones_con_ventaja:
            mods.advantage_sources.append("Aura of Purity")

    def modify_incoming_damage_aura(self, damage: int, damage_type: Any,
                                     target: Any, attacker: Any,
                                     ctx: Any = None) -> int:
        """Hook: Aura of Purity da Resistencia a daño de veneno."""
        if not self._aura_of_purity_active:
            return damage
        if not self._es_aliado_en_rango_aura(target, ctx):
            return damage
        from .....core.enums import DamageType, parse_damage_type
        dt = damage_type if isinstance(damage_type, DamageType) else parse_damage_type(str(damage_type))
        if dt == DamageType.POISON:
            return damage // 2
        return damage


def apply_peace(pj: Any, level: int | None = None, rng: Any = None,
              lista: Any = None) -> PeaceFeatures:
    """Aplica el Dominio de la Paz al PJ (requiere Clérigo base ya aplicado).

    - Añade hechizos de dominio a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``PeaceFeatures`` en ``pj.traits``.
    - Añade opciones "Emboldening Bond" y "Balm of Peace" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Clérigo (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < CLERIC_SUBCLASS_LEVEL:
        raise ValueError(f"Peace Domain requiere nivel >= {CLERIC_SUBCLASS_LEVEL}")

    # Buscar el rasgo ClericFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Clérigo con apply_cleric(pj).")

    # Añadir hechizos de dominio al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio(pj, caster, lvl, lista)

    # Crear rasgo de dominio
    trait = PeaceFeatures(name="Peace Domain", level=lvl)
    trait.owner = pj
    # Registrar datos sin efecto
    trait.implement_of_peace_data = (lvl >= 3)
    trait.balm_of_peace_data = (lvl >= 3)
    trait.protective_bond_data = (lvl >= 6)
    trait.potent_spellcasting_data = (lvl >= 8)
    trait.expansive_bond_data = (lvl >= 17)

    # Registrar hooks en el rasgo base (duck-typing)
    _encadenar_hooks(rasgo_base, trait)

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


def _añadir_hechizos_dominio(pj: Any, caster: PCSpellcasting, nivel: int,
                             lista_clase: Any) -> None:
    """Añade hechizos de Peace Domain a preparados (si están en pool legal y soportados).

    Los domain spells no cuentan contra el límite de preparados.
    Se ganan en niveles de Clérigo 3, 5, 7, 9.
    """
    from .....core.classes import PEACE_DOMAIN_SPELLS
    from ....spells import hechizo_soportado
    from ....spells.caster import PJSpellAction
    from ....spells.actions import HeroismAction

    # Recolectar índices de domain spells para niveles <= nivel del PJ
    domain_indices = set()
    for clvl, spells in PEACE_DOMAIN_SPELLS.items():
        if clvl <= nivel:
            domain_indices.update(spells)

    # Buscar en lista_clase los hechizos con esos índices
    for spell in lista_clase:
        idx = getattr(spell, "index", None)
        if idx in domain_indices and (hechizo_soportado(spell) or idx in _PEACE_DOMAIN_SUPPORTED):
            # Verificar que no esté ya preparado
            ya_preparado = any(getattr(s, "index", None) == idx
                               for s in caster.preparados)
            if not ya_preparado:
                caster.preparados.append(spell)
                # Para Heroism: usar acción custom (ya existe en Order Domain)
                if idx == "heroism":
                    heroism_action = HeroismAction(spell=spell)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(heroism_action)
                # Para Sanctuary: crear acción custom (solo spell)
                elif idx == "sanctuary":
                    from ....spells.actions import SanctuaryAction
                    sanctuary_action = SanctuaryAction(spell=spell)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(sanctuary_action)
                # Para Warding Bond: crear acción custom (spell + caster)
                elif idx == "warding-bond":
                    from ....spells.actions import WardingBondAction
                    warding_bond_action = WardingBondAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(warding_bond_action)
                # Para Beacon of Hope: crear acción custom (solo spell)
                elif idx == "beacon-of-hope":
                    from ....spells.actions import BeaconOfHopeAction
                    beacon_action = BeaconOfHopeAction(spell=spell)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(beacon_action)
                # Para Aura of Purity: crear acción custom (solo spell)
                elif idx == "aura-of-purity":
                    from ....spells.actions import AuraOfPurityAction
                    aura_action = AuraOfPurityAction(spell=spell)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(aura_action)
                # Para Aid: usar PJSpellAction genérica (AidAction no tiene campo spell)
                elif idx == "aid":
                    pj_action = PJSpellAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(pj_action)
                # Para Greater Restoration: crear acción custom
                elif idx == "greater-restoration":
                    from ....spells.actions import GreaterRestorationAction
                    gr_action = GreaterRestorationAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(gr_action)
                else:
                    # PJSpellAction genérica
                    pj_action = PJSpellAction(spell=spell, caster=caster)
                    ya_accion = any(getattr(a, "spell", None) is spell
                                    for a in pj.actions)
                    if not ya_accion:
                        pj.actions.append(pj_action)


def _encadenar_hooks(base: ClericFeatures, domain: PeaceFeatures) -> None:
    """Encadena hooks de PeaceFeatures tras los de ClericFeatures."""
    # Encadenar grant_attack_modifiers (para Emboldening Bond)
    # Expected signature: (mods, attacker, target, rango, ctx, rng, atk)
    original_grant_attack = getattr(base, "grant_attack_modifiers", None)

    def grant_attack_encadenada(mods: Any, attacker: Any, target: Any,
                                 rango: Any = None, ctx: Any = None, rng: Any = None, atk: Any = None) -> None:
        if original_grant_attack:
            original_grant_attack(mods, attacker, target, rango, ctx, rng, atk)
        domain.grant_attack_modifiers_emboldening(mods, attacker, target, ctx, rng)

    base.grant_attack_modifiers = grant_attack_encadenada

    # Encadenar grant_save_modifiers (para Emboldening Bond, Sanctuary, Warding Bond,
    # Beacon of Hope, Aura of Purity)
    original_grant_save = getattr(base, "grant_save_modifiers", None)

    def grant_save_encadenada(mods: Any, target: Any, ability: str,
                               kind: str | None = None, ctx: Any = None,
                               rng: Any = None) -> None:
        if original_grant_save:
            original_grant_save(mods, target, ability, kind, ctx)
        domain.grant_save_modifiers_emboldening(mods, target, ability, kind, ctx, rng)
        domain.grant_save_modifiers_sanctuary(mods, target, ability, kind, ctx)
        domain.grant_save_modifiers_warding_bond(mods, target, ability, kind, ctx)
        domain.grant_save_modifiers_beacon(mods, target, ability, kind, ctx)
        domain.grant_save_modifiers_aura(mods, target, ability, kind, ctx)

    base.grant_save_modifiers = grant_save_encadenada

    # Encadenar defensa_ante_ataque (para Sanctuary)
    original_defensa = getattr(base, "defensa_ante_ataque", None)

    def defensa_encadenada(target: Any, attacker: Any, rango: Any,
                           total: int | None = None, ca: int | None = None,
                           ctx: Any = None, rng: Any = None) -> Any:
        if original_defensa:
            resultado = original_defensa(target, attacker, rango, total, ca, ctx, rng)
            if resultado is not None:
                return resultado
        return domain.defensa_ante_ataque_sanctuary(target, attacker, rango, total, ca, ctx, rng)

    base.defensa_ante_ataque = defensa_encadenada

    # Encadenar grant_ac_modifiers (para Warding Bond +1 CA)
    original_grant_ac = getattr(base, "grant_ac_modifiers", None)

    def grant_ac_encadenada(mods: Any, target: Any, ctx: Any = None) -> None:
        if original_grant_ac:
            original_grant_ac(mods, target, ctx)
        domain.grant_ac_modifiers_warding_bond(mods, target, ctx)

    base.grant_ac_modifiers = grant_ac_encadenada

    # Encadenar modify_incoming_damage (para Protective Bond, Warding Bond Resistencia, Aura of Purity)
    original_modify_damage = getattr(base, "modify_incoming_damage", None)

    def modify_damage_encadenada(damage: int, damage_type: Any, target: Any,
                                  attacker: Any, ctx: Any = None) -> int:
        # Protective Bond se maneja aparte (necesita devolver 0 y aplicar a protector)
        # Warding Bond Resistencia
        damage = domain.modify_incoming_damage_warding_bond(damage, damage_type, target, attacker, ctx)
        # Aura of Purity Resistencia veneno
        damage = domain.modify_incoming_damage_aura(damage, damage_type, target, attacker, ctx)
        if original_modify_damage:
            damage = original_modify_damage(damage, damage_type, target, attacker, ctx)
        return damage

    base.modify_incoming_damage = modify_damage_encadenada

    # Encadenar after_damage_taken (para Warding Bond reflexión, Protective Bond se hace en modify)
    # Base signature: (target, amount, damage_type, source, ctx)
    # Domain signature: (target, attacker, damage, damage_type, ctx, rng)
    original_after_damage = getattr(base, "after_damage_taken", None)

    def after_damage_encadenada(target: Any, amount: int, damage_type: Any,
                                 source: Any, ctx: Any = None) -> None:
        if original_after_damage:
            original_after_damage(target, amount, damage_type, source, ctx)
        # Call domain method with mapped arguments: attacker=source, damage=amount, rng=None
        domain.after_damage_taken_warding_bond(target, source, amount, damage_type, ctx, None)

    base.after_damage_taken = after_damage_encadenada


# Import needed for Sanctuary defense hook
from ....saves import saving_throw

__all__ = ["PeaceFeatures", "apply_peace"]