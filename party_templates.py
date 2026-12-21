"""Plantillas de party organizadas por clase con subclases."""

from __future__ import annotations

from dataclasses import dataclass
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
    "warlock": [("Dardo de fuego", "1d10", "cha", "ranged")],
    "ranger": [("Arco largo", "1d8", "dex", "ranged")],
    "bard": [("Rapier", "1d6", "dex", "melee")],
}


# =============================================================================
# HABILIDADES DE CLASE (para validación en apply_class)
# =============================================================================

_BARBARIAN_SKILLS = ("athletics", "intimidation", "perception", "survival", "nature")
_FIGHTER_SKILLS = ("acrobatics", "animal-handling", "athletics", "history", "insight", "intimidation", "perception", "persuasion", "survival")
_ROGUE_SKILLS = ("acrobatics", "athletics", "deception", "insight", "investigation", "perception", "performance", "persuasion", "sleight-of-hand", "stealth")
_MONK_SKILLS = ("acrobatics", "athletics", "history", "insight", "religion", "stealth")
_CLERIC_SKILLS = ("history", "insight", "medicine", "persuasion", "religion")
_PALADIN_SKILLS = ("athletics", "insight", "persuasion", "religion")
_DRUID_SKILLS = ("arcana", "animal-handling", "insight", "medicine", "nature", "perception", "religion")
_RANGER_SKILLS = ("animal-handling", "athletics", "insight", "investigation", "nature", "perception", "stealth")
_SORCERER_SKILLS = ("arcana", "deception", "insight", "intimidation", "persuasion", "religion")
_WARLOCK_SKILLS = ("arcana", "deception", "history", "intimidation", "investigation", "nature", "religion")
_WIZARD_SKILLS = ("arcana", "history", "insight", "investigation", "medicine", "religion")
_BARD_SKILLS = ("acrobatics", "athletics", "deception", "insight", "intimidation", "perception", "performance", "persuasion")

# Rasgos de raza y trasfondo (SRD 2024 vía dnd5eapi.co; ?lang=es no los
# traduce, se guardan en inglés). Se inyectan en cada plantilla para que
# /api/party/generate los devuelva con source "race"/"background" sin red.
_RACE_TRAITS: dict[str, tuple[str, ...]] = {
    "Goliath": ("Giant Ancestry", "Large Form", "Powerful Build"),
    "Humano": ("Resourceful", "Skillful", "Versatile"),
    "Mediano": ("Brave", "Halfling Nimbleness", "Luck", "Naturally Stealthy"),
    "Enano": ("Darkvision (120 ft.)", "Dwarven Resilience", "Dwarven Toughness", "Stonecunning"),
    "Elfo": ("Darkvision (60 ft.)", "Elven Lineage", "Fey Ancestry", "Keen Senses", "Trance"),
    "Dragonborn": ("Draconic Ancestry", "Darkvision (60 ft.)", "Draconic Flight"),
    "Tiefling": ("Darkvision (60 ft.)", "Fiendish Legacy", "Otherworldly Presence"),
    "Gnomo": ("Darkvision (60 ft.)", "Gnomish Cunning", "Gnomish Lineage"),
}

_BACKGROUND_TRAITS: dict[str, tuple[str, ...]] = {
    "Soldado": ("Savage Attacker",),
    "Criminal": ("Alert",),
    "Acólito": ("Magic Initiate",),
    "Sabio": ("Magic Initiate",),
}


# =============================================================================
# HELPERS PARA CREAR PLANTILLAS BASE
# =============================================================================

def _base_paladin(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, spell_list: str = "paladin") -> dict:
    return dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Dragonborn",
        background="Soldado",
        class_name="paladin",
        subclass_name=subclass,
        save_proficiencies=("wis", "cha"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
        spell_list=spell_list,
    )


def _base_barbarian(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict) -> dict:
    return dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Goliath",
        background="Soldado",
        class_name="barbarian",
        subclass_name=subclass,
        save_proficiencies=("str", "con"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
    )


def _base_fighter(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict) -> dict:
    return dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Humano",
        background="Soldado",
        class_name="fighter",
        subclass_name=subclass,
        save_proficiencies=("str", "con"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
    )


