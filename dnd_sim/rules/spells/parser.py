"""Interpreta el JSON de los hechizos de la API (dnd5eapi.co, PHB 2024).

Este módulo es la versión del parser que vive en la capa ``rules`` para
respetar la arquitectura (rules no importa de data).

Se ha movido desde ``dnd_sim.data.spell_parser``.
"""

from __future__ import annotations

import contextlib
import re
import warnings
from typing import Any

from ...model.actions import ActionType
from ..conditions import Condition, ConditionEffect
from ..damage import DamageType, parse_damage_type
from ..saves import normalize_ability
from ..spells import (
    Spell,
    Spellcasting,
)

# ---------------------------------------------------------------------------
# Vocabulario del PHB 2024 (expresiones literales de los textos de la API)
# ---------------------------------------------------------------------------

# «1 minute», «1 hour», «1 day» en el tiempo de lanzamiento: no se modela.
LONG_CASTING_RE = re.compile(r"\b(\d+)\s*(minute|hour|day)s?\b", re.IGNORECASE)
# «Action», «Bonus Action», «Reaction, which you take...».
CASTING_TIME_RE = re.compile(r"^\s*(?:\d+\s*)?(bonus action|reaction|action)\b", re.IGNORECASE)
_ACTION_TYPES = {
    "bonus action": ActionType.BONUS_ACTION,
    "reaction": ActionType.REACTION,
    "action": ActionType.ACTION,
}
# «Make a ranged spell attack» / «Make a melee spell attack».
SPELL_ATTACK_RE = re.compile(r"\b(ranged|melee)\s+spell attack\b", re.IGNORECASE)
# «a Constitution saving throw» (primera mención del texto).
SAVE_RE = re.compile(
    r"\b(Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)"
    r"\s+saving throw",
    re.IGNORECASE,
)
# «half as much damage» / «takes half as much damage only».
HALF_RE = re.compile(r"half as much damage", re.IGNORECASE)
# «The damage increases by 1d6 for each spell slot level above 1.»
UPCAST_DAMAGE_RE = re.compile(
    r"damage increases by (\d+d\d+) for each spell slot level above (\d+)", re.IGNORECASE
)
# «The healing increases by 2d8 for each spell slot level above 1.»
UPCAST_HEAL_RE = re.compile(
    r"healing increases by (\d+d\d+) for each spell slot level above (\d+)", re.IGNORECASE
)
# Cantrips: «levels 5 (2d6), 11 (3d6), and 17 (4d6)».
CANTRIP_UPGRADE_RE = re.compile(
    r"levels 5 \((\w+)\), 11 \((\w+)\), and 17 \((\w+)\)", re.IGNORECASE
)
# «You create three glowing darts» / «You hurl three fiery rays».
ELEMENT_RE = re.compile(
    r"\b(two|three|four|five|six)\s+(?:\w+\s+)?(?:beams|rays|darts|bolts)\b", re.IGNORECASE
)
# «fire», «cold», etc. (tipos de daño 5e).
DAMAGE_TYPES_RE = re.compile(
    r"\b(acid|cold|fire|force|lightning|necrotic|piercing|poison|psychic|radiant|thunder|slashing|bludgeoning|piercing)\b",
    re.IGNORECASE,
)
# Tipos de daño normalizados para busca en texto.
DAMAGE_TYPE_ALIASES = {
    "bludgeoning": "bludgeoning",
    "piercing": "piercing",
    "slashing": "slashing",
    "blunt": "bludgeoning",
    "points": "piercing",
    "edges": "slashing",
    "acid": "acid",
    "cold": "cold",
    "fire": "fire",
    "force": "force",
    "lightning": "lightning",
    "necrotic": "necrotic",
    "poison": "poison",
    "psychic": "psychic",
    "radiant": "radiant",
    "thunder": "thunder",
}

