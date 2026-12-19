"""Interpreta el JSON de los hechizos de la API (dnd5eapi.co, PHB 2024).

Formato real (verificado sobre los hechizos del PHB 2024):

.. code-block:: json

    {"name": "Ray of Frost", "index": "ray-of-frost", "level": 0,
     "casting_time": "Action", "range": "60 feet",
     "components": ["V", "S"], "duration": "Instantaneous",
     "concentration": false, "ritual": false,
     "school": {"index": "evocation", "name": "Evocation", "url": "..."},
     "damage": {"damage_type": {"index": "cold", "url": "..."},
                "damage_at_slot_level": {"0": "1d8"}},
     "description": "A frigid beam ... Make a ranged spell attack ...",
     "higher_level": null}

Diferencias con la SRD 2014 que condicionan el parser:

- ``description``/``higher_level`` son **cadenas** (no listas), ``school`` es
  un objeto y ``damage`` es **un objeto** (no una lista) con solo
  ``damage_at_slot_level`` (los cantrips usan la clave ``"0"``).
- **No** hay campos ``dc``, ``attack_type`` ni ``heal_at_slot_level``: la
  característica de la salvación («Dexterity saving throw»), el medio daño
  («half as much damage»), el daño fijo («base damage is 12d6»), la
  curación («regains ... Hit Points equal to 2d8») y las condiciones
  («have the Blinded condition») salen del **texto**.
- El escalado (upcast) también vive en el texto: «increases by 1d6 for
  each spell slot level above 1» (daño o curación) y en los cantrips
  «levels 5 (2d6), 11 (3d6), and 17 (4d6)».
- El lanzador va en ``actions`` (bloque «Spellcasting») con ``dc`` y
  ``spells[].usage`` («at will» / «per day N»): sin ``modifier``, ``level``
  ni ``slots``; el bono de ataque se deriva de la CD (CD − 8) y el nivel de
  lanzador se estima como 2 × nivel de hechizo máx − 1.

# TODO: el parser es frágil por naturaleza (texto libre): si un hechizo
se clasifica mal, hay que ajustar el regex correspondiente aquí.
"""
from __future__ import annotations

import re
import warnings
from typing import Any

from ..model.actions import ActionType
from ..model.attack import ExtraDamage
from ..rules.conditions import Condition, ConditionEffect
from ..rules.damage import DamageType, parse_damage_type
from ..rules.saves import normalize_ability
from ..rules.spells import (Spell, Spellcasting, StateEffect, dado_por_nivel,
                            duracion_en_rondas, spell_action)
from ..rules.usage import ActionUsage, UsageKind
from .area_classifier import is_area_action
from .condition_parser import CONDITION_KEYWORDS
from .escape_parser import parse_escape


# ---------------------------------------------------------------------------
# Vocabulario del PHB 2024 (expresiones literales de los textos de la API)
# ---------------------------------------------------------------------------

# «1 minute», «1 hour», «1 day» en el tiempo de lanzamiento: no se modela.
LONG_CASTING_RE = re.compile(r"\b(\d+)\s*(minute|hour|day)s?\b", re.IGNORECASE)
# «Action», «Bonus Action», «Reaction, which you take...».
CASTING_TIME_RE = re.compile(
    r"^\s*(?:\d+\s*)?(bonus action|reaction|action)\b", re.IGNORECASE)
_ACTION_TYPES = {"bonus action": ActionType.BONUS_ACTION,
                 "reaction": ActionType.REACTION,
                 "action": ActionType.ACTION}
# «Make a ranged spell attack» / «Make a melee spell attack».
SPELL_ATTACK_RE = re.compile(r"\b(ranged|melee)\s+spell attack\b",
                             re.IGNORECASE)
# «a Constitution saving throw» (primera mención del texto).
SAVE_RE = re.compile(
    r"\b(Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma)"
    r"\s+saving throw", re.IGNORECASE)
# «half as much damage» / «takes half as much damage only».
HALF_RE = re.compile(r"half as much damage", re.IGNORECASE)
# «The damage increases by 1d6 for each spell slot level above 1.»
UPCAST_DAMAGE_RE = re.compile(
    r"damage increases by (\d+d\d+) for each spell slot level above (\d+)",
    re.IGNORECASE)
# «The healing increases by 2d8 for each spell slot level above 1.»
UPCAST_HEAL_RE = re.compile(
    r"healing increases by (\d+d\d+) for each spell slot level above (\d+)",
    re.IGNORECASE)
# Cantrips: «levels 5 (2d6), 11 (3d6), and 17 (4d6)».
CANTRIP_UPGRADE_RE = re.compile(
    r"levels 5 \((\w+)\), 11 \((\w+)\), and 17 \((\w+)\)", re.IGNORECASE)
# «You create three glowing darts» / «You hurl three fiery rays».
ELEMENT_RE = re.compile(
    r"\b(two|three|four|five|six)\s+(?:\w+\s+)?(?:beams|rays|darts|bolts)\b",
    re.IGNORECASE)
# «The spell creates two beams at level 5, three beams at level 11, ...»
ELEMENT_BY_LEVEL_RE = re.compile(
    r"\b(two|three|four|five)\s+(?:\w+\s+)?(?:beams|rays|darts|bolts)"
    r"\s+at level (\d+)", re.IGNORECASE)
# «Make a separate attack roll for each beam» / «attack for each ray».
SEPARATE_ELEMENTS_RE = re.compile(
    r"separate attack roll for each|attack for each|"
    r"roll (?:a|an|the) .{0,40} for each", re.IGNORECASE)
# «have the Charmed condition» / «has the Prone and Incapacitated
# conditions» / «or fall Prone» / «be knocked prone».
CONDITION_2024_RE = re.compile(
    r"\b(?:have|has)\s+(?:the\s+)?([a-z]+(?:\s+and\s+[a-z]+)*)\s+conditions?\b"
    r"|\bor fall\s+(\w+)\b"
    r"|\bbe knocked\s+(\w+)\b", re.IGNORECASE)
# Frase con salvación: «saving throw», «On a failed save», «repeats the
# save», «fails the second save»...
_SALVACION_EN_FRASE_RE = re.compile(
    r"saving throw|failed save|fails?\b[^.]{0,40}\bsave\b|"
    r"repeats? the save|that save", re.IGNORECASE)
# «the target repeats the save» / «it makes another Wisdom saving throw».
REPEAT_SAVE_RE = re.compile(
    r"(?:repeat(?:s)?|makes? another)\s+(?:\w+\s+)?(?:saving throw|save)",
    re.IGNORECASE)
# «If the target fails the second save, the target has the Unconscious
# condition for the duration» (Sleep 2024): escalado de la repetición.
ESCALATE_RE = re.compile(
    r"fails the (?:second|repeat)[^.]*?has the (\w+) condition",
    re.IGNORECASE)