def _base_rogue(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, expertise: tuple = ()) -> dict:
    return dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Mediano",
        background="Criminal",
        class_name="rogue",
        subclass_name=subclass,
        save_proficiencies=("dex", "int"),
        skill_proficiencies=skills,
        skill_expertise=expertise,
        abilities=abilities,
        attacks=attacks,
    )


def _base_monk(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict) -> dict:
    return dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Humano",
        background="Acólito",
        class_name="monk",
        subclass_name=subclass,
        save_proficiencies=("str", "dex"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
    )


def _base_cleric(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict) -> dict:
    return dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Enano",
        background="Acólito",
        class_name="cleric",
        subclass_name=subclass,
        save_proficiencies=("wis", "cha"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
    )


def _base_druid(name: str, subclass: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, **extra) -> dict:
    d = dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Elfo",
        background="Sabio",
        class_name="druid",
        subclass_name=subclass,
        save_proficiencies=("int", "wis"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
    )
    d.update(extra)
    return d


def _base_ranger(name: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, subclass_name: str | None = None, **extra) -> dict:
    d = dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Humano",
        background="Sabio",
        class_name="ranger",
        subclass_name=subclass_name,
        save_proficiencies=("str", "dex"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
    )
    d.update(extra)
    return d


def _base_sorcerer(name: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, subclass_name: str | None = None, spell_list: str = "sorcerer", **extra) -> dict:
    d = dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Tiefling",
        background="Sabio",
        class_name="sorcerer",
        subclass_name=subclass_name,
        save_proficiencies=("dex", "cha"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
        spell_list=spell_list,
    )
    d.update(extra)
    return d


def _base_warlock(name: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, subclass_name: str | None = None, spell_list: str = "warlock", **extra) -> dict:
    d = dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Tiefling",
        background="Criminal",
        class_name="warlock",
        subclass_name=subclass_name,
        save_proficiencies=("wis", "cha"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
        spell_list=spell_list,
    )
    d.update(extra)
    return d


def _base_wizard(name: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, subclass_name: str | None = None, spell_list: str = "wizard", **extra) -> dict:
    d = dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Gnomo",
        background="Sabio",
        class_name="wizard",
        subclass_name=subclass_name,
        save_proficiencies=("int", "wis"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
        spell_list=spell_list,
    )
    d.update(extra)
    return d


def _base_bard(name: str, ac: int, hp: int, attacks, skills: tuple, abilities: dict, subclass_name: str | None = None, spell_list: str = "bard", **extra) -> dict:
    d = dict(
        name=name,
        max_hp=hp,
        ac=ac,
        level=5,
        race="Elfo",
        background="Acólito",
        class_name="bard",
        subclass_name=subclass_name,
        save_proficiencies=("dex", "cha"),
        skill_proficiencies=skills,
        abilities=abilities,
        attacks=attacks,
        spell_list=spell_list,
    )
    d.update(extra)
    return d


# =============================================================================
# PARTY_TEMPLATES_BY_CLASS: dict[clase] -> dict con "base" y "subclasses"
# =============================================================================