# Daño fijo (Magic Missile: "three darts of force, each deals 1d4").
FIXED_DAMAGE_RE = re.compile(
    r"\b(\d+)\s+darts?\s+of\s+(\w+)\s*,?\s*each deals\s+(\d+d\d+)",
    re.IGNORECASE,
)
# «each dart deals 1d4 force damage»
FIXED_DAMAGE_EACH_RE = re.compile(
    r"each\s+(?:dart|ray|beam|bolt)\s+deals\s+(\d+d\d+)\s+(\w+)",
    re.IGNORECASE,
)
# «deals X force damage» / «deals X damage»
DAMAGE_RE = re.compile(
    r"deals\s+(\d+d\d+)\s+(\w+)?\s+damage",
    re.IGNORECASE,
)
# «XdY damage» genérico al final de frase.
TRAILING_DAMAGE_RE = re.compile(
    r"(\d+d\d+)\s+(\w+)?\s+damage\.?\s*$",
    re.IGNORECASE,
)
# Curación: «regains X hit points» / «regains X HP» / «heals X»
HEAL_RE = re.compile(
    r"\b(regains?|heals?)\s+(\d+d\d+|\d+)\s+(?:hit\s+points?|hp)\b",
    re.IGNORECASE,
)
# Puntos de vida temporales.
TEMP_HP_RE = re.compile(r"temporary\s+hit\s+points", re.IGNORECASE)
# «condition», «condition for N rounds»
CONDITION_RE = re.compile(
    r"\b(\w+)\s+condition\s+(?:for\s+(\d+)\s+(?:round|minute)s?)?",
    re.IGNORECASE,
)
# «saving throw» / «save» para extraer la CD.
DC_RE = re.compile(r"DC\s+(\d+)", re.IGNORECASE)
# «The damage increases by 1d6 for each spell slot level above 1.»
UPCAST_DAMAGE_RE = re.compile(
    r"damage increases by (\d+d\d+) for each spell slot level above (\d+)", re.IGNORECASE
)
# «The healing increases by 2d8 for each spell slot level above 1.»
UPCAST_HEAL_RE = re.compile(
    r"healing increases by (\d+d\d+) for each spell slot level above (\d+)", re.IGNORECASE
)
# Cantrips: «levels 5 (2d6), 11 (3d6), and 17 (4d6)».
CANTRIP_UPGRADE_RE = re.compile(
    r"levels 5 \((\w+)\), 11 \((\w+)\), and 17 \((\w+)\)", re.IGNORECASE
)
# «You create three glowing darts» / «You hurl three fiery rays».
ELEMENT_RE = re.compile(
    r"\b(two|three|four|five|six)\s+(?:\w+\s+)?(?:beams|rays|darts|bolts)\b", re.IGNORECASE
)
# «increases by 1d6 for each slot level above 1st»
UPCAST_DAMAGE_SLOT_RE = re.compile(
    r"increases by (\d+d\d+) for each spell slot level above (\d+)", re.IGNORECASE
)
# «increases by 1d6 for each spell slot level above 1st» (alt)
UPCAST_DAMAGE_SLOT_RE2 = re.compile(
    r"for each spell slot level above (\d+)(?:st|nd|rd|th)", re.IGNORECASE
)
# «target must succeed on a ... saving throw or ...»
SAVE_OR_RE = re.compile(
    r"must succeed on a\s+(\w+)\s+saving throw\s+or\s+(.+?)(?:\.|$)",
    re.IGNORECASE,
)
# «on a successful save, ... takes half»
SAVE_HALF_RE = re.compile(
    r"on a successful save[,.]?\s*(?:the target\s+)?takes?\s+half",
    re.IGNORECASE,
)
# «the target ... on a failed save»
FAILED_SAVE_RE = re.compile(
    r"on a failed save[,.]?\s*(.+?)(?:\.|$)",
    re.IGNORECASE,
)

