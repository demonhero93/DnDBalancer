"""Plantillas de party organizadas por clase con subclases."""

from __future__ import annotations

from typing import Any

# =============================================================================
# ATAQUES BASE POR CLASE
# =============================================================================

_BARBARIAN_ATTACKS = [("Hacha de batalla", "1d12", "str", "melee")]
_BARBARIAN_ATTACKS_2H = [("Hacha grande", "1d12", "str", "melee")]
_BARBARIAN_ATTACKS_1H = [("Hacha de mano", "1d6", "str", "melee")]
_BARBARIAN_ATTACKS_VERSATILE = [("Espada larga", "1d8", "str", "melee")]
_BARBARIAN_ATTACKS_MAUL = [("Mazo grande", "1d10", "str", "melee")]
_BARBARIAN_ATTACKS_SCIMITAR = [("Cimitarra", "1d6", "str", "melee")]
_BARBARIAN_ATTACKS_TRIDENT = [("Tridente", "1d8", "str", "melee")]
_BARBARIAN_ATTACKS_WARHAMMER = [("Hacha de guerra", "1d8", "str", "melee")]
_BARBARIAN_ATTACKS_CLAW = [("Garra", "1d8", "str", "melee")]
_BARBARIAN_ATTACKS_MACE = [("Maza", "1d6", "str", "melee")]
_BARBARIAN_ATTACKS_GREATAXE = [("Hacha grande", "1d12", "str", "melee")]
_BARBARIAN_ATTACKS_SPEAR = [("Lanza", "1d10", "str", "melee")]

_PALADIN_ATTACKS = [("Espada larga", "1d8", "str", "melee")]
_PALADIN_ATTACKS_GREATSWORD = [("Espadón", "1d10", "str", "melee")]
_PALADIN_ATTACKS_WARHAMMER = [("Hacha de guerra", "1d8", "str", "melee")]
_PALADIN_ATTACKS_LANCE = [("Lanza", "1d10", "str", "melee")]
_PALADIN_ATTACKS_HALBERD = [("Alería", "1d10", "str", "melee")]

_FIGHTER_ATTACKS = [("Espada larga", "1d8", "str", "melee")]
_FIGHTER_ATTACKS_RANGED = [("Arco largo", "1d8", "dex", "ranged")]
_FIGHTER_ATTACKS_GREATSWORD = [("Espadón", "1d10", "str", "melee")]
_FIGHTER_ATTACKS_SPEAR = [("Lanza", "1d10", "str", "melee")]
_FIGHTER_ATTACKS_GREATAXE = [("Hacha grande", "1d12", "str", "melee")]
_FIGHTER_ATTACKS_KATANA = [("Katana", "1d8", "str", "melee")]

_ROGUE_ATTACKS = [("Daga", "1d4", "dex", "melee")]
_ROGUE_ATTACKS_RANGED = [("Arco corto", "1d6", "dex", "ranged")]
_ROGUE_ATTACKS_RAPIER = [("Rapier", "1d6", "dex", "melee")]

_MONK_ATTACKS = [("Puño", "1d6", "dex", "melee")]

_CLERIC_ATTACKS = [("Maza", "1d6", "str", "melee")]

_GENERIC_ATTACKS = {
    "paladin": [("Maza", "1d6", "str", "melee")],
    "druid": [("Bastón", "1d6", "str", "melee")],
    "wizard": [("Dardo de fuego", "1d10", "int", "ranged")],
    "sorcerer": [("Dardo de fuego", "1d10", "cha", "ranged")],
    "ranger": [("Arco largo", "1d8", "dex", "ranged")],
    "bard": [("Rapier", "1d6", "dex", "melee")],
    "warlock": [("Explosión mística", "1d10", "cha", "ranged")],
}


# =============================================================================
# HABILIDADES DE CLASE (para validación en apply_class)
# =============================================================================

_BARBARIAN_SKILLS = ("athletics", "intimidation", "perception", "survival", "nature")
_FIGHTER_SKILLS = (
    "acrobatics",
    "animal-handling",
    "athletics",
    "history",
    "insight",
    "intimidation",
    "perception",
    "persuasion",
    "survival",
)
_ROGUE_SKILLS = (
    "acrobatics",
    "athletics",
    "deception",
    "insight",
    "intimidation",
    "investigation",
    "perception",
    "performance",
    "persuasion",
    "sleight-of-hand",
    "stealth",
)
_MONK_SKILLS = ("acrobatics", "athletics", "history", "insight", "religion", "stealth")
_CLERIC_SKILLS = ("history", "insight", "medicine", "persuasion", "religion")
_PALADIN_SKILLS = ("athletics", "insight", "persuasion", "religion")