# «... until the end of your next turn»: la condición dura 1 ronda.
UNTIL_NEXT_TURN_RE = re.compile(
    r"until the end of (?:your|its|his|her|their) next turn", re.IGNORECASE)
# «regains a number of Hit Points equal to 2d8 plus your spellcasting
# ability modifier».
HEAL_RE = re.compile(
    r"regains (?:a number of )?Hit Points equal to (\d+d\d+)"
    r"(\s*plus your spellcasting ability modifier)?", re.IGNORECASE)
# «The spell's base damage is 12d6» (Delayed Blast Fireball).
BASE_DAMAGE_RE = re.compile(r"base damage is (\d+d\d+)", re.IGNORECASE)
# «A creature takes Fire damage equal to the total accumulated damage»:
# tipo de daño del hechizo sin campo estructurado (Delayed Blast Fireball).
DAMAGE_TYPE_TEXT_RE = re.compile(r"takes (\w+) damage", re.IGNORECASE)
# «taking 7d8 + 30 Necrotic damage on a failed save» (Finger of Death):
# daño con salvación sin campo estructurado en la API.
SAVE_DAMAGE_TEXT_RE = re.compile(
    r"taking (\d+d\d+)(?:\s*\+\s*(\d+))?\s+(\w+) damage", re.IGNORECASE)
# «A dart deals 1d4 + 1 Force damage to its target» (Magic Missile).
PER_ELEMENT_DAMAGE_RE = re.compile(
    r"(\d+)d(\d+)\s*\+\s*(\d+)\s+(\w+)\s+damage", re.IGNORECASE)
# «The spell creates one more dart for each spell slot level above 1.»
ONE_MORE_ELEMENT_RE = re.compile(
    r"creates one more \w+ for each spell slot level above (\d+)",
    re.IGNORECASE)
# «damage to its target» / «takes 2d8 Fire damage».
DIRECT_DAMAGE_RE = re.compile(r"damage to (?:its|the) target|"
                              r"takes? [\w\d+ ]*damage", re.IGNORECASE)
# «You gain 2d4 + 4 Temporary Hit Points»: no se modelan.
TEMP_HP_RE = re.compile(r"temporary hit points", re.IGNORECASE)

# Expresiones de dados «NdX», «NdX+3» o «NdX+MOD» (para sumar upcast).
_DADOS_RE = re.compile(r"^(\d+)d(\d+)(?:([+-])(\d+|MOD))?$", re.IGNORECASE)

_NUMEROS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}

# Hechizos de estado del SRD (vocabulario cerrado):
# nombre -> (condición, destino, necesita salvación).
# - Guidance: +1d4 a una prueba durante 1 minuto (PHB 2024: no se consume
#   al usarla).
# - Divine Favor / Hunter's Mark: el **portador** inflige daño extra con
#   sus ataques (véase CONDITION_ATTACK_DAMAGE en rules.conditions).
# - Charm Person / Faerie Fire necesitan salvación, que sale del texto.
SPELL_STATES: dict[str, tuple[str, str, bool]] = {
    "guidance": ("guided", "ally", False),
    "charm person": ("charmed", "enemy", True),
    "faerie fire": ("marked", "enemy", True),
    "enlarge/reduce": ("enlarged", "self", False),
    "divine favor": ("divine_favor", "self", False),
    "hunter's mark": ("hunters_mark", "self", False),
}

# Marcas de texto para lo que NO se modela (sin daño ni condición).
CREATE_MARKERS = ("you create", "you conjure", "appear in your hand",
                  "appear in your hands")
MOVEMENT_MARKERS = ("speed", "teleport", "dash", "levitate", "push", "pull",
                    "shove", "knock", "swim", "jump", "walk", "fly",
                    "flying", "movement", "descent")

# Gravedad de las condiciones 2024: cuando el texto enumera varias («the
# Prone and Incapacitated conditions»), se aplica la más grave.
GRAVEDAD: tuple[str, ...] = (
    "stunned", "paralyzed", "unconscious", "petrified", "incapacitated",
    "restrained", "blinded", "prone", "poisoned", "frightened", "charmed")


def _avisar(monster_name: str, nombre: str, motivo: str) -> None:
    warnings.warn(f"[hechizo] {nombre} ({monster_name or 'SRD'}): {motivo}",
                  stacklevel=2)


# ---------------------------------------------------------------------------
# Auxiliares de texto
# ---------------------------------------------------------------------------

def _frases(texto: str) -> list[str]:
    """Divide el texto en frases (exige misma frase para salvación+condición)."""
    return [f.strip() for f in re.split(r"(?<=[.!?])\s+|\n+", texto) if f.strip()]


def _condiciones_de_frase(frase: str) -> list[str]:
    """Condiciones del vocabulario 2024 presentes en la frase."""
    match = CONDITION_2024_RE.search(frase)
    if not match:
        return []
    bruto = match.group(1) or match.group(2) or match.group(3) or ""
    candidatos = [p.strip().lower()
                  for p in re.split(r"\s+and\s+", bruto) if p.strip()]
    return [c for c in candidatos if c in CONDITION_KEYWORDS]


def _condicion_con_salvacion(texto: str) -> Condition | None:
    """Condición ligada textualmente a una salvación (PHB 2024).

    Vocabulario: «or have the Charmed condition», «has the Prone and
    Incapacitated conditions» (se elige la más grave) u «or fall Prone».
    La frase debe contener también palabras de salvación para no confundir
    efectos secundarios de otras frases.
    """
    for frase in _frases(texto):
        if not _SALVACION_EN_FRASE_RE.search(frase):
            continue
        candidatos = _condiciones_de_frase(frase)
        if not candidatos:
            continue
        candidatos.sort(key=lambda c: (GRAVEDAD.index(c) if c in GRAVEDAD
                                       else len(GRAVEDAD)))
        return Condition(CONDITION_KEYWORDS[candidatos[0]])
    return None


def _slot_table(entry: dict) -> dict[str, str]:
    """Tabla {nivel: dados} del objeto ``damage`` (2024: solo slots)."""
    tabla = (entry.get("damage_at_slot_level")
             or entry.get("damage_at_character_level") or {})
    if not isinstance(tabla, dict):
        return {}
    out: dict[str, str] = {}
    for clave, valor in tabla.items():
        try:
            out[str(int(clave))] = str(valor)
        except (TypeError, ValueError):
            continue
    return out


def _tipo_de_dano(entries: list) -> str:
    for entry in entries:
        tipo = entry.get("damage_type") or {}
        if isinstance(tipo, dict):
            return str(tipo.get("index") or "")
        return str(tipo or "")
    return ""