# Hechizos de estado sin salvación (vocabulario cerrado).
SPELL_STATES = {
    "bless": Condition.BLESSED,
    "guidance": Condition.GUIDED,
    "resistance": Condition.RESISTANT,
    "bane": Condition.BANED,
    "frightened": Condition.FRIGHTENED,
    "charmed": Condition.CHARMED,
    "poisoned": Condition.POISONED,
    "invisible": Condition.INVISIBLE,
    "paralyzed": Condition.PARALYZED,
    "stunned": Condition.STUNNED,
    "unconscious": Condition.UNCONSCIOUS,
    "restrained": Condition.RESTRAINED,
    "prone": Condition.PRONE,
    "grappled": Condition.GRAPPLED,
    "incapacitated": Condition.INCAPACITATED,
    "exhaustion": Condition.EXHAUSTION,
    "blinded": Condition.BLINDED,
    "silence": Condition.SILENCED,
    "exhausted": Condition.EXHAUSTION,
    "petrified": Condition.PETRIFIED,
    "marked": Condition.MARKED,
    "radiant": Condition.RADIANT_MARKED,
}

# Condiciones que terminan al recibir daño.
CONDITIONS_ENDED_BY_DAMAGE = {
    Condition.INVISIBLE,
    Condition.CHARMED,
    Condition.FRIGHTENED,
    Condition.PRONE,
    Condition.STUNNED,
    Condition.PARALYZED,
    Condition.INCAPACITATED,
}

# Hechizos de dominio de clérigo por nombre (se procesan antes que los genéricos).
DOMAIN_SPELL_PARSERS = {}

# Palabras clave para detectar «área» vs «objetivo único».
AREA_KEYWORDS = [
    "all creatures", "each creature", "every creature", "creatures in",
    "creatures within", "in a", "radius", "cube", "cone", "line",
    "sphere", "hemisphere", "cylinder", "emanation", "allies in",
    "enemies in", "hostiles in", "hostile creatures", "creatures that",
]

SINGLE_TARGET_KEYWORDS = [
    "target", "one creature", "one target", "a creature",
    "the target", "a willing creature", "a creature you can see",
]

# ---------------------------------------------------------------------------
# Utilidades internas
# ---------------------------------------------------------------------------

_RNG_AVISO = 0

def _avisar(monster_name: str, nombre: str, motivo: str) -> None:
    """Emite un warning con el motivo por el que un hechizo se ignora."""
    global _RNG_AVISO
    _RNG_AVISO += 1
    warnings.warn(
        f"[{_RNG_AVISO}] {monster_name}: hechizo '{nombre}' ignorado ({motivo})",
        stacklevel=2,
    )


def _crear_spell(raw: dict) -> tuple[Spell, str, str, int]:
    """Crea el objeto Spell base a partir del JSON raw."""
    nombre = raw.get("name", "Unknown")
    nivel = int(raw.get("level", 0))
    casting_time = raw.get("casting_time", "")
    rango = raw.get("range", "")
    components = raw.get("components", [])
    duration = raw.get("duration", "")
    concentration = raw.get("concentration", False)
    ritual = raw.get("ritual", False)
    school = raw.get("school", {})
    school_name = school.get("name", "Unknown")
    desc = raw.get("desc", "")
    texto_completo = " ".join(desc) if isinstance(desc, list) else desc or ""
    higher_level = raw.get("higher_level", "")
    if isinstance(higher_level, list):
        higher_level = " ".join(higher_level)
    damage_raw = raw.get("damage")

    spell = Spell(
        name=nombre,
        index=raw.get("index", ""),
        level=nivel,
        casting_time=casting_time,
        range=rango,
        components=components,
        duration=duration,
        concentration=concentration,
        ritual=ritual,
        school=school_name,
        desc=texto_completo,
        higher_level=higher_level,
        damage_raw=damage_raw,
    )
    return spell, nombre, texto_completo, nivel


def _parse_life_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    """Parsea hechizos específicos del Life Domain (clérigo)."""
    # Cure Wounds, Healing Word, Prayer of Healing, etc. ya se manejan genéricamente.
    return False