PARTY_TEMPLATES_BY_CLASS: dict[str, dict[str, Any]] = {
    "barbarian": {
        "base": _base_barbarian(
            "Bárbaro", "beast", 12, 60, _BARBARIAN_ATTACKS,
            ("athletics", "intimidation", "perception", "survival"),
            dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
        ),
        "subclasses": {
            "ancestral_guardian": _base_barbarian(
                "Guardián Ancestral", "ancestral_guardian", 15, 60, _BARBARIAN_ATTACKS,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "battlerager": _base_barbarian(
                "Battlerager", "battlerager", 16, 60, [("Púas de armadura", "1d6", "str", "melee")],
                ("athletics", "intimidation", "nature", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "beast": _base_barbarian(
                "Bestia", "beast", 12, 60, _BARBARIAN_ATTACKS,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "berserker": _base_barbarian(
                "Berserker", "berserker", 14, 60, _BARBARIAN_ATTACKS_GREATAXE,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "giant": _base_barbarian(
                "Gigante", "giant", 14, 65, _BARBARIAN_ATTACKS_MAUL,
                ("athletics", "nature", "perception", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "storm_herald_desert": _base_barbarian(
                "Heraldo Tormenta (Desierto)", "storm_herald_desert", 15, 55, _BARBARIAN_ATTACKS_SCIMITAR,
                ("athletics", "nature", "perception", "survival"),
                dict(str=16, dex=14, con=16, int=8, wis=12, cha=10),
            ),
            "storm_herald_sea": _base_barbarian(
                "Heraldo Tormenta (Mar)", "storm_herald_sea", 15, 55, _BARBARIAN_ATTACKS_TRIDENT,
                ("athletics", "nature", "perception", "survival"),
                dict(str=16, dex=14, con=16, int=8, wis=12, cha=10),
            ),
            "storm_herald_tundra": _base_barbarian(
                "Heraldo Tormenta (Tundra)", "storm_herald_tundra", 15, 55, _BARBARIAN_ATTACKS_WARHAMMER,
                ("athletics", "nature", "perception", "survival"),
                dict(str=16, dex=14, con=16, int=8, wis=12, cha=10),
            ),
            "wild_heart": _base_barbarian(
                "Corazón Salvaje", "wild_heart", 15, 60, _BARBARIAN_ATTACKS_CLAW,
                ("athletics", "intimidation", "nature", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "wild_magic": _base_barbarian(
                "Magia Salvaje", "wild_magic", 14, 58, _BARBARIAN_ATTACKS_VERSATILE,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=16, dex=14, con=16, int=8, wis=12, cha=12),
            ),
            "world_tree": _base_barbarian(
                "Árbol del Mundo", "world_tree", 15, 60, _BARBARIAN_ATTACKS_1H,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
            "zealot": _base_barbarian(
                "Zelote", "zealot", 14, 60, _BARBARIAN_ATTACKS_MACE,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=18, dex=14, con=16, int=8, wis=10, cha=12),
            ),
        },
    },
    "fighter": {
        "base": _base_fighter(
            "Guerrero", "battle_master", 18, 50, _FIGHTER_ATTACKS + [("Arco corto", "1d6", "dex", "ranged")],
            ("athletics", "intimidation", "perception", "survival"),
            dict(str=16, dex=12, con=14, int=10, wis=12, cha=8),
        ),
        "subclasses": {
            "arcane_archer": _base_fighter(
                "Arquero Arcano", "arcane_archer", 17, 50, _FIGHTER_ATTACKS_RANGED,
                ("acrobatics", "insight", "perception", "survival"),
                dict(str=12, dex=16, con=14, int=14, wis=10, cha=8),
            ),
            "battle_master": _base_fighter(
                "Maestro de Batalla", "battle_master", 18, 50, _FIGHTER_ATTACKS + [("Arco corto", "1d6", "dex", "ranged")],
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=16, dex=12, con=14, int=10, wis=12, cha=8),
            ),
            "cavalier": _base_fighter(
                "Cavalier", "cavalier", 18, 55, _FIGHTER_ATTACKS_SPEAR,
                ("animal-handling", "athletics", "intimidation", "perception"),
                dict(str=16, dex=12, con=14, int=10, wis=12, cha=10),
            ),
            "champion": _base_fighter(
                "Campeón", "champion", 18, 55, _FIGHTER_ATTACKS_GREATSWORD,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=16, dex=14, con=14, int=10, wis=10, cha=8),
            ),
            "eldritch_knight": dict(_base_fighter(
                "Caballero Eldritch", "eldritch_knight", 18, 50, _FIGHTER_ATTACKS,
                ("athletics", "intimidation", "perception", "survival"),
                dict(str=16, dex=12, con=14, int=14, wis=10, cha=8),
            ), spell_list="wizard"),
            "psi_warrior": _base_fighter(
                "Guerrero Psiónico", "psi_warrior", 17, 50, _FIGHTER_ATTACKS,
                ("athletics", "insight", "perception", "survival"),
                dict(str=16, dex=12, con=14, int=14, wis=10, cha=8),
            ),
            "rune_knight": _base_fighter(
                "Caballero de Runas", "rune_knight", 18, 55, _FIGHTER_ATTACKS_GREATAXE,
                ("athletics", "history", "intimidation", "perception"),
                dict(str=16, dex=12, con=14, int=12, wis=10, cha=8),
            ),
            "samurai": _base_fighter(
                "Samurái", "samurai", 17, 52, _FIGHTER_ATTACKS_KATANA,
                ("athletics", "history", "insight", "persuasion"),
                dict(str=16, dex=12, con=14, int=10, wis=12, cha=12),
            ),
        },
    },
    "rogue": {
        "base": _base_rogue(
            "Pícaro", "thief", 15, 50, _ROGUE_ATTACKS,
            ("stealth", "sleight-of-hand", "perception", "deception"),
            dict(str=10, dex=16, con=12, int=14, wis=10, cha=14),
            ("stealth", "sleight-of-hand"),
        ),
        "subclasses": {
            "arcane_trickster": _base_rogue(
                "Truhán Arcano", "arcane_trickster", 15, 50, _ROGUE_ATTACKS,
                ("stealth", "sleight-of-hand", "perception", "deception"),
                dict(str=10, dex=16, con=12, int=14, wis=10, cha=14),
                ("stealth", "sleight-of-hand"),
            ),
            "assassin": _base_rogue(
                "Asesino", "assassin", 15, 50, _ROGUE_ATTACKS,
                ("stealth", "deception", "insight", "acrobatics"),
                dict(str=10, dex=16, con=12, int=14, wis=10, cha=14),
                ("stealth", "deception"),
            ),
            "inquisitive": _base_rogue(
                "Inquisitivo", "inquisitive", 15, 50, _ROGUE_ATTACKS,
                ("insight", "perception", "investigation", "stealth"),
                dict(str=10, dex=16, con=12, int=14, wis=12, cha=14),
                ("insight", "perception"),
            ),
            "mastermind": _base_rogue(
                "Cerebro", "mastermind", 15, 50, _ROGUE_ATTACKS,
                ("deception", "insight", "persuasion", "stealth"),
                dict(str=8, dex=16, con=12, int=16, wis=10, cha=14),
                ("deception", "insight"),
            ),
            "phantom": _base_rogue(
                "Fantasma", "phantom", 14, 48, _ROGUE_ATTACKS,
                ("stealth", "insight", "investigation", "perception"),
                dict(str=8, dex=16, con=12, int=14, wis=12, cha=14),
                ("stealth", "insight"),
            ),
            "scout": _base_rogue(
                "Explorador", "scout", 15, 50, _ROGUE_ATTACKS_RANGED,
                ("perception", "stealth", "investigation", "insight"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                ("perception", "stealth"),
            ),
            "soulknife": _base_rogue(
                "Cuchilla de Alma", "soulknife", 15, 50, _ROGUE_ATTACKS,
                ("stealth", "acrobatics", "insight", "perception"),
                dict(str=10, dex=16, con=12, int=16, wis=10, cha=14),
                ("stealth", "acrobatics"),
            ),
            "swashbuckler": _base_rogue(
                "Espadachín", "swashbuckler", 15, 50, _ROGUE_ATTACKS_RAPIER,
                ("acrobatics", "deception", "persuasion", "stealth"),
                dict(str=8, dex=16, con=12, int=12, wis=10, cha=16),
                ("deception", "persuasion"),
            ),
            "thief": _base_rogue(
                "Ladrón", "thief", 15, 50, _ROGUE_ATTACKS,
                ("stealth", "sleight-of-hand", "perception", "deception"),
                dict(str=10, dex=16, con=12, int=14, wis=10, cha=14),
                ("stealth", "sleight-of-hand"),
            ),
        },
    },
    "monk": {
        "base": _base_monk(
            "Monje", "open_hand", 17, 50, _MONK_ATTACKS,
            ("acrobatics", "stealth"),
            dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
        ),
        "subclasses": {
            "ascendant_dragon": _base_monk(
                "Dragón Ascendiente", "ascendant_dragon", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=12),
            ),
            "astral_self": _base_monk(
                "Yo Astral", "astral_self", 17, 50, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=16, cha=8),
            ),
            "drunken_master": _base_monk(
                "Maestro Borracho", "drunken_master", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=12),
            ),
            "elements": _base_monk(
                "Guerrero de los Elementos", "elements", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=16, cha=8),
            ),
            "long_death": _base_monk(
                "Larga Muerte", "long_death", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=12),
            ),
            "mercy": _base_monk(
                "Guerrero de la Misericordia", "mercy", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=16, cha=12),
            ),
            "open_hand": _base_monk(
                "Mano Abierta", "open_hand", 17, 50, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
            ),
            "shadow": _base_monk(
                "Guerrero de las Sombras", "shadow", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=12),
            ),
            "sun_soul": _base_monk(
                "Alma del Sol", "sun_soul", 16, 48, _MONK_ATTACKS,
                ("acrobatics", "stealth"),
                dict(str=12, dex=16, con=14, int=10, wis=16, cha=12),
            ),
        },
    },
    "cleric": {
        "base": _base_cleric(
            "Clérigo", "life", 16, 50, _CLERIC_ATTACKS,
            ("insight", "religion"),
            dict(str=14, dex=10, con=14, int=8, wis=16, cha=12),
        ),
        "subclasses": {
            "life": _base_cleric(
                "Dominio de la Vida", "life", 16, 50, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=14, dex=10, con=14, int=8, wis=16, cha=12),
            ),
            "light": _base_cleric(
                "Dominio de la Luz", "light", 15, 48, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=12, dex=14, con=14, int=10, wis=16, cha=12),
            ),
            "forge": _base_cleric(
                "Dominio de la Forja", "forge", 17, 52, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=14, dex=12, con=14, int=10, wis=16, cha=12),
            ),
            "grave": _base_cleric(
                "Dominio de la Tumba", "grave", 15, 48, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=12, dex=14, con=14, int=10, wis=16, cha=12),
            ),
            "order": _base_cleric(
                "Dominio del Orden", "order", 16, 50, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=14, dex=10, con=14, int=8, wis=16, cha=12),
            ),
            "peace": _base_cleric(
                "Dominio de la Paz", "peace", 15, 48, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=12, dex=14, con=14, int=10, wis=16, cha=12),
            ),
            "trickery": _base_cleric(
                "Dominio del Engaño", "trickery", 15, 48, _CLERIC_ATTACKS,
                ("insight", "religion"),
                dict(str=12, dex=14, con=14, int=10, wis=16, cha=12),
            ),
        },
    },
    "paladin": {
        "base": _base_paladin(
            "Paladín", "devotion", 18, 55, _PALADIN_ATTACKS,
            ("athletics", "insight", "persuasion", "religion"),
            dict(str=16, dex=10, con=14, int=8, wis=12, cha=16),
        ),
        "subclasses": {
            "ancients": _base_paladin(
                "Juramento de los Ancestros", "ancients", 17, 53, _PALADIN_ATTACKS,
                ("athletics", "insight", "persuasion", "religion"),
                dict(str=16, dex=10, con=14, int=8, wis=14, cha=16),
            ),
            "conquest": _base_paladin(
                "Juramento de la Conquista", "conquest", 18, 55, _PALADIN_ATTACKS_GREATSWORD,
                ("athletics", "intimidation", "persuasion", "religion"),
                dict(str=16, dex=10, con=14, int=8, wis=12, cha=16),
            ),
            "crown": _base_paladin(
                "Juramento de la Corona", "crown", 18, 55, _PALADIN_ATTACKS_WARHAMMER,
                ("athletics", "insight", "persuasion", "religion"),
                dict(str=16, dex=10, con=14, int=10, wis=12, cha=16),
            ),
            "devotion": _base_paladin(
                "Juramento de Devoción", "devotion", 18, 55, _PALADIN_ATTACKS,
                ("athletics", "insight", "persuasion", "religion"),
                dict(str=16, dex=10, con=14, int=8, wis=12, cha=16),
            ),
            "glory": _base_paladin(
                "Juramento de la Gloria", "glory", 17, 53, _PALADIN_ATTACKS_LANCE,
                ("athletics", "insight", "persuasion", "religion"),
                dict(str=16, dex=12, con=14, int=8, wis=12, cha=16),
            ),
            "vengeance": _base_paladin(
                "Juramento de Venganza", "vengeance", 17, 53, _PALADIN_ATTACKS,
                ("athletics", "insight", "intimidation", "persuasion"),
                dict(str=16, dex=12, con=14, int=8, wis=12, cha=16),
            ),
            "watchers": _base_paladin(
                "Juramento de los Vigilantes", "watchers", 17, 53, _PALADIN_ATTACKS_HALBERD,
                ("athletics", "insight", "intimidation", "religion"),
                dict(str=16, dex=12, con=14, int=10, wis=14, cha=16),
            ),
        },
    },
    "druid": {
        "base": _base_druid(
            "Druida", "land", 14, 45, _GENERIC_ATTACKS["druid"],
            ("medicine", "nature"),
            dict(str=12, dex=12, con=14, int=10, wis=16, cha=10),
        ),
        "subclasses": {
            "land_arid": _base_druid(
                "Círculo de la Tierra (Árida)", "land", 14, 45, _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                dict(str=12, dex=12, con=14, int=10, wis=16, cha=10),
                land_type="arid",
            ),
            "land_polar": _base_druid(
                "Círculo de la Tierra (Polar)", "land", 14, 45, _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                dict(str=12, dex=12, con=14, int=10, wis=16, cha=10),
                land_type="polar",
            ),
            "land_temperate": _base_druid(
                "Círculo de la Tierra (Templada)", "land", 14, 45, _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                dict(str=12, dex=12, con=14, int=10, wis=16, cha=10),
                land_type="temperate",
            ),
            "land_tropical": _base_druid(
                "Círculo de la Tierra (Tropical)", "land", 14, 45, _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                dict(str=12, dex=12, con=14, int=10, wis=16, cha=10),
                land_type="tropical",
            ),
            "moon": _base_druid(
                "Círculo de la Luna", "moon", 13, 42, _GENERIC_ATTACKS["druid"],
                ("animal-handling", "nature"),
                dict(str=14, dex=14, con=14, int=8, wis=16, cha=8),
            ),
            "sea": _base_druid(
                "Círculo del Mar", "sea", 14, 45, _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                dict(str=12, dex=14, con=14, int=10, wis=16, cha=10),
            ),
            "stars": _base_druid(
                "Círculo de las Estrellas", "stars", 13, 42, _GENERIC_ATTACKS["druid"],
                ("arcana", "medicine"),
                dict(str=10, dex=14, con=14, int=12, wis=16, cha=10),
            ),
            "spores": _base_druid(
                "Círculo de las Esporas", "spores", 15, 48, _GENERIC_ATTACKS["druid"],
                ("medicine", "nature"),
                dict(str=12, dex=12, con=16, int=10, wis=16, cha=8),
            ),
        },
    },
    "ranger": {
        "base": _base_ranger(
            "Explorador", 15, 48, _GENERIC_ATTACKS["ranger"],
            ("nature", "perception", "stealth", "survival"),
            dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
        ),
        "subclasses": {
            "beast_master": _base_ranger(
                "Maestro de Bestias", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="beast_master",
                beast_kind="land",
                beast_damage_type="slashing",
            ),
            "hunter": _base_ranger(
                "Cazador", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="hunter",
            ),
            "drakewarden": _base_ranger(
                "Campeón Dracónico", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="drakewarden",
                drake_essence="fire",
                drake_mobility="fly",
            ),
            "fey_wanderer": _base_ranger(
                "Vagabundo de las Hadas", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="fey_wanderer",
            ),
            "gloom_stalker": _base_ranger(
                "Acechador de las Sombras", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="gloom_stalker",
            ),
            "hollow_warden": _base_ranger(
                "Guardián Hueco", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="hollow_warden",
            ),
            "horizon_walker": _base_ranger(
                "Caminante del Horizonte", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="horizon_walker",
            ),
            "monster_slayer": _base_ranger(
                "Cazamonstruos", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="monster_slayer",
            ),
            "swarmkeeper": _base_ranger(
                "Guardián del Enjambre", 15, 48, _GENERIC_ATTACKS["ranger"],
                ("nature", "perception", "stealth", "survival"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="swarmkeeper",
            ),
        },
    },
    "sorcerer": {
        "base": _base_sorcerer(
            "Hechicero", 13, 42, _GENERIC_ATTACKS["sorcerer"],
            ("arcana", "deception"),
            dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
        ),
        "subclasses": {
            "draconic": _base_sorcerer(
                "Origen Dragónico", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="draconic",
            ),
            "wild_magic": _base_sorcerer(
                "Magia Salvaje", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="wild_magic",
            ),
            "aberrant_mind": _base_sorcerer(
                "Mente Aberrante", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="aberrant_mind",
            ),
            "clockwork_soul": _base_sorcerer(
                "Alma de Relojería", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="clockwork_soul",
            ),
            "divine_soul": _base_sorcerer(
                "Alma Divina", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="divine_soul",
            ),
            "shadow_magic": _base_sorcerer(
                "Magia de Sombras", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="shadow_magic",
            ),
            "storm_sorcery": _base_sorcerer(
                "Magia de Tormenta", 13, 42, _GENERIC_ATTACKS["sorcerer"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="storm_sorcery",
            ),
        },
    },
    "warlock": {
        "base": _base_warlock(
            "Hechicero", 13, 42, _GENERIC_ATTACKS["warlock"],
            ("arcana", "deception"),
            dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
        ),
        "subclasses": {
            "archfey": _base_warlock(
                "Arcafeo", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="archfey",
            ),
            "celestial": _base_warlock(
                "Celestial", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="celestial",
            ),
            "fathomless": _base_warlock(
                "Sin Fondo", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="fathomless",
            ),
            "fiend": _base_warlock(
                "Fiende", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="fiend",
            ),
            "genie": _base_warlock(
                "Genie", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="genie",
            ),
            "great_old_one": _base_warlock(
                "Gran Viejo Uno", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="great_old_one",
            ),
            "hexblade": _base_warlock(
                "Hechicero Espada", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="hexblade",
            ),
            "undead": _base_warlock(
                "No Muerto", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="undead",
            ),
            "undying": _base_warlock(
                "Inmortal", 13, 42, _GENERIC_ATTACKS["warlock"],
                ("arcana", "deception"),
                dict(str=8, dex=14, con=12, int=10, wis=12, cha=16),
                subclass_name="undying",
            ),
        },
    },
    "wizard": {
        "base": _base_wizard(
            "Mago", 13, 38, _GENERIC_ATTACKS["wizard"],
            ("arcana", "history"),
            dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
        ),
        "subclasses": {
            "abjuration": _base_wizard(
                "Abjurador", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="abjuration",
            ),
            "bladesinger": _base_wizard(
                "Bladesinger", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="bladesinger",
            ),
            "divination": _base_wizard(
                "Divinador", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="divination",
            ),
            "enchantment": _base_wizard(
                "Encantador", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="enchantment",
            ),
            "evocation": _base_wizard(
                "Evocador", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="evocation",
            ),
            "illusion": _base_wizard(
                "Ilusionista", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="illusion",
            ),
            "necromancy": _base_wizard(
                "Necromante", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="necromancy",
            ),
            "scribes": _base_wizard(
                "Escritorios", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="scribes",
            ),
            "transmutation": _base_wizard(
                "Transmutador", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="transmutation",
            ),
            "war": _base_wizard(
                "Guerrero", 13, 38, _GENERIC_ATTACKS["wizard"],
                ("arcana", "history"),
                dict(str=8, dex=14, con=12, int=16, wis=12, cha=10),
                subclass_name="war",
            ),
        },
    },
    "bard": {
        "base": _base_bard(
            "Bardo", 14, 45, _GENERIC_ATTACKS["bard"],
            ("deception", "insight", "performance"),
            dict(str=8, dex=14, con=12, int=12, wis=10, cha=16),
        ),
        "subclasses": {
            "creation": _base_bard(
                "Creador", 13, 38, _GENERIC_ATTACKS["bard"],
                ("stealth", "sleight-of-hand", "perception"),
                dict(str=10, dex=16, con=12, int=14, wis=10, cha=14),
                subclass_name="creation",
            ),
            "dance": _base_bard(
                "Bailarín", 13, 40, _GENERIC_ATTACKS["bard"],
                ("stealth", "deception", "insight"),
                dict(str=10, dex=16, con=12, int=14, wis=12, cha=14),
                subclass_name="dance",
            ),
            "eloquence": _base_bard(
                "Eloquencia", 13, 40, _GENERIC_ATTACKS["bard"],
                ("insight", "perception", "stealth"),
                dict(str=10, dex=16, con=14, int=12, wis=14, cha=14),
                subclass_name="eloquence",
            ),
            "glamour": _base_bard(
                "Glamour", 13, 38, _GENERIC_ATTACKS["bard"],
                ("deception", "insight", "persuasion"),
                dict(str=8, dex=16, con=12, int=16, wis=10, cha=14),
                subclass_name="glamour",
            ),
            "lore": _base_bard(
                "Lore", 13, 38, _GENERIC_ATTACKS["bard"],
                ("stealth", "insight", "perception"),
                dict(str=8, dex=16, con=12, int=14, wis=12, cha=14),
                subclass_name="lore",
            ),
            "spirits": _base_bard(
                "Espíritus", 13, 40, _GENERIC_ATTACKS["bard"],
                ("perception", "stealth", "insight"),
                dict(str=12, dex=16, con=14, int=10, wis=14, cha=8),
                subclass_name="spirits",
            ),
            "swords": _base_bard(
                "Espadas", 13, 38, _GENERIC_ATTACKS["bard"],
                ("stealth", "acrobatics", "insight"),
                dict(str=10, dex=16, con=12, int=16, wis=10, cha=14),
                subclass_name="swords",
            ),
            "valor": _base_bard(
                "Valor", 13, 38, _GENERIC_ATTACKS["bard"],
                ("acrobatics", "deception", "persuasion"),
                dict(str=8, dex=16, con=12, int=12, wis=10, cha=16),
                subclass_name="valor",
            ),
            "whispers": _base_bard(
                "Susurros", 13, 38, _GENERIC_ATTACKS["bard"],
                ("stealth", "sleight-of-hand", "perception"),
                dict(str=10, dex=16, con=12, int=14, wis=10, cha=14),
                subclass_name="whispers",
            ),
        },
    },
}


# Fase 2: cada plantilla lleva sus rasgos de raza y trasfondo para que
# generate/preview los devuelva sin llamadas a la API.
for _class_data in PARTY_TEMPLATES_BY_CLASS.values():
    for _template in [_class_data.get("base"), *(_class_data.get("subclasses") or {}).values()]:
        if _template:
            _template["race_traits"] = _RACE_TRAITS[_template["race"]]
            _template["background_traits"] = _BACKGROUND_TRAITS[_template["background"]]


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
    PARTY_TEMPLATES_BY_CLASS["sorcerer"]["base"],
    PARTY_TEMPLATES_BY_CLASS["warlock"]["base"],
    PARTY_TEMPLATES_BY_CLASS["wizard"]["base"],
    PARTY_TEMPLATES_BY_CLASS["bard"]["base"]
]

# Todas las plantillas (bases + todas las subclases) para selección aleatoria
PARTY_TEMPLATES_RANDOM = []
for class_data in PARTY_TEMPLATES_BY_CLASS.values():
    if class_data["base"]:
        PARTY_TEMPLATES_RANDOM.append(class_data["base"])
    if class_data.get("subclasses") and class_data is not PARTY_TEMPLATES_BY_CLASS.get("generic"):
        PARTY_TEMPLATES_RANDOM.extend(class_data["subclasses"].values())


__all__ = [
    "PARTY_TEMPLATES_BY_CLASS",
    "PARTY_TEMPLATES",
    "PARTY_TEMPLATES_RANDOM",
]