def _tabla_cantrip(base: str, texto: str,
                   con_base: bool = True) -> dict[str, str]:
    """Tabla de escalado de cantrip por **nivel de personaje**."""
    tabla = {"1": base} if con_base else {}
    match = CANTRIP_UPGRADE_RE.search(texto)
    if match:
        tabla["5"] = str(match.group(1))
        tabla["11"] = str(match.group(2))
        tabla["17"] = str(match.group(3))
    return tabla


def _dados_hasta(tabla: dict[str, str], nivel: int) -> str:
    """Dados de la clave más alta <= nivel ('' si no hay ninguna)."""
    try:
        claves = sorted(int(k) for k in tabla)
    except (TypeError, ValueError):
        return ""
    elegido = None
    for clave in claves:
        if clave <= nivel:
            elegido = clave
    return str(tabla[str(elegido)]) if elegido is not None else ""


def _sumar_dados(base: str, incremento: str) -> str | None:
    """Suma dos expresiones de dados de igual cara (upcast).

    Devuelve None si no se puede (cara distinta o formato raro): quien
    llama no extiende la tabla y avisa.
    """
    m1 = _DADOS_RE.match(str(base).strip())
    m2 = _DADOS_RE.match(str(incremento).strip())
    if not m1 or not m2:
        return None
    n1, c1, s1, f1 = m1.groups()
    n2, c2, s2, f2 = m2.groups()
    if c1 != c2:
        return None
    if f1 is None and f2 is None:
        flat = ""
    elif f1 is None:
        flat = f"{s2}{f2}"
    elif f2 is None:
        flat = f"{s1}{f1}"
    elif s1 == s2 and f1 == f2:
        flat = f"{s1}{f1}"  # MOD+MOD (o el mismo plano)
    elif f1.isdigit() and f2.isdigit():
        total = int(f1) + (int(f2) if s2 == "+" else -int(f2))
        flat = f"{s1}{total}" if total else ""
    else:
        return None
    return f"{int(n1) + int(n2)}d{c1}{flat}"


def _extender_tabla(tabla: dict[str, str], incremento: str, desde: int,
                    monster_name: str, nombre: str) -> dict[str, str]:
    """Extiende la tabla de daño/curación con el upcast del texto."""
    out = {str(k): str(v) for k, v in tabla.items()}
    if str(desde) not in out:
        return out
    for nivel in range(desde + 1, 10):
        previo = out.get(str(nivel - 1))
        if previo is None:
            break
        nuevo = _sumar_dados(previo, incremento)
        if nuevo is None:
            _avisar(monster_name, nombre,
                    f"upcast con dados distintos ({previo} + {incremento}): "
                    "tabla sin extender")
            break
        out[str(nivel)] = nuevo
    return out


def _elementos_totales(texto: str) -> int:
    match = ELEMENT_RE.search(texto)
    if not match:
        return 1
    return _NUMEROS.get(match.group(1).lower(), 1)


def _elementos_por_nivel(texto: str, nivel: int) -> int:
    """Elementos por nivel de lanzador («two beams at level 5, ...»)."""
    tabla: dict[int, int] = {}
    for match in ELEMENT_BY_LEVEL_RE.finditer(texto):
        tabla[int(match.group(2))] = _NUMEROS.get(match.group(1).lower(), 1)
    if not tabla:
        return _elementos_totales(texto)
    elegido = 1
    for clave in sorted(tabla):
        if clave <= nivel:
            elegido = tabla[clave]
    return elegido


# ---------------------------------------------------------------------------
# Parser de un hechizo
# ---------------------------------------------------------------------------

def _crear_spell(raw: dict) -> tuple[Spell, str, str, int]:
    nombre = str(raw.get("name") or "")
    desc_str = str(raw.get("description") or "")
    higher = str(raw.get("higher_level") or "")
    texto_completo = (desc_str + " " + higher).strip()
    desc = [p.strip() for p in desc_str.split("\n") if p.strip()]
    school = raw.get("school") or ""
    if isinstance(school, dict):
        school = str(school.get("index") or "")
    nivel = int(raw.get("level") or 0)
    spell = Spell(
        name=nombre,
        index=str(raw.get("index") or ""),
        level=nivel,
        school=str(school),
        casting_time=str(raw.get("casting_time") or ""),
        range=str(raw.get("range") or ""),
        duration=str(raw.get("duration") or ""),
        concentration=bool(raw.get("concentration")),
        desc=desc,
        slot_level=nivel,
    )
    return spell, nombre, texto_completo, nivel


def _parse_estado_spell(spell: Spell, estado: tuple | None) -> bool:
    if estado is None or estado[2]:
        return False
    spell.kind = "state"
    spell.state_target = estado[1]
    spell.state = StateEffect(
        condition=Condition(estado[0]),
        duration_rounds=duracion_en_rondas(spell.duration),
        target=estado[1],
    )
    return True


def _parse_true_strike(spell: Spell, texto_completo: str,
                       nivel_lanzador: int) -> bool:
    if spell.name.lower() != "true strike":
        return False
    spell.kind = "attack"
    spell.attack_type = "melee"
    spell.damage = "1d8"
    spell.damage_type = "radiant"
    spell.damage_bonus_from_ability = True
    extra = _dados_hasta(
        _tabla_cantrip("1d6", texto_completo, con_base=False),
        nivel_lanzador)
    if extra:
        spell.extra_damage = [ExtraDamage(extra, DamageType.RADIANT)]
    return True


