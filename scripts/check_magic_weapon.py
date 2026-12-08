import json
from dnd_sim.data.spell_parser import parse_spell
from dnd_sim.rules.spells import Spellcasting

data = json.load(open('cache/spells/magic-weapon.json'))
sc = Spellcasting(ability='wis', save_dc=15, attack_bonus=7, level=5)
spell = parse_spell(data, 'Test', sc)
print(f"kind: {spell.kind}")
print(f"ignored: {spell.ignored}")
print(f"supported: {spell.ignored == ''}")
print(f"level: {spell.level}")
print(f"concentration: {spell.concentration}")