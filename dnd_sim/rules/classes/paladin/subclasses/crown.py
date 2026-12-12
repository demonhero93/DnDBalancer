"""Subclase Oath of the Crown (Juramento de la Corona, PHB 2024 / SCAG).

Rasgos por nivel:
- **Channel Divinity: Champion Challenge / Turn the Tide** (3): opciones de
  Canalizar Divinidad. Champion Challenge: acción, criaturas 30 pies, save SAB
  o compelled duel (no se alejan voluntariamente, desventaja ataques a otros).
  Turn the Tide: acción, cura 1d6 + nivel Paladín a aliados 30 pies (bloodied).
- **Oath Spells** (3): hechizos de dominio siempre preparados (no cuentan
  contra el límite). Se añaden en ``apply_crown`` tras ``apply_paladin``.
- **Divine Allegiance** (7): reacción al aliado 10 pies recibir daño:
  el Paladín toma el daño en su lugar (resistencias/immunidades del Paladín aplican).
- **Unyielding Spirit** (15): ventaja en salvaciones vs paralizado y aturdido.
- **Exalted Champion** (20): acción, 1 hora, resistencias a contundente/perforante/cortante
  no mágico, ventaja en salvaciones, críticos 19-20, aliados 30 pies ventaja en saves.

Decisiones de simulación:
- Sin posiciones: "a ≤10/30 pies" = cobertura 1.0 (todos los aliados/enemigos válidos).
- Champion Challenge: aplica compelled duel (save SAB DC 8 + PB + CHA).
  Objetivo: no puede alejarse voluntariamente del Paladín (dato: frightened
  ya impide acercarse, compelled duel es lo inverso). Desventaja a ataques
  contra otros (hook grant_attack_modifiers).
- Turn the Tide: cura 1d6 + nivel a aliados bloodied (hp <= max_hp // 2).
- Divine Allegiance: reacción, intercepta daño dirigido a aliado 10 pies.
  Hook ``on_reaction`` o ``modify_incoming_damage`` en rasgo base.
- Unyielding Spirit: ventaja en saves vs paralyzed/stunned
  (hook modify_save_modifiers).
- Exalted Champion: estado ``exalted_champion_active`` con ``exalted_champion_ends``
  (ronda + 600 - 1 = 1 hora). Resistencias bludgeoning/piercing/slashing no mágico,
  ventaja en todos los saves, críticos 19-20 (dato), aliados ventaja saves.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any

from .....core.classes import (
    MIN_LEVEL,
    MAX_LEVEL,
    PALADIN_SUBCLASS_LEVEL,
)
from .....core.dice import roll_dice
from .....core.log import log_line as _log_line
from .....core.randomness import pick
from ....spells import aplicar_lanzamiento
from ..features import PaladinFeatures, _rasgo, _añadir_hechizos_dominio_genérico, _encadenar_hooks
from ....conditions import Condition, apply_condition, remove_condition
from ....traits.base import Trait

_RNG_CREACION = random.Random(0)

#: Hechizos de juramento (PHB 2024) por nivel de acceso.
CROWN_OATH_SPELLS: dict[int, list[str]] = {
    3: ["command", "compelled_duel"],
    5: ["warding_bond", "zone_of_truth"],
    9: ["aura_of_vitality", "spirit_guardians"],
    13: ["banishment", "guardian_of_faith"],
    17: ["circle_of_power", "geas"],
}


@dataclass
class CrownFeatures(Trait):
    """Rasgos del Juramento de la Corona y estado por combate."""

    level: int = PALADIN_SUBCLASS_LEVEL
    owner: Any = field(default=None, repr=False, compare=False)

    # Champion Challenge (Channel Divinity): compelled duel
    champion_challenge_target: Any = field(default=None, repr=False)
    champion_challenge_ends: int = 0

    # Turn the Tide (Channel Divinity): ya resuelto en acción
    # Divine Allegiance (7): reacción para tomar daño por aliado
    # Unyielding Spirit (15): ventaja saves vs paralyzed/stunned
    # Exalted Champion (20): resistencias, ventaja saves, críticos 19-20
    exalted_champion_active: bool = False
    exalted_champion_ends: int = 0
    exalted_champion_used: bool = False  # 1/descanso largo

    def reset(self) -> None:
        """Un combate nuevo: limpia estado temporal."""
        self.champion_challenge_target = None
        self.champion_challenge_ends = 0
        self.exalted_champion_active = False
        self.exalted_champion_ends = 0
        # exalted_champion_used NO se resetea (1/descanso largo)

    def on_turn_start(self, actor: Any, ctx: Any = None) -> None:
        """Inicio de turno: Exalted Champion duración; Champion Challenge save."""
        owner = self.owner
        if owner is None:
            return

        # Exalted Champion: duración 1 hora (600 rondas)
        if self.exalted_champion_active and actor is owner:
            ctx_round = getattr(ctx, "round", 1)
            if ctx_round >= self.exalted_champion_ends:
                self.exalted_champion_active = False
                _log_line(ctx, f"{owner.name} Exalted Champion termina")

        # Champion Challenge: objetivo repite save SAB al final de SU turno
        if self.champion_challenge_target is not None:
            target = self.champion_challenge_target
            if target is actor:  # Al final del turno del objetivo
                ctx_round = getattr(ctx, "round", 1)
                if ctx_round >= self.champion_challenge_ends:
                    # Duración agotada - quitar compelled duel (marca personalizada)
                    self.champion_challenge_target = None
                    _log_line(ctx, f"{owner.name} Champion Challenge termina en {target.name} (duración)")
                else:
                    # Repetir save SAB
                    dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
                    from ....checks import skill_check
                    save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
                    save_prof = getattr(target, "save_proficiencies", set())
                    if "wis" in save_prof:
                        save_bonus += target.proficiency
                    rng = getattr(ctx, "rng", None) if ctx else None
                    if rng is None:
                        import random as _r
                        rng = _r.Random()
                    roll = rng.randint(1, 20) + save_bonus
                    if roll >= dc:
                        self.champion_challenge_target = None
                        _log_line(ctx, f"{target.name} sale de Champion Challenge (save {roll} vs DC {dc})")
                    else:
                        _log_line(ctx, f"{target.name} sigue compelled por Champion Challenge (save {roll} vs DC {dc})")

    def on_any_turn_end(self, actor: Any, ctx: Any = None) -> None:
        """Final de cualquier turno: sin efectos por turno en Crown base."""
        pass

    # --- Champion Challenge (Channel Divinity) ---
    def can_champion_challenge(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Champion Challenge? (nivel 3, tiene CD)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return True

    def activate_champion_challenge(self, ctx: Any, rng: Any, target: Any) -> bool:
        """Activa Champion Challenge: acción, objetivo 30 pies, save SAB compelled duel."""
        if not self.can_champion_challenge(ctx, rng):
            return False
        if target is None:
            return False

        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return False

        # Save SAB
        dc = 8 + owner.proficiency + getattr(owner.abilities, "mod", lambda x: 0)("cha")
        save_bonus = getattr(target.abilities, "mod", lambda x: 0)("wis")
        save_prof = getattr(target, "save_proficiencies", set())
        if "wis" in save_prof:
            save_bonus += target.proficiency
        roll = rng.randint(1, 20) + save_bonus

        rasgo_base.channel_divinity_used += 1

        if roll >= dc:
            _log_line(ctx, f"{owner.name} Champion Challenge: {target.name} save exitoso ({roll} vs DC {dc})")
            return True

        # Falló: compelled duel 1 minuto (10 rondas)
        ctx_round = getattr(ctx, "round", 1)
        self.champion_challenge_target = target
        self.champion_challenge_ends = ctx_round + 10 - 1
        _log_line(ctx, f"{owner.name} Champion Challenge: {target.name} compelled "
                       f"(save {roll} vs DC {dc}, hasta ronda {self.champion_challenge_ends})")
        return True

    def champion_challenge_attack_disadvantage(self, attacker: Any, target: Any) -> bool:
        """True si ``attacker`` ataca a otro que no sea el Paladín mientras compelled."""
        if self.champion_challenge_target is None:
            return False
        if target is not self.champion_challenge_target:
            return False
        if attacker is self.owner:
            return False
        return True

    # --- Turn the Tide (Channel Divinity) ---
    def can_turn_the_tide(self, ctx: Any, rng: Any) -> bool:
        """¿Puede usar Turn the Tide? (nivel 3, tiene CD, hay aliados bloodied)."""
        if self.level < 3:
            return False
        rasgo_base = _rasgo(self.owner)
        if rasgo_base is None or rasgo_base.channel_divinity_current <= 0:
            return False
        return bool(_aliados_bloodied(self.owner, ctx))

    def apply_turn_the_tide(self, ctx: Any, rng: Any) -> None:
        """Ejecuta Turn the Tide: cura 1d6 + nivel a aliados bloodied 30 pies."""
        owner = self.owner
        rasgo_base = _rasgo(owner)
        if rasgo_base is None:
            return
        rasgo_base.channel_divinity_used += 1

        aliados = _aliados_bloodied(owner, ctx)
        if not aliados:
            return

        heal = roll_dice("1d6", rng) + self.level
        for target in aliados:
            antes = target.hp
            target.hp = min(target.max_hp, antes + heal)
            _log_line(ctx, f"{owner.name} Turn the Tide en {target.name}: "
                           f"+{heal} PG (HP {target.hp}/{target.max_hp})")

    # --- Divine Allegiance (7) ---
    def can_divine_allegiance(self, target: Any, damage: int, ctx: Any) -> bool:
        """True si puede usar Divine Allegiance: aliado 10 pies, daño > 0."""
        if self.level < 7:
            return False
        if target is self.owner:
            return False
        owner = self.owner
        if owner is None:
            return False
        if damage <= 0:
            return False
        # Sin posiciones: todos los aliados válidos
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return False
        if getattr(target, "dead", False):
            return False
        return True

    def apply_divine_allegiance(self, target: Any, damage: int, damage_type: Any, ctx: Any) -> int:
        """Intercepta daño: el Paladín lo toma en su lugar. Retorna daño tomado."""
        owner = self.owner
        if owner is None:
            return 0
        _log_line(ctx, f"{owner.name} Divine Allegiance: toma {damage} daño por {target.name}")
        return damage

    # --- Unyielding Spirit (15) ---
    def modify_save_modifiers(self, mods: Any, attacker: Any, target: Any,
                              rango: Any, ctx: Any = None,
                              rng: Any = None, atk: Any = None) -> None:
        """Ventaja en saves vs paralizado y aturdido (Unyielding Spirit)."""
        if target is not self.owner:
            return
        if self.level < 15:
            return
        # Heurística: save vs efecto que causa paralizado/aturdido
        # ctx.spell o atk.spell o fuente del efecto
        causa_paralizado_aturdido = False
        if ctx is not None:
            fuente = getattr(ctx, "source", None)
            if fuente and hasattr(fuente, "condition"):
                cond = str(fuente.condition).lower()
                if cond in ("paralyzed", "stunned", "paralizado", "aturdido"):
                    causa_paralizado_aturdido = True
        if atk is not None and getattr(atk, "condition", None):
            cond = str(atk.condition).lower()
            if cond in ("paralyzed", "stunned"):
                causa_paralizado_aturdido = True
        if causa_paralizado_aturdido:
            mods.advantage = True

    # --- Exalted Champion (20) ---
    def can_exalted_champion(self, ctx: Any, rng: Any) -> bool:
        """¿Puede activar Exalted Champion? (nivel 20, no usado, no activo)."""
        if self.level < 20:
            return False
        if self.exalted_champion_used:
            return False
        if self.exalted_champion_active:
            return False
        return True

    def activate_exalted_champion(self, ctx: Any, rng: Any) -> bool:
        """Activa Exalted Champion: acción, 1 hora, 1/descanso largo."""
        if not self.can_exalted_champion(ctx, rng):
            return False
        self.exalted_champion_active = True
        self.exalted_champion_used = True
        ctx_round = getattr(ctx, "round", 1)
        self.exalted_champion_ends = ctx_round + 600 - 1  # 1 hora = 600 rondas
        owner = self.owner
        _log_line(ctx, f"{owner.name} activa Exalted Champion "
                       f"(hasta ronda {self.exalted_champion_ends})")
        return True

    def exalted_champion_resistances(self) -> tuple[str, ...]:
        """Resistencias a bludgeoning/piercing/slashing no mágico (Exalted Champion)."""
        if not self.exalted_champion_active:
            return ()
        return ("bludgeoning", "piercing", "slashing")

    def modify_incoming_damage(self, target: Any, amount: int,
                               damage_type: Any, source: Any,
                               ctx: Any = None) -> int | None:
        """Resistencia a daño no mágico B/P/S (Exalted Champion) + Divine Allegiance."""
        owner = self.owner
        if owner is None:
            return None

        # Divine Allegiance: interceptar daño a aliado
        if target is not owner and self.level >= 7:
            if self.can_divine_allegiance(target, amount, ctx):
                # El Paladín toma el daño en su lugar
                # Aplicar resistencias del Paladín
                taken = self.apply_divine_allegiance(target, amount, damage_type, ctx)
                # Verificar resistencias del Paladín (Exalted Champion)
                if self.exalted_champion_active:
                    dt = str(damage_type).lower()
                    if dt in ("bludgeoning", "piercing", "slashing"):
                        # Verificar si es mágico (heurística: source tiene .is_magical o .spell)
                        es_magico = False
                        if hasattr(source, "is_magical") and source.is_magical:
                            es_magico = True
                        if hasattr(source, "spell") and source.spell:
                            es_magico = True
                        if not es_magico:
                            return taken // 2
                # El daño original al objetivo se anula (retornar None = no aplicar a target)
                # El daño al Paladín se aplica por separado en el hook
                return 0  # Indica que el daño original no se aplica al target

        # Exalted Champion: resistencias del propio Paladín
        if target is owner and self.exalted_champion_active:
            dt = str(damage_type).lower()
            if dt in ("bludgeoning", "piercing", "slashing"):
                es_magico = False
                if hasattr(source, "is_magical") and source.is_magical:
                    es_magico = True
                if hasattr(source, "spell") and source.spell:
                    es_magico = True
                if not es_magico:
                    return amount // 2
        return None

    def grant_save_modifiers(self, mods: Any, attacker: Any, target: Any,
                             rango: Any, ctx: Any = None,
                             rng: Any = None, atk: Any = None) -> None:
        """Aliados 30 pies tienen ventaja en saves (Exalted Champion)."""
        if not self.exalted_champion_active:
            return
        if target is self.owner:
            return
        owner = self.owner
        if owner is None:
            return
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(target):
            return
        if getattr(target, "dead", False):
            return False
        mods.advantage = True


def _aliados_bloodied(owner: Any, ctx: Any) -> list[Any]:
    """Aliados bloodied (hp <= max_hp // 2) a ≤30 pies (cobertura 1.0)."""
    if not ctx or not hasattr(ctx, "combatants"):
        return []
    res = []
    for c in ctx.combatants:
        if getattr(c, "dead", False):
            continue
        if c is owner:
            if c.hp <= c.max_hp // 2:
                res.append(c)
            continue
        hostil = getattr(owner, "is_hostile_to", None)
        if hostil is not None and hostil(c):
            continue
        if c.hp <= c.max_hp // 2:
            res.append(c)
    return res


def apply_crown(pj: Any, level: int | None = None,
                lista: Any = None, rng: Any = None) -> CrownFeatures:
    """Aplica el Juramento de la Corona al PJ (requiere Paladín base ya aplicado).

    - Añade hechizos de juramento a ``caster.preparados`` (no cuentan contra el límite).
    - Registra ``CrownFeatures`` en ``pj.traits``.
    - Añade opciones "Champion Challenge" y "Turn the Tide" a Channel Divinity.

    Parámetros:
    - ``lista``: lista de hechizos de la clase Paladín (la pasa apply_class).
    """
    lvl = level if level is not None else getattr(pj, "level", None)
    lvl = max(MIN_LEVEL, min(MAX_LEVEL, int(lvl))) if lvl is not None else MIN_LEVEL

    if lvl < PALADIN_SUBCLASS_LEVEL:
        raise ValueError(f"Oath of the Crown requiere nivel >= {PALADIN_SUBCLASS_LEVEL}")

    # Buscar el rasgo PaladinFeatures base
    rasgo_base = _rasgo(pj)
    if rasgo_base is None:
        raise ValueError("Primero aplica la clase Paladín con apply_paladin(pj).")

    # Añadir hechizos de juramento al caster
    caster = getattr(pj, "spellcasting_pc", None)
    if caster is not None and lista is not None:
        _añadir_hechizos_dominio_genérico(pj, caster, lvl, lista, CROWN_OATH_SPELLS)

    # Crear rasgo de juramento
    trait = CrownFeatures(name="Oath of the Crown", level=lvl)
    trait.owner = pj

    # Encadenar hooks del juramento (declarativo)
    _encadenar_hooks(rasgo_base, trait, {
        "modify_attack_modifiers": "accumulate",   # Champion Challenge desventaja
        "modify_incoming_damage": "modify",        # Divine Allegiance + Exalted Champion
        "modify_save_modifiers": "accumulate",     # Unyielding Spirit + Exalted Champion aliados
        "on_turn_start": "chain",                  # Exalted Champion + Champion Challenge
        "grant_save_modifiers": "accumulate",      # Exalted Champion aliados
    })

    pj.traits = list(getattr(pj, "traits", None) or []) + [trait]
    return trait


__all__ = ["CROWN_OATH_SPELLS", "CrownFeatures", "apply_crown"]