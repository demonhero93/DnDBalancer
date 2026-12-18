"""Tests del Order Domain (Dominio del Orden, TCoE 2014)."""

from dnd_sim.core.abilities import Abilities
from dnd_sim.data.spell_parser import parse_spell
from dnd_sim.model.combatant import PlayerCharacter
from dnd_sim.rules.classes.cleric import apply_cleric
from dnd_sim.rules.classes.cleric.subclasses.order import apply_order
from dnd_sim.rules.spells import Spellcasting


def _pj_base(nivel: int = 3) -> PlayerCharacter:
    """Crea un PJ Clérigo nivel `nivel` con stats mínimos."""
    pj = PlayerCharacter(
        name="TestCleric",
        level=nivel,
        abilities=Abilities(str=10, dex=10, con=10, int=10, wis=16, cha=10),
        max_hp=30,
        ac=15,
        proficiency=2,
        attacks=[],
    )
    return pj


# ---------------------------------------------------------------------------
# 1) Divine Strike (nivel 8): SOLO psíquico (override)
# ---------------------------------------------------------------------------


def test_divine_strike_damage_types_order_domain():
    """Order Domain: Divine Strike usa SOLO psíquico (override, NO base)."""
    pj = _pj_base(nivel=8)
    apply_cleric(pj, level=8, lista=[])
    apply_order(pj, level=8, lista=[])
    rasgo_base = next(t for t in pj.traits if t.name == "Clérigo")

    # Verificar que divine_strike_damage_types es SOLO psíquico (override)
    expected = (("psychic", "psíquico"),)
    assert rasgo_base.divine_strike_damage_types == expected
    # Confirmar que NO tiene radiante/necrótico base
    assert ("radiant", "radiante") not in rasgo_base.divine_strike_damage_types
    assert ("necrotic", "necrótico") not in rasgo_base.divine_strike_damage_types


# ---------------------------------------------------------------------------
# 2) Spell Parsing para hechizos de dominio Order
# ---------------------------------------------------------------------------