def _parse_life_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                               nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Life Domain que no encajan en el parseo general."""
    nombre = spell.name.lower()

    # Aid: sube PG máximos y actuales (es curación, no daño)
    if nombre == "aid":
        spell.kind = "heal"
        # Bonus de PG: 5 + 5 por nivel sobre 2
        spell.heal_table = {str(spell.slot_level): "5"}
        match = UPCAST_HEAL_RE.search(texto_completo)
        if match:
            # Higher level: +5 por nivel sobre 2
            spell.heal_table = _extender_tabla(
                spell.heal_table, match.group(1), int(match.group(2)),
                "", spell.name)
        spell.heal = dado_por_nivel(spell.heal_table, spell.slot_level)
        spell.elements = 3  # hasta 3 objetivos
        spell.area = False
        return True

    # Lesser Restoration / Greater Restoration: quita condiciones
    if nombre in ("lesser restoration", "greater restoration"):
        spell.kind = "condition"
        # La condición se determina en el action según las presentes
        spell.condition = None  # se resuelve en execute
        spell.action_type = ActionType.BONUS_ACTION if "lesser" in nombre else ActionType.ACTION
        return True

    # Mass Cure Wounds: curación multi-objetivo (no es hechizo de dominio)
    if nombre == "mass cure wounds":
        spell.kind = "heal"
        match = HEAL_RE.search(texto_completo)
        if match:
            dados = match.group(1)
            base = f"{dados}+MOD" if match.group(2) else dados
            spell.heal_table = {str(spell.slot_level): base}
            match2 = UPCAST_HEAL_RE.search(texto_completo)
            if match2:
                spell.heal_table = _extender_tabla(
                    spell.heal_table, match2.group(1), int(match2.group(2)),
                    "", spell.name)
            spell.heal = dado_por_nivel(
                spell.heal_table, spell.slot_level,
                int(getattr(sc, "heal_modifier", 0) or 0))
        spell.area = True
        spell.elements = 6  # hasta 6 objetivos
        return True

    # Death Ward: protege contra la muerte (trait en action)
    if nombre == "death ward":
        spell.kind = "fixed"
        spell.damage = "0"
        spell.action_type = ActionType.ACTION
        return True

    # Bless: +1d4 a ataques y salvaciones, hasta 3 + 1 por nivel sobre 1, concentración
    if nombre == "bless":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        # elements = número máximo de objetivos (3 base + 1 por nivel sobre 1)
        spell.elements = 3
        return True

    # Aura of Life: concentración con aura (trait en caster)
    if nombre == "aura of life":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "10 minutes"
        spell.action_type = ActionType.ACTION
        return True

    return False


def _parse_arcana_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                 nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Arcana Domain (Magic Missile, Magic Weapon)."""
    nombre = spell.name.lower()

    # Magic Missile (nivel 1): 3 dardos de fuerza, +1 por nivel sobre 1, impacto automático
    if nombre == "magic missile":
        spell.kind = "fixed"
        spell.damage_type = "force"
        # 3 dardos base, +1 por nivel sobre 1
        spell.elements = 3
        # Damage por dardo: 1d4+1
        spell.damage_table = {str(spell.slot_level): "1d4+1"}
        match = ONE_MORE_ELEMENT_RE.search(texto_completo)
        if match:
            desde = int(match.group(1))
            tabla: dict[str, str] = {}
            for slot in range(1, 10):
                dardos = 3 + max(0, slot - desde)
                tabla[str(slot)] = f"{dardos}d4+{dardos}"
            spell.damage_table = tabla
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.area = False
        return True

    # Magic Weapon (nivel 2): +1 a ataque y daño de arma no mágica, concentración
    if nombre == "magic weapon":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 hour"
        spell.action_type = ActionType.BONUS_ACTION
        # El bonus se aplica via trait en el caster/objetivo
        # Guardamos el bonus por nivel de slot en damage_table
        # PHB: +1 nivel 2, +2 nivel 3-4, +3 nivel 5+
        spell.damage_table = {
            "2": "1",
            "3": "2",
            "4": "2",
            "5": "3",
            "6": "3",
            "7": "3",
            "8": "3",
            "9": "3",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.area = False
        return True

    return False


def _parse_forge_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Forge Domain.
    
    Hechizos a implementar: Searing Smite, Heat Metal, Elemental Weapon,
    Protection from Energy. Magic Weapon y Wall of Fire ya existen.
    """
    nombre = spell.name.lower()

    # Searing Smite (nivel 1): bonus action, concentración, rider al impactar cuerpo a cuerpo
    if nombre == "searing smite":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.BONUS_ACTION
        # Damage extra en el impacto: 1d6 fire + 1d6 por nivel sobre 1
        spell.damage_table = {
            "1": "1d6",
            "2": "2d6",
            "3": "3d6",
            "4": "4d6",
            "5": "5d6",
            "6": "6d6",
            "7": "7d6",
            "8": "8d6",
            "9": "9d6",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "fire"
        spell.area = False
        return True

    # Heat Metal (nivel 2): concentración, acción para repetir daño
    if nombre == "heat metal":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        # Damage base: 2d8 + 1d8 por nivel sobre 2
        spell.damage_table = {
            "2": "2d8",
            "3": "3d8",
            "4": "4d8",
            "5": "5d8",
            "6": "6d8",
            "7": "7d8",
            "8": "8d8",
            "9": "9d8",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "fire"
        spell.area = False
        return True

    # Elemental Weapon (nivel 3): +1 ataque, +1d4 daño elemental, concentración
    if nombre == "elemental weapon":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        # Bonus de ataque: +1 (slot 3-4), +2 (slot 5-6), +3 (slot 7+)
        # Daño extra: 1d4 (slot 3-4), 2d4 (slot 5+)
        spell.damage_table = {
            "3": "1d4",
            "4": "1d4",
            "5": "2d4",
            "6": "2d4",
            "7": "2d4",
            "8": "2d4",
            "9": "2d4",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        # El tipo de daño se elige al lanzar (acid, cold, fire, lightning, thunder)
        spell.damage_type = "fire"  # default, se sobrescribe al lanzar
        spell.area = False
        return True

    # Protection from Energy (nivel 3): resistencia a un tipo de daño
    if nombre == "protection from energy":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        # No hace daño, solo da resistencia
        spell.heal = "0"
        spell.damage_type = "fire"  # default
        spell.area = False
        return True

    return False


def _parse_order_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Order Domain (Hold Person, Heroism, Slow, Compulsion, Dominate Person, Mass Healing Word)."""
    from ..core.enums import DamageType, parse_damage_type
    from ..rules.conditions import Condition, ConditionEffect
    from .spell_parser import duracion_en_rondas, REPEAT_SAVE_RE, UNTIL_NEXT_TURN_RE
    nombre = spell.name.lower()

    # Hold Person (nivel 2): concentración, paraliza humanoides, salvación SAB repetida
    if nombre == "hold person":
        spell.kind = "condition"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "wis"
        spell.dc_success = "none"
        duracion = duracion_en_rondas(spell.duration)
        repite = bool(REPEAT_SAVE_RE.search(texto_completo))
        spell.condition = ConditionEffect(
            condition=Condition.PARALYZED,
            save_ability="wis",
            dc=int(getattr(sc, "save_dc", 10) or 10),
            duration_rounds=duracion,
            repeat_save=repite,
            magical=True,
            spell_level=int(spell.level or 0),
            spell_index=getattr(spell, "index", None),
            spell_name=getattr(spell, "name", None),
        )
        spell.area = False
        return True

    # Heroism (nivel 1): concentración, inmunidad a asustado, PG temporales al inicio del turno
    if nombre == "heroism":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        # PG temporales = mod SAB del lanzador (se aplica via trait/hook)
        spell.heal = "0"  # No cura, da PG temporales
        spell.area = False
        return True

    # Slow (nivel 3): concentración, 1 min, debuff a AC, DEX saves, speed, acciones
    if nombre == "slow":
        spell.kind = "condition"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "wis"
        spell.dc_success = "none"
        duracion = duracion_en_rondas(spell.duration)
        repite = bool(REPEAT_SAVE_RE.search(texto_completo))
        spell.condition = ConditionEffect(
            condition=Condition.SLOWED,
            save_ability="wis",
            dc=int(getattr(sc, "save_dc", 10) or 10),
            duration_rounds=duracion,
            repeat_save=repite,
            magical=True,
            spell_level=int(spell.level or 0),
            spell_index=getattr(spell, "index", None),
            spell_name=getattr(spell, "name", None),
        )
        spell.area = True
        return True

    # Compulsion (nivel 4): concentración, 1 min, fuerza movimiento a criaturas
    if nombre == "compulsion":
        spell.kind = "condition"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "wis"
        spell.dc_success = "none"
        duracion = duracion_en_rondas(spell.duration)
        repite = bool(REPEAT_SAVE_RE.search(texto_completo))
        spell.condition = ConditionEffect(
            condition=Condition.COMPULSION,
            save_ability="wis",
            dc=int(getattr(sc, "save_dc", 10) or 10),
            duration_rounds=duracion,
            repeat_save=repite,
            magical=True,
            spell_level=int(spell.level or 0),
            spell_index=getattr(spell, "index", None),
            spell_name=getattr(spell, "name", None),
        )
        spell.area = True
        return True

    # Dominate Person (nivel 5): concentración, 1 min, encanta humanoides
    if nombre == "dominate person":
        spell.kind = "condition"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "wis"
        spell.dc_success = "none"
        duracion = duracion_en_rondas(spell.duration)
        repite = bool(REPEAT_SAVE_RE.search(texto_completo))
        spell.condition = ConditionEffect(
            condition=Condition.CHARMED,
            save_ability="wis",
            dc=int(getattr(sc, "save_dc", 10) or 10),
            duration_rounds=duracion,
            repeat_save=repite,
            magical=True,
            spell_level=int(spell.level or 0),
            spell_index=getattr(spell, "index", None),
            spell_name=getattr(spell, "name", None),
        )
        spell.area = False
        return True

    # Mass Healing Word (nivel 3): bonus action, cura hasta 6 criaturas 2d4+mod
    if nombre == "mass healing word":
        spell.kind = "heal"
        spell.duration = "Instantaneous"
        spell.action_type = ActionType.BONUS_ACTION
        # Curación base: 2d4 + mod SAB por nivel de slot sobre 3
        spell.heal_table = {
            "3": "2d4",
            "4": "3d4",
            "5": "4d4",
            "6": "5d4",
            "7": "6d4",
            "8": "7d4",
            "9": "8d4",
        }
        spell.heal = dado_por_nivel(spell.heal_table, spell.slot_level)
        spell.area = True
        return True

    # Zone of Truth (nivel 2): zona donde no se puede mentir - utilidad, sin efecto combate
    if nombre == "zone of truth":
        spell.ignored = "utilidad sin efecto en combate (zona de verdad)"
        return True

    # Locate Creature (nivel 4): localiza criatura - utilidad
    if nombre == "locate creature":
        spell.ignored = "utilidad sin efecto en combate (localizar criatura)"
        return True

    # Commune (nivel 5): ritual, pregunta a deidad - utilidad
    if nombre == "commune":
        spell.ignored = "ritual sin efecto en combate"
        return True

    return False


def _parse_trickery_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                   nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Trickery Domain (Mirror Image, Blink)."""
    from ..core.enums import DamageType, parse_damage_type
    from ..rules.conditions import Condition, ConditionEffect
    from .spell_parser import duracion_en_rondas
    nombre = spell.name.lower()

    # Mirror Image (nivel 2): concentración, crea duplicados, 75% miss chance en ataques
    if nombre == "mirror image":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        # El efecto se maneja en TrickeryFeatures.defensa_ante_ataque (75% miss)
        return True

    # Blink (nivel 3): concentración, 50% miss chance + etéreo
    if nombre == "blink":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        # El efecto se maneja en TrickeryFeatures.defensa_ante_ataque (50% miss + etéreo)
        return True

    return False


def _parse_war_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                              nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del War Domain.
    
    Hechizos: Shield of Faith, Spiritual Weapon, Crusader's Mantle,
    Spirit Guardians, Freedom of Movement, Stoneskin.
    Divine Favor ya está en SPELL_STATES, Magic Weapon en Arcana Domain.
    """
    from ..core.enums import DamageType, parse_damage_type
    from ..rules.conditions import Condition, ConditionEffect
    from .spell_parser import duracion_en_rondas
    nombre = spell.name.lower()

    # Shield of Faith (nivel 1): bonus action, self, 10 min, concentración, +2 CA
    if nombre == "shield of faith":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "10 minutes"
        spell.action_type = ActionType.BONUS_ACTION
        spell.heal = "0"
        spell.area = False
        # +2 CA se aplica via hook grant_attack_modifiers / grant_save_modifiers
        return True

    # Spiritual Weapon (nivel 2): bonus action, crea arma espectral, 1 min, daño de fuerza
    if nombre == "spiritual weapon":
        spell.kind = "fixed"
        spell.damage_type = "force"
        # 1d8 + mod SAB, +1d8 por nivel sobre 2
        spell.damage_table = {str(spell.slot_level): "1d8"}
        match = UPCAST_DAMAGE_RE.search(texto_completo)
        if match:
            # Higher level: +1d8 por nivel sobre 2
            spell.damage_table = _extender_tabla(
                spell.damage_table, match.group(1), int(match.group(2)),
                "", spell.name)
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.action_type = ActionType.BONUS_ACTION
        spell.duration = "1 minute"
        spell.concentration = False
        spell.area = False
        return True

    # Crusader's Mantle (nivel 3): action, self, 1 min, concentración, radiant damage on hit
    if nombre == "crusader's mantle":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        # 1d4 radiante extra a ataques de armas del caster y aliados a 30ft
        return True

    # Spirit Guardians (nivel 3): action, self, 10 min, concentración, daño a enemigos en 15ft
    if nombre == "spirit guardians":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "10 minutes"
        spell.action_type = ActionType.ACTION
        # Daño: 3d8 radiante (o necrótico si mal) + 1d8 por nivel sobre 3
        spell.damage_table = {str(spell.slot_level): "3d8"}
        match = UPCAST_DAMAGE_RE.search(texto_completo)
        if match:
            spell.damage_table = _extender_tabla(
                spell.damage_table, match.group(1), int(match.group(2)),
                "", spell.name)
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "radiant"
        spell.area = True
        # Radio 15ft (cobertura 1.0 en simulación sin posiciones)
        return True

    # Freedom of Movement (nivel 4): action, self/aliado, 1 hora, inmunidad difficult terrain/restrained
    if nombre == "freedom of movement":
        spell.kind = "state"
        spell.concentration = False
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        return True

    # Stoneskin (nivel 4): action, self, 1 hora, concentración, resistencia a B/P/S no mágico
    if nombre == "stoneskin":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        # Resistencia a contundente, perforante, cortante no mágico
        # Se aplica via grant_damage_resistance hook
        return True

    return False


def _parse_grave_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Grave Domain.
    
    Hechizos: Ray of Enfeeblement, Vampiric Touch, Blight, Death Ward, Antilife Shell.
    """
    from ..core.enums import DamageType, parse_damage_type
    from ..rules.conditions import Condition, ConditionEffect
    from .spell_parser import duracion_en_rondas
    nombre = spell.name.lower()

    # Ray of Enfeeblement (nivel 2): concentración, 1 min, daño necrótico + penalidad FUE
    if nombre == "ray of enfeeblement":
        spell.kind = "save"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "con"
        spell.dc_success = "half"
        # Daño: 2d8 necrótico + 1d8 por nivel sobre 2
        spell.damage_table = {
            "2": "2d8",
            "3": "3d8",
            "4": "4d8",
            "5": "5d8",
            "6": "6d8",
            "7": "7d8",
            "8": "8d8",
            "9": "9d8",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "necrotic"
        spell.area = False
        return True

    # Vampiric Touch (nivel 3): concentración, 1 min, daño necrótico + cura mitad
    if nombre == "vampiric touch":
        spell.kind = "attack"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.attack_type = "melee"
        # Daño: 3d6 necrótico + 1d6 por nivel sobre 3
        spell.damage_table = {
            "3": "3d6",
            "4": "4d6",
            "5": "5d6",
            "6": "6d6",
            "7": "7d6",
            "8": "8d6",
            "9": "9d6",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "necrotic"
        spell.area = False
        return True

    # Blight (nivel 4): daño necrótico, salvación CON
    if nombre == "blight":
        spell.kind = "save"
        spell.duration = "Instantaneous"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "con"
        spell.dc_success = "half"
        # Daño: 8d8 necrótico + 1d8 por nivel sobre 4
        spell.damage_table = {
            "4": "8d8",
            "5": "9d8",
            "6": "10d8",
            "7": "11d8",
            "8": "12d8",
            "9": "13d8",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "necrotic"
        spell.area = False
        return True

    # Death Ward (nivel 4): protección contra la muerte
    if nombre == "death ward":
        spell.kind = "state"
        spell.concentration = False
        spell.duration = "8 hours"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        return True

    # Antilife Shell (nivel 5): barrera contra criaturas vivas (requiere posiciones)
    if nombre == "antilife shell":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = True
        return True

    return False


def _parse_peace_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Peace Domain.
    
    Hechizos: Sanctuary, Warding Bond, Beacon of Hope, Aura of Purity.
    Heroism y Aid ya están en otros dominios (Order/Life).
    """
    from ..core.enums import DamageType, parse_damage_type
    from ..rules.conditions import Condition, ConditionEffect
    from .spell_parser import duracion_en_rondas
    nombre = spell.name.lower()

    # Sanctuary (nivel 1): bonus action, 1 min, salvación SAB para atacar al protegido
    if nombre == "sanctuary":
        spell.kind = "state"
        spell.duration = "1 minute"
        spell.action_type = ActionType.BONUS_ACTION
        spell.heal = "0"
        spell.area = False
        return True

    # Warding Bond (nivel 2): 1 hora, +1 CA/saves, resistencia, daño compartido
    if nombre == "warding bond":
        spell.kind = "state"
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        return True

    # Beacon of Hope (nivel 3): concentración, 1 min, Ventaja en salvaciones SAB/CAR,
    # curación máxima
    if nombre == "beacon of hope":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = True
        return True

    # Aura of Purity (nivel 4): concentración, 10 min, inmunidad enfermedad/veneno,
    # ventaja contra frágil/encantado/aturdido
    if nombre == "aura of purity":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "10 minutes"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = True
        return True

    return False


def _parse_twilight_domain_spells(spell: Spell, raw: dict, texto_completo: str,
                                   nivel_lanzador: int, sc: Spellcasting | None) -> bool:
    """Parseo especial para hechizos del Twilight Domain.
    
    Hechizos: Moonbeam, See Invisibility, Aura of Vitality, Aura of Life.
    Faerie Fire ya está en SPELL_STATES.
    """
    from ..core.enums import DamageType, parse_damage_type
    from ..rules.conditions import Condition, ConditionEffect
    from .spell_parser import duracion_en_rondas
    nombre = spell.name.lower()

    # Moonbeam (nivel 2): concentración, 1 min, daño radiante en área
    if nombre == "moonbeam":
        spell.kind = "save"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.dc_ability = "con"
        spell.dc_success = "half"
        # Daño: 2d10 radiante + 1d10 por nivel sobre 2
        spell.damage_table = {
            "2": "2d10",
            "3": "3d10",
            "4": "4d10",
            "5": "5d10",
            "6": "6d10",
            "7": "7d10",
            "8": "8d10",
            "9": "9d10",
        }
        spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)
        spell.damage_type = "radiant"
        spell.area = True
        return True

    # See Invisibility (nivel 2): 1 hora, ve invisibles
    if nombre == "see invisibility":
        spell.kind = "state"
        spell.duration = "1 hour"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = False
        return True

    # Aura of Vitality (nivel 3): concentración, 1 min, acción bonus cura 2d6
    if nombre == "aura of vitality":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "1 minute"
        spell.action_type = ActionType.ACTION
        spell.heal = "2d6"  # por acción bonus
        spell.area = True
        return True

    # Aura of Life (nivel 4): concentración, 10 min, PG temporales + estabilización
    if nombre == "aura of life":
        spell.kind = "state"
        spell.concentration = True
        spell.duration = "10 minutes"
        spell.action_type = ActionType.ACTION
        spell.heal = "0"
        spell.area = True
        return True

    return False