def _parse_arcana_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_forge_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    """Parsea hechizos específicos del Forge Domain (clérigo)."""
    nombre = spell.name.lower()
    if nombre == "searing-smite":
        # Searing Smite: bonus action, 1r nivel, 1d6 fire + weapon, concentration
        spell.action_type = ActionType.BONUS_ACTION
        spell.kind = "attack"
        spell.requires_concentration = True
        spell.damage = "1d6"
        spell.damage_type = DamageType.FIRE
        # Extra damage scales with slot level
        spell.damage_at_slot_level = {str(i): "1d6" for i in range(1, 10)}
        return True
    if nombre == "heat-metal":
        # Heat Metal: 2r nivel, 2d8 fire, concentration
        spell.action_type = ActionType.ACTION
        spell.kind = "save"
        spell.requires_concentration = True
        spell.save_ability = "constitution"
        spell.damage = "2d8"
        spell.damage_type = DamageType.FIRE
        spell.half_on_save = True
        spell.damage_at_slot_level = {str(i): "2d8" for i in range(2, 10)}
        return True
    if nombre == "elemental-weapon":
        # Elemental Weapon: 3r nivel, +1 attack/damage, elemental type
        spell.action_type = ActionType.BONUS_ACTION
        spell.kind = "buff"
        spell.requires_concentration = True
        return True
    if nombre == "protection-from-energy":
        # Protection from Energy: 3r nivel, resistance to one type
        spell.action_type = ActionType.ACTION
        spell.kind = "buff"
        spell.requires_concentration = True
        return True
    if nombre == "magic-weapon":
        # Magic Weapon: 2r nivel, +1 attack/damage
        spell.action_type = ActionType.BONUS_ACTION
        spell.kind = "buff"
        spell.requires_concentration = True
        return True
    if nombre == "wall-of-fire":
        # Wall of Fire: 4r nivel, 5d8 fire
        spell.action_type = ActionType.ACTION
        spell.kind = "area_save"
        spell.damage = "5d8"
        spell.damage_type = DamageType.FIRE
        spell.half_on_save = True
        return True
    return False


def _parse_order_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_trickery_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_war_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_grave_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_peace_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_twilight_domain_spells(
    spell: Spell, raw: dict, texto: str, nivel_lanzador: int, sc: Any
) -> bool:
    return False


def _parse_estado_spell(spell: Spell, estado: str | None) -> bool:
    """Parsea hechizos que aplican un estado sin salvación (buffs/debuffs directos)."""
    if estado is None:
        return False
    spell.kind = "condition"
    spell.condition = ConditionEffect(condition=estado)
    return True


def _parse_true_strike(spell: Spell, texto: str, nivel_lanzador: int) -> bool:
    if "true strike" not in spell.name.lower():
        return False
    # True Strike: cantrip, attack with weapon, +radiant damage
    spell.kind = "attack"
    spell.attack_type = "spell_attack"
    spell.damage = "1d8"
    spell.damage_type = DamageType.RADIANT
    # Upcast: extra d8 at levels 5, 11, 17
    spell.damage_at_slot_level = {str(i): "1d8" for i in range(0, 10)}
    return True


def _parse_curacion(
    spell: Spell, texto: str, save_ability: str, sc: Any, monster_name: str, nombre: str
) -> bool:
    """Parsea hechizos de curación (heal)."""
    match = HEAL_RE.search(texto)
    if not match:
        return False
    spell.kind = "heal"
    spell.heal = True
    # Extraer cantidad (dados o número fijo)
    cantidad = match.group(2)
    spell.heal_dice = cantidad
    # El modificador de característica se añade en la ejecución
    return True


def _parse_ataque_spell(spell: Spell, texto: str, nivel_lanzador: int) -> bool:
    """Parsea hechizos de ataque (spell attack)."""
    if SPELL_ATTACK_RE.search(texto):
        spell.kind = "attack"
        spell.attack_type = "spell_attack"
        # Intentar extraer daño del texto
        match = DAMAGE_RE.search(texto)
        if match:
            spell.damage = match.group(1)
            dmg_type = match.group(2)
            if dmg_type:
                with contextlib.suppress(Exception):
                    spell.damage_type = parse_damage_type(dmg_type)
        elif TRAILING_DAMAGE_RE.search(texto):
            m = TRAILING_DAMAGE_RE.search(texto)
            if m:
                spell.damage = m.group(1)
        # Si no hay daño explícito, asumir d8 genérico
        if not spell.damage:
            spell.damage = "1d8"
        return True
    return False