# =============================================================================
# HELPERS PARA CREAR PLANTILLAS BASE
# =============================================================================


def _base_paladin(
    name: str,
    subclass: str,
    ac: int,
    hp: int,
    attacks,
    skills: tuple,
    abilities: dict,
    spell_list: str = "paladin",
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "paladin",
        "subclass_name": subclass,
        "save_proficiencies": ("wis", "cha"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
        "spell_list": spell_list,
    }


def _base_barbarian(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "barbarian",
        "subclass_name": subclass,
        "save_proficiencies": ("str", "con"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
    }


def _base_fighter(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "fighter",
        "subclass_name": subclass,
        "save_proficiencies": ("str", "con"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
    }


def _base_rogue(
    name: str,
    subclass: str,
    ac: int,
    hp: int,
    attacks,
    skills: tuple,
    abilities: dict,
    expertise: tuple = (),
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "rogue",
        "subclass_name": subclass,
        "save_proficiencies": ("dex", "int"),
        "skill_proficiencies": skills,
        "skill_expertise": expertise,
        "abilities": abilities,
        "attacks": attacks,
    }


def _base_monk(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "monk",
        "subclass_name": subclass,
        "save_proficiencies": ("str", "dex"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
    }


def _base_cleric(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "cleric",
        "subclass_name": subclass,
        "save_proficiencies": ("wis", "cha"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
    }


def _base_druid(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, **extra
) -> dict:
    d = {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "druid",
        "subclass_name": subclass,
        "save_proficiencies": ("int", "wis"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
    }
    d.update(extra)
    return d


def _base_generic(
    name: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, saves: tuple, **extra
) -> dict:
    d = {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "save_proficiencies": saves,
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
    }
    d.update(extra)
    return d


def _base_bard(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, expertise: tuple = ()
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "bard",
        "subclass_name": subclass,
        "save_proficiencies": ("dex", "cha"),
        "skill_proficiencies": skills,
        "skill_expertise": expertise,
        "abilities": abilities,
        "attacks": attacks,
        "spell_list": "bard",
    }


def _base_sorcerer(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "sorcerer",
        "subclass_name": subclass,
        "save_proficiencies": ("dex", "cha"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
        "spell_list": "sorcerer",
    }


def _base_warlock(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "warlock",
        "subclass_name": subclass,
        "save_proficiencies": ("wis", "cha"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
        "spell_list": "warlock",
    }


def _base_wizard(
    name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict
) -> dict:
    return {
        "name": name,
        "max_hp": hp,
        "ac": ac,
        "level": 5,
        "class_name": "wizard",
        "subclass_name": subclass,
        "save_proficiencies": ("int", "wis"),
        "skill_proficiencies": skills,
        "abilities": abilities,
        "attacks": attacks,
        "spell_list": "wizard",
    }


# =============================================================================
# PARTY_TEMPLATES_BY_CLASS: dict[clase] -> dict con "base" y "subclasses"
# =============================================================================

PARTY_TEMPLATES_BY_CLASS: dict[str, dict[str, Any]] = {
    "barbarian": {
        "base": _base_barbarian(
            "Bárbaro",
            "beast",
            12,
            60,
            _BARBARIAN_ATTACKS,
            ("athletics", "intimidation", "perception", "survival"),
            {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
        ),
        "subclasses": {
            "ancestral_guardian": _base_barbarian(
                "Guardián Ancestral",
                "ancestral_guardian",
                15,
                60,
                _BARBARIAN_ATTACKS,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "battlerager": _base_barbarian(
                "Battlerager",
                "battlerager",
                16,
                60,
                [("Púas de armadura", "1d6", "str", "melee")],
                ("athletics", "intimidation", "nature", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "beast": _base_barbarian(
                "Bestia",
                "beast",
                12,
                60,
                _BARBARIAN_ATTACKS,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "berserker": _base_barbarian(
                "Berserker",
                "berserker",
                14,
                60,
                _BARBARIAN_ATTACKS_GREATAXE,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "giant": _base_barbarian(
                "Gigante",
                "giant",
                14,
                65,
                _BARBARIAN_ATTACKS_MAUL,
                ("athletics", "nature", "perception", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "storm_herald_desert": _base_barbarian(
                "Heraldo Tormenta (Desierto)",
                "storm_herald_desert",
                15,
                55,
                _BARBARIAN_ATTACKS_SCIMITAR,
                ("athletics", "nature", "perception", "survival"),
                {"str": 16, "dex": 14, "con": 16, "int": 8, "wis": 12, "cha": 10},
            ),
            "storm_herald_sea": _base_barbarian(
                "Heraldo Tormenta (Mar)",
                "storm_herald_sea",
                15,
                55,
                _BARBARIAN_ATTACKS_TRIDENT,
                ("athletics", "nature", "perception", "survival"),
                {"str": 16, "dex": 14, "con": 16, "int": 8, "wis": 12, "cha": 10},
            ),
            "storm_herald_tundra": _base_barbarian(
                "Heraldo Tormenta (Tundra)",
                "storm_herald_tundra",
                15,
                55,
                _BARBARIAN_ATTACKS_WARHAMMER,
                ("athletics", "nature", "perception", "survival"),
                {"str": 16, "dex": 14, "con": 16, "int": 8, "wis": 12, "cha": 10},
            ),
            "wild_heart": _base_barbarian(
                "Corazón Salvaje",
                "wild_heart",
                15,
                60,
                _BARBARIAN_ATTACKS_CLAW,
                ("athletics", "intimidation", "nature", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "wild_magic": _base_barbarian(
                "Magia Salvaje",
                "wild_magic",
                14,
                58,
                _BARBARIAN_ATTACKS_VERSATILE,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 16, "dex": 14, "con": 16, "int": 8, "wis": 12, "cha": 12},
            ),
            "world_tree": _base_barbarian(
                "Árbol del Mundo",
                "world_tree",
                15,
                60,
                _BARBARIAN_ATTACKS_1H,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
            "zealot": _base_barbarian(
                "Zelote",
                "zealot",
                14,
                60,
                _BARBARIAN_ATTACKS_MACE,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 18, "dex": 14, "con": 16, "int": 8, "wis": 10, "cha": 12},
            ),
        },
    },
    "fighter": {
        "base": _base_fighter(
            "Guerrero",
            "battle_master",
            18,
            50,
            _FIGHTER_ATTACKS + [("Arco corto", "1d6", "dex", "ranged")],
            ("athletics", "intimidation", "perception", "survival"),
            {"str": 16, "dex": 12, "con": 14, "int": 10, "wis": 12, "cha": 8},
        ),
        "subclasses": {
            "arcane_archer": _base_fighter(
                "Arquero Arcano",
                "arcane_archer",
                17,
                50,
                _FIGHTER_ATTACKS_RANGED,
                ("acrobatics", "insight", "perception", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 14, "wis": 10, "cha": 8},
            ),
            "battle_master": _base_fighter(
                "Maestro de Batalla",
                "battle_master",
                18,
                50,
                _FIGHTER_ATTACKS + [("Arco corto", "1d6", "dex", "ranged")],
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 16, "dex": 12, "con": 14, "int": 10, "wis": 12, "cha": 8},
            ),
            "cavalier": _base_fighter(
                "Cavalier",
                "cavalier",
                18,
                55,
                _FIGHTER_ATTACKS_SPEAR,
                ("animal-handling", "athletics", "intimidation", "perception"),
                {"str": 16, "dex": 12, "con": 14, "int": 10, "wis": 12, "cha": 10},
            ),
            "champion": _base_fighter(
                "Campeón",
                "champion",
                18,
                55,
                _FIGHTER_ATTACKS_GREATSWORD,
                ("athletics", "intimidation", "perception", "survival"),
                {"str": 16, "dex": 14, "con": 14, "int": 10, "wis": 10, "cha": 8},
            ),
            "eldritch_knight": dict(
                _base_fighter(
                    "Caballero Eldritch",
                    "eldritch_knight",
                    18,
                    50,
                    _FIGHTER_ATTACKS,
                    ("athletics", "intimidation", "perception", "survival"),
                    {"str": 16, "dex": 12, "con": 14, "int": 14, "wis": 10, "cha": 8},
                ),
                spell_list="wizard",
            ),
            "psi_warrior": _base_fighter(
                "Guerrero Psiónico",
                "psi_warrior",
                17,
                50,
                _FIGHTER_ATTACKS,
                ("athletics", "insight", "perception", "survival"),
                {"str": 16, "dex": 12, "con": 14, "int": 14, "wis": 10, "cha": 8},
            ),
            "rune_knight": _base_fighter(
                "Caballero de Runas",
                "rune_knight",
                18,
                55,
                _FIGHTER_ATTACKS_GREATAXE,
                ("athletics", "history", "intimidation", "perception"),
                {"str": 16, "dex": 12, "con": 14, "int": 12, "wis": 10, "cha": 8},
            ),
            "samurai": _base_fighter(
                "Samurái",
                "samurai",
                17,
                52,
                _FIGHTER_ATTACKS_KATANA,
                ("athletics", "history", "insight", "persuasion"),
                {"str": 16, "dex": 12, "con": 14, "int": 10, "wis": 12, "cha": 12},
            ),
        },
    },
    "rogue": {
        "base": _base_rogue(
            "Pícaro",
            "thief",
            15,
            50,
            _ROGUE_ATTACKS,
            ("stealth", "sleight-of-hand", "perception", "deception"),
            {"str": 10, "dex": 16, "con": 12, "int": 14, "wis": 10, "cha": 14},
            ("stealth", "sleight-of-hand"),
        ),
        "subclasses": {
            "arcane_trickster": _base_rogue(
                "Truhán Arcano",
                "arcane_trickster",
                15,
                50,
                _ROGUE_ATTACKS,
                ("stealth", "sleight-of-hand", "perception", "deception"),
                {"str": 10, "dex": 16, "con": 12, "int": 14, "wis": 10, "cha": 14},
                ("stealth", "sleight-of-hand"),
            ),
            "assassin": _base_rogue(
                "Asesino",
                "assassin",
                15,
                50,
                _ROGUE_ATTACKS,
                ("stealth", "deception", "insight", "acrobatics"),
                {"str": 10, "dex": 16, "con": 12, "int": 14, "wis": 10, "cha": 14},
                ("stealth", "deception"),
            ),
            "inquisitive": _base_rogue(
                "Inquisitivo",
                "inquisitive",
                15,
                50,
                _ROGUE_ATTACKS,
                ("insight", "perception", "investigation", "stealth"),
                {"str": 10, "dex": 16, "con": 12, "int": 14, "wis": 12, "cha": 14},
                ("insight", "perception"),
            ),
            "mastermind": _base_rogue(
                "Cerebro",
                "mastermind",
                15,
                50,
                _ROGUE_ATTACKS,
                ("deception", "insight", "persuasion", "stealth"),
                {"str": 8, "dex": 16, "con": 12, "int": 16, "wis": 10, "cha": 14},
                ("deception", "insight"),
            ),
            "phantom": _base_rogue(
                "Fantasma",
                "phantom",
                14,
                48,
                _ROGUE_ATTACKS,
                ("stealth", "insight", "investigation", "perception"),
                {"str": 8, "dex": 16, "con": 12, "int": 14, "wis": 12, "cha": 14},
                ("stealth", "insight"),
            ),
            "scout": _base_rogue(
                "Explorador",
                "scout",
                15,
                50,
                _ROGUE_ATTACKS_RANGED,
                ("perception", "stealth", "investigation", "insight"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("perception", "stealth"),
            ),
            "soulknife": _base_rogue(
                "Cuchilla de Alma",
                "soulknife",
                15,
                50,
                _ROGUE_ATTACKS,
                ("stealth", "acrobatics", "insight", "perception"),
                {"str": 10, "dex": 16, "con": 12, "int": 16, "wis": 10, "cha": 14},
                ("stealth", "acrobatics"),
            ),
            "swashbuckler": _base_rogue(
                "Espadachín",
                "swashbuckler",
                15,
                50,
                _ROGUE_ATTACKS_RAPIER,
                ("acrobatics", "deception", "persuasion", "stealth"),
                {"str": 8, "dex": 16, "con": 12, "int": 12, "wis": 10, "cha": 16},
                ("deception", "persuasion"),
            ),
            "thief": _base_rogue(
                "Ladrón",
                "thief",
                15,
                50,
                _ROGUE_ATTACKS,
                ("stealth", "sleight-of-hand", "perception", "deception"),
                {"str": 10, "dex": 16, "con": 12, "int": 14, "wis": 10, "cha": 14},
                ("stealth", "sleight-of-hand"),
            ),
        },
    },
    "monk": {
        "base": _base_monk(
            "Monje",
            "open_hand",
            17,
            50,
            _MONK_ATTACKS,
            ("acrobatics", "stealth"),
            {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
        ),
        "subclasses": {
            "ascendant_dragon": _base_monk(
                "Dragón Ascendiente",
                "ascendant_dragon",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
            ),
            "astral_self": _base_monk(
                "Yo Astral",
                "astral_self",
                17,
                50,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 16, "cha": 8},
            ),
            "drunken_master": _base_monk(
                "Maestro Borracho",
                "drunken_master",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
            ),
            "elements": _base_monk(
                "Guerrero de los Elementos",
                "elements",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 16, "cha": 8},
            ),
            "kensei": _base_monk(
                "Kensei",
                "kensei",
                17,
                50,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 12, "wis": 14, "cha": 10},
            ),
            "long_death": _base_monk(
                "Larga Muerte",
                "long_death",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
            ),
            "mercy": _base_monk(
                "Guerrero de la Misericordia",
                "mercy",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "open_hand": _base_monk(
                "Mano Abierta",
                "open_hand",
                17,
                50,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
            ),
            "shadow": _base_monk(
                "Guerrero de las Sombras",
                "shadow",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
            ),
            "sun_soul": _base_monk(
                "Alma del Sol",
                "sun_soul",
                16,
                48,
                _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
        },
    },
    "cleric": {
        "base": _base_cleric(
            "Clérigo",
            "life",
            16,
            50,
            _CLERIC_ATTACKS,
            ("insight", "religion"),
            {"str": 14, "dex": 10, "con": 14, "int": 8, "wis": 16, "cha": 12},
        ),
        "subclasses": {
            "life": _base_cleric(
                "Dominio de la Vida",
                "life",
                16,
                50,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 14, "dex": 10, "con": 14, "int": 8, "wis": 16, "cha": 12},
            ),
            "light": _base_cleric(
                "Dominio de la Luz",
                "light",
                15,
                48,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "forge": _base_cleric(
                "Dominio de la Forja",
                "forge",
                17,
                52,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 14, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "arcana": _base_cleric(
                "Dominio Arcano",
                "arcana",
                15,
                48,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "grave": _base_cleric(
                "Dominio de la Tumba",
                "grave",
                15,
                48,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "order": _base_cleric(
                "Dominio del Orden",
                "order",
                16,
                50,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 14, "dex": 10, "con": 14, "int": 8, "wis": 16, "cha": 12},
            ),
            "peace": _base_cleric(
                "Dominio de la Paz",
                "peace",
                15,
                48,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "trickery": _base_cleric(
                "Dominio del Engaño",
                "trickery",
                15,
                48,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "twilight": _base_cleric(
                "Dominio del Crepúsculo",
                "twilight",
                15,
                48,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
            "war": _base_cleric(
                "Dominio de la Guerra",
                "war",
                16,
                50,
                _CLERIC_ATTACKS,
                ("insight", "religion"),
                {"str": 14, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 12},
            ),
        },
    },
    "paladin": {
        "base": _base_paladin(
            "Paladín",
            "devotion",
            18,
            55,
            _PALADIN_ATTACKS,
            ("athletics", "insight", "persuasion", "religion"),
            {"str": 16, "dex": 10, "con": 14, "int": 8, "wis": 12, "cha": 16},
        ),
        "subclasses": {
            "ancients": _base_paladin(
                "Juramento de los Ancestros",
                "ancients",
                17,
                53,
                _PALADIN_ATTACKS,
                ("athletics", "insight", "persuasion", "religion"),
                {"str": 16, "dex": 10, "con": 14, "int": 8, "wis": 14, "cha": 16},
            ),
            "conquest": _base_paladin(
                "Juramento de la Conquista",
                "conquest",
                18,
                55,
                _PALADIN_ATTACKS_GREATSWORD,
                ("athletics", "intimidation", "persuasion", "religion"),
                {"str": 16, "dex": 10, "con": 14, "int": 8, "wis": 12, "cha": 16},
            ),
            "crown": _base_paladin(
                "Juramento de la Corona",
                "crown",
                18,
                55,
                _PALADIN_ATTACKS_WARHAMMER,
                ("athletics", "insight", "persuasion", "religion"),
                {"str": 16, "dex": 10, "con": 14, "int": 10, "wis": 12, "cha": 16},
            ),
            "devotion": _base_paladin(
                "Juramento de Devoción",
                "devotion",
                18,
                55,
                _PALADIN_ATTACKS,
                ("athletics", "insight", "persuasion", "religion"),
                {"str": 16, "dex": 10, "con": 14, "int": 8, "wis": 12, "cha": 16},
            ),
            "glory": _base_paladin(
                "Juramento de la Gloria",
                "glory",
                17,
                53,
                _PALADIN_ATTACKS_LANCE,
                ("athletics", "insight", "persuasion", "religion"),
                {"str": 16, "dex": 12, "con": 14, "int": 8, "wis": 12, "cha": 16},
            ),
            "vengeance": _base_paladin(
                "Juramento de Venganza",
                "vengeance",
                17,
                53,
                _PALADIN_ATTACKS,
                ("athletics", "insight", "intimidation", "persuasion"),
                {"str": 16, "dex": 12, "con": 14, "int": 8, "wis": 12, "cha": 16},
            ),
            "watchers": _base_paladin(
                "Juramento de los Vigilantes",
                "watchers",
                17,
                53,
                _PALADIN_ATTACKS_HALBERD,
                ("athletics", "insight", "intimidation", "religion"),
                {"str": 16, "dex": 12, "con": 14, "int": 10, "wis": 14, "cha": 16},
            ),
            "oathbreaker": _base_paladin(
                "Rompejuramentos",
                "oathbreaker",
                17,
                53,
                _PALADIN_ATTACKS_GREATSWORD,
                ("athletics", "intimidation", "persuasion", "religion"),
                {"str": 16, "dex": 10, "con": 14, "int": 8, "wis": 12, "cha": 16},
            ),
        },
    },
    "druid": {
        "base": _base_druid(
            "Druida",
            "land",
            14,
            45,
            _GENERIC_ATTACKS["druid"],
            ("medicine", "nature"),
            {"str": 12, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 10},
        ),
        "subclasses": {
            "land_arid": _base_druid(
                "Círculo de la Tierra (Árida)",
                "land",
                14,
                45,
                _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                {"str": 12, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 10},
                land_type="arid",
            ),
            "land_polar": _base_druid(
                "Círculo de la Tierra (Polar)",
                "land",
                14,
                45,
                _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                {"str": 12, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 10},
                land_type="polar",
            ),
            "land_temperate": _base_druid(
                "Círculo de la Tierra (Templada)",
                "land",
                14,
                45,
                _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                {"str": 12, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 10},
                land_type="temperate",
            ),
            "land_tropical": _base_druid(
                "Círculo de la Tierra (Tropical)",
                "land",
                14,
                45,
                _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                {"str": 12, "dex": 12, "con": 14, "int": 10, "wis": 16, "cha": 10},
                land_type="tropical",
            ),
            "moon": _base_druid(
                "Círculo de la Luna",
                "moon",
                13,
                42,
                _GENERIC_ATTACKS["druid"],
                ("animal-handling", "nature"),
                {"str": 14, "dex": 14, "con": 14, "int": 8, "wis": 16, "cha": 8},
            ),
            "sea": _base_druid(
                "Círculo del Mar",
                "sea",
                14,
                45,
                _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                {"str": 12, "dex": 14, "con": 14, "int": 10, "wis": 16, "cha": 10},
            ),
            "stars": _base_druid(
                "Círculo de las Estrellas",
                "stars",
                13,
                42,
                _GENERIC_ATTACKS["druid"],
                ("arcana", "medicine"),
                {"str": 10, "dex": 14, "con": 14, "int": 12, "wis": 16, "cha": 10},
            ),
            "spores": _base_druid(
                "Círculo de las Esporas",
                "spores",
                15,
                48,
                _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                {"str": 12, "dex": 12, "con": 16, "int": 10, "wis": 16, "cha": 8},
            ),
        },
    },
    "ranger": {
        "base": _base_generic(
            "Explorador",
            15,
            48,
            _GENERIC_ATTACKS["ranger"],
            ("nature", "perception", "stealth", "survival"),
            {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
            ("str", "dex"),
        ),
        "subclasses": {
            "beast_master": _base_generic(
                "Maestro de Bestias",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("str", "dex"),
                beast_kind="land",
                beast_damage_type="slashing",
            ),
            "hunter": _base_generic(
                "Cazador",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("str", "dex"),
            ),
            "drakewarden": _base_generic(
                "Campeón Dracónico",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("str", "dex"),
                drake_essence="fire",
                drake_mobility="fly",
            ),
            "fey_wanderer": _base_generic(
                "Errante Feérico",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
                ("str", "dex"),
            ),
            "gloom_stalker": _base_generic(
                "Acechador de la Penumbra",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("str", "dex"),
            ),
            "hollow_warden": _base_generic(
                "Guardián del Vacío",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("str", "dex"),
            ),
            "horizon_walker": _base_generic(
                "Caminante del Horizonte",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
                ("str", "dex"),
            ),
            "monster_slayer": _base_generic(
                "Destripador de Monstruos",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 8},
                ("str", "dex"),
            ),
            "swarmkeeper": _base_generic(
                "Guardián del Enjambre",
                15,
                48,
                _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                {"str": 12, "dex": 16, "con": 14, "int": 10, "wis": 14, "cha": 12},
                ("str", "dex"),
            ),
        },
    },
    "generic": {
        "base": None,
        "subclasses": {
            "paladin": _base_generic(
                "Paladín",
                18,
                55,
                _GENERIC_ATTACKS["paladin"],
                ("athletics", "insight", "persuasion", "religion"),
                {"str": 16, "dex": 10, "con": 14, "int": 8, "wis": 12, "cha": 14},
                ("wis", "cha"),
            ),
        },
    },
    "bard": {
        "base": _base_bard(
            "Bardo",
            "lore",
            14,
            45,
            _GENERIC_ATTACKS["bard"],
            ("deception", "insight", "performance", "persuasion"),
            {"str": 8, "dex": 14, "con": 12, "int": 12, "wis": 10, "cha": 16},
            ("deception", "performance"),
        ),
        "subclasses": {
            "lore": _base_bard(
                "Colegio del Saber",
                "lore",
                14,
                45,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 14, "wis": 10, "cha": 16},
                ("deception", "performance"),
            ),
            "valor": _base_bard(
                "Colegio del Valor",
                "valor",
                15,
                48,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "persuasion"),
                {"str": 10, "dex": 14, "con": 14, "int": 12, "wis": 10, "cha": 16},
                ("deception", "performance"),
            ),
            "creation": _base_bard(
                "Colegio de la Creación",
                "creation",
                14,
                45,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 14, "wis": 12, "cha": 16},
                ("deception", "performance"),
            ),
            "dance": _base_bard(
                "Colegio de la Danza",
                "dance",
                15,
                48,
                _GENERIC_ATTACKS["bard"],
                ("acrobatics", "deception", "performance", "persuasion"),
                {"str": 8, "dex": 16, "con": 12, "int": 12, "wis": 10, "cha": 16},
                ("acrobatics", "performance"),
            ),
            "eloquence": _base_bard(
                "Colegio de la Elocuencia",
                "eloquence",
                14,
                45,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 12, "wis": 12, "cha": 18},
                ("persuasion", "deception"),
            ),
            "glamour": _base_bard(
                "Colegio del Glamour",
                "glamour",
                14,
                45,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 12, "wis": 10, "cha": 18},
                ("performance", "persuasion"),
            ),
            "spirits": _base_bard(
                "Colegio de los Espíritus",
                "spirits",
                14,
                45,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 14, "wis": 14, "cha": 16},
                ("insight", "performance"),
            ),
            "swords": _base_bard(
                "Colegio de las Espadas",
                "swords",
                15,
                48,
                [("Espada larga", "1d8", "dex", "melee")],
                ("acrobatics", "deception", "performance", "persuasion"),
                {"str": 10, "dex": 16, "con": 12, "int": 12, "wis": 10, "cha": 16},
                ("acrobatics", "performance"),
            ),
            "whispers": _base_bard(
                "Colegio de los Susurros",
                "whispers",
                14,
                45,
                _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "performance", "stealth"),
                {"str": 8, "dex": 16, "con": 12, "int": 14, "wis": 10, "cha": 16},
                ("deception", "stealth"),
            ),
        },
    },
    "sorcerer": {
        "base": _base_sorcerer(
            "Hechicero",
            "draconic",
            13,
            42,
            _GENERIC_ATTACKS["sorcerer"],
            ("arcana", "persuasion"),
            {"str": 8, "dex": 14, "con": 12, "int": 10, "wis": 12, "cha": 16},
        ),
        "subclasses": {
            "draconic": _base_sorcerer(
                "Linaje Draconico",
                "draconic",
                14,
                45,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 10, "wis": 12, "cha": 16},
            ),
            "wild_magic": _base_sorcerer(
                "Magia Salvaje",
                "wild_magic",
                13,
                42,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 10, "wis": 14, "cha": 16},
            ),
            "aberrant_mind": _base_sorcerer(
                "Mente Aberrante",
                "aberrant_mind",
                13,
                42,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 14, "wis": 12, "cha": 16},
            ),
            "clockwork_soul": _base_sorcerer(
                "Alma Relojeria",
                "clockwork_soul",
                14,
                45,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 14, "wis": 12, "cha": 16},
            ),
            "divine_soul": _base_sorcerer(
                "Alma Divina",
                "divine_soul",
                13,
                42,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 10, "wis": 14, "cha": 16},
            ),
            "shadow_magic": _base_sorcerer(
                "Magia de las Sombras",
                "shadow_magic",
                13,
                42,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 10, "wis": 12, "cha": 16},
            ),
            "storm_sorcery": _base_sorcerer(
                "Hechicería de la Tormenta",
                "storm_sorcery",
                13,
                42,
                _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 10, "wis": 14, "cha": 16},
            ),
        },
    },
    "warlock": {
        "base": _base_warlock(
            "Brujo",
            "fiend",
            13,
            42,
            _GENERIC_ATTACKS["warlock"],
            ("arcana", "deception", "intimidation", "persuasion"),
            {"str": 8, "dex": 14, "con": 12, "int": 12, "wis": 10, "cha": 16},
        ),
        "subclasses": {
            "archfey": _base_warlock(
                "Señor Feérico",
                "archfey",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 12, "wis": 10, "cha": 16},
            ),
            "fiend": _base_warlock(
                "Demonio",
                "fiend",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 12, "wis": 10, "cha": 16},
            ),
            "great_old_one": _base_warlock(
                "Gran Antiguo",
                "great_old_one",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 12, "int": 14, "wis": 12, "cha": 16},
            ),
            "hexblade": _base_warlock(
                "Hoja Malefica",
                "hexblade",
                15,
                45,
                [("Espada larga", "1d8", "cha", "melee")],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 16, "con": 14, "int": 12, "wis": 10, "cha": 16},
            ),
            "celestial": _base_warlock(
                "Celestial",
                "celestial",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 12, "wis": 12, "cha": 16},
            ),
            "fathomless": _base_warlock(
                "Insondable",
                "fathomless",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 12, "wis": 12, "cha": 16},
            ),
            "genie": _base_warlock(
                "Genio",
                "genie",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 12, "wis": 12, "cha": 16},
            ),
            "undead": _base_warlock(
                "No-Muerto",
                "undead",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 12, "wis": 12, "cha": 16},
            ),
            "undying": _base_warlock(
                "Inmortal",
                "undying",
                13,
                42,
                _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception", "intimidation", "persuasion"),
                {"str": 8, "dex": 14, "con": 14, "int": 12, "wis": 12, "cha": 16},
            ),
        },
    },
    "wizard": {
        "base": _base_wizard(
            "Mago",
            "evocation",
            13,
            38,
            _GENERIC_ATTACKS["wizard"],
            ("arcana", "history", "insight", "investigation"),
            {"str": 8, "dex": 14, "con": 12, "int": 16, "wis": 12, "cha": 10},
        ),
        "subclasses": {
            "abjuration": _base_wizard(
                "Escuela de Abjuración",
                "abjuration",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 14, "int": 16, "wis": 12, "cha": 10},
            ),
            "divination": _base_wizard(
                "Escuela de Adivinación",
                "divination",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 12, "int": 16, "wis": 14, "cha": 10},
            ),
            "enchantment": _base_wizard(
                "Escuela de Encantamiento",
                "enchantment",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 12, "int": 16, "wis": 12, "cha": 14},
            ),
            "evocation": _base_wizard(
                "Escuela de Evocación",
                "evocation",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 12, "int": 16, "wis": 12, "cha": 10},
            ),
            "illusion": _base_wizard(
                "Escuela de Ilusión",
                "illusion",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 12, "int": 16, "wis": 12, "cha": 12},
            ),
            "necromancy": _base_wizard(
                "Escuela de Nigromancia",
                "necromancy",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 14, "int": 16, "wis": 12, "cha": 10},
            ),
            "transmutation": _base_wizard(
                "Escuela de Transmutación",
                "transmutation",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 12, "int": 16, "wis": 12, "cha": 10},
            ),
            "bladesinger": _base_wizard(
                "Bladesinger",
                "bladesinger",
                14,
                40,
                [("Espada larga", "1d8", "int", "melee")],
                ("acrobatics", "arcana", "history", "insight"),
                {"str": 8, "dex": 16, "con": 12, "int": 16, "wis": 12, "cha": 10},
            ),
            "scribes": _base_wizard(
                "Orden de los Escribas",
                "scribes",
                13,
                38,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 12, "int": 18, "wis": 12, "cha": 10},
            ),
            "war": _base_wizard(
                "Magia de Guerra",
                "war",
                14,
                40,
                _GENERIC_ATTACKS["wizard"],
                ("arcana", "history", "insight", "investigation"),
                {"str": 8, "dex": 14, "con": 14, "int": 16, "wis": 14, "cha": 10},
            ),
        },
    },
}