def _parse_dano(spell: Spell, raw: dict, texto_completo: str,
                monster_name: str, nombre: str, nivel_lanzador: int) -> None:
    damage = raw.get("damage")
    entries = [damage] if isinstance(damage, dict) else list(damage or [])
    entries = [entry for entry in entries if isinstance(entry, dict)]
    if entries:
        tipo = _tipo_de_dano(entries)
        if tipo:
            spell.damage_type = parse_damage_type(tipo).value
        tabla_slots = _slot_table(entries[0])
        if spell.level == 0:
            base = tabla_slots.get("0") or tabla_slots.get("1") or ""
            if base:
                spell.damage_table = _tabla_cantrip(base, texto_completo)
                spell.damage = dado_por_nivel(
                    spell.damage_table, nivel_lanzador)
        else:
            spell.damage_table = dict(tabla_slots)
            match = UPCAST_DAMAGE_RE.search(texto_completo)
            if match:
                spell.damage_table = _extender_tabla(
                    spell.damage_table, match.group(1), int(match.group(2)),
                    monster_name, nombre)
            spell.damage = dado_por_nivel(
                spell.damage_table, spell.slot_level)
        return

    match = BASE_DAMAGE_RE.search(texto_completo)
    if not match:
        return
    spell.damage_table = {str(spell.slot_level): match.group(1)}
    match_tipo = DAMAGE_TYPE_TEXT_RE.search(texto_completo)
    if match_tipo:
        spell.damage_type = parse_damage_type(match_tipo.group(1)).value
    match2 = UPCAST_DAMAGE_RE.search(texto_completo)
    if match2:
        spell.damage_table = _extender_tabla(
            spell.damage_table, match2.group(1), int(match2.group(2)),
            monster_name, nombre)
    spell.damage = dado_por_nivel(spell.damage_table, spell.slot_level)