def _parse_salvacion_dano(
    spell: Spell, texto: str, save_ability: str, half: bool, monster_name: str, nombre: str
) -> bool:
    """Parsea hechizos de daño con salvación (save for half/full)."""
    if not save_ability:
        match = SAVE_RE.search(texto)
        if match:
            save_ability = normalize_ability(match.group(1))
        else:
            return False
    if SAVE_HALF_RE.search(texto):
        half = True
    if FAILED_SAVE_RE.search(texto):
        # Hay efecto en fallo
        pass
    spell.kind = "save"
    spell.save_ability = save_ability
    spell.half_on_save = half
    # Intentar extraer daño
    match = DAMAGE_RE.search(texto)
    if match:
        spell.damage = match.group(1)
        dmg_type = match.group(2)
        if dmg_type:
            with contextlib.suppress(Exception):
                spell.damage_type = parse_damage_type(dmg_type)
    elif TRAILING_DAMAGE_RE.search(texto):
        m = TRAILING_DAMAGE_RE.search(texto)
        if m:
            spell.damage = m.group(1)
    return True


def _parse_condicion_spell(
    spell: Spell, texto: str, save_ability: str, estado: str | None, sc: Any
) -> bool:
    """Parsea hechizos que imponen una condición (con o sin salvación)."""
    if estado and _parse_estado_spell(spell, estado):
        if save_ability:
            spell.save_ability = save_ability
        return True
    return False


def _parse_dano_fijo(
    spell: Spell, texto: str, save_ability: str, monster_name: str, nombre: str
) -> bool:
    """Parsea hechizos de daño fijo (Magic Missile, etc.)."""
    # Magic Missile: darts de fuerza
    if "magic missile" in nombre.lower():
        spell.kind = "attack"
        spell.attack_type = "auto_hit"
        spell.damage = "1d4"
        spell.damage_type = DamageType.FORCE
        spell.elements = 3  # 3 darts base
        return True
    # Daño fijo explícito
    match = FIXED_DAMAGE_RE.search(texto)
    if match:
        spell.kind = "attack"
        spell.attack_type = "auto_hit"
        spell.damage = match.group(3)
        with contextlib.suppress(Exception):
            spell.damage_type = parse_damage_type(match.group(2))
        spell.elements = int(match.group(1))
        return True
    match = FIXED_DAMAGE_EACH_RE.search(texto)
    if match:
        spell.kind = "attack"
        spell.attack_type = "auto_hit"
        spell.damage = match.group(1)
        with contextlib.suppress(Exception):
            spell.damage_type = parse_damage_type(match.group(2))
        return True
    return False


def _parse_dano(
    spell: Spell, raw: dict, texto: str, monster_name: str, nombre: str, nivel_lanzador: int
) -> None:
    """Parsea el campo damage estructurado de la API."""
    damage_raw = raw.get("damage")
    if not damage_raw:
        return
    damage_type_raw = damage_raw.get("damage_type", {})
    dmg_type_str = damage_type_raw.get("index", "")
    with contextlib.suppress(Exception):
        spell.damage_type = parse_damage_type(dmg_type_str)
    damage_at_slot = damage_raw.get("damage_at_slot_level", {})
    if damage_at_slot:
        spell.damage_at_slot_level = {str(k): v for k, v in damage_at_slot.items()}
    if "damage" in damage_raw and isinstance(damage_raw["damage"], str):
        # Formato: "1d8"
        spell.damage = damage_raw["damage"]