# Lista plana para compatibilidad con --party (elige las bases de cada clase + genéricos)
PARTY_TEMPLATES = [
    PARTY_TEMPLATES_BY_CLASS["barbarian"]["base"],
    PARTY_TEMPLATES_BY_CLASS["fighter"]["base"],
    PARTY_TEMPLATES_BY_CLASS["rogue"]["base"],
    PARTY_TEMPLATES_BY_CLASS["monk"]["base"],
    PARTY_TEMPLATES_BY_CLASS["cleric"]["base"],
    PARTY_TEMPLATES_BY_CLASS["druid"]["base"],
    PARTY_TEMPLATES_BY_CLASS["ranger"]["base"],
    PARTY_TEMPLATES_BY_CLASS["paladin"]["base"],
    PARTY_TEMPLATES_BY_CLASS["bard"]["base"],
    PARTY_TEMPLATES_BY_CLASS["sorcerer"]["base"],
    PARTY_TEMPLATES_BY_CLASS["warlock"]["base"],
    PARTY_TEMPLATES_BY_CLASS["wizard"]["base"],
]

# Todas las plantillas (bases + todas las subclases) para selección aleatoria
PARTY_TEMPLATES_RANDOM = []
for class_data in PARTY_TEMPLATES_BY_CLASS.values():
    if class_data["base"]:
        PARTY_TEMPLATES_RANDOM.append(class_data["base"])
    PARTY_TEMPLATES_RANDOM.extend(class_data["subclasses"].values())


__all__ = [
    "PARTY_TEMPLATES_BY_CLASS",
    "PARTY_TEMPLATES",
    "PARTY_TEMPLATES_RANDOM",
]