def _parse_curacion(spell: Spell, texto_completo: str, save_ability: str,
                    spellcasting: Spellcasting | None,
                    monster_name: str, nombre: str) -> bool:
    match = HEAL_RE.search(texto_completo)
    if (not match or save_ability
            or SPELL_ATTACK_RE.search(texto_completo)):
        return False
    dados = match.group(1)
    base = f"{dados}+MOD" if match.group(2) else dados
    spell.kind = "heal"
    spell.heal_table = {str(spell.slot_level): base}
    match2 = UPCAST_HEAL_RE.search(texto_completo)
    if match2:
        spell.heal_table = _extender_tabla(
            spell.heal_table, match2.group(1), int(match2.group(2)),
            monster_name, nombre)
    spell.heal = dado_por_nivel(
        spell.heal_table, spell.slot_level,
        int(getattr(spellcasting, "heal_modifier", 0) or 0))
    return True


def _parse_ataque_spell(spell: Spell, texto_completo: str,
                        nivel_lanzador: int) -> bool:
    match = SPELL_ATTACK_RE.search(texto_completo)
    if not match:
        return False
    spell.kind = "attack"
    spell.attack_type = match.group(1).lower()
    if SEPARATE_ELEMENTS_RE.search(texto_completo):
        if ELEMENT_BY_LEVEL_RE.search(texto_completo):
            spell.elements = _elementos_por_nivel(
                texto_completo, nivel_lanzador)
        else:
            spell.elements = _elementos_totales(texto_completo)
    return True