def test_slow_spell_parsed_correctly():
    """Slow (nivel 3): condition SLOWED, concentración, área."""
    from pathlib import Path

    from dnd_sim.data.spell_parser import parse_spell
    from dnd_sim.rules.spells import Spellcasting

    Path(__file__).parents[2] / "fixtures" / "spells"
    # Crear fixture mock para Slow
    slow_data = {
        "index": "slow",
        "name": "Slow",
        "level": 3,
        "casting_time": "Action",
        "concentration": True,
        "duration": "1 minute",
        "school": {"index": "transmutation"},
        "description": "You alter time around up to six creatures of your choice in a 40-foot cube within range. Each target must succeed on a Wisdom saving throw or be affected by this spell for the duration. An affected target's speed is halved, it takes a -2 penalty to AC and Dexterity saving throws, and it can't use reactions. On its turn, it can use either an action or a bonus action, not both. Regardless of the creature's abilities or magic items, it can't make more than one melee or ranged attack during its turn. An affected target can make a Wisdom saving throw at the end of each of its turns. On a success, the effect ends for that target.",  # noqa: E501
        "range": "120 feet",
        "components": ["V", "S", "M"],
        "material": "a drop of molasses",
        "ritual": False,
        "damage": None,
        "heal": None,
        "area_of_effect": {"type": "cube", "size": 40},
        "dc": {"dc_type": {"index": "wis"}, "dc_success": "none"},
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(slow_data, "Test", sc)
    assert spell.kind == "condition"
    assert spell.concentration is True
    assert spell.area is True
    assert spell.condition is not None
    assert spell.condition.condition.name == "SLOWED"
    assert spell.dc_ability == "wis"


def test_compulsion_spell_parsed_correctly():
    """Compulsion (nivel 4): condition COMPULSION, concentración, área."""
    compulsion_data = {
        "index": "compulsion",
        "name": "Compulsion",
        "level": 4,
        "casting_time": "Action",
        "concentration": True,
        "duration": "1 minute",
        "school": {"index": "enchantment"},
        "description": "Creatures of your choice that you can see within range and that can hear you must make a Wisdom saving throw. A target automatically succeeds on this saving throw if it can't be charmed. On a failed save, a target is affected by this spell. Until the spell ends, you can use a bonus action on each of your turns to designate a direction that is horizontal to you. Each affected target must use as much of its movement as possible to move in that direction on its next turn. It can take its action before it moves. After moving in this way, it can make another Wisdom saving throw to try to end the effect. A target isn't compelled to move into an obviously deadly hazard, such as a fire or a pit. An affected target can make a Wisdom saving throw at the end of each of its turns, ending the effect on itself on a success.",  # noqa: E501
        "range": "30 feet",
        "components": ["V", "S"],
        "ritual": False,
        "damage": None,
        "heal": None,
        "dc": {"dc_type": {"index": "wis"}, "dc_success": "none"},
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(compulsion_data, "Test", sc)
    assert spell.kind == "condition"
    assert spell.concentration is True
    assert spell.area is True
    assert spell.condition is not None
    assert spell.condition.condition.name == "COMPULSION"
    assert spell.dc_ability == "wis"


def test_dominate_person_spell_parsed_correctly():
    """Dominate Person (nivel 5): condition CHARMED, concentración."""
    dominate_data = {
        "index": "dominate-person",
        "name": "Dominate Person",
        "level": 5,
        "casting_time": "Action",
        "concentration": True,
        "duration": "1 minute",
        "school": {"index": "enchantment"},
        "description": 'You attempt to beguile a humanoid that you can see within range. It must succeed on a Wisdom saving throw or be charmed by you for the duration. While the target is charmed, you have a telepathic link with it as long as the two of you are on the same plane of existence. You can use this telepathic link to issue commands to the creature while you are conscious (no action required), which it does its best to obey. You can specify a simple and general course of action, such as "Attack that creature," "Run over there," or "Fetch that object." The creature can make a Wisdom saving throw at the end of each of its turns. On a success, the effect ends for that target.',  # noqa: E501
        "range": "60 feet",
        "components": ["V", "S"],
        "ritual": False,
        "damage": None,
        "heal": None,
        "dc": {"dc_type": {"index": "wis"}, "dc_success": "none"},
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(dominate_data, "Test", sc)
    assert spell.kind == "condition"
    assert spell.concentration is True
    assert spell.area is False
    assert spell.condition is not None
    assert spell.condition.condition.name == "CHARMED"
    assert spell.dc_ability == "wis"


def test_mass_healing_word_spell_parsed_correctly():
    """Mass Healing Word (nivel 3): bonus action, cura 2d4+mod, área."""
    mhw_data = {
        "index": "mass-healing-word",
        "name": "Mass Healing Word",
        "level": 3,
        "casting_time": "Bonus Action",
        "concentration": False,
        "duration": "Instantaneous",
        "school": {"index": "evocation"},
        "description": "As you call out words of restoration, up to six creatures of your choice that you can see within range regain hit points equal to 2d4 + your spellcasting ability modifier. This spell has no effect on undead or constructs. At Higher Levels: When you cast this spell using a spell slot of 4th level or higher, the healing increases by 1d4 for each slot level above 3rd.",  # noqa: E501
        "range": "60 feet",
        "components": ["V"],
        "ritual": False,
        "damage": None,
        "heal": None,
        "dc": None,
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(mhw_data, "Test", sc)
    assert spell.kind == "heal"
    assert spell.action_type.name == "BONUS_ACTION"
    assert spell.area is True
    assert "2d4" in spell.heal


def test_zone_of_truth_marked_ignored():
    """Zone of Truth (nivel 2): utilidad, marcada como ignorada."""
    zot_data = {
        "index": "zone-of-truth",
        "name": "Zone of Truth",
        "level": 2,
        "casting_time": "Action",
        "concentration": True,
        "duration": "10 minutes",
        "school": {"index": "enchantment"},
        "description": "You create a magical zone that guards against deception in a 15-foot-radius sphere centered on a point of your choice within range. Until the spell ends, a creature that enters the spell's area for the first time on a turn or starts its turn there must make a Charisma saving throw. On a failed save, a creature can't speak a deliberate lie while in the radius. You know whether each creature succeeds or fails on its saving throw. An affected creature is aware of the spell and can thus avoid answering questions to which it would normally respond with a lie. Such a creature can be evasive in its answers as long as it remains within the boundaries of the truth.",  # noqa: E501
        "range": "60 feet",
        "components": ["V", "S"],
        "ritual": False,
        "damage": None,
        "heal": None,
        "dc": {"dc_type": {"index": "cha"}, "dc_success": "none"},
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(zot_data, "Test", sc)
    assert spell.ignored is not None
    assert "utilidad" in spell.ignored.lower()


def test_locate_creature_marked_ignored():
    """Locate Creature (nivel 4): utilidad, marcada como ignorada."""
    lc_data = {
        "index": "locate-creature",
        "name": "Locate Creature",
        "level": 4,
        "casting_time": "Action",
        "concentration": True,
        "duration": "1 hour",
        "school": {"index": "divination"},
        "description": "Describe or name a creature that is familiar to you. You sense the direction to the creature's location, as long as that creature is within 1,000 feet of you. If the creature is moving, you know the direction of its movement. The spell can locate a specific creature known to you, or the nearest creature of a specific kind (such as a human or a unicorn), so long as you have seen such a creature up close—within 30 feet—at least once. Creatures running water, 10 feet or wider, block the spell.",  # noqa: E501
        "range": "Self",
        "components": ["V", "S", "M"],
        "material": "a bit of fur from a bloodhound",
        "ritual": False,
        "damage": None,
        "heal": None,
        "dc": None,
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(lc_data, "Test", sc)
    assert spell.ignored is not None
    assert "utilidad" in spell.ignored.lower()


def test_commune_marked_ignored():
    """Commune (nivel 5): ritual, marcada como ignorada."""
    commune_data = {
        "index": "commune",
        "name": "Commune",
        "level": 5,
        "casting_time": "1 minute",
        "concentration": False,
        "duration": "1 minute",
        "school": {"index": "divination"},
        "description": "You contact your deity or a divine proxy and ask up to three questions that can be answered with a yes or no. You must ask your questions before the spell ends. You receive a correct answer for each question. Divine beings aren't necessarily omniscient, so you might receive \"unclear\" as an answer for a question that pertains to information beyond the deity's knowledge. In a situation where the answer is unclear, the DM might give you a short explanation. If you cast the spell two or more times before finishing your next long rest, there is a 25 percent chance for each casting after the first that you get no answer.",  # noqa: E501
        "range": "Self",
        "components": ["V", "S", "M"],
        "material": "incense and a vial of holy or unholy water",
        "ritual": True,
        "damage": None,
        "heal": None,
        "dc": None,
    }
    sc = Spellcasting(ability="int", save_dc=20, attack_bonus=12, level=18)
    spell = parse_spell(commune_data, "Test", sc)
    assert spell.ignored is not None
    assert "ritual" in spell.ignored.lower()