def parse_spell(
    raw: dict, monster_name: str = "", spellcasting: Spellcasting | None = None
) -> Spell | None:
    """Interpreta la ficha de un hechizo del PHB 2024.

    Devuelve un :class:`Spell` con el efecto ya interpretado, o ``None`` si
    no se modela (ritual, 1 minuto de casteo, utilidad...). En ese caso se
    emite un aviso con el motivo.
    """
    spell, nombre, texto_completo, nivel = _crear_spell(raw)
    sc = spellcasting
    nivel_lanzador = int(getattr(sc, "level", 0) or 0) or max(1, nivel)

    # (0) Hechizos especiales de dominio (parseo por nombre, antes de ritual/casteo).
    # Estos tienen prioridad para manejar hechizos que son rituales o tienen
    # casteo largo pero sí tienen efectos de combate (ej. Commune en Order).
    if _parse_life_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_arcana_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_forge_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_order_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_trickery_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_war_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_grave_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_peace_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell
    if _parse_twilight_domain_spells(spell, raw, texto_completo, nivel_lanzador, sc):
        return spell

    # (1) Ritual: no se modela el componente ni el tiempo.
    if raw.get("ritual"):
        spell.ignored = "ritual"
        _avisar(monster_name, nombre, spell.ignored)
        return None
    # (2) Tiempo de lanzamiento largo («1 minute» o más).
    if LONG_CASTING_RE.search(spell.casting_time):
        spell.ignored = "1 minuto"
        _avisar(monster_name, nombre, spell.ignored)
        return None
    # (3) Tiempo de lanzamiento -> tipo de acción («Action», «Bonus
    #     Action», «Reaction, which you take...»).
    # Solo si no lo ha establecido ya un parser de dominio.
    if spell.action_type is None:
        match = CASTING_TIME_RE.match(spell.casting_time)
        if match:
            spell.action_type = _ACTION_TYPES[match.group(1).lower()]
        else:
            spell.action_type = ActionType.ACTION

    # (4) Hechizos de estado sin salvación (vocabulario cerrado).
    estado = SPELL_STATES.get(nombre.lower())
    if _parse_estado_spell(spell, estado):
        return spell

    # (5) True Strike: ataque real con el arma del lanzador (genérica 1d8
    #     Radiante) + daño extra Radiante según el nivel del lanzador.
    if _parse_true_strike(spell, texto_completo, nivel_lanzador):
        return spell

    # (6) Puntos de vida temporales: no se modelan.
    if TEMP_HP_RE.search(texto_completo):
        spell.ignored = "puntos de vida temporales: no se modelan."
        _avisar(monster_name, nombre, spell.ignored)
        return None

    # --- Daño estructurado (objeto `damage` con damage_at_slot_level) ---
    _parse_dano(spell, raw, texto_completo, monster_name, nombre, nivel_lanzador)

    match = SAVE_RE.search(texto_completo)
    save_ability = normalize_ability(match.group(1)) if match else ""
    half = bool(HALF_RE.search(texto_completo))

    # (7) Curación por texto («regains ... Hit Points equal to 2d8 plus
    #     your spellcasting ability modifier»). No hay salvación ni ataque.
    if _parse_curacion(spell, texto_completo, save_ability, sc, monster_name, nombre):
        return spell
    if _parse_ataque_spell(spell, texto_completo, nivel_lanzador):
        return spell

    if _parse_salvacion_dano(spell, texto_completo, save_ability, half, monster_name, nombre):
        return spell

    if _parse_condicion_spell(spell, texto_completo, save_ability, estado, sc):
        return spell

    if _parse_dano_fijo(spell, texto_completo, save_ability, monster_name, nombre):
        return True

    # Si no se clasificó, marcar como utilidad sin efecto en combate
    spell.ignored = "utilidad sin efecto en combate"
    _avisar(monster_name, nombre, spell.ignored)
    return None


# Para compatibilidad con código que importe desde data
def parse_spellcasting(monster_json: dict) -> Spellcasting | None:
    """Parsea el Spellcasting de un monstruo."""
    from ..spells.casting import Spellcasting
    sc_data = monster_json.get("spellcasting")
    if not sc_data:
        return None
    return Spellcasting(
        level=sc_data.get("level", 1),
        ability=sc_data.get("ability", "wis"),
        slots=sc_data.get("slots", {}),
        preparados=sc_data.get("preparados", {}),
        cantrips=sc_data.get("cantrips", []),
        spells=sc_data.get("spells", []),
    )