def _parse_salvacion_dano(spell: Spell, texto_completo: str,
                          save_ability: str, half: bool,
                          monster_name: str, nombre: str) -> bool:
    if save_ability and not spell.damage:
        match = SAVE_DAMAGE_TEXT_RE.search(texto_completo)
        if match:
            base = (f"{match.group(1)}+{match.group(2)}" if match.group(2)
                    else match.group(1))
            spell.damage_table = {str(spell.slot_level): base}
            match2 = UPCAST_DAMAGE_RE.search(texto_completo)
            if match2:
                spell.damage_table = _extender_tabla(
                    spell.damage_table, match2.group(1), int(match2.group(2)),
                    monster_name, nombre)
            spell.damage = dado_por_nivel(
                spell.damage_table, spell.slot_level)
            spell.damage_type = parse_damage_type(match.group(3)).value
    if not save_ability or not spell.damage:
        return False
    spell.kind = "save"
    spell.dc_ability = save_ability
    spell.dc_success = "half" if half else "none"
    spell.area = is_area_action({"desc": texto_completo})
    return True


def _parse_condicion_spell(spell: Spell, texto_completo: str,
                           save_ability: str, estado: tuple,
                           spellcasting: Spellcasting | None) -> bool:
    if not save_ability:
        return False
    condicion = None
    if estado is not None:
        condicion = Condition(estado[0])
    if condicion is None:
        condicion = _condicion_con_salvacion(texto_completo)
    if condicion is None:
        return False
    duracion = (1 if UNTIL_NEXT_TURN_RE.search(texto_completo)
                else duracion_en_rondas(spell.duration))
    repite = bool(REPEAT_SAVE_RE.search(texto_completo))
    escala_a = None
    escala_rondas = None
    match = ESCALATE_RE.search(texto_completo)
    if match:
        try:
            escala_a = Condition(match.group(1).lower())
            escala_rondas = duracion_en_rondas(spell.duration)
        except ValueError:
            escala_a = None
    spell.kind = "condition"
    spell.dc_success = "none"
    spell.area = is_area_action({"desc": texto_completo})
    spell.condition = ConditionEffect(
        condition=condicion,
        save_ability=save_ability,
        dc=int(getattr(spellcasting, "save_dc", 10) or 10),
        duration_rounds=duracion,
        repeat_save=repite,
        escape=parse_escape(texto_completo),
        escalate_to=escala_a,
        escalate_rounds=escala_rondas,
        magical=True,
        spell_level=int(spell.level or 0),
        spell_index=getattr(spell, "index", None),
        spell_name=getattr(spell, "name", None),
    )
    return True


def _parse_dano_fijo(spell: Spell, texto_completo: str,
                     save_ability: str, monster_name: str,
                     nombre: str) -> bool:
    match = PER_ELEMENT_DAMAGE_RE.search(texto_completo)
    match2 = ONE_MORE_ELEMENT_RE.search(texto_completo)
    if (spell.kind or save_ability or not match or not match2
            or not DIRECT_DAMAGE_RE.search(texto_completo)):
        return False
    caras = int(match.group(2))
    plano = int(match.group(3))
    base = _elementos_totales(texto_completo)
    desde = int(match2.group(1))
    tabla: dict[str, str] = {}
    for slot in range(1, 10):
        dardos = base + max(0, slot - desde)
        tabla[str(slot)] = f"{dardos}d{caras}+{dardos * plano}"
    spell.kind = "fixed"
    spell.damage_type = parse_damage_type(match.group(4)).value
    spell.damage_table = tabla
    spell.damage = dado_por_nivel(tabla, spell.slot_level)
    spell.area = False
    _avisar(monster_name, nombre,
            "daño fijo modelado como el total de los elementos "
            "(se aplica a un solo objetivo)")
    return True


