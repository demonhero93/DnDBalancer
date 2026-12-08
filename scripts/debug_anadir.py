import json
from dnd_sim.data.class_spells import load_class_spell_list
from dnd_sim.rules.spells import hechizo_soportado
from dnd_sim.core.classes import ARCANA_DOMAIN_SPELLS

# Simulate _añadir_hechizos_dominio for level 5
nivel = 5
domain_indices = set()
for clvl, spells in ARCANA_DOMAIN_SPELLS.items():
    if clvl <= nivel:
        domain_indices.update(spells)
print("Domain indices:", domain_indices)

# Load wizard spells
wizard_spells = load_class_spell_list("wizard", nivel_lanzador=5)
print(f"Total wizard spells: {len(wizard_spells)}")

# Search for domain spells
found = []
for spell in wizard_spells:
    idx = getattr(spell, "index", None)
    if idx in domain_indices and hechizo_soportado(spell):
        found.append(spell.index)
        
print(f"Found: {found}")