def _parse_ignorado(spell: Spell, texto_completo: str,
                     monster_name: str, nombre: str) -> None:
    texto_bajo = texto_completo.lower()
    if "illusion" in spell.school.lower():
        motivo = "ilusión sin estado en el rival"
    elif any(marker in texto_bajo for marker in CREATE_MARKERS):
        motivo = "crea objetos sin daño ni efecto"
    elif any(marker in texto_bajo for marker in MOVEMENT_MARKERS):
        motivo = "solo afecta al movimiento"
    else:
        motivo = "utilidad sin efecto en combate"
    spell.ignored = motivo
    _avisar(monster_name, nombre, motivo)

def parse_spell(raw: dict, monster_name: str = "",
                spellcasting: Spellcasting | None = None) -> Spell | None:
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
    _parse_dano(spell, raw, texto_completo, monster_name, nombre,
                 nivel_lanzador)

    match = SAVE_RE.search(texto_completo)
    save_ability = normalize_ability(match.group(1)) if match else ""
    half = bool(HALF_RE.search(texto_completo))

    # (7) Curación por texto («regains ... Hit Points equal to 2d8 plus
    #     your spellcasting ability modifier»). No hay salvación ni ataque.
    if _parse_curacion(spell, texto_completo, save_ability, sc,
                       monster_name, nombre):
        return spell
    if _parse_ataque_spell(spell, texto_completo, nivel_lanzador):
        return spell

    if _parse_salvacion_dano(spell, texto_completo, save_ability, half,
                             monster_name, nombre):
        return spell

    if _parse_condicion_spell(spell, texto_completo, save_ability, estado, sc):
        return spell

    if _parse_dano_fijo(spell, texto_completo, save_ability,
                        monster_name, nombre):
        return spell

    _parse_ignorado(spell, texto_completo, monster_name, nombre)
    return None


# ---------------------------------------------------------------------------
# Lanzador y carga de acciones
# ---------------------------------------------------------------------------

def parse_spellcasting(monster_json: dict) -> Spellcasting | None:
    """Datos del lanzador del monstruo (bloque «Spellcasting» del PHB 2024).

    El bloque va en ``actions`` (no en ``special_abilities``) y trae
    ``ability``, ``dc`` y ``spells`` (cada entrada con ``level`` y
    ``usage``). No hay ``modifier``, ``level`` ni ``slots``:

    - bono de ataque = CD − 8 (en 5e el bono de ataque de un hechizo es 8
      menos su CD);
    - MOD de característica = bono de ataque − competencia (si la ficha la
      trae);
    - nivel de lanzador estimado = 2 × nivel de hechizo máx − 1 (clamp
      1..20), para escalar los cantrips.
    """
    if not isinstance(monster_json, dict):
        return None
    for ability in monster_json.get("actions") or []:
        if not isinstance(ability, dict):
            continue
        if str(ability.get("name") or "").strip().lower() != "spellcasting":
            continue
        data = ability.get("spellcasting") or {}
        abilidad = data.get("ability") or {}
        if isinstance(abilidad, dict):
            index = abilidad.get("index")
        else:
            index = abilidad
        dc = int(data.get("dc") or 10)
        attack_bonus = dc - 8
        ability_mod = None
        proficiency = monster_json.get("proficiency_bonus")
        if proficiency is not None:
            try:
                ability_mod = attack_bonus - int(proficiency)
            except (TypeError, ValueError):
                ability_mod = None
        spells = [s for s in (data.get("spells") or []) if isinstance(s, dict)]
        max_level = max((int(s.get("level") or 0) for s in spells), default=0)
        level = max(1, min(20, 2 * max_level - 1)) if max_level > 0 else 1
        return Spellcasting(
            ability=str(index or "int"),
            save_dc=dc,
            attack_bonus=attack_bonus,
            level=level,
            slots={},
            spells=spells,
            ability_mod=ability_mod,
        )
    return None


def _uso_de_entrada(entrada: dict, monster_name: str,
                    spell: Spell) -> ActionUsage | None:
    """Uso por hechizo del PHB 2024 (sin pools compartidos por nivel).

    - Cantrips (nivel 0): ``None`` = usos infinitos.
    - «at will»: uso ilimitado (siempre disponible).
    - «per day N»: N usos **propios** de ese hechizo.
    """
    if spell.is_cantrip:
        return None
    uso = entrada.get("usage") or {}
    tipo = str(uso.get("type") or "").strip().lower()
    if tipo == "at will":
        return ActionUsage(UsageKind.AT_WILL)
    if tipo == "per day":
        try:
            veces = int(uso.get("times") or 0)
        except (TypeError, ValueError):
            veces = 0
        if veces > 0:
            return ActionUsage(UsageKind.PER_DAY, veces)
        _avisar(monster_name, spell.name,
                "uso «per day» sin veces: se ignora")
    return None


def build_spell_actions(monster_json: dict, monster_name: str = "",
                        get_spell: Any = None,
                        max_spell_level: int | None = None) -> list:
    """Carga los hechizos del bloque «Spellcasting» del PHB 2024.

    Cada entrada de ``spells`` trae su ``level`` (el **slot** con el que la
    lanza el monstruo, p. ej. Fireball a nivel 5) y su ``usage`` («at
    will» = ilimitado; «per day N» = N usos propios del hechizo).
    ``max_spell_level`` filtra por el nivel de la entrada (los cantrips
    siempre pasan).
    """
    if not isinstance(monster_json, dict):
        return []
    spellcasting = parse_spellcasting(monster_json)
    if spellcasting is None:
        return []
    if get_spell is None:
        from .api_client import get_spell as _get
        get_spell = _get
    acciones: list = []
    for entrada in spellcasting.spells:
        nivel = int(entrada.get("level") or 0)
        if max_spell_level is not None and nivel > max_spell_level:
            continue
        url = str(entrada.get("url") or "")
        indice = (url.rstrip("/").split("/")[-1] if url
                  else str(entrada.get("name") or "").lower().replace(" ", "-"))
        try:
            raw = get_spell(indice)
            spell = parse_spell(raw, monster_name, spellcasting)
        except Exception as exc:  # red, 404, JSON raro...
            _avisar(monster_name, str(entrada.get("name") or indice),
                    f"no se ha podido cargar ({exc})")
            continue
        if spell is None:
            continue
        # El slot de la entrada es el nivel con el que el monstruo lanza
        # el hechizo (upcast): Fireball a nivel 5 tira sus dados de 5.
        accion = spell_action(spell, spellcasting, slot_level=nivel or None)
        if accion is None:
            continue
        accion.usage = _uso_de_entrada(entrada, monster_name, spell)
        acciones.append(accion)
    return acciones


__all__ = [
    "parse_spell", "parse_spellcasting", "build_spell_actions",
    "SPELL_STATES", "LONG_CASTING_RE", "ELEMENT_RE",